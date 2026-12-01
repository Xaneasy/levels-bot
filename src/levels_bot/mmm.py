"""Market Maker Model (STRATEGY.md sections 3-4): per-day state machine, long and mirrored short.

Candle-level phases run on closed 5m candles (MSS swings from 15m); the engine places/cancels the limit order. Phases:
bias -> 1 range -> 2 sweep (pierce, reclaim) -> 3 MSS + displacement -> 4 entry plan -> 5 target / R:R.
One setup per day (the bias side only), so a cancelled order is never re-armed.
"""

import math
from dataclasses import dataclass, field
from datetime import datetime, time

import pandas as pd

from .bars import period_key, resample
from .bias import bias_action, daily_bias
from .candles import NS_PER_MIN, CandleBuilder
from .levels import prior_levels
from .config import StrategyCfg
from .ict import aggressor_ratio, displacement, fvg_at, invalidated, mss, order_block
from .sessions import ET, trading_day
from .types import Trade

_EPS = 1e-9
_HOUR = pd.Timedelta(hours=1)


@dataclass
class Plan:
    side: str
    limit: float
    stop: float
    target: float
    ctx: dict


def _et(ts_ns: int) -> datetime:
    return pd.Timestamp(ts_ns, tz="UTC").tz_convert(ET).to_pydatetime()


def kill_zone(cfg: StrategyCfg, t: time) -> tuple[time, time] | None:
    zones = [(cfg.am_start, cfg.am_end)] + ([(cfg.pm_start, cfg.pm_end)] if cfg.killzones == "ampm" else [])
    return next(((a, b) for a, b in zones if a <= t < b), None)


def consolidation_range(bars: pd.DataFrame, now, cfg: StrategyCfg) -> tuple[float, float] | None:
    """(high, low) of the last consol_bars closed 1H bars if tighter than consol_max_mult x the average bar."""
    done = bars[bars.index + _HOUR <= now]
    last = done.tail(cfg.consol_bars)
    if len(last) < cfg.consol_bars:
        return None
    hi, lo = float(last["high"].max()), float(last["low"].min())
    avg = float((done["high"] - done["low"]).tail(cfg.consol_avg_bars).mean())
    return (hi, lo) if hi - lo <= cfg.consol_max_mult * avg else None


def target_4h_session(bars: pd.DataFrame, now, side: str, entry: float) -> float | None:
    """Nearest high above entry (long) / low below it (short) among today's completed 4H bars, else the prior session's.

    "Today" is the trading day that began at 18:00 ET. The result may still not be beyond the entry (the
    prior-session fallback is returned as is); the caller rejects that.
    """
    done = bars[bars.index + _HOUR <= now]
    if done.empty:
        return None
    h4 = resample(done, "4H")
    today = [trading_day(ts) == trading_day(now) and period_key(ts, "4H") < period_key(now, "4H") for ts in h4.index]
    h4 = h4[today]
    col = "high" if side == "long" else "low"
    beyond = h4[col][h4[col] > entry] if side == "long" else h4[col][h4[col] < entry]
    if len(beyond):
        return float(beyond.min() if side == "long" else beyond.max())
    return prior_levels(done, now).get(f"D_{col}")


def ce_limit(ce: float, tick: float, s: int) -> float:
    """Snap the CE onto the tick grid toward the better price (down for longs, up for shorts).

    round() would go half-to-even, so a half-tick CE would land deeper or shallower depending on the tick count.
    """
    n = ce / tick
    return (math.floor(n + _EPS) if s == 1 else math.ceil(n - _EPS)) * tick


@dataclass
class MMM:
    cfg: StrategyCfg
    tick: float
    bars: pd.DataFrame | None
    memo: dict | None = None  # daily bias by day, shared across combos on the same bars (bias ignores the grid axes)
    plan: Plan | None = None  # set for one print when phase 4-5 pass; the engine enters it
    state: str = "new"  # new | range | sweep | mss | armed | done
    side: str | None = None
    risk_mult: float = 0.0
    candles: list = field(default_factory=list)
    candles15: list = field(default_factory=list)  # closed 15m candles: swings for the MSS reference
    _b5: CandleBuilder = field(default_factory=lambda: CandleBuilder(5))
    _b15: CandleBuilder = field(default_factory=lambda: CandleBuilder(15))
    _range: tuple[float, float] | None = None
    _range_hour: int | None = None
    _pierce: int = 0
    _pierce_kz: tuple[time, time] | None = None  # kill zone the pierce happened in; the reclaim must land in it
    _ext: float = 0.0  # sweep extreme: lowest low (long) / highest high (short) since the pierce
    _zone = None
    _target: float = 0.0
    _kz_end: time | None = None
    _invalid: bool = False

    def reset(self) -> None:
        self.__init__(self.cfg, self.tick, self.bars, self.memo)

    @property
    def _s(self) -> int:
        return 1 if self.side == "long" else -1

    def on_trade(self, trade: Trade, day, log) -> None:
        """Feed one RTH print; `log(dict)` journals each phase that fires."""
        self.plan = None
        if self.state == "new":
            self._bias(trade, day, log)
        if c15 := self._b15.update(trade):
            self.candles15.append(c15)
        c = self._b5.update(trade)
        if c is None or self.state in ("new", "done"):
            return
        self.candles.append(c)
        i = len(self.candles) - 1
        if self.state == "range":
            self._watch_range(c, i, trade, day, log)
        if self.state == "sweep":
            self._sweep(c, i, log)
        if self.state == "mss":
            self._flip(c, i, trade, day, log)
        elif self.state == "armed" and invalidated(self._zone, c):
            self._invalid = True

    def cancel_reason(self, trade: Trade) -> str | None:
        """Why the resting limit should be cancelled on this print, if it should."""
        if self.state != "armed":
            return None
        p, s = trade.price, self._s
        if s * (p - self._target) >= 0:
            return "target_hit"
        if self._invalid:
            return "zone_invalidated"
        if s * (p - self._ext) < 0:
            return "sweep_broken"
        if _et(trade.ts_ns).time() >= self._kz_end:
            return "killzone_end"
        return None

    # -- phases ---------------------------------------------------------------------------------

    def _bias(self, trade, day, log) -> None:
        now = datetime.combine(day, self.cfg.bias_time, tzinfo=ET)
        c = self.cfg
        key = ("bias", now, c.bias_lower, c.bias_upper, c.bias_lookback)
        if self.bars is None:
            score, f = 0, {}
        elif self.memo is not None and key in self.memo:
            score, f = self.memo[key]
        else:
            score, f = daily_bias(self.bars, now, lower=c.bias_lower, upper=c.bias_upper, lookback=c.bias_lookback)
            if self.memo is not None:
                self.memo[key] = (score, f)
        self.side, self.risk_mult = bias_action(score, c.bias_min)
        self.state = "range" if self.side else "done"
        log({"phase": 0, "name": "bias", "ts_ns": trade.ts_ns, "score": score, "factors": f,
             "side": self.side, "risk_mult": self.risk_mult, "bias_min": c.bias_min})

    def _watch_range(self, c, i, trade, day, log) -> None:
        cfg, bars, now = self.cfg, self.bars, pd.Timestamp(trade.ts_ns, tz="UTC")
        hour = trade.ts_ns // (60 * NS_PER_MIN)
        if bars is not None and hour != self._range_hour:
            self._range_hour = hour  # the consolidation is recomputed hourly
            rng = consolidation_range(bars, now, cfg)
            if rng != self._range:
                self._range = rng
                log({"phase": 1, "name": "range", "ts_ns": trade.ts_ns, "high": rng and rng[0], "low": rng and rng[1]})
        if self._range is None:
            return
        hi, lo = self._range
        pierce = self.cfg.sweep_pierce_ticks * self.tick - _EPS
        if (self.side == "long" and c.low <= lo - pierce) or (self.side == "short" and c.high >= hi + pierce):
            self.state, self._pierce, self._ext = "sweep", i, c.low if self.side == "long" else c.high
            self._pierce_kz = kill_zone(cfg, _et(c.start_ns).time())

    def _sweep(self, c, i, log) -> None:
        hi, lo = self._range
        level, s = (lo if self.side == "long" else hi), self._s
        self._ext = min(self._ext, c.low) if s == 1 else max(self._ext, c.high)
        kz = kill_zone(self.cfg, _et(c.start_ns).time())
        same_kz = kz is not None and kz == self._pierce_kz
        reclaimed = s * (c.close - level) > 0
        if same_kz and not reclaimed:
            return  # still below the level: keep waiting until the kill zone ends
        if same_kz and aggressor_ratio([c], self.side) >= self.cfg.flow_min:
            self.state = "mss"
            log({"phase": 2, "name": "sweep", "ts_ns": self.candles[self._pierce].start_ns, "level": level,
                 "extreme": self._ext, "reclaim_ts_ns": c.start_ns})
        else:
            self.state = "done"
            log({"phase": 2, "name": "sweep_failed", "ts_ns": c.start_ns, "level": level, "extreme": self._ext,
                 "reason": "flow" if same_kz else "killzone"})

    def _flip(self, c, i, trade, day, log) -> None:
        cfg, s, cs = self.cfg, self._s, self.candles
        if i > self._pierce:  # the pierce candle was already folded into the extreme
            self._ext = min(self._ext, c.low) if s == 1 else max(self._ext, c.high)
        if c.start_ns - cs[self._pierce].start_ns > cfg.mss_window_minutes * NS_PER_MIN:
            self.state = "done"
            log({"phase": 3, "name": "mss_timeout", "ts_ns": c.start_ns})
            return
        run = displacement(cs, i, self.side, cfg.disp_min_run, cfg.disp_body_ratio, cfg.flow_min,
                           cfg.fvg_min_ticks, self.tick)
        if run is None or run[0] < self._pierce or not any(self._mss15(k) for k in range(run[0], i + 1)):
            return
        self.state = "done"  # one attempt: every exit below is final unless the order is armed
        ev = {"ts_ns": trade.ts_ns, "disp_start_ns": cs[run[0]].start_ns, "disp_end_ns": c.start_ns}
        zone = self._pick_zone(run, i)
        if zone is None:
            return log({"phase": 3, "name": "mss", **ev, "zone": None, "skip": "no_zone"})
        # kill zone is judged on the MSS candle and the print that closes it, i.e. where the order is placed
        kz = kill_zone(cfg, _et(trade.ts_ns).time())
        if kz is None or kill_zone(cfg, _et(c.start_ns).time()) is None:
            return log({"phase": 3, "name": "mss", **ev, "skip": "outside_killzone"})
        tick = self.tick
        entry = ce_limit(zone.ce, tick, s)
        far = max(x.high for x in cs[run[0]:i + 1]) if s == 1 else min(x.low for x in cs[run[0]:i + 1])
        log({"phase": 3, "name": "mss", **ev, "zone": zone.kind, "zone_low": zone.low, "zone_high": zone.high,
             "disp_extreme": far})
        if s * (entry - (self._ext + far) / 2) > _EPS:
            return log({"phase": 4, "name": "skip", "ts_ns": trade.ts_ns, "reason": "not_in_discount",
                        "limit": entry, "extreme": self._ext, "disp_extreme": far})
        stop = self._ext - s * cfg.stop_buffer_ticks * tick
        target = self._pick_target(entry, trade, day)
        log({"phase": 4, "name": "entry", "ts_ns": trade.ts_ns, "limit": entry, "stop": stop, "extreme": self._ext})
        if target is None:
            return log({"phase": 5, "name": "skip", "ts_ns": trade.ts_ns, "reason": "no_target"})
        rr = s * (target - entry) / (s * (entry - stop)) if s * (entry - stop) > 0 else 0.0
        log({"phase": 5, "name": "target" if rr >= cfg.min_rr else "skip", "ts_ns": trade.ts_ns,
             "target": target, "rr": rr, "target_kind": cfg.target, **({} if rr >= cfg.min_rr else {"reason": "rr"})})
        if rr < cfg.min_rr:
            return
        self.state, self._zone, self._target, self._kz_end = "armed", zone, target, kz[1]
        self.plan = Plan(self.side, entry, stop, target, {
            "strategy": "mmm", "zone": zone.kind, "zone_low": zone.low, "zone_high": zone.high,
            "sweep_extreme": self._ext, "rr": rr, "range_high": self._range[0], "range_low": self._range[1]})

    def _mss15(self, k) -> bool:
        """5m candle k is the first close beyond the latest swing among the 15m candles closed by its end."""
        cs, end = self.candles, self.candles[k].start_ns + 5 * NS_PER_MIN
        ref = [x for x in self.candles15 if x.start_ns + 15 * NS_PER_MIN <= end]
        return mss(cs, k, self.side, self.cfg.swing_n, ref)

    def _pick_zone(self, run, i):
        if self.cfg.zone == "ob":
            return order_block(self.candles, run[0], self.side)
        return next((z for k in range(max(run[0] + 1, 2), i + 1)
                     if (z := fvg_at(self.candles, k, self.side, self.cfg.fvg_min_ticks, self.tick))), None)

    def _pick_target(self, entry, trade, day) -> float | None:
        hi, lo = self._range
        t = (hi if self.side == "long" else lo) if self.cfg.target == "range" else (
            target_4h_session(self.bars, pd.Timestamp(trade.ts_ns, tz="UTC"), self.side, entry))
        return t if t is not None and self._s * (t - entry) > 0 else None
