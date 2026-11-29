from datetime import date, datetime, timezone

import pandas as pd

from levels_bot.bars import resample
from levels_bot.sessions import ET, is_rth, rth_bounds, trading_day


def utc(*a):
    return datetime(*a, tzinfo=timezone.utc)


def test_trading_day_18et_boundary():
    # hand-built, not market data (January, EST = UTC-5)
    assert trading_day(utc(2026, 1, 14, 22, 59)) == date(2026, 1, 14)  # 17:59 ET
    assert trading_day(utc(2026, 1, 14, 23, 0)) == date(2026, 1, 15)  # 18:00 ET


def test_trading_day_accepts_pandas_timestamp_and_et():
    # hand-built, not market data
    assert trading_day(pd.Timestamp("2026-01-14 23:00", tz="UTC")) == date(2026, 1, 15)
    assert trading_day(datetime(2026, 1, 14, 18, 0, tzinfo=ET)) == date(2026, 1, 15)


def test_trading_day_dst_week():
    # hand-built, not market data. DST starts Sun 2026-03-08 02:00 ET.
    assert trading_day(utc(2026, 3, 6, 22, 59)) == date(2026, 3, 6)  # Fri 17:59 EST
    assert trading_day(utc(2026, 3, 6, 23, 0)) == date(2026, 3, 7)  # Fri 18:00 EST open
    assert trading_day(utc(2026, 3, 8, 21, 59)) == date(2026, 3, 8)  # Sun 17:59 EDT
    assert trading_day(utc(2026, 3, 8, 22, 0)) == date(2026, 3, 9)  # Sun 18:00 EDT open


def test_dst_week_resample_groups():
    # hand-built, not market data: hourly bars either side of the DST change.
    fri = pd.date_range("2026-03-06 21:00", periods=3, freq="h", tz="UTC")  # 16,17,18 ET
    sun = pd.date_range("2026-03-08 22:00", periods=8, freq="h", tz="UTC")  # 18..01 ET
    idx = fri.append(sun)
    df = pd.DataFrame(
        {"open": range(11), "high": [i + 10 for i in range(11)], "low": list(range(11)),
         "close": [i + 1 for i in range(11)], "volume": [1] * 11},
        index=idx,
    )
    d = resample(df, "D")
    assert list(d.index) == [idx[0], idx[2], idx[3]]
    assert list(d["volume"]) == [2, 1, 8]
    assert d.iloc[2]["open"] == 3 and d.iloc[2]["close"] == 11
    assert d.iloc[2]["high"] == 20 and d.iloc[2]["low"] == 3

    h4 = resample(df, "4H")
    # Fri 16-17 ET | Fri 18 ET (day 03-07, bin 0) | Sun 18-21 ET | Sun 22-01 ET
    assert list(h4["volume"]) == [2, 1, 4, 4]
    assert list(h4.index[2:]) == [idx[3], idx[7]]


def test_week_and_month_resample():
    # hand-built, not market data
    idx = pd.DatetimeIndex(
        ["2026-01-30 15:00", "2026-02-02 15:00", "2026-02-03 15:00"], tz="UTC"
    )
    df = pd.DataFrame({"open": [1, 2, 3], "high": [5, 6, 7], "low": [0, 1, 2],
                       "close": [4, 5, 6], "volume": [1, 1, 1]}, index=idx)
    assert list(resample(df, "W")["volume"]) == [1, 2]
    assert list(resample(df, "M")["volume"]) == [1, 2]


def test_is_rth():
    # hand-built, not market data
    assert not is_rth(utc(2026, 1, 14, 14, 29))  # 09:29 ET
    assert is_rth(utc(2026, 1, 14, 14, 30))  # 09:30 ET
    assert is_rth(utc(2026, 1, 14, 20, 59))  # 15:59 ET
    assert not is_rth(utc(2026, 1, 14, 21, 0))  # 16:00 ET
    assert not is_rth(utc(2026, 1, 17, 15, 0))  # Saturday


def test_rth_bounds_follow_dst():
    # hand-built, not market data
    assert rth_bounds(date(2026, 3, 6)) == (utc(2026, 3, 6, 14, 30), utc(2026, 3, 6, 21, 0))
    assert rth_bounds(date(2026, 3, 9)) == (utc(2026, 3, 9, 13, 30), utc(2026, 3, 9, 20, 0))


def test_naive_timestamp_rejected():
    import pytest

    with pytest.raises(ValueError):
        trading_day(datetime(2026, 1, 14, 18, 0))
