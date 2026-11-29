import pandas as pd
import pytest

from levels_bot.bars import period_key, resample


def test_aggregation_first_max_min_last_sum():
    # hand-built, not market data: Tue 2026-02-03 15:00-17:00 UTC, one trading day, one 4H bin (10-14 ET).
    idx = pd.date_range("2026-02-03 15:00", periods=3, freq="h", tz="UTC")
    df = pd.DataFrame({"open": [1, 2, 3], "high": [5, 9, 6], "low": [1, 0, 2],
                       "close": [4, 5, 6], "volume": [10, 20, 30]}, index=idx)
    for tf in ("4H", "D", "W", "M"):
        out = resample(df, tf)
        assert out.index[0] == idx[0]
        assert out.iloc[0].to_dict() == {"open": 1, "high": 9, "low": 0, "close": 6, "volume": 60}


def test_unknown_timeframe():
    with pytest.raises(ValueError):
        period_key(pd.Timestamp("2026-02-03", tz="UTC"), "2H")
