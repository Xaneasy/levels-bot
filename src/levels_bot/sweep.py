"""Prior-day-extreme sweep (STRATEGY.md section 9, model 5): RTH price trades beyond yesterday's high (low), a 5m
candle then closes back inside -> market entry against the sweep on the next print.

Phases: 1 sweep -> 2 reclaim -> 3 entry or skip (killzone, no_target). Each side triggers once per day.
"""

from dataclasses import dataclass, field

import pandas as pd

from .candles import CandleBuilder
from .config import StrategyCfg
from .keylevel import key_levels
from .mmm import _EPS, Plan, _et, kill_zone
from .types import Trade


@dataclass
class Sweep:
    cfg: StrategyCfg
    tick: float
    bars: pd.DataFrame | None
    memo: dict | None = None  # unused; keeps the strategy constructor signature shared with the others
    plan: Plan | None = None
    risk_mult: float = 1.0
    _b5: CandleBuilder = field(default_factory=lambda: CandleBuilder(5))
    _ref: dict = field(default_factory=dict)  # side -> prior-day extreme to sweep (short: high, long: low)
    _ext: dict = field(default_factory=dict)  # side -> most extreme print since the pierce (pierced sides only)
    _done: set = field(default_factory=set)  # sides already triggered today
    _new: bool = True

    def reset(self) -> None:
        self.__init__(self.cfg, self.tick, self.bars, self.memo)

    def on_trade(self, trade: Trade, day, log) -> None:
        self.plan = None
        if self._new:
            self._new = False
            lv = self._levels(trade)
            self._ref = {s: lv[k] for s, k in (("short", "D high"), ("long", "D low")) if k in lv}
        if c := self._b5.update(trade):  # judged before this print, which belongs to the next candle
            for side in list(self._ext):
                if (c.close < self._ref[side]) if side == "short" else (c.close > self._ref[side]):
                    self._reclaim(side, c, trade, log)
        pierce = self.cfg.sweep_pierce_ticks * self.tick - _EPS
        for side, ref in self._ref.items():
            if side in self._done:
                continue
            beyond = (trade.price - ref) if side == "short" else (ref - trade.price)
            if side in self._ext:
                self._ext[side] = (max if side == "short" else min)(self._ext[side], trade.price)
            elif beyond >= pierce:
                self._ext[side] = trade.price
                log({"phase": 1, "name": "sweep", "ts_ns": trade.ts_ns, "side": side, "level": ref})

    def _levels(self, trade: Trade) -> dict[str, float]:
        if self.bars is None:
            return {}
        return key_levels(self.bars, pd.Timestamp(trade.ts_ns, tz="UTC"), "d4h")

    def _reclaim(self, side: str, c, trade: Trade, log) -> None:
        ext = self._ext.pop(side)
        self._done.add(side)
        log({"phase": 2, "name": "reclaim", "ts_ns": trade.ts_ns, "side": side, "level": self._ref[side],
             "extreme": ext, "close": c.close})

        def skip(reason, **kw):
            log({"phase": 3, "name": "skip", "ts_ns": trade.ts_ns, "reason": reason, "side": side, **kw})

        if kill_zone(self.cfg, _et(trade.ts_ns).time()) is None:
            return skip("killzone")
        s = 1 if side == "long" else -1
        t = self.tick
        entry = trade.price
        # the nearest key level in the trade's direction, at least 4 ticks beyond the entry; fixed at entry time
        px = [v for v in self._levels(trade).values() if s * (v - entry) >= 4 * t - _EPS]
        if not px:
            return skip("no_target")
        target = (min(px) if s == 1 else max(px)) - s * 2 * t
        stop = ext - s * self.cfg.stop_buffer_ticks * t
        log({"phase": 3, "name": "entry", "ts_ns": trade.ts_ns, "side": side, "limit": None, "stop": stop,
             "target": target})
        self.plan = Plan(side, None, stop, target, {"strategy": "sweep", "level_price": self._ref[side], "extreme": ext})

    def cancel_reason(self, trade: Trade) -> str | None:
        return None  # market entries never rest

    def release(self) -> None:
        pass  # once per side per day: a rejected or closed trade does not re-arm
