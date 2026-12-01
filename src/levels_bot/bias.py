from datetime import datetime

import pandas as pd

from .bars import period_key, resample
from .sessions import ET

SWING_N = 2  # candles each side, STRATEGY.md 2.1


def _pos(price: float, hi: float, lo: float) -> float | None:
    return (price - lo) / (hi - lo) if hi > lo else None


def _band(p: float | None, lo: float, hi: float) -> int:
    """+1 above `hi`, -1 below `lo`, else 0 (flat range -> 0)."""
    return 0 if p is None else int(p > hi) - int(p < lo)


def _order_flow(daily: pd.DataFrame, lookback: int) -> int:
    """+1/-1 if the latest daily swing broken on a close (within `lookback` days) was a high/low."""
    n, last = SWING_N, len(daily)
    h, l, c = daily["high"].to_numpy(), daily["low"].to_numpy(), daily["close"].to_numpy()
    act_hi = act_lo = None
    flow = 0
    for j in range(last):
        i = j - n - 1  # a swing at i is only known once n later candles closed, so it can break from i+n+1
        if i >= n:
            if h[i] > max(h[i - n:i]) and h[i] > max(h[i + 1:i + n + 1]):
                act_hi = h[i]
            if l[i] < min(l[i - n:i]) and l[i] < min(l[i + 1:i + n + 1]):
                act_lo = l[i]
        up, dn = act_hi is not None and c[j] > act_hi, act_lo is not None and c[j] < act_lo
        if up:
            act_hi = None
        if dn:
            act_lo = None
        if j >= last - lookback and (up or dn):
            flow = int(up) - int(dn)  # both on one day cancel to 0
    return flow


def daily_bias(bars_1h: pd.DataFrame, now, *, lower: float = 0.45, upper: float = 0.55,
               lookback: int = 10) -> tuple[int, dict[str, int]]:
    """STRATEGY.md section 3. Uses only 1H bars closed by `now`; a factor with too little history scores 0."""
    now = pd.Timestamp(now)
    df = bars_1h[bars_1h.index + pd.Timedelta(hours=1) <= now]
    f = dict.fromkeys(("weekly_structure", "weekly_pd", "order_flow", "liquidity", "prior_close"), 0)
    if df.empty:
        return 0, f
    price = float(df["close"].iloc[-1])

    def done(tf: str) -> pd.DataFrame:  # periods that ended before the one containing `now`
        agg, cur = resample(df, tf), period_key(now, tf)
        return agg[[period_key(ts, tf) < cur for ts in agg.index]]

    wk, day = done("W"), done("D")
    if len(wk) >= 2:
        a, b = wk.iloc[-2], wk.iloc[-1]
        f["weekly_structure"] = int(b.high > a.high and b.low > a.low) - int(b.high < a.high and b.low < a.low)
    if len(wk):
        f["weekly_pd"] = -_band(_pos(price, wk.high.iloc[-1], wk.low.iloc[-1]), lower, upper)  # discount is bullish
    if len(day):
        d = day.iloc[-1]
        f["order_flow"] = _order_flow(day, lookback)
        f["liquidity"] = int(abs(d.high - price) < abs(price - d.low)) - int(abs(d.high - price) > abs(price - d.low))
        f["prior_close"] = _band(_pos(d.close, d.high, d.low), lower, upper)
    return sum(f.values()), f


def bias_action(score: int, min_abs: int = 2) -> tuple[str | None, float]:
    """(side, risk multiplier): |score| >= 4 full risk, 2-3 half, below `min_abs` no trade."""
    a = abs(score)
    if a < min_abs or a < 2:
        return None, 0.0
    return ("long" if score > 0 else "short"), (1.0 if a >= 4 else 0.5)


def day_bias(bars_1h: pd.DataFrame | None, day, cfg, memo: dict | None) -> tuple[int, dict[str, int]]:
    """daily_bias at cfg.bias_time of `day`, memoised in `memo` (bias ignores the grid axes, so combos share it)."""
    now = datetime.combine(day, cfg.bias_time, tzinfo=ET)
    key = ("bias", now, cfg.bias_lower, cfg.bias_upper, cfg.bias_lookback)
    if bars_1h is None:
        return 0, {}
    if memo is not None and key in memo:
        return memo[key]
    out = daily_bias(bars_1h, now, lower=cfg.bias_lower, upper=cfg.bias_upper, lookback=cfg.bias_lookback)
    if memo is not None:
        memo[key] = out
    return out
