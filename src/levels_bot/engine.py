"""One engine for every mode: trades in, journal events and broker orders out."""

import math
from collections.abc import Iterable
from dataclasses import asdict, dataclass
from datetime import date, time

import pandas as pd

from .config import Config
from .confidence import Confidence
from .keylevel import KeyLevel
from .levels import prior_levels, rth_levels
from .mmm import MMM
from .flip import Flip
from .v3 import V3
from .sweep import Sweep
from .sessions import ET, is_rth, trading_day
from .types import Broker, ClosedTrade, Journal, Order, Trade

_HOUR_NS = 3_600_000_000_000
_DAY_ROLL = time(18, 0)  # trading day rolls here; stop forcing flats after it


@dataclass
class Account:
    """Balance and blow-up state; shared across the engines of one grid run (one per contract roll)."""
    balance: float
    blown_on: date | None = None
    never_blow: bool = False  # analysis only (--noblow): sizing unchanged, the blown stop is skipped


class Engine:
    def __init__(self, config: Config, broker: Broker, journal: Journal,
                 bars_1h: pd.DataFrame | None = None, prior_cache: dict | None = None,
                 account: Account | None = None, bars_1m: pd.DataFrame | None = None) -> None:
        self.cfg, self.broker, self.journal, self.bars = config, broker, journal, bars_1h
        self.prior_cache = prior_cache  # clock hour -> prior_levels, shared across engines on the same bars
        self.account = account if account is not None else Account(config.account.start_balance)
        self._pending_ctx: dict = {}
        self._ts_ns = 0
        self.trading = True  # False = warm-up: track state, never enter
        self.inst = config.instrument
        self._hour: int | None = None
        self._prior: dict[str, float] = {}
        self._rth: dict = {}  # trading day -> {price: RTH volume}
        self._day = None
        strat = {"keylevel": KeyLevel, "sweep": Sweep, "confidence": Confidence, "flip": Flip, "v3": V3}.get(config.strategy.setup, MMM)
        # the confidence model prices costs in R, so it needs the contract's dollar maths
        slip_usd = config.slippage_ticks * self.inst.tick_size * self.inst.point_value
        extra = ({"point_value": self.inst.point_value, "cost_usd": 2 * self.inst.commission_per_side + slip_usd}
                 if strat is Confidence else {"bars_1m": bars_1m} if issubclass(strat, Flip) else {})
        self.strat = strat(config.strategy, self.inst.tick_size, bars_1h, prior_cache, **extra)
        self._reset_day()

    def _reset_day(self) -> None:
        self.trades_today, self.day_pnl, self.flattened = 0, 0.0, False
        r = self.cfg.risk  # compounding: the daily cap keeps its share of the account (e.g. $800 of $3,000)
        self.day_cap = r.max_daily_loss * (self.account.balance / self.cfg.account.start_balance if r.risk_pct else 1)
        self._last_skip = None
        self.strat.reset()

    def on_trade(self, trade: Trade) -> None:
        ts = trade.ts
        self._ts_ns = trade.ts_ns
        day = trading_day(ts)
        if day != self._day:
            # Nothing carries into a new trading day: an early close never reaches the 15:55 flatten.
            self.cancel_pending("day_roll")
            self._exit(self.broker.flatten(trade))
            self._day = day
            self._reset_day()
        rth = is_rth(ts)
        if rth:
            vol = self._rth.setdefault(day, {})
            vol[trade.price] = vol.get(trade.price, 0) + trade.size
            self.strat.on_trade(trade, day, self._phase)  # candles and phases advance even while a trade is open

        # Time-based cancel goes before the fill: a real order is pulled at kz_end, before any later print can fill it.
        if self.broker.pending is not None and (why := self.strat.cancel_reason(trade)) in ("killzone_end", "timeout", "target_first"):
            self.cancel_pending(why)
        closed = self.broker.on_trade(trade)
        self._journal_fill(trade)  # before the exit: a fill can be stopped on the same print
        self._exit(closed)
        if rth and self.broker.position is not None and (part := getattr(self.strat, "partial", None)):
            if (step := part(trade, self.broker.position)) is not None:
                self._partial(trade, step)
        if rth and self.broker.position is not None and (manage := getattr(self.strat, "manage", None)):
            self.strat.move_reason = None
            if (stop := manage(trade, self.broker.position)) is not None:  # trade management: move the resting stop
                self.broker.modify_stop(stop)
                self._journal_stop(trade, stop, self.strat.move_reason)
        if self.cfg.flatten <= ts.astimezone(ET).time() < _DAY_ROLL:
            self.flattened = True
            self.cancel_pending("flatten")
            self._exit(self.broker.flatten(trade))
        # The hook also runs while a limit order rests, so the strategy can cancel it (target hit first,
        # zone invalidated, kill zone over); _enter refuses a second order.
        if self.trading and rth and not self.flattened and self.broker.position is None:
            self._checklist(trade, day)
        elif (p := self.strat.plan) is not None:
            # Every plan must end in a fill or a journalled reason; warm-up/flatten/open position used to drop it silently.
            reason = "warmup" if not self.trading else "position_open" if self.broker.position is not None else "flattened"
            ctx = {k: v for k, v in p.ctx.items() if k != "size_mode"}  # same event shape as _enter, which takes it as an arg
            self.journal.record({**ctx, "type": "signal", "ts_ns": trade.ts_ns, "price": trade.price if p.limit is None else p.limit,
                                 "side": p.side, "stop": p.stop, "target": p.target, "qty": 0, "taken": False, "reason": reason})
            self.strat.release()  # don't leave the strategy armed

    def _checklist(self, trade: Trade, day) -> None:
        """Place the limit order the strategy planned, or cancel a resting one."""
        m = self.strat
        if m.plan is not None:
            p = m.plan
            if not self._enter(trade, p.side, p.stop, p.target, limit=p.limit, risk_mult=m.risk_mult, risk_frac=p.f, **p.ctx):
                m.release()  # rejected: the strategy is told its order never existed
        elif self.broker.pending is not None and (why := m.cancel_reason(trade)):
            self.cancel_pending(why)

    def _phase(self, event: dict) -> None:
        self.journal.record({"type": "phase", **event})

    def _journal_stop(self, trade: Trade, stop: float, reason: str | None) -> None:
        self.journal.record({"type": "stop_move", "ts_ns": trade.ts_ns, "stop": stop,
                             **({"reason": reason} if reason else {})})

    def _partial(self, trade: Trade, step: dict) -> None:
        """Section 15 partial: close step["k"] contracts at market (none with one contract), then lock the stop."""
        k, pos = step["k"], self.broker.position
        sign = 1 if pos.side == "long" else -1
        fill = trade.price - sign * self.cfg.slippage_ticks * self.inst.tick_size
        if k:
            closed = self.broker.partial_close(trade, k)
            fill = closed.exit_price
            self.day_pnl += closed.pnl
            self.account.balance += closed.pnl
        self.journal.record({"type": "partial", "ts_ns": trade.ts_ns, "price": trade.price, "fill": fill, "qty": k,
                             "qty_open": pos.qty - k, "p": step["p"], "trigger": step["trigger"], "stop": step["stop"]})
        if sign * (step["stop"] - pos.stop) > 0:
            self.broker.modify_stop(step["stop"])
            self._journal_stop(trade, step["stop"], "lock")

    def _exit(self, closed: ClosedTrade | None) -> None:
        if closed is None:
            return
        if self.strat.plan is None:  # a plan made on this same print still goes through _checklist, which releases on reject
            self.strat.release()
        self.day_pnl += closed.pnl
        self.account.balance += closed.pnl
        self.journal.record({"type": "exit", "ts_ns": closed.exit_ts_ns, **asdict(closed)})
        self._check_blown(closed.exit_ts_ns)

    def _check_blown(self, ts_ns: int) -> bool:
        """Blown = the balance can't fund a full-risk trade; trading stops for the rest of the run."""
        acct = self.account
        if acct.blown_on is None and not acct.never_blow and acct.balance < self.cfg.risk.max_loss_per_trade:
            acct.blown_on = self._day
            self.cancel_pending("blown")
            self.journal.record({"type": "blown", "ts_ns": ts_ns, "date": str(self._day), "balance": acct.balance})
        return acct.blown_on is not None

    def _journal_fill(self, trade: Trade) -> None:
        fill = self.broker.pop_fill()
        if fill is None:
            return
        o, price = fill
        self.trades_today += 1  # a limit order counts when it fills
        self.journal.record({**self._pending_ctx, "type": "entry", "ts_ns": trade.ts_ns, "side": o.side,
                             "qty": o.qty, "price": price, "stop": o.stop, "target": o.target})
        self._pending_ctx = {}

    def cancel_pending(self, reason: str) -> None:
        """Cancel the resting limit order (kill zone over, setup invalidated...) and journal why."""
        o = self.broker.cancel()
        if o is not None:
            self.strat.release()
            self.journal.record({**self._pending_ctx, "type": "cancel", "ts_ns": self._ts_ns, "side": o.side,
                                 "limit": o.limit, "reason": reason})
            self._pending_ctx = {}

    def finish(self, trade: Trade) -> None:
        """Flatten any open position at `trade` and journal it (end of feed); drop any resting order."""
        self.cancel_pending("end_of_data")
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

    def _enter(self, trade: Trade, side: str, stop: float, target: float, limit: float | None = None,
               risk_mult: float = 1.0, risk_frac: float | None = None,
               size_mult: float = 1.0, size_mode: str = "risk", **context) -> bool:
        """Risk-check, size and submit a market entry (or a resting limit one); `context` is journalled.

        A limit order is checked and sized at the limit price. risk_mult scales max_loss_per_trade (bias).
        size_mult/size_mode (v3 high-C sizing): "risk" scales the risk budget; "qty" scales the contracts of a trade that
        already fits at 1x, still capped by the remaining daily loss and the balance.
        risk_frac (confidence model) instead risks that fraction of the current balance, with the same per-contract
        cost as every model (STRATEGY.md section 10: floor(risk / (S x $/pt + 2 ticks slippage + round-trip commission)))
        Returns True if an order was sent; False, without journalling, while another order rests.
        """
        if self.broker.pending is not None:
            return False
        tick, px = self.inst.tick_size, trade.price if limit is None else limit
        sign = 1 if side == "long" else -1
        # A stop only triggers on the tick grid: snap away from entry so sizing sees the loss the broker will fill.
        stop = (math.floor if sign == 1 else math.ceil)(stop / tick + sign * 1e-9) * tick
        qty, reason = 0, None
        risk = self.cfg.risk
        if self._check_blown(trade.ts_ns):  # also catches a start balance below one trade's risk
            reason = "blown"
        elif self.trades_today >= risk.max_trades_per_day:
            reason = "max_trades"
        elif self.day_pnl <= -self.day_cap:
            reason = "max_daily_loss"
        elif limit is not None and sign * (trade.price - limit) <= 0:
            reason = "limit_marketable"  # a real broker fills at market at once; the sim would wait and fill worse
        elif sign * (target - px) <= self.cfg.slippage_ticks * tick + 1e-9:
            reason = "no_room"  # entry slippage would eat the whole move to target
        elif sign * (px - stop) <= 0:
            reason = "bad_stop"
        elif abs(px - stop) < self.cfg.min_stop_ticks * tick - 1e-9:
            reason = "too_tight"
        elif self.cfg.max_stop_ticks and abs(px - stop) > self.cfg.max_stop_ticks * tick + 1e-9:
            reason = "too_wide"
        else:
            # Size on the worst-case stop-out: entry and stop both slip, and both sides pay commission.
            per_contract = ((abs(px - stop) + 2 * self.cfg.slippage_ticks * tick) * self.inst.point_value
                            + 2 * self.inst.commission_per_side)
            want = (risk.risk_pct * self.account.balance if risk.risk_pct else risk.max_loss_per_trade) * risk_mult * (size_mult if size_mode == "risk" else 1.0) if risk_frac is None else risk_frac * self.account.balance
            allowed = min(want, self.day_cap + self.day_pnl, self.account.balance)
            qty = int(allowed // per_contract)
            if qty == 0:
                reason = "risk_too_wide"
            elif size_mode == "qty" and size_mult > 1:
                cap = int(min(self.day_cap + self.day_pnl, self.account.balance) // per_contract)
                qty = min(int(qty * size_mult + 1e-9), cap)  # cap >= the 1x qty: both come from the same remaining-loss limit

        if size_mult != 1:
            context["size_mult"] = size_mult  # audit trail on the signal and the entry (kept out of context when off)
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
        fill = self.broker.submit(Order(side, qty, stop, target, limit), trade)
        if limit is not None:
            self._pending_ctx = context  # the entry is journalled when it fills
            return True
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
