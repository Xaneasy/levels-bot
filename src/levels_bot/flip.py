"""Structure flip model (STRATEGY.md section 11, locked): the first 5m close beyond the most recent confirmed 15m
swing, inside a kill zone, enters at market on the next print with a 1R target.

Phases: 1 trigger -> 2 entry or skip (no_stop). Each 15m swing is spent by its first close beyond it, whether or
not that close was in a kill zone.
"""

from dataclasses import dataclass, field

import pandas as pd

from .candles import CandleBuilder
from .confidence import _ceil_ticks, atr
from .config import StrategyCfg
from .ict import swings
from .mmm import _EPS, Plan, _et, kill_zone
from .types import Trade


@dataclass
class Flip:
    cfg: StrategyCfg
    tick: float
    bars: pd.DataFrame | None = None  # unused; keeps the strategy constructor signature shared with the others
    memo: dict | None = None
    plan: Plan | None = None
    risk_mult: float = 1.0
    _b5: CandleBuilder = field(default_factory=lambda: CandleBuilder(5))
    _b15: CandleBuilder = field(default_factory=lambda: CandleBuilder(15))
    c15: list = field(default_factory=list)
    _spent: set = field(default_factory=set)  # (kind, swing candle start_ns) already broken once

    def reset(self) -> None:
        self.__init__(self.cfg, self.tick, self.bars, self.memo)

    def on_trade(self, trade: Trade, day, log) -> None:
        self.plan = None
        if c := self._b15.update(trade):
            self.c15.append(c)
        if c := self._b5.update(trade):  # this print is the first of the next candle = the entry print
            sw = swings(self.c15, self.cfg.swing_n)  # confirmed only: needs n closed candles on the right
            for side, kind in (("long", "high"), ("short", "low")):
                last = next((s for s in reversed(sw) if s.kind == kind), None)
                if last is None:
                    continue
                key = (kind, self.c15[last.index].start_ns)
                if key in self._spent or not (c.close > last.price if side == "long" else c.close < last.price):
                    continue
                self._spent.add(key)
                if kill_zone(self.cfg, _et(trade.ts_ns).time()) is not None:
                    self._trigger(side, last.price, trade, sw, log)

    def _trigger(self, side: str, swing_px: float, trade: Trade, sw, log) -> None:
        d = 1 if side == "long" else -1
        entry, t = trade.price, self.tick
        opp = next((s for s in reversed(sw) if s.kind == ("low" if d == 1 else "high")), None)
        a = atr(self.c15)
        cand = [x for x in (d * (entry - (opp.price - d * self.cfg.stop_buffer_ticks * t)) if opp else None,
                            0.5 * a if a else None) if x is not None]
        S = _ceil_ticks(max(cand), t) if cand and max(cand) > _EPS else None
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
