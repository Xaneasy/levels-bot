"""Pure ICT building blocks (STRATEGY.md section 2) over a list of candles with open/high/low/close.

No look-ahead: every function that decides something "at candle i" reads only candles[:i+1].
Directions are "long" / "short"; the short side mirrors the long side.
"""

import math
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Swing:
    index: int  # the swing candle; only knowable once candle index+n has closed
    kind: str  # "high" | "low"
    price: float


@dataclass(frozen=True, slots=True)
class Zone:
    kind: str  # "fvg" | "ob"
    side: str  # "long" (bullish) | "short" (bearish)
    low: float
    high: float
    index: int  # fvg: C3 (the candle that completes it); ob: the order-block candle

    @property
    def ce(self) -> float:
        return (self.low + self.high) / 2


def _check_side(side: str) -> None:
    if side not in ("long", "short"):
        raise ValueError(f"side must be 'long' or 'short', got {side!r}")


def aggressor_ratio(candles, side: str) -> float:
    """Aggressive buy / sell volume for a long, sell / buy for a short (order flow, STRATEGY.md section 1).

    A zero denominator is inf when the numerator is positive and 0 when both are zero, so one-sided flow passes
    any threshold and a silent tape never does.
    """
    _check_side(side)
    buy, sell = sum(c.buy_vol for c in candles), sum(c.sell_vol for c in candles)
    num, den = (buy, sell) if side == "long" else (sell, buy)
    return num / den if den else (math.inf if num else 0.0)


def swings(candles, n: int = 2) -> list[Swing]:
    """Confirmed swings: strictly beyond the n candles each side, so the last n candles never hold one."""
    out = []
    for i in range(n, len(candles) - n):
        around = candles[i - n : i] + candles[i + 1 : i + n + 1]
        if all(candles[i].high > c.high for c in around):
            out.append(Swing(i, "high", candles[i].high))
        if all(candles[i].low < c.low for c in around):
            out.append(Swing(i, "low", candles[i].low))
    return out


def mss(candles, i: int, side: str, n: int = 2, ref=None) -> bool:
    """True if candle i is the FIRST close beyond the latest swing high (long) / low (short) known at i.

    Swings come from `candles` itself, or from `ref` (e.g. 15m candles closed by the end of candle i) while
    `candles` (5m) supplies the closes.
    """
    _check_side(side)
    known = candles[: i + 1]
    kind = "high" if side == "long" else "low"
    last = [s for s in swings(known if ref is None else ref, n) if s.kind == kind]
    if not last:
        return False
    s = last[-1]
    beyond = (lambda c: c.close > s.price) if side == "long" else (lambda c: c.close < s.price)
    # an earlier close beyond it would already have been the flip (or a plain BOS)
    after = known[s.index + 1 : i] if ref is None else [c for c in known[:i] if c.start_ns >= ref[s.index].start_ns]
    return beyond(known[i]) and not any(beyond(c) for c in after)


def fvg_at(candles, i: int, side: str, min_ticks: int = 2, tick: float = 0.25) -> Zone | None:
    """FVG formed by candles i-2, i-1, i (C1..C3), at least min_ticks wide."""
    _check_side(side)
    if i < 2:
        return None
    c1, c3 = candles[i - 2], candles[i]
    low, high = (c1.high, c3.low) if side == "long" else (c3.high, c1.low)
    # round() so 0.5 / 0.25 float noise can't flip a gap that is exactly min_ticks wide
    if round((high - low) / tick, 6) < min_ticks:
        return None
    return Zone("fvg", side, low, high, i)


def displacement(
    candles,
    end: int,
    side: str,
    min_run: int = 3,
    body_ratio: float = 0.7,
    flow_min: float = 1.5,
    min_ticks: int = 2,
    tick: float = 0.25,
) -> tuple[int, int] | None:
    """(start, end) of the same-direction run ending at `end` if it is a displacement, else None.

    Besides the run length, body size and FVG, the run's aggressor ratio in its direction must reach flow_min.
    """
    _check_side(side)

    def strong(c) -> bool:
        body, rng = c.close - c.open, c.high - c.low
        return rng > 0 and (body if side == "long" else -body) >= body_ratio * rng

    start = end
    while start >= 0 and strong(candles[start]):
        start -= 1
    start += 1
    if end - start + 1 < min_run:
        return None
    if aggressor_ratio(candles[start : end + 1], side) < flow_min:
        return None
    # C1 may be the candle just before the run: the textbook gap is OB candle -> second run candle.
    if not any(fvg_at(candles, k, side, min_ticks, tick) for k in range(max(start + 1, 2), end + 1)):
        return None
    return start, end


def order_block(candles, disp_start: int, side: str) -> Zone | None:
    """Last opposite-colour candle before the displacement start (down candle for long).

    The search has no floor, so pass only the session's candles or it can return yesterday's candle.
    """
    _check_side(side)
    for j in range(disp_start - 1, -1, -1):
        c = candles[j]
        if (c.close < c.open) if side == "long" else (c.close > c.open):
            return Zone("ob", side, c.low, c.high, j)
    return None


def invalidated(zone: Zone, candle) -> bool:
    """True if this candle CLOSES beyond the zone's far edge (below it for long, above for short)."""
    return candle.close < zone.low if zone.side == "long" else candle.close > zone.high
