"""Key-level 30m-close setup (STRATEGY.md section 4b): a print at a 4H / week / month level, then a 30m close
respecting it (reversal) or breaking it (continuation), confirmed by order flow, entered on a limit at the level.

Approach direction = the side of the level the previous print was on (the side price came from). Phases:
1 level_hit -> 2 trigger (respected | disrespected) -> 3 entry or skip (flow, bias, killzone, no_target, rr).
"""

from dataclasses import dataclass, field
import pandas as pd

from .bars import period_key, resample
from .bias import bias_action, day_bias
from .candles import CandleBuilder
from .config import StrategyCfg
from .ict import aggressor_ratio, swings
from .levels import prior_levels
from .mmm import _EPS, _HOUR, Plan, _et, ce_limit, kill_zone
from .sessions import ET, trading_day
from .types import Trade

_BUCKET_NS = 30 * 60 * 1_000_000_000


def key_levels(bars: pd.DataFrame, now, mode: str) -> dict[str, float]:
    """Levels from 1H bars closed by `now`: 4H high/low of the completed 4H bars of the last two trading days
    (an unfinished 4H bar is excluded), previous week / month high, low and mid."""
    done = bars[bars.index + _HOUR <= now]
    out: dict[str, float] = {}
    if done.empty:
        return out
    if mode in ("4h", "all"):
        h4 = resample(done, "4H")
        h4 = h4[[period_key(ts, "4H") < period_key(now, "4H") for ts in h4.index]]
        days = [trading_day(ts) for ts in h4.index]
        keep = set(sorted(set(days))[-2:])
        for ts, d, row in zip(h4.index, days, h4.itertuples()):
            if d in keep:
                tag = ts.tz_convert(ET).strftime("%m-%d %H:%M")
                out[f"4H {tag} high"], out[f"4H {tag} low"] = float(row.high), float(row.low)
    if mode in ("wm", "all"):
        p = prior_levels(done, now)
        for tf in ("W", "M"):
            if f"{tf}_high" in p:
                hi, lo = p[f"{tf}_high"], p[f"{tf}_low"]
                out.update({f"{tf} high": hi, f"{tf} low": lo, f"{tf} mid": (hi + lo) / 2})
    return out


@dataclass
class KeyLevel:
    cfg: StrategyCfg
    tick: float
    bars: pd.DataFrame | None
    memo: dict | None = None  # daily bias by day, shared with MMM / other combos on the same bars
    slip_ticks: int = 0  # the broker's market-fill slippage: a flip fills at the through print +- this
    plan: Plan | None = None  # set for one print when the setup passes; the engine enters it
    state: str = "new"  # new | idle | hit | await (flip: waiting for a print through the level) | armed
    bias_side: str | None = None
    risk_mult: float = 0.0
    candles: list = field(default_factory=list)
    _b30: CandleBuilder = field(default_factory=lambda: CandleBuilder(30))
    _levels: dict = field(default_factory=dict)
    _used: set = field(default_factory=set)
    _hit: tuple | None = None  # (name, level, +1 came from above / -1 from below, candle index of the hit)
    _last: float | None = None
    _s: int = 0
    _target: float = 0.0
    _kz_end = None
    _open: float = 0.0  # first RTH print of the day (kl_trend reference)
    _flip: tuple | None = None  # (f, level name, original limit, candle stop for f, ctx) while "await"
    _why: str | None = None

    def reset(self) -> None:
        self.__init__(self.cfg, self.tick, self.bars, self.memo, self.slip_ticks)

    def on_trade(self, trade: Trade, day, log) -> None:
        """Feed one RTH print; `log(dict)` journals each phase that fires."""
        self.plan = None
        if self._why:  # the engine consumed last print's cancel; look for new setups again
            self.state, self._why = "idle", None
        if self.state == "new":
            self._open = trade.price
            self._bias(trade, day, log)
            self._refresh(trade)
        if self.state in ("armed", "await"):
            self._why = self._reason(trade)
            if self._why and self.state == "await":
                log({"phase": 3, "name": "cancel", "ts_ns": trade.ts_ns, "reason": self._why})
        if self.state == "await" and not self._why:
            self._fire(trade, log)
        if c := self._b30.update(trade):
            self.candles.append(c)
            self._close(c, trade, log)
            self._refresh(trade)
        if self.state == "idle" and self._last is not None:
            self._watch(trade, log)
        self._last = trade.price

    def _fire(self, trade: Trade, log) -> None:
        """Flip: the original limit would fill on this print, so go the other way at market. The stop and target
        are measured from the expected fill (print +- broker slippage), not from the level."""
        f, name, limit, cstop, ctx = self._flip
        if self._s * (limit - trade.price) <= 0:
            return
        fill = trade.price + f * self.slip_ticks * self.tick
        reason, stop, target, rr = self._sizing(f, fill, cstop, trade)
        if reason:
            self.state = "idle"
            log({"phase": 3, "name": "skip", "ts_ns": trade.ts_ns, "reason": reason, "level": name, "limit": fill,
                 "stop": stop, "target": target, "rr": rr})
            return
        log({"phase": 3, "name": "entry", "ts_ns": trade.ts_ns, "level": name, "limit": None, "stop": stop,
             "target": target, "rr": rr, "flip": True})
        self.state, self._s, self._target = "armed", f, target
        self.plan = Plan("long" if f == 1 else "short", None, stop, target, {**ctx, "rr": rr, "flip": True})

    def _sizing(self, f, ref, cstop, trade):
        """Stop and target for side f entering at `ref`: (skip reason | None, stop, target, rr)."""
        cfg = self.cfg
        stop = cstop if cfg.kl_stop == "candle" else ref - f * float(cfg.kl_stop)
        risk = f * (ref - stop)
        if risk <= 0:
            return "stop", stop, None, None
        if cfg.kl_target == "swing":
            target = self._pick_target(ref, f, trade)
            if target is None:
                return "no_target", stop, None, None
            rr = f * (target - ref) / risk
            return ("rr" if rr < cfg.min_rr else None), stop, target, rr
        rr = float(cfg.kl_target[0])
        return None, stop, ref + f * rr * risk, rr

    def cancel_reason(self, trade: Trade) -> str | None:
        return self._why

    def release(self) -> None:
        """The engine's order is gone (rejected, cancelled, dropped, or the trade closed): look for setups again."""
        if self.state == "armed":
            self.state, self._why = "idle", None

    def _reason(self, trade: Trade) -> str | None:
        if self._s * (trade.price - self._target) >= 0:
            return "target_hit"
        return "killzone_end" if _et(trade.ts_ns).time() >= self._kz_end else None

    def _refresh(self, trade: Trade) -> None:
        if self.bars is not None:
            # levels only change on the hour, so one 30m bucket shares a result across prints and combos
            key = ("kl", trade.ts_ns // _BUCKET_NS, self.cfg.kl_levels)
            if self.memo is None or key not in self.memo:
                levels = key_levels(self.bars, pd.Timestamp(trade.ts_ns, tz="UTC"), self.cfg.kl_levels)
                if self.memo is not None:
                    self.memo[key] = levels
            self._levels = levels if self.memo is None else self.memo[key]

    def _bias(self, trade, day, log) -> None:
        c = self.cfg
        score, f = day_bias(self.bars, day, c, self.memo)
        # bias_min 0 = filter off: any side, full risk
        self.bias_side, self.risk_mult = (None, 1.0) if c.bias_min == 0 else bias_action(score, c.bias_min)
        self.state = "idle"
        log({"phase": 0, "name": "bias", "ts_ns": trade.ts_ns, "score": score, "factors": f,
             "side": self.bias_side, "risk_mult": self.risk_mult, "bias_min": c.bias_min})

    def _watch(self, trade, log) -> None:
        reach = self.cfg.kl_hit_ticks * self.tick + _EPS
        for name, level in self._levels.items():
            if level in self._used or abs(trade.price - level) > reach or (came := self._last - level) == 0:
                continue
            self._hit = (name, level, 1 if came > 0 else -1, len(self.candles))
            self.state = "hit"
            log({"phase": 1, "name": "level_hit", "ts_ns": trade.ts_ns, "level": name, "price": level,
                 "from": "above" if came > 0 else "below"})
            return

    def _close(self, c, trade, log) -> None:
        """A 30m candle closed (on `trade`): judge a pending hit."""
        if self.state != "hit":
            return
        name, level, a, idx = self._hit
        gap = a * (c.close - level)
        if gap > 0:
            kind, s = "respected", a  # back on the near side: reverse (long off a level hit from above)
        elif -gap >= self.tick - _EPS:
            kind, s = "disrespected", -a  # at least a tick through: continue in the direction of travel
        else:  # at the level or inside the last tick below it: neither, wait for the next candle
            if len(self.candles) - idx >= self.cfg.kl_confirm_bars:
                self.state = "idle"
                log({"phase": 2, "name": "expired", "ts_ns": trade.ts_ns, "level": name})
            return
        self.state, self._s, self._used = "idle", s, self._used | {level}  # a level triggers once a day (by price: equal highs are one level)
        side, cfg, tick = ("long" if s == 1 else "short"), self.cfg, self.tick
        ratio = aggressor_ratio([c], side)
        log({"phase": 2, "name": "trigger", "ts_ns": trade.ts_ns, "level": name, "kind": kind, "side": side,
             "ratio": ratio})

        def skip(reason, **kw):
            log({"phase": 3, "name": "skip", "ts_ns": trade.ts_ns, "reason": reason, "level": name, **kw})

        kz = kill_zone(cfg, _et(trade.ts_ns).time())
        if ratio < cfg.flow_min:
            return skip("flow", ratio=ratio)
        if cfg.bias_min and self.bias_side != side:
            return skip("bias", bias_side=self.bias_side)
        if kz is None or kill_zone(cfg, _et(c.start_ns).time()) is None:
            return skip("killzone")
        f = -s if cfg.kl_flip else s  # side actually traded
        if cfg.kl_trend == "with_open" and f * (trade.price - self._open) <= 0:
            return skip("trend", open=self._open)
        limit = ce_limit(level, tick, s)
        buf = cfg.stop_buffer_ticks * tick
        cstop = {x: (c.low if x == 1 else c.high) - x * buf for x in (s, f)}  # candle extreme, per side
        ctx = {"strategy": "keylevel", "level": name, "level_price": level, "kind": kind, "ratio": ratio}
        self._kz_end = kz[1]
        if cfg.kl_flip:
            # Fills at market on a print through the level, so the stop/target wait for that print (_fire).
            # Cancel barrier = the original trade's own target, so flipped trades are the originals reversed.
            _, _, orig, _ = self._sizing(s, limit, cstop[s], trade)
            self.state, self._target = "await", s * float("inf") if orig is None else orig
            self._flip = (f, name, limit, cstop[f], ctx)
            log({"phase": 3, "name": "await", "ts_ns": trade.ts_ns, "level": name, "side": "long" if f == 1 else "short",
                 "limit": None, "barrier": self._target, "flip": True})
            return
        reason, stop, target, rr = self._sizing(s, limit, cstop[s], trade)
        if reason:
            return skip(reason, limit=limit, stop=stop, target=target, rr=rr)
        log({"phase": 3, "name": "entry", "ts_ns": trade.ts_ns, "level": name, "limit": limit,
             "stop": stop, "target": target, "rr": rr})
        self.state, self._target = "armed", target
        self.plan = Plan(side, limit, stop, target, {**ctx, "rr": rr})

    def _pick_target(self, entry, f, trade) -> float | None:
        """Nearest 1H swing beyond the entry (high for long, low for short) among the last kl_target_bars bars."""
        done = self.bars[self.bars.index + _HOUR <= pd.Timestamp(trade.ts_ns, tz="UTC")].tail(self.cfg.kl_target_bars)
        kind = "high" if f == 1 else "low"
        px = [w.price for w in swings(list(done.itertuples()), self.cfg.swing_n)
              if w.kind == kind and f * (w.price - entry) > 0]
        return (min(px) if f == 1 else max(px)) if px else None
