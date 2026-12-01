"""Structure flip model (STRATEGY.md section 11, locked): the first 5m close beyond the most recent confirmed 15m
swing, inside a kill zone, enters at market on the next print with a 1R target.

Phases: 1 trigger -> 2 entry or skip (no_stop). Each 15m swing is spent by its first close beyond it, whether or
not that close was in a kill zone.
"""

from dataclasses import dataclass, field
from datetime import datetime, timedelta

import pandas as pd

from .candles import NS_PER_MIN, Candle, CandleBuilder
from .confidence import _ceil_ticks, atr
from .config import StrategyCfg
from .ict import swings
from .mmm import _EPS, Plan, _et, kill_zone
from .sessions import ET
from .types import Trade


def _agg(rows, minutes: int) -> list[Candle]:
    """Clock-aligned candles from 1-minute (start_ns, o, h, l, c, v) rows, the same buckets as CandleBuilder."""
    w, out = minutes * NS_PER_MIN, []
    for t, o, h, l, c, v in rows:
        k = t // w * w
        if out and out[-1].start_ns == k:
            x = out[-1]
            out[-1] = Candle(k, x.open, max(x.high, h), min(x.low, l), c, x.volume + v, 0, 0)
        else:
            out.append(Candle(k, o, h, l, c, v, 0, 0))
    return out


def seed_window(day, bars_1m) -> tuple[pd.Timestamp, pd.Timestamp] | None:
    """Previous trading day 09:30 ET -> `day` 09:30 ET. A trading day is one with 1m bars in its [09:30, 16:00)
    session (half days count), so holidays and weekends are skipped from the data. None if none within 7 days."""
    at = lambda d, h, m: pd.Timestamp(datetime(d.year, d.month, d.day, h, m, tzinfo=ET))
    for back in range(1, 8):
        prev = day - timedelta(days=back)
        if len(bars_1m.loc[at(prev, 9, 30):at(prev, 16, 0)].loc[lambda b: b.index < at(prev, 16, 0)]):
            return at(prev, 9, 30), at(day, 9, 30)
    return None


@dataclass
class Flip:
    cfg: StrategyCfg
    tick: float
    bars: pd.DataFrame | None = None  # unused; keeps the strategy constructor signature shared with the others
    memo: dict | None = None
    bars_1m: pd.DataFrame | None = None  # ES 1-minute bars, only used when cfg.flip_seed == "overnight"
    plan: Plan | None = None
    risk_mult: float = 1.0
    _b5: CandleBuilder = field(default_factory=lambda: CandleBuilder(5))
    _b15: CandleBuilder = field(default_factory=lambda: CandleBuilder(15))
    c15: list = field(default_factory=list)
    _spent: set = field(default_factory=set)  # (kind, swing candle start_ns) already broken once
    _seeded: bool = False

    def reset(self) -> None:
        self.__init__(self.cfg, self.tick, self.bars, self.memo, bars_1m=self.bars_1m)

    def _seed(self, trade: Trade, day, log) -> None:
        """STRATEGY.md 11b: 15m candles from the 1m bars closed before 09:30, swings broken by a pre-open 5m close
        spent. Without bars for the window the day runs as v1 and says so."""
        win = None if self.bars_1m is None else seed_window(day, self.bars_1m)
        sub = None
        if win:
            lo, hi = win
            sub = self.bars_1m.loc[lo:hi]
            # [lo, hi): a bar starting 09:29 closes at 09:30 and counts, one starting 09:30 does not
            sub = sub[sub.index < hi]
        if sub is None or sub.empty:
            log({"phase": 0, "name": "seed_missing", "ts_ns": trade.ts_ns, "reason": "no_1m_bars"})
            return
        rows = [(t.value, r.open, r.high, r.low, r.close, r.volume) for t, r in zip(sub.index, sub.itertuples())]
        seed15, w15, i = _agg(rows, 15), 15 * NS_PER_MIN, 0
        for c in _agg(rows, 5):  # judge each pre-open 5m close against the swings confirmed by then; never trade
            while i < len(seed15) and seed15[i].start_ns + w15 <= c.start_ns + 5 * NS_PER_MIN:
                i += 1
            self._check(c, seed15[:i], None, log)
        self.c15 = seed15
        log({"phase": 0, "name": "seed", "ts_ns": trade.ts_ns, "bars_1m": len(rows), "c15": len(seed15),
             "spent": len(self._spent)})

    def on_trade(self, trade: Trade, day, log) -> None:
        self.plan = None
        if not self._seeded:
            self._seeded = True
            if self.cfg.flip_seed == "overnight":
                self._seed(trade, day, log)
        if c := self._b15.update(trade):
            self.c15.append(c)
        if c := self._b5.update(trade):  # this print is the first of the next candle = the entry print
            self._check(c, self.c15, trade, log)

    def _check(self, c, c15, trade: Trade | None, log) -> None:
        """5m candle c just closed. The first close beyond a swing spends it; it trades only with a live `trade`."""
        sw = swings(c15, self.cfg.swing_n)  # confirmed only: needs n closed candles on the right
        for side, kind in (("long", "high"), ("short", "low")):
            last = next((s for s in reversed(sw) if s.kind == kind), None)
            if last is None:
                continue
            key = (kind, c15[last.index].start_ns)
            if key in self._spent or not (c.close > last.price if side == "long" else c.close < last.price):
                continue
            self._spent.add(key)
            if trade is not None and kill_zone(self.cfg, _et(trade.ts_ns).time()) is not None:
                self._trigger(side, last.price, trade, sw, log)

    def _stop(self, d: int, entry: float, sw) -> float | None:
        """S = max(distance to 2 ticks beyond the latest confirmed 15m swing on the other side, 0.5 x ATR(15m, 14))."""
        t = self.tick
        opp = next((s for s in reversed(sw) if s.kind == ("low" if d == 1 else "high")), None)
        a = atr(self.c15)
        cand = [x for x in (d * (entry - (opp.price - d * self.cfg.stop_buffer_ticks * t)) if opp else None,
                            0.5 * a if a else None) if x is not None]
        return _ceil_ticks(max(cand), t) if cand and max(cand) > _EPS else None

    def _trigger(self, side: str, swing_px: float, trade: Trade, sw, log) -> None:
        d = 1 if side == "long" else -1
        entry = trade.price
        S = self._stop(d, entry, sw)
        log({"phase": 1, "name": "trigger", "ts_ns": trade.ts_ns, "side": side, "swing": swing_px, "S": S})
        if S is None:
            log({"phase": 2, "name": "skip", "ts_ns": trade.ts_ns, "reason": "no_stop", "side": side})
            return
        log({"phase": 2, "name": "entry", "ts_ns": trade.ts_ns, "side": side, "limit": None,
             "stop": entry - d * S, "target": entry + d * S})
        self.plan = Plan(side, None, entry - d * S, entry + d * S, {"strategy": "flip", "swing": swing_px, "S": S})

    def cancel_reason(self, trade: Trade) -> str | None:
        return None  # market entries never rest

    def release(self) -> None:
        pass  # a spent swing never re-arms
