import pandas as pd

from .sessions import ET, trading_day

_AGG = {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}


def period_key(ts, tf: str) -> int:
    """Sortable int id of the period containing ts."""
    day = trading_day(ts)
    if tf == "D":
        return day.toordinal()
    if tf == "W":
        iso = day.isocalendar()
        return iso.year * 100 + iso.week
    if tf == "M":
        return day.year * 100 + day.month
    if tf == "4H":
        # 4H bins start at 18:00 ET: 18,22,02,06,10,14.
        return day.toordinal() * 6 + ((ts.astimezone(ET).hour - 18) % 24) // 4
    raise ValueError(f"unknown timeframe {tf!r}")


def resample(df: pd.DataFrame, tf: str) -> pd.DataFrame:
    """Hourly OHLCV -> tf bars grouped by trading-day keys (pandas offset resample gets DST wrong)."""
    keys = [period_key(ts, tf) for ts in df.index]
    out = df.groupby(keys, sort=True).agg(_AGG)
    out.index = pd.DatetimeIndex(df.index.to_series().groupby(keys, sort=True).first().to_numpy(), tz=df.index.tz)
    return out
