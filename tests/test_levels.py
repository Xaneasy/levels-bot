import pandas as pd
import pytest

from levels_bot.levels import prior_levels, rth_levels


def test_prior_levels_excludes_current_period():
    # hand-built, not market data: 96 hourly bars from Mon 2026-02-02 00:00 UTC; bar i has low=i, high=i+10.
    idx = pd.date_range("2026-02-02", periods=96, freq="h", tz="UTC")
    df = pd.DataFrame({"open": range(96), "high": [i + 10 for i in range(96)],
                       "low": list(range(96)), "close": range(96), "volume": 1}, index=idx)
    now = pd.Timestamp("2026-02-03 15:30", tz="UTC")  # Tue 10:30 ET

    lv = prior_levels(df, now)

    assert (lv["1H_high"], lv["1H_low"]) == (48, 38)  # the 14:00 UTC bar
    assert (lv["4H_high"], lv["4H_low"]) == (48, 35)  # 06-10 ET block, not the open 10-14 ET one
    assert (lv["D_high"], lv["D_low"]) == (32, 0)  # Mon trading day only
    # No earlier week or month in the data -> omitted, not guessed.
    assert not any(k.startswith(("W_", "M_")) for k in lv)


def test_prior_week_and_month():
    # hand-built, not market data
    idx = pd.DatetimeIndex(["2026-01-28 15:00", "2026-01-29 15:00", "2026-02-03 15:00"], tz="UTC")
    df = pd.DataFrame({"open": [1, 2, 3], "high": [10, 20, 99], "low": [5, 4, 1],
                       "close": [1, 2, 3], "volume": 1}, index=idx)
    lv = prior_levels(df, pd.Timestamp("2026-02-03 16:30", tz="UTC"))
    assert (lv["W_high"], lv["W_low"]) == (20, 4)
    assert (lv["M_high"], lv["M_low"]) == (20, 4)
    assert lv["D_high"] == 20


def test_prior_levels_empty_history():
    # hand-built, not market data
    df = pd.DataFrame({c: [] for c in ("open", "high", "low", "close", "volume")},
                      index=pd.DatetimeIndex([], tz="UTC"))
    assert prior_levels(df, pd.Timestamp("2026-02-03 15:00", tz="UTC")) == {}


def test_rth_levels():
    # hand-built, not market data: {price: volume}
    vol = {5000.25: 1, 5010.0: 1, 4995.5: 1}
    assert rth_levels(vol) == {"RTH_high": 5010.0, "RTH_low": 4995.5, "RTH_mid": 5002.75}
    assert rth_levels({1.0: 1, 3.0: 1})["RTH_mid"] == pytest.approx(2.0)
    assert rth_levels({}) == {}


def test_rth_vwap_and_poc():
    # hand-built session: 10 @ 100, 30 @ 101, 10 @ 104 -> vwap 101.4, poc 101
    vol = {100.0: 10, 101.0: 30, 104.0: 10}
    assert rth_levels(vol, "vwap") == {"RTH_high": 104.0, "RTH_low": 100.0, "RTH_vwap": pytest.approx(101.4)}
    assert rth_levels(vol, "poc")["RTH_poc"] == 101.0
    assert rth_levels({102.0: 5, 100.0: 5}, "poc")["RTH_poc"] == 100.0  # tie -> lower price
