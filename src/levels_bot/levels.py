from collections.abc import Iterable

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


def rth_levels(prices: Iterable[float]) -> dict[str, float]:
    p = list(prices)
    if not p:
        return {}
    hi, lo = max(p), min(p)
    # The trader's "session median" is the midpoint of the range, not a statistical median.
    return {"RTH_high": hi, "RTH_low": lo, "RTH_mid": (hi + lo) / 2}
