"""One engine for every mode: trades in, journal events and broker orders out."""

from collections.abc import Iterable
from dataclasses import asdict
from datetime import time

import pandas as pd

from .config import Config
from .delta import RollingDelta
from .levels import prior_levels, rth_levels
from .sessions import ET, is_rth, trading_day
from .swings import SwingTracker
from .types import Broker, ClosedTrade, Journal, Order, Trade

_HOUR_NS = 3_600_000_000_000
_DAY_ROLL = time(18, 0)  # trading day rolls here; stop forcing flats after it


class Engine:
    def __init__(self, config: Config, broker: Broker, journal: Journal,
                 bars_1h: pd.DataFrame | None = None) -> None:
        self.cfg, self.broker, self.journal, self.bars = config, broker, journal, bars_1h
        self.inst = config.instrument
        d = config.delta
        self.delta = RollingDelta(d.window_s, d.influx_pct, d.min_volume)
        self.swings = SwingTracker(config.swing.min_move_ticks, self.inst.tick_size)
        self._hour: int | None = None
        self._prior: dict[str, float] = {}
        self._rth: dict = {}  # trading day -> [low, high] of RTH trades
        self._day = None
        self._reset_day()

    def _reset_day(self) -> None:
        self.trades_today, self.day_pnl, self.flattened = 0, 0.0, False
        self._last_skip = None

    def on_trade(self, trade: Trade) -> None:
        ts = trade.ts
        day = trading_day(ts)
        if day != self._day:
            self._day = day
            self._reset_day()
        self.delta.update(trade.ts_ns, trade.size, trade.side)
        self.swings.update(trade.price)
        rth = is_rth(ts)
        if rth:
            lo_hi = self._rth.setdefault(day, [trade.price, trade.price])
            lo_hi[0], lo_hi[1] = min(lo_hi[0], trade.price), max(lo_hi[1], trade.price)

        self._exit(self.broker.on_trade(trade))
        if self.cfg.flatten <= ts.astimezone(ET).time() < _DAY_ROLL:
            self.flattened = True
            self._exit(self.broker.flatten(trade))
        if rth and not self.flattened and self.broker.position is None:
            self._checklist(trade, day)

    def _exit(self, closed: ClosedTrade | None) -> None:
        if closed is None:
            return
        self.day_pnl += closed.pnl
        self.journal.record({"type": "exit", "ts_ns": closed.exit_ts_ns, **asdict(closed)})

    def finish(self, trade: Trade) -> None:
        """Flatten any open position at `trade` and journal it (end of feed)."""
        self._exit(self.broker.flatten(trade))

    def _levels(self, trade: Trade, day) -> list[tuple[str, float]]:
        h = trade.ts_ns // _HOUR_NS
        if h != self._hour:  # prior_levels regroups all history, so once per clock hour
            self._hour = h
            now = pd.Timestamp(trade.ts)
            past = self.bars[self.bars.index < now.floor("h")] if self.bars is not None else None
            self._prior = prior_levels(past, now) if past is not None and len(past) else {}
        out = dict(self._prior)
        prev = max((d for d in self._rth if d < day), default=None)
        if prev is not None:
            out.update(rth_levels(self._rth[prev]))
        return list(out.items()) + [("swing", p) for p in self.swings.levels]

    def _checklist(self, trade: Trade, day) -> None:
        side = {"buy": "long", "sell": "short"}.get(self.delta.influx())
        if side is None:
            return
        tick, px = self.inst.tick_size, trade.price
        band = self.cfg.at_level_ticks * tick
        levels = self._levels(trade, day)
        sign = 1 if side == "long" else -1
        # Longs bounce off support (level <= px), shorts off resistance: a level on the wrong
        # side would give a 1-tick stop and a huge size.
        near = [(n, p) for n, p in levels if 0 <= sign * (px - p) <= band + 1e-9]
        if not near:
            return
        name, lvl = min(near, key=lambda np: abs(px - np[1]))
        stop = lvl - sign * self.cfg.stop_ticks * tick
        # The nearest level ahead is the target, even inside the at-level band (trader's call).
        ahead = [p for _, p in levels if sign * (p - px) > 1e-9]
        target = min(ahead, key=lambda p: abs(p - px)) if ahead else None
        qty, reason = 0, None
        risk = self.cfg.risk
        if self.trades_today >= risk.max_trades_per_day:
            reason = "max_trades"
        elif self.day_pnl <= -risk.max_daily_loss:
            reason = "max_daily_loss"
        elif target is None:
            reason = "no_target"
        elif sign * (target - px) <= self.cfg.slippage_ticks * tick + 1e-9:
            reason = "no_room"  # entry slippage would eat the whole move to target
        elif sign * (px - stop) <= 0:
            reason = "bad_stop"
        else:
            # Size on the worst-case stop-out: entry and stop both slip, and both sides pay commission.
            per_contract = ((abs(px - stop) + 2 * self.cfg.slippage_ticks * tick) * self.inst.point_value
                            + 2 * self.inst.commission_per_side)
            allowed = min(risk.max_loss_per_trade, risk.max_daily_loss + self.day_pnl)
            qty = int(allowed // per_contract)
            if qty == 0:
                reason = "risk_too_wide"

        event = {"type": "signal", "ts_ns": trade.ts_ns, "price": px, "side": side,
                 "level": name, "level_price": lvl, "stop": stop, "target": target, "qty": qty,
                 "buy_volume": self.delta.buy_volume, "sell_volume": self.delta.sell_volume,
                 "delta": self.delta.delta, "taken": reason is None, "reason": reason}
        if reason is not None:
            # don't repeat the same skipped signal, but a new reason is news
            if self._last_skip != (side, name, lvl, reason):
                self._last_skip = (side, name, lvl, reason)
                self.journal.record(event)
            return
        self._last_skip = None
        self.journal.record(event)
        fill = self.broker.submit(Order(side, qty, stop, target), trade)
        self.trades_today += 1
        self.journal.record({"type": "entry", "ts_ns": trade.ts_ns, "side": side, "qty": qty,
                             "price": fill, "stop": stop, "target": target, "level": name})


def run(feed: Iterable[Trade], engine: Engine) -> None:
    trade = None
    try:
        for trade in feed:
            engine.on_trade(trade)
    except KeyboardInterrupt:  # Ctrl-C is how a replay is stopped: close out and report, not a traceback
        engine.journal.record({"type": "interrupted", "ts_ns": trade.ts_ns if trade else None})
    # A position still open when the data ends would silently vanish from the report.
    if trade is not None:
        engine.finish(trade)
