"""Confidence model (STRATEGY.md section 10): one logistic neuron scores every 5m close inside a kill zone, long and
short. It fires only at p >= p_min; the same z sets the stop range, the take-profit level and the size.

The maths is in pure functions at the top (strengths, p, P(b), EV, G, plan_trade); the Confidence class only
gathers the inputs from candles, key levels and bias, and journals every evaluation.
"""

import math
from dataclasses import dataclass, field
from datetime import datetime, time, timedelta

import pandas as pd

from .bias import day_bias
from .candles import NS_PER_MIN, CandleBuilder
from .config import StrategyCfg
from .ict import aggressor_ratio, displacement, fvg_at, mss, order_block, swings
from .keylevel import key_levels
from .mmm import _EPS, Plan, _et, kill_zone
from .sessions import ET, trading_day
from .types import Trade

_BUCKET_NS = 30 * NS_PER_MIN
_WINDOW = 60 * NS_PER_MIN  # sweep / structure-flip lookback
_COOLDOWN = 30 * NS_PER_MIN
_FACTORS = ("bias", "sweep", "flip", "pd", "prem", "flow", "room")
_FLOW_SCALE = 0.23  # 1.23 = top 10% of real 5m aggressor ratios
_SWEEP_FULL = 8  # sweep depth (ticks) that scores a full 1


def _clamp(x: float, lo: float = -1.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, x))


def bias_strength(score: int, d: int) -> float:
    return d * score / 5


def sweep_strength(depth_ticks: float) -> float:
    return min(1.0, depth_ticks / _SWEEP_FULL)


def flip_strength(break_dir: int | None, displaced: bool, d: int) -> float:
    """Latest 5m break of a 15m swing in the last hour: with d = +1 (+0.5 without displacement), against d = -1."""
    if break_dir is None:
        return 0.0
    return (1.0 if displaced else 0.5) if break_dir == d else -1.0


def pd_strength(price: float, zone, tick: float) -> float:
    """1 within 2 ticks of the zone's CE, 0.5 inside the zone, else 0."""
    if zone is None:
        return 0.0
    if abs(price - zone.ce) <= 2 * tick + _EPS:
        return 1.0
    return 0.5 if zone.low - _EPS <= price <= zone.high + _EPS else 0.0


def premium_strength(price: float, lo: float, hi: float, d: int) -> float:
    """Long likes discount, short likes premium; a flat range says nothing."""
    return d * (1 - 2 * (price - lo) / (hi - lo)) if hi > lo else 0.0


def flow_strength(r: float) -> float:
    if r >= 1:
        return min(1.0, (r - 1) / _FLOW_SCALE)  # r = inf (one-sided tape) lands on 1
    return -1.0 if r <= 0 else -min(1.0, (1 / r - 1) / _FLOW_SCALE)


def room_strength(b1: float | None) -> float:
    return -1.0 if b1 is None else _clamp((b1 - 1) / 2)


def weights(alone: list[float]) -> list[float]:
    return [math.log(a / (1 - a)) for a in alone]


def z_score(w0: float, w: list[float], s: dict[str, float]) -> float:
    return w0 + sum(wi * s[k] for wi, k in zip(w, _FACTORS))


def confidence(z: float) -> float:
    return 1 / (1 + math.exp(-z))


def p_hit(z: float, b: float) -> float:
    """Chance of +b R before -1 R for a neuron with log-odds z; b = 1 gives confidence(z)."""
    if abs(z) < 1e-9:
        return 1 / (1 + b)  # limit of the formula as z -> 0 (a fair walk)
    return math.expm1(-z) / math.expm1(-z * (1 + b))


def expected_value(P: float, b: float, c: float) -> float:
    return P * b - (1 - P) - c


def growth(f: float, b: float, P: float) -> float:
    return P * math.log(1 + f * b) + (1 - P) * math.log(1 - f)


def plan_trade(z: float, bs: list[float], c: float, f_cap: float, lam: float) -> tuple[float, float, float, float] | None:
    """Pick the take-profit among candidate reward multiples `bs` (R) by highest growth G.

    Returns (b, P, EV, f) for the winner, or None when no candidate has EV > 0. f = min(f_cap, lam x Kelly-ish).
    """
    best = None
    for b in bs:
        P = p_hit(z, b)
        ev = expected_value(P, b, c)
        if ev <= 0:
            continue
        f = min(f_cap, lam * ev / b)
        g = growth(f, b, P)
        if best is None or g > best[0]:
            best = (g, (b, P, ev, f))
    return best[1] if best else None


def atr(candles, n: int = 14) -> float | None:
    """Mean true range of the last n candles (fewer if fewer exist); None with no candles."""
    if not candles:
        return None
    tr = [max(c.high - c.low, abs(c.high - p.close), abs(c.low - p.close)) if p else c.high - c.low
          for p, c in zip([None, *candles], candles)]
    tr = tr[-n:]
    return sum(tr) / len(tr)


def _ceil_ticks(x: float, tick: float) -> float:
    return math.ceil(round(x / tick, 6)) * tick


def d4h_levels(bars, memo: dict | None, ts_ns: int) -> dict[str, float]:
    """Key levels (4H + prior day high/low) from 1H bars closed by ts_ns; memoised per 30 min in `memo`."""
    if bars is None:
        return {}
    key = ("kl", ts_ns // _BUCKET_NS, "d4h")  # same cache slot KeyLevel uses for d4h
    if memo is not None and key in memo:
        return memo[key]
    levels = key_levels(bars, pd.Timestamp(ts_ns, tz="UTC"), "d4h")
    if memo is not None:
        memo[key] = levels
    return levels


def day_range(bars, hi: float, lo: float, ts_ns: int, day) -> tuple[float, float]:
    """Trading day so far: closed 1H bars since 18:00 ET plus the RTH extremes (hi, lo) already seen."""
    if bars is not None:
        start = datetime.combine(day - timedelta(days=1), time(18), tzinfo=ET)
        now = pd.Timestamp(ts_ns, tz="UTC")
        b = bars[(bars.index >= start) & (bars.index + pd.Timedelta(hours=1) <= now)]
        if len(b):
            hi, lo = max(hi, float(b["high"].max())), min(lo, float(b["low"].min()))
    return hi, lo


def sweep_depth(levels, window, px: float, d: int, tick: float) -> tuple[float, float | None]:
    """Deepest pierce (ticks, >= 1) of a key level on the far side within `window`'s candles, with price back across it."""
    depth, ext = 0.0, None
    e = min(c.low for c in window) if d == 1 else max(c.high for c in window)
    for lv in levels:
        if d * (px - lv) > 0:
            dep = d * (lv - e) / tick
            if round(dep, 6) >= 1 and dep > depth:
                depth, ext = dep, e
    return depth, ext


@dataclass
class Confidence:
    cfg: StrategyCfg
    tick: float
    bars: pd.DataFrame | None
    memo: dict | None = None
    point_value: float = 5.0
    cost_usd: float = 2.75  # round trip: commission both sides + 1 tick of slippage
    plan: Plan | None = None
    risk_mult: float = 1.0  # unused: this model sizes by Plan.f
    _b5: CandleBuilder = field(default_factory=lambda: CandleBuilder(5))
    _b15: CandleBuilder = field(default_factory=lambda: CandleBuilder(15))
    c5: list = field(default_factory=list)
    c15: list = field(default_factory=list)
    _new: bool = True
    _score: int = 0
    _hi: float = -math.inf  # RTH extremes of the day so far
    _lo: float = math.inf
    _armed: str | None = None  # side of the order the engine holds (or is about to place)
    _plan_ts: int = 0
    _ts: int = 0
    _cool: dict = field(default_factory=dict)  # side -> ts_ns of its last exit

    def reset(self) -> None:
        self.__init__(self.cfg, self.tick, self.bars, self.memo, self.point_value, self.cost_usd)

    def cancel_reason(self, trade: Trade) -> str | None:
        return None  # market entries never rest

    def release(self) -> None:
        """The engine's order is gone. Released on the print the plan was made = rejected (no cooldown);
        later = the trade closed, so that side waits out the cooldown."""
        if self._armed is None:
            return
        if self._ts != self._plan_ts:
            self._cool[self._armed] = self._ts
        self._armed = None

    def on_trade(self, trade: Trade, day, log) -> None:
        self.plan, self._ts = None, trade.ts_ns
        self._hi, self._lo = max(self._hi, trade.price), min(self._lo, trade.price)
        if self._new:
            self._new = False
            self._score, f = day_bias(self.bars, day, self.cfg, self.memo)
            log({"phase": 0, "name": "bias", "ts_ns": trade.ts_ns, "score": self._score, "factors": f})
        if c := self._b15.update(trade):
            self.c15.append(c)
        if c := self._b5.update(trade):  # judged on the print that closes it, which also is the entry print
            self.c5.append(c)
            if kill_zone(self.cfg, _et(trade.ts_ns).time()) is not None:
                self._evaluate(trade, log)

    def _levels(self, trade: Trade) -> dict[str, float]:
        return d4h_levels(self.bars, self.memo, trade.ts_ns)

    def _day_range(self, trade: Trade, day) -> tuple[float, float]:
        return day_range(self.bars, self._hi, self._lo, trade.ts_ns, day)

    def _latest_break(self, i: int) -> tuple[int, int] | None:
        """(5m index, side) of the latest first-close break of a 15m swing in the last hour, else None."""
        cs, n = self.c5, self.cfg.swing_n
        for j in range(i, -1, -1):
            if cs[j].start_ns < cs[i].start_ns - _WINDOW + 5 * NS_PER_MIN:
                break
            end = cs[j].start_ns + 5 * NS_PER_MIN
            ref = [x for x in self.c15 if x.start_ns + 15 * NS_PER_MIN <= end]
            for d, side in ((1, "long"), (-1, "short")):
                if mss(cs, j, side, n, ref):
                    return j, d
        return None

    def _evaluate(self, trade: Trade, log) -> None:
        cfg, tick, cs = self.cfg, self.tick, self.c5
        i, px = len(cs) - 1, trade.price
        levels = list(self._levels(trade).values())
        window = [c for c in cs if c.start_ns >= cs[i].start_ns - _WINDOW + 5 * NS_PER_MIN]
        a15 = atr(self.c15)
        brk = self._latest_break(i)
        hi, lo = self._day_range(trade, trading_day(trade.ts))
        w = weights(cfg.conf_alone)
        sw15 = swings(self.c15, cfg.swing_n)
        decisions = []
        for d, side in ((1, "long"), (-1, "short")):
            # structure flip and the PD array it left
            run = zone = None
            if brk is not None and brk[1] == d:
                run = displacement(cs, brk[0], side, cfg.disp_min_run, cfg.disp_body_ratio, 0, cfg.fvg_min_ticks, tick)
                if run is not None:
                    zone = next((z for k in range(max(run[0] + 1, 2), brk[0] + 1)
                                 if (z := fvg_at(cs, k, side, cfg.fvg_min_ticks, tick))), None) \
                        or order_block(cs, run[0], side)
            # sweep: the deepest pierce of a key level on the far side in the last hour, price back across it
            depth, ext = sweep_depth(levels, window, px, d, tick)
            # stop: structure (sweep extreme, else the latest 15m swing against d) vs half an ATR
            ref = ext if ext is not None else next(
                (s.price for s in reversed(sw15) if s.kind == ("low" if d == 1 else "high")), None)
            buf = cfg.stop_buffer_ticks * tick
            struct = d * (px - (ref - d * buf)) if ref is not None else 0.0
            S = max(struct, 0.5 * a15 if a15 else 0.0)
            S = _ceil_ticks(S, tick) if S > 0 else None
            # key levels beyond the entry, nearest first
            beyond = sorted(d * (lv - px) for lv in levels if d * (lv - px) >= 4 * tick - _EPS)[:2]
            s = {"bias": bias_strength(self._score, d),
                 "sweep": sweep_strength(depth),
                 "flip": flip_strength(brk[1] if brk else None, run is not None, d),
                 "pd": pd_strength(px, zone, tick),
                 "prem": premium_strength(px, lo, hi, d),
                 "flow": flow_strength(aggressor_ratio(cs[-3:], side)),
                 "room": 0.0 if S is None and beyond else room_strength(beyond[0] / S if beyond else None)}
            z = z_score(cfg.conf_w0, w, s)
            p = confidence(z)
            log({"phase": 1, "name": "score", "ts_ns": trade.ts_ns, "side": side, "strengths": s, "z": z, "p": p, "S": S})
            dec = self._decide(d, side, trade, s, z, p, S, beyond)
            decisions.append(dec)
        fired = [x for x in decisions if x[1] is not None]
        best = max(fired, key=lambda x: x[2]["ev"], default=None)
        for x in decisions:
            ev = {"phase": 2, "ts_ns": trade.ts_ns, "side": x[0], **x[2]}
            if x is best:
                self._armed, self._plan_ts = x[0], trade.ts_ns
                self.plan = x[1]
                log({**ev, "name": "fire"})
            else:
                log({**ev, "name": "skip", "reason": "position_open" if x[1] is not None else x[2]["reason"]})

    def _decide(self, d, side, trade, s, z, p, S, beyond):
        """(side, Plan | None, journal fields): the plan when the side fires, else the reason in the fields."""
        cfg, tick = self.cfg, self.tick

        def no(reason, **kw):
            return side, None, {"reason": reason, "p": p, **kw}

        if self._armed is not None:
            return no("position_open")
        if (last := self._cool.get(side)) is not None and trade.ts_ns - last < _COOLDOWN:
            return no("cooldown")
        if p < cfg.p_min:
            return no("p_min")
        if S is None:
            return no("no_stop")
        if not beyond:
            return no("no_level")
        c = self.cost_usd / (S * self.point_value)
        bs = [(dist - 2 * tick) / S for dist in beyond]
        got = plan_trade(z, bs, c, cfg.f_cap, cfg.kelly_lambda)
        if got is None:
            return no("ev", S=S)
        b, P, ev, f = got
        px = trade.price
        target = px + d * (beyond[bs.index(b)] - 2 * tick)
        stop = px - d * S
        info = {"p": p, "z": z, "b": b, "P": P, "ev": ev, "f": f, "S": S}
        ctx = {"strategy": "confidence", **info, "strengths": s}
        return side, Plan(side, None, stop, target, ctx, f), info
