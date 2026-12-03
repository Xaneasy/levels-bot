"""v3 (STRATEGY.md section 12): the flip trigger of 11b opens a confidence check over nine factors in three layers
(big picture H, price action L, key trading methods K). C = w_H*mean(H) + w_L*mean(L) + w_K*mean(K); trade when
C >= c_min. Every trigger is journalled with all nine strengths, C and the reason it did or did not trade.

The trigger, kill zone, seeding and stop S are the Flip model's; this class adds the scoring, the confidence-set
target, the entry mode (market / retest limit) and trade management (breakeven at +1R, then a trailing stop).
"""

import math
from dataclasses import dataclass, field
from datetime import datetime, time, timedelta

import pandas as pd

from .bias import day_bias
from .candles import NS_PER_MIN
from .confidence import (_ceil_ticks, _clamp, atr, bias_strength, d4h_levels, day_range, flow_strength, premium_strength,
                         room_strength, sweep_depth, sweep_strength)
from .flip import Flip, seed_window
from .ict import aggressor_ratio, displacement, fvg_at, swings
from .mmm import _EPS, Plan
from .sessions import ET
from .types import Trade

_WINDOW = 60 * NS_PER_MIN  # sweep lookback
_RETEST_TTL = 30 * NS_PER_MIN
_STRONG = 0.50  # C at or above this takes the second key level as the target
FACTORS = ("h1", "h2", "h3", "l1", "l2", "l3", "k1", "k2", "k3")


def premarket_strength(d: int, open_px: float, prior_close: float | None, prior_range: float | None) -> float:
    """h2: the move from the prior RTH close to the 09:30 price, in half prior-day ranges, signed for d."""
    if prior_close is None or not prior_range:
        return 0.0
    return _clamp(d * (open_px - prior_close) / (0.5 * prior_range))


def overnight_strength(d: int, px: float, hi: float | None, lo: float | None, prior_range: float | None) -> float:
    """h3: beyond the overnight extreme in d's direction +1 if the overnight range was coiled (<= 50% of the prior
    RTH range) else +0.5; beyond the opposite extreme -1; inside d*(2*pos - 1)*0.5."""
    if hi is None or lo is None:
        return 0.0
    if d * (px - (hi if d == 1 else lo)) > 0:
        # spec: an unknown prior range counts as not coiled
        return 1.0 if prior_range and hi - lo <= 0.5 * prior_range else 0.5
    if d * (px - (lo if d == 1 else hi)) < 0:
        return -1.0
    pos = (px - lo) / (hi - lo) if hi > lo else 0.5
    return d * (2 * pos - 1) * 0.5


def keylevel_strength(d: int, candle, levels) -> float:
    """k1: the trigger candle opened on one side of a key level and closed through it in direction d."""
    return 1.0 if any(d * (lv - candle.open) > 0 and d * (candle.close - lv) > 0 for lv in levels) else 0.0


def confidence_c(s: dict[str, float], w: list[float], fw: list[float] | None = None) -> float:
    if fw:  # section 13: per-factor weights, normalised so they sum to 1
        return sum(x * s[k] for x, k in zip(fw, FACTORS)) / sum(fw)
    mean = lambda ks: sum(s[k] for k in ks) / len(ks)
    return w[0] * mean(FACTORS[:3]) + w[1] * mean(FACTORS[3:6]) + w[2] * mean(FACTORS[6:])


def pick_target(d: int, entry: float, S: float, C: float, levels) -> float:
    """C >= 0.50: the second key level beyond entry that is >= 1R away; else the first such; none: 2R."""
    # set: the prior-day high/low always equals one of that day's 4H levels, and a duplicate must not count as "second"
    ahead = sorted({round(d * (lv - entry), 6) for lv in levels if d * (lv - entry) >= S - _EPS})
    dist = ahead[1] if C >= _STRONG - _EPS and len(ahead) > 1 else ahead[0] if ahead else 2 * S
    return entry + d * dist


def c_rel(C: float, c_min: float) -> float:
    """Section 15: 0 = just cleared the gate, 1 = maximum confidence."""
    return _clamp((C - c_min) / max(1 - c_min, _EPS), 0.0, 1.0)


def ladder_fp(st, cr: float) -> tuple[float, float]:
    """Partial trigger fraction f (higher confidence waits longer) and share p of contracts closed (higher keeps more)."""
    return st.f_lo + (st.f_hi - st.f_lo) * cr, st.p_hi - (st.p_hi - st.p_lo) * cr


def ladder_target(d: int, entry: float, S: float, C: float, cr: float, st, levels,
                  tick: float = 0.25) -> tuple[float, int | None, float | None]:
    """Section 15 take-profit: (target, index among the candidates or None, level price or None). Candidates are the
    distinct key-level prices beyond entry at least tp_min_r x S away, nearest first."""
    # tp_r_hi: higher confidence demands a farther target; the fallback moves by the same amount
    shift = (st.tp_r_hi - st.tp_min_r) * cr if st.tp_r_hi else 0.0
    ahead = sorted({lv for lv in levels if d * (lv - entry) >= (st.tp_min_r + shift) * S - _EPS},
                   key=lambda lv: d * (lv - entry))
    if not ahead:
        return entry + d * (st.tp_fallback_r + shift) * S, None, None
    i = ((1 if C >= _STRONG - _EPS else 0) if st.tp_mode == "c50" else 0 if cr < 1 / 3 else 1 if cr < 2 / 3 else 2)
    i = min(i, len(ahead) - 1)
    # tp_front: the target sits that many ticks before the level (still beyond entry); the level itself is reported
    tgt = ahead[i] - d * st.tp_front * tick
    return (tgt if d * (tgt - entry) > 0 else ahead[i]), i, ahead[i]


def partial_plan(qty: int, p: float) -> int:
    """Contracts to close: round-half-up of p x qty, at least 1 and leaving 1; none with a single contract."""
    return 0 if qty < 2 else min(max(int(p * qty + 0.5), 1), qty - 1)


def trail_swings(cs, kind: str, seen: set, d: int, stop: float, price: float, st, tick: float) -> float:
    """Stop 2 ticks beyond each newly confirmed swing of `kind` in cs (added to `seen`): only tightens, never placed
    at or through `price`."""
    out = stop
    for sw in swings(cs, st.swing_n):
        key = cs[sw.index].start_ns
        if sw.kind != kind or key in seen:
            continue
        seen.add(key)
        cand = sw.price - d * st.stop_buffer_ticks * tick
        if d * (cand - out) > 0 and d * (price - cand) > 0:
            out = cand
    return out


@dataclass
class V3(Flip):
    c5: list = field(default_factory=list)  # RTH 5m candles of the day
    _hi: float = float("-inf")  # RTH extremes so far
    _lo: float = float("inf")
    _day: object = None
    _ctx: dict | None = None  # per-day: bias score, 09:30 price, prior RTH close / range, overnight high / low
    _trig: object = None  # the 5m candle _check is judging
    _live: dict | None = None  # the order the engine holds (or is about to place); cleared by release()
    _stop_src: str = "15m"  # timeframe the last _stop used; journalled when v3_stop_tf is not the default
    move_reason: str | None = None  # why manage() last returned a stop (ladder trails); the engine journals it

    def on_trade(self, trade: Trade, day, log) -> None:
        self._hi, self._lo, self._day = max(self._hi, trade.price), min(self._lo, trade.price), day
        if self._ctx is None:
            self._ctx = self._context(trade, day)
        super().on_trade(trade, day, log)

    def _context(self, trade: Trade, day) -> dict:
        """Only data from before this first RTH print: bias at 09:00 from 1H bars, 1m bars up to 09:30."""
        score, _ = day_bias(self.bars, day, self.cfg, self.memo)
        ctx = {"score": score, "open": trade.price, "close": None, "range": None, "on_hi": None, "on_lo": None}
        win = None if self.bars_1m is None else seed_window(day, self.bars_1m)
        if win:
            prev_open, today_open = win
            prev_close = prev_open.replace(hour=16, minute=0)
            rth = self.bars_1m.loc[prev_open:prev_close]
            rth = rth[rth.index < prev_close]
            ctx["close"], ctx["range"] = float(rth["close"].iloc[-1]), float(rth["high"].max() - rth["low"].min())
            start = pd.Timestamp(datetime.combine(day - timedelta(days=1), time(18), tzinfo=ET))
            on = self.bars_1m.loc[start:today_open]
            on = on[on.index < today_open]  # bars closed by 09:30
            if len(on):
                ctx["on_hi"], ctx["on_lo"] = float(on["high"].max()), float(on["low"].min())
        return ctx

    def _check(self, c, c15, trade, log) -> None:
        if trade is not None:  # seeded pre-open candles only mark swings spent; they have no aggressor volume
            self.c5.append(c)
        self._trig = c
        super()._check(c, c15, trade, log)

    def _strengths(self, d: int, side: str, px: float, S: float | None, levels, trade: Trade) -> dict[str, float]:
        cfg, tick, cs, x = self.cfg, self.tick, self.c5, self._ctx
        window = [c for c in cs if c.start_ns >= cs[-1].start_ns - _WINDOW + 5 * NS_PER_MIN]
        hi, lo = day_range(self.bars, self._hi, self._lo, trade.ts_ns, self._day)
        beyond = sorted(d * (lv - px) for lv in levels if d * (lv - px) >= 4 * tick - _EPS)
        run = displacement(cs, len(cs) - 1, side, cfg.disp_min_run, cfg.disp_body_ratio, 0, cfg.fvg_min_ticks, tick)
        return {"h1": bias_strength(x["score"], d),
                "h2": premarket_strength(d, x["open"], x["close"], x["range"]),
                "h3": overnight_strength(d, px, x["on_hi"], x["on_lo"], x["range"]),
                "l1": 1.0 if run else 0.5,
                "l2": sweep_strength(sweep_depth(levels, window, px, d, tick)[0]),
                "l3": flow_strength(aggressor_ratio(cs[-3:], side)),
                "k1": keylevel_strength(d, self._trig, levels),
                "k2": premium_strength(px, lo, hi, d),
                # a missing S (no stop) can't size a room; score it as no room rather than divide by nothing
                "k3": room_strength(beyond[0] / S if beyond and S else None)}

    def _stop(self, d: int, entry: float, sw) -> float | None:
        """v3_stop_tf 5m: the Flip rule on the 5m swings / ATR; no confirmed 5m swing on that side or no ATR: the 15m rule."""
        cfg, t = self.cfg, self.tick
        self._stop_src = "15m"
        if cfg.v3_stop_tf == "5m":
            opp = next((s for s in reversed(swings(self.c5, cfg.swing_n)) if s.kind == ("low" if d == 1 else "high")), None)
            a = atr(self.c5)
            if opp and a:
                S = _ceil_ticks(max(d * (entry - (opp.price - d * cfg.stop_buffer_ticks * t)), 0.5 * a), t)
                if S > _EPS:
                    self._stop_src = "5m"
                    return S
        elif cfg.v3_stop_tf == "zone" and self._trig is not None:  # tight: just beyond the zone the retest buys
            S = _ceil_ticks(d * (entry - (self._zone(d)[1] - d * cfg.stop_buffer_ticks * t)), t)
            if S > _EPS:
                self._stop_src = "zone"
                return S
        return super()._stop(d, entry, sw)

    def _zone(self, d: int) -> tuple[float, float]:
        """(near, far) edges of the displacement's FVG, else of the trigger candle; near = the edge a pullback reaches first."""
        cs, cfg, tick = self.c5, self.cfg, self.tick
        i, c, side = len(cs) - 1, self._trig, "long" if d == 1 else "short"
        run = displacement(cs, i, side, cfg.disp_min_run, cfg.disp_body_ratio, 0, cfg.fvg_min_ticks, tick)
        zone = run and next((z for k in range(max(run[0] + 1, 2), i + 1)
                             if (z := fvg_at(cs, k, side, cfg.fvg_min_ticks, tick))), None)
        lo, hi = (zone.low, zone.high) if zone else (c.low, c.high)
        return (hi, lo) if d == 1 else (lo, hi)

    def _limit(self, d: int, side: str) -> float:
        """Retest entry: v3_limit_frac of the way from the near edge to the far edge of the displacement's FVG, else of
        the trigger candle (0.5: the FVG CE / the high-low midpoint)."""
        tick = self.tick
        near, far = self._zone(d)
        f = self.cfg.v3_limit_frac
        return round((near * (1 - f) + far * f) / tick) * tick  # at f = 0.5 this is exactly (lo + hi) / 2

    def _trigger(self, side: str, swing_px: float, trade: Trade, sw, log) -> None:
        cfg, tick = self.cfg, self.tick
        d, px = (1 if side == "long" else -1), trade.price
        levels = list(d4h_levels(self.bars, self.memo, trade.ts_ns).values())
        S = self._stop(d, px, sw)
        s = self._strengths(d, side, px, S, levels, trade)
        C = confidence_c(s, cfg.v3_w, cfg.v3_fw)
        reason = ("position_open" if self._live else "no_stop" if S is None else "c_min" if C < cfg.v3_c_min - _EPS
                  else "htf" if cfg.v3_htf and not (self._ctx["score"] * d >= 2 and s["h2"] >= 0) else None)
        log({"phase": 1, "name": "v3", "ts_ns": trade.ts_ns, "side": side, "swing": swing_px, "S": S,
             "strengths": s, "C": C, "fired": reason is None, "reason": reason})
        if reason:
            return
        limit = self._limit(d, side) if cfg.v3_entry == "retest" else None
        entry = px if limit is None else limit
        if limit is not None:  # S and the target are measured from where the order actually fills
            S = self._stop(d, entry, sw)
            if S is None:
                log({"phase": 2, "name": "skip", "ts_ns": trade.ts_ns, "reason": "no_stop", "side": side})
                return
        st, extra = cfg, {}
        if st.exit_mode == "ladder":
            on = [x for x in (self._ctx["on_hi"], self._ctx["on_lo"]) if x is not None]
            keys = sorted({*levels, *on})  # exact-price dedupe; the prior-day H/L repeat a 4H level
            cr = c_rel(C, st.v3_c_min)
            target, idx, lvl = ladder_target(d, entry, S, C, cr, st, keys, self.tick)
            f, p = ladder_fp(st, cr)
            extra = {"C_rel": cr, "tp_mode": st.tp_mode, "tp_index": idx, "tp_level": lvl, "f_trig": f, "p_close": p}
        stop, target = entry - d * S, target if extra else pick_target(d, entry, S, C, levels)
        log({"phase": 2, "name": "entry", "ts_ns": trade.ts_ns, "side": side, "limit": limit, "stop": stop,
             "target": target})
        late_ns = None
        if extra and st.late_trail != "off":
            t = time.fromisoformat(st.late_trail)
            late_ns = int(datetime.fromtimestamp(trade.ts_ns / 1e9, ET).replace(
                hour=t.hour, minute=t.minute, second=0, microsecond=0).timestamp() * 1e9)
        self._live = {"d": d, "entry": entry, "S": S, "target": target, "ts": trade.ts_ns, "be": False,
                      "late_ns": late_ns, "late": False,
                      "seen": set(), "n15": 0, "part": False, "keys": keys if extra else [], **extra}
        hi = cfg.v3_c_hi != "off" and C >= cfg.v3_c_hi - _EPS
        sized = {"size_mult": cfg.v3_hi_mult, "size_mode": cfg.v3_hi_mode} if hi else {}  # read by Engine._enter
        stop_src = {"stop_src": self._stop_src} if cfg.v3_stop_tf != "15m" else {}
        self.plan = Plan(side, limit, stop, target, {"strategy": "v3", "swing": swing_px, "S": S, "C": C,
                                                     "strengths": s, **extra, **sized, **stop_src})

    def cancel_reason(self, trade: Trade) -> str | None:
        """A resting retest order: pulled after 30 min, or when price gets to the target before the fill."""
        if (l := self._live) is None:
            return None
        if trade.ts_ns - l["ts"] >= _RETEST_TTL:
            return "timeout"
        return "target_first" if l["d"] * (trade.price - l["target"]) >= 0 else None

    def release(self) -> None:
        self._live = None

    def partial(self, trade: Trade, pos) -> dict | None:
        """Section 15, once per trade: when price reaches entry + f x (target - entry), the contracts to close (k, 0 with
        a single contract) and the locked stop. Evaluated print by print after the entry fill."""
        l = self._live
        if l is None or self.cfg.exit_mode != "ladder" or l["part"]:
            return None
        d, entry = l["d"], l["entry"]
        trig = entry + l["f_trig"] * (l["target"] - entry)
        if d * (trade.price - trig) < -_EPS:
            return None
        l["part"] = True
        tick = self.tick
        lock = entry + self.cfg.lock * (trig - entry)
        lock = (math.floor if d == 1 else math.ceil)(lock / tick + d * 1e-9) * tick  # on the tick grid, away from price
        stop = lock if d * (lock - pos.stop) > 0 else pos.stop
        kind = "low" if d == 1 else "high"
        cs = self.c15 if self.cfg.trail == "swing15" else self.c5  # swings already confirmed don't count as new
        l["seen"] = {cs[s.index].start_ns for s in swings(cs, self.cfg.swing_n) if s.kind == kind}
        l["n"] = len(cs)
        return {"k": partial_plan(pos.qty, l["p_close"]), "p": l["p_close"], "trigger": trig, "stop": stop}

    def _ladder_trail(self, trade: Trade, pos) -> float | None:
        l, st, tick = self._live, self.cfg, self.tick
        if not l["part"] or st.trail == "none":
            return None
        d, stop, px = l["d"], pos.stop, trade.price
        if st.trail == "level":
            buf = st.trail_buf * tick
            out = stop
            for lv in l["keys"]:
                cand = lv - d * buf
                if d * (px - lv) >= buf - _EPS and d * (cand - out) > 0 and d * (px - cand) > 0:
                    out = cand
            why = "level"
        else:
            cs = self.c15 if st.trail == "swing15" else self.c5
            if len(cs) == l["n"]:
                return None
            l["n"] = len(cs)
            out = trail_swings(cs, "low" if d == 1 else "high", l["seen"], d, stop, px, st, tick)
            why = "swing"
        if out == stop:
            return None
        self.move_reason = why
        return out

    def _r_trail(self, trade: Trade, pos) -> float | None:
        """trail_r_after: once the best price since the fill is that many R in favour, the stop sits trail_r_dist R behind
        it (on the tick grid, away from price), only tightening and never at or through the price."""
        l, st, tick = self._live, self.cfg, self.tick
        if not st.trail_r_after:
            return None
        d, S, px = l["d"], l["S"], trade.price
        best = l["best"] = d * max(d * l.get("best", l["entry"]), d * px)
        if d * (best - l["entry"]) < st.trail_r_after * S - _EPS:
            return None
        cand = best - d * st.trail_r_dist * S
        cand = (math.floor if d == 1 else math.ceil)(cand / tick + d * 1e-9) * tick
        return cand if d * (cand - pos.stop) > 0 and d * (px - cand) > 0 else None

    def _late_trail(self, trade: Trade, pos) -> float | None:
        """From late_trail ET on, 2 ticks beyond each 5m swing confirmed after that time, tightening only."""
        l = self._live
        if l.get("late_ns") is None or trade.ts_ns < l["late_ns"]:
            return None
        d, kind = l["d"], "low" if l["d"] == 1 else "high"
        if not l.get("late"):  # swings already confirmed at the switch-on don't count as new
            l["late"] = True
            l["seen5"] = {self.c5[s.index].start_ns for s in swings(self.c5, self.cfg.swing_n) if s.kind == kind}
            l["n5"] = len(self.c5)
            return None
        if len(self.c5) == l["n5"]:
            return None
        l["n5"] = len(self.c5)
        out = trail_swings(self.c5, kind, l["seen5"], d, pos.stop, trade.price, self.cfg, self.tick)
        return out if out != pos.stop else None

    def manage(self, trade: Trade, pos) -> float | None:
        """New stop for the open position, or None. +1R: breakeven. After that: 2 ticks beyond each newly confirmed
        15m swing in the trade's direction, never loosening and never at or through the current price."""
        l = self._live
        if l is None:
            return None
        if self.cfg.exit_mode == "ladder":
            a, b = self._ladder_trail(trade, pos), self._late_trail(trade, pos)
            if a is None or (b is not None and l["d"] * (b - a) > 0):
                if b is not None:
                    self.move_reason = "late"
                a = b
            r = self._r_trail(trade, pos)
            if r is not None and (a is None or l["d"] * (r - a) > 0):
                self.move_reason = "trail_r"
                return r
            return a
        d, stop = l["d"], pos.stop
        kind = "low" if d == 1 else "high"
        if not l["be"]:
            if d * (trade.price - l["entry"]) < l["S"] - _EPS:
                return None
            l["be"] = True
            l["seen"] = {self.c15[s.index].start_ns for s in swings(self.c15, self.cfg.swing_n) if s.kind == kind}
            l["n15"] = len(self.c15)
            return l["entry"] if d * (l["entry"] - stop) > 0 else None
        if len(self.c15) == l["n15"]:
            return None
        l["n15"] = len(self.c15)
        out = trail_swings(self.c15, kind, l["seen"], d, stop, trade.price, self.cfg, self.tick)
        return out if out != stop else None
