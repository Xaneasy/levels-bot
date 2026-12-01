from pathlib import Path

import pandas as pd
import pytest

from levels_bot.bias import _order_flow, bias_action, daily_bias
from levels_bot.data import load

ET = "America/New_York"
FIXTURE = Path(__file__).parent / "fixtures" / "es_ohlcv-1h_2026-01-05_2026-03-11.dbn.zst"


def bars(rows):
    """Hand-built, not market data: one 12:00 ET 1H bar per (date, high, low, close) row."""
    idx = pd.DatetimeIndex([pd.Timestamp(f"{d} 12:00", tz=ET) for d, *_ in rows], tz=ET)
    return pd.DataFrame({"open": [r[3] for r in rows], "high": [r[1] for r in rows],
                         "low": [r[2] for r in rows], "close": [r[3] for r in rows], "volume": 1}, index=idx)


def now_at(d):
    return pd.Timestamp(f"{d} 09:00", tz=ET)


def factors(rows, d):
    return daily_bias(bars(rows), now_at(d))[1]


# Two finished weeks (Mon 01-05, Mon 01-12), now = Tue 01-20 (third week).
@pytest.mark.parametrize("w1,w2,want", [((100, 50), (110, 60), 1), ((100, 50), (90, 40), -1),
                                        ((100, 50), (110, 40), 0)])
def test_weekly_structure(w1, w2, want):
    rows = [("2026-01-05", *w1, 75), ("2026-01-12", *w2, 75)]
    assert factors(rows, "2026-01-20")["weekly_structure"] == want


@pytest.mark.parametrize("price,want", [(110, 1), (190, -1), (150, 0)])
def test_weekly_premium_discount(price, want):
    # last week range 100..200; 45% = 145, 55% = 155
    assert factors([("2026-01-12", 200, 100, price)], "2026-01-20")["weekly_pd"] == want


def flow(highs, lows, closes, lookback=10):
    return _order_flow(bars([(f"2026-01-{5 + i:02d}", h, lo, c) for i, (h, lo, c) in
                             enumerate(zip(highs, lows, closes))]), lookback)


H = [1, 2, 9, 3, 2, 3, 4, 5]  # swing high at index 2, confirmed after index 4
L = [0, 1, 2, 3, 4, 5, 6, 7]  # rising lows: no swing low


def test_order_flow_swing_high_broken():
    assert flow(H, L, [0.5, 1, 2, 3, 3, 4, 10, 4]) == 1


def test_order_flow_swing_low_broken():
    # mirror image: swing low at index 2, closed below at index 6
    assert flow([-x for x in L], [-x for x in H], [-0.5, -1, -2, -3, -3, -4, -10, -4]) == -1


def test_order_flow_none_broken_or_wick_only():
    assert flow(H, L, [0.5, 1, 2, 3, 3, 4, 8, 4]) == 0  # no close beyond 9
    assert flow([x if x != 5 else 12 for x in H], L, [0.5, 1, 2, 3, 3, 4, 5, 4]) == 0  # wick above 9, close below


def test_order_flow_break_outside_lookback():
    assert flow(H, L, [0.5, 1, 2, 3, 3, 4, 10, 4], lookback=1) == 0


def test_order_flow_swing_not_known_until_two_candles_closed():
    # index 3 closes above 9 before the swing at index 2 is confirmed (needs index 4)
    assert flow([1, 2, 9, 3, 2], [0, 1, 2, 3, 4], [0.5, 1, 2, 10, 3]) == 0


@pytest.mark.parametrize("price,want", [(190, 1), (110, -1), (150, 0)])
def test_draw_on_liquidity(price, want):
    # prior day 100..200; price is the last close, 150 is equidistant
    assert factors([("2026-01-12", 200, 100, price)], "2026-01-13")["liquidity"] == want


@pytest.mark.parametrize("close,want", [(190, 1), (110, -1), (150, 0)])
def test_prior_day_close(close, want):
    assert factors([("2026-01-12", 200, 100, close)], "2026-01-13")["prior_close"] == want


def test_no_lookahead_bar_after_now_is_ignored():
    rows = [("2026-01-05", 100, 50, 75), ("2026-01-12", 200, 100, 190)]
    base = daily_bias(bars(rows), now_at("2026-01-14"))
    # a bar opening at 09:00 closes after `now`; a huge range there must change nothing
    late = bars(rows + [("2026-01-14", 9999, 1, 5000)])
    late.index = late.index[:-1].append(pd.DatetimeIndex([now_at("2026-01-14")]))
    assert daily_bias(late, now_at("2026-01-14")) == base


def test_missing_history_scores_zero():
    assert daily_bias(bars([]), now_at("2026-01-14")) == (0, dict.fromkeys(
        ("weekly_structure", "weekly_pd", "order_flow", "liquidity", "prior_close"), 0))
    one_week = factors([("2026-01-12", 200, 100, 190)], "2026-01-14")
    assert one_week["weekly_structure"] == 0 and one_week["order_flow"] == 0


@pytest.mark.parametrize("score,min_abs,want", [
    (5, 2, ("long", 1.0)), (4, 2, ("long", 1.0)), (3, 2, ("long", 0.5)), (2, 2, ("long", 0.5)),
    (1, 2, (None, 0.0)), (0, 2, (None, 0.0)), (-1, 2, (None, 0.0)), (-2, 2, ("short", 0.5)),
    (-3, 2, ("short", 0.5)), (-4, 2, ("short", 1.0)), (-5, 2, ("short", 1.0)),
    (3, 4, (None, 0.0)), (-3, 4, (None, 0.0)), (4, 4, ("long", 1.0)), (-5, 4, ("short", 1.0)),
])
def test_bias_action(score, min_abs, want):
    assert bias_action(score, min_abs) == want


def test_real_data_smoke():
    df = load(FIXTURE).to_df()
    if "instrument_id" in df:
        df = df[df["instrument_id"] == df["instrument_id"].value_counts().idxmax()]
    df = df.tz_convert("UTC") if df.index.tz else df.tz_localize("UTC")
    score, f = daily_bias(df, pd.Timestamp("2026-02-24 09:00", tz=ET))
    assert isinstance(score, int) and -5 <= score <= 5
    assert score == sum(f.values()) and set(f.values()) <= {-1, 0, 1}
    assert len(f) == 5
