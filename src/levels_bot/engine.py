"""One engine for every mode: trades in, journal events and broker orders out."""

import math
from collections.abc import Iterable
from dataclasses import asdict
from datetime import time

import pandas as pd

from .config import Config
from .levels import prior_levels, rth_levels
from .sessions import ET, is_rth, trading_day
from .types import Broker, ClosedTrade, Journal, Order, Trade

_HOUR_NS = 3_600_000_000_000
_DAY_ROLL = time(18, 0)  # trading day rolls here; stop forcing flats after it


class Engine:
    def __init__(self, config: Config, broker: Broker, journal: Journal,
                 bars_1h: pd.DataFrame | None = None, prior_cache: dict | None = None) -> None:
        self.cfg, self.broker, self.journal, self.bars = config, broker, journal, bars_1h
        self.prior_cache = prior_cache  # clock hour -> prior_levels, shared across engines on the same bars
        self.trading = True  # False = warm-up: track state, never enter
        self.inst = config.instrument
        self._hour: int | None = None
        self._prior: dict[str, float] = {}
        self._rth: dict = {}  # trading day -> {price: RTH volume}
        self._day = None
        self._reset_day()

    def _reset_day(self) -> None:
        self.trades_today, self.day_pnl, self.flattened = 0, 0.0, False
        self._last_skip = None

    def on_trade(self, trade: Trade) -> None:
        ts = trade.ts
        day = trading_day(ts)
        if day != self._day:
            # Nothing carries into a new trading day: an early close never reaches the 15:55 flatten.
            self._exit(self.broker.flatten(trade))
            self._day = day
            self._reset_day()
        rth = is_rth(ts)
        if rth:
            vol = self._rth.setdefault(day, {})
            vol[trade.price] = vol.get(trade.price, 0) + trade.size

        self._exit(self.broker.on_trade(trade))
        if self.cfg.flatten <= ts.astimezone(ET).time() < _DAY_ROLL:
            self.flattened = True
            self._exit(self.broker.flatten(trade))
        if self.trading and rth and not self.flattened and self.broker.position is None:
            self._checklist(trade, day)

    def _checklist(self, trade: Trade, day) -> None:
        """Strategy hook: decide whether to enter on this trade, then call _enter. No strategy yet (M7)."""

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
            cache = self.prior_cache
            if cache is not None and h in cache:
                self._prior = cache[h]
            else:
                now = pd.Timestamp(trade.ts)
                past = self.bars[self.bars.index < now.floor("h")] if self.bars is not None else None
                self._prior = prior_levels(past, now) if past is not None and len(past) else {}
                if cache is not None:
                    cache[h] = self._prior
        out = dict(self._prior)
        prev = max((d for d in self._rth if d < day), default=None)
        if prev is not None:
            out.update(rth_levels(self._rth[prev]))
        return list(out.items())

    def _enter(self, trade: Trade, side: str, stop: float, target: float, **context) -> bool:
        """Risk-check, size and submit a market entry; `context` (level, reason for the setup...) is journalled.

        Returns True if an order was sent.
        """
        tick, px = self.inst.tick_size, trade.price
        sign = 1 if side == "long" else -1
        # A stop only triggers on the tick grid: snap away from entry so sizing sees the loss the broker will fill.
        stop = (math.floor if sign == 1 else math.ceil)(stop / tick + sign * 1e-9) * tick
        qty, reason = 0, None
        risk = self.cfg.risk
        if self.trades_today >= risk.max_trades_per_day:
            reason = "max_trades"
        elif self.day_pnl <= -risk.max_daily_loss:
            reason = "max_daily_loss"
        elif sign * (target - px) <= self.cfg.slippage_ticks * tick + 1e-9:
            reason = "no_room"  # entry slippage would eat the whole move to target
        elif sign * (px - stop) <= 0:
            reason = "bad_stop"
        elif abs(px - stop) < self.cfg.min_stop_ticks * tick - 1e-9:
            reason = "too_tight"
        else:
            # Size on the worst-case stop-out: entry and stop both slip, and both sides pay commission.
            per_contract = ((abs(px - stop) + 2 * self.cfg.slippage_ticks * tick) * self.inst.point_value
                            + 2 * self.inst.commission_per_side)
            allowed = min(risk.max_loss_per_trade, risk.max_daily_loss + self.day_pnl)
            qty = int(allowed // per_contract)
            if qty == 0:
                reason = "risk_too_wide"

        # context first, so a strategy key named like a core field can't overwrite it
        event = {**context, "type": "signal", "ts_ns": trade.ts_ns, "price": px, "side": side, "stop": stop,
                 "target": target, "qty": qty, "taken": reason is None, "reason": reason}
        if reason is not None:
            # don't repeat the same skipped signal, but a new reason is news
            key = (side, stop, target, reason)
            if self._last_skip != key:
                self._last_skip = key
                self.journal.record(event)
            return False
        self._last_skip = None
        self.journal.record(event)
        fill = self.broker.submit(Order(side, qty, stop, target), trade)
        self.trades_today += 1
        self.journal.record({**context, "type": "entry", "ts_ns": trade.ts_ns, "side": side, "qty": qty,
                             "price": fill, "stop": stop, "target": target})
        return True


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
