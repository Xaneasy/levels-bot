import pandas as pd

from .bars import period_key, resample


def prior_levels(df_1h: pd.DataFrame, now) -> dict[str, float]:
    """High/low of the last completed period before the one containing `now`."""
    now = pd.Timestamp(now)
    out: dict[str, float] = {}

    def add(name: str, bar: pd.Series) -> None:
        out[f"{name}_high"], out[f"{name}_low"] = float(bar["high"]), float(bar["low"])

    done = df_1h[df_1h.index < now.floor("h")]
    if len(done):
        add("1H", done.iloc[-1])
    for tf in ("4H", "D", "W", "M"):
        agg = resample(df_1h, tf)
        cur = period_key(now, tf)
        agg = agg[[period_key(ts, tf) < cur for ts in agg.index]]
        if len(agg):
            add(tf, agg.iloc[-1])
    return out


def rth_levels(vol_by_price: dict[float, int], median: str = "mid") -> dict[str, float]:
    """RTH high/low plus one middle level: range midpoint, volume-weighted average or point of control."""
    if not vol_by_price:
        return {}
    hi, lo = max(vol_by_price), min(vol_by_price)
    if median == "vwap":
        mid = sum(p * v for p, v in vol_by_price.items()) / sum(vol_by_price.values())
    elif median == "poc":
        mid = min(vol_by_price, key=lambda p: (-vol_by_price[p], p))  # tie -> lower price
    else:
        # The trader's "session median" defaults to the midpoint of the range, not a statistical median.
        mid = (hi + lo) / 2
    return {"RTH_high": hi, "RTH_low": lo, f"RTH_{median}": mid}
