# All candles below are hand-built, not market data, except the real-data test at the bottom.
import math
from pathlib import Path

import pytest

from levels_bot.candles import Candle, CandleBuilder
from levels_bot.feed import HistoricalFeed
from levels_bot.ict import aggressor_ratio, displacement, fvg_at, invalidated, mss, order_block, swings

FIXTURE = Path(__file__).parent / "fixtures" / "es_trades_2026-03-10_0930-1030.dbn.zst"


def C(o, h, l, c, buy=0, sell=0):  # noqa: E741
    return Candle(0, o, h, l, c, 1, buy, sell)


def flat(price=100.0, n=1):  # small-body candle
    return [C(price, price + 0.5, price - 0.5, price + 0.1)] * n


def up(o, c):  # full-body up candle with buy-side flow only
    return C(o, c, o, c, buy=10)


def down(o, c):
    return C(o, o, c, c, sell=10)


# --- swings ---------------------------------------------------------------
HIGHS = [C(1, h, 0, 1) for h in (1, 2, 5, 2, 1, 2)]


def test_swing_high_needs_n_later_candles():
    assert swings(HIGHS[:4]) == []  # only 1 candle after index 2
    assert [(s.index, s.kind, s.price) for s in swings(HIGHS[:5])] == [(2, "high", 5)]


def test_swing_low_and_equal_neighbours():
    lows = [C(9, 9, l, 9) for l in (5, 4, 1, 4, 5)]
    assert [(s.index, s.kind) for s in swings(lows)] == [(2, "low")]
    tie = [C(9, h, 0, 9) for h in (1, 5, 5, 2, 1)]
    assert [s for s in swings(tie) if s.kind == "high"] == []  # equal highs are not strictly higher


# --- MSS ------------------------------------------------------------------
def test_mss_long_close_above_swing_high():
    cs = HIGHS[:5] + [C(2, 6, 2, 5.5)]
    assert mss(cs, 5, "long")
    assert not mss(cs, 4, "long")


def test_mss_wick_only_is_not_a_break():
    cs = HIGHS[:5] + [C(2, 6, 2, 4.9)]
    assert not mss(cs, 5, "long")


def test_mss_only_first_close_counts():
    cs = HIGHS[:5] + [C(2, 6, 2, 5.5), C(5.5, 7, 5, 6.5)]
    assert mss(cs, 5, "long") and not mss(cs, 6, "long")


def test_mss_short_close_below_swing_low():
    cs = [C(9, 9, l, 9) for l in (5, 4, 1, 4, 5)] + [C(4, 4, 0, 0.5)]
    assert mss(cs, 5, "short")
    assert not mss(cs[:5] + [C(4, 4, 0, 1.5)], 5, "short")  # wick below, close above


def test_mss_ignores_unconfirmed_swing_and_future():
    assert not mss(HIGHS, 3, "long")  # swing at 2 not confirmed at i=3
    with pytest.raises(ValueError):
        mss(HIGHS, 3, "up")


def test_mss_with_ref_swings_from_other_timeframe():
    # 15m-style reference: swing high 5 at ref index 2 (start_ns 20); 5m closes supply the break
    ref = [Candle(10 * k, 1, h, 0, 1, 1, 0, 0) for k, h in enumerate((1, 2, 5, 2, 1))]
    five = lambda t, c: Candle(t, 2, 6, 2, c, 1, 0, 0)  # noqa: E731
    cs = [five(40, 4), five(50, 5.5), five(60, 6)]
    assert mss(cs, 1, "long", ref=ref) and not mss(cs, 0, "long", ref=ref)
    assert not mss(cs, 2, "long", ref=ref)  # only the first close beyond counts
    assert not mss(cs, 1, "long", ref=ref[:4])  # swing not confirmed yet in the reference


# --- FVG ------------------------------------------------------------------
def test_fvg_bullish_and_bearish():
    bull = [C(0, 10, 0, 10), C(10, 14, 10, 14), C(14, 16, 11, 15)]
    z = fvg_at(bull, 2, "long")
    assert (z.kind, z.side, z.low, z.high, z.ce, z.index) == ("fvg", "long", 10, 11, 10.5, 2)
    assert fvg_at(bull, 2, "short") is None
    bear = [C(20, 20, 10, 10), C(10, 10, 6, 6), C(6, 9, 4, 5)]
    z = fvg_at(bear, 2, "short")
    assert (z.low, z.high, z.ce) == (9, 10, 9.5)


def test_fvg_min_size_is_two_ticks():
    mk = lambda gap: [C(0, 10, 0, 10), C(10, 14, 10, 14), C(14, 16, 10 + gap, 15)]  # noqa: E731
    assert fvg_at(mk(0.25), 2, "long") is None  # 1 tick
    assert fvg_at(mk(0.5), 2, "long") is not None  # exactly 2 ticks
    assert fvg_at(mk(0.5), 1, "long") is None  # too early for 3 candles


def test_invalidated_needs_close_beyond_far_edge():
    z = fvg_at([C(0, 10, 0, 10), C(10, 14, 10, 14), C(14, 16, 11, 15)], 2, "long")
    assert not invalidated(z, C(12, 12, 9, 10))  # wick through, close on the edge
    assert invalidated(z, C(12, 12, 9, 9.9))
    zs = fvg_at([C(20, 20, 10, 10), C(10, 10, 6, 6), C(6, 9, 4, 5)], 2, "short")
    assert invalidated(zs, C(8, 11, 8, 10.1)) and not invalidated(zs, C(8, 11, 8, 10))


# --- displacement ---------------------------------------------------------
BASE = flat(100, 20)  # small bodies (0.1)


def test_displacement_long_run_of_three():
    cs = BASE + [up(100, 102), up(102, 104), up(104, 106)]
    assert displacement(cs, 22, "long") == (20, 22)
    assert displacement(cs, 22, "short") is None


def test_displacement_short_mirror():
    cs = BASE + [down(100, 98), down(98, 96), down(96, 94)]
    assert displacement(cs, 22, "short") == (20, 22)


def test_displacement_run_of_two_is_not_enough():
    assert displacement(BASE + [up(100, 102), up(102, 104)], 21, "long") is None


def test_displacement_doji_breaks_run():
    cs = BASE + [up(100, 102), C(102, 104, 100, 102.1), up(102, 104), up(104, 106)]
    assert displacement(cs, 23, "long") is None  # run after the doji is only 2
    assert displacement(cs, 22, "long") is None


def test_displacement_needs_flow_in_its_direction():
    run = lambda mk: BASE + [mk(100, 102), mk(102, 104), mk(104, 106)]  # noqa: E731
    cs = BASE + [C(100, 102, 100, 102, 6, 4), C(102, 104, 102, 104, 6, 4), C(104, 106, 104, 106, 6, 4)]  # 18/12 = 1.5
    assert displacement(cs, 22, "long", flow_min=1.5) == (20, 22)
    assert displacement(cs, 22, "long", flow_min=2.0) is None
    assert displacement(run(lambda o, c: C(o, c, o, c, 0, 10)), 22, "long") is None  # strong bodies, sellers aggressive
    assert displacement(run(lambda o, c: C(o, c, o, c)), 22, "long") is None  # no aggressor info at all


def test_displacement_flow_between_the_grid_thresholds():
    cs = BASE + [C(100, 102, 100, 102, 5, 3), C(102, 104, 102, 104, 5, 3), C(104, 106, 104, 106, 5, 3)]  # 15 / 9 = 1.67
    assert displacement(cs, 22, "long", flow_min=1.5) == (20, 22)
    assert displacement(cs, 22, "long", flow_min=2.0) is None


def test_displacement_short_flow_is_sell_over_buy():
    cs = BASE + [C(100, 100, 98, 98, 3, 6), C(98, 98, 96, 96, 3, 6), C(96, 96, 94, 94, 3, 6)]  # 18 / 9 = 2.0
    assert displacement(cs, 22, "short", flow_min=2.0) == (20, 22)
    assert displacement(cs, 22, "long") is None


def test_displacement_needs_no_baseline_or_big_bodies():
    # the old "1.5x the previous 20 candles" rule is gone: a run right at the start, small bodies, still counts
    assert displacement([up(100, 102), up(102, 104), up(104, 106)], 2, "long") == (0, 2)


# --- aggressor ratio ----------------------------------------------------------
def test_aggressor_ratio_long_short_and_zero_denominator():
    cs = [C(1, 1, 1, 1, 6, 2), C(1, 1, 1, 1, 0, 1)]  # buy 6, sell 3
    assert aggressor_ratio(cs, "long") == 2.0 and aggressor_ratio(cs, "short") == 0.5
    assert aggressor_ratio([C(1, 1, 1, 1, 5, 0)], "long") == math.inf
    assert aggressor_ratio([C(1, 1, 1, 1, 5, 0)], "short") == 0.0  # sells 0 / buys 5
    assert aggressor_ratio([C(1, 1, 1, 1, 0, 0)], "long") == 0.0 and aggressor_ratio([], "short") == 0.0
    with pytest.raises(ValueError):
        aggressor_ratio(cs, "up")


def test_displacement_requires_fvg():
    # overlapping bodies, and only a 1-tick gap from the base candle (high 100.5) to the second candle (low 100.75)
    cs = BASE + [C(100, 105, 100, 105), C(101, 106, 100.75, 106), C(102, 107, 102, 107)]
    assert displacement(cs, 22, "long") is None


# --- order block ----------------------------------------------------------
def test_order_block_long_is_last_down_candle():
    cs = BASE + [down(101, 100), up(100, 102), up(102, 104), up(104, 106)]
    # displacement starts at 21; the last down candle before it is index 20
    z = order_block(cs, 21, "long")
    assert (z.kind, z.side, z.low, z.high, z.ce, z.index) == ("ob", "long", 100, 101, 100.5, 20)
    assert invalidated(z, C(100, 100, 98, 99.9)) and not invalidated(z, C(100, 100, 98, 100))


def test_order_block_short_and_none():
    cs = [down(100, 99), up(99, 101), down(101, 95)]
    z = order_block(cs, 2, "short")
    assert (z.low, z.high, z.index) == (99, 101, 1)
    assert invalidated(z, C(100, 102, 100, 101.1))
    assert order_block([up(1, 2)], 1, "long") is None


# --- real data --------------------------------------------------------------
def test_real_swings_beat_their_neighbours():
    b, candles = CandleBuilder(5), []
    for t in HistoricalFeed(FIXTURE):
        if c := b.update(t):
            candles.append(c)
    candles.append(b.flush())
    found = swings(candles, 2)
    assert found, "expected at least one swing in an hour of ES"
    for s in found:
        near = candles[s.index - 2 : s.index] + candles[s.index + 1 : s.index + 3]
        assert len(near) == 4
        if s.kind == "high":
            assert all(s.price > c.high for c in near) and s.price == candles[s.index].high
        else:
            assert all(s.price < c.low for c in near) and s.price == candles[s.index].low


def test_displacement_fvg_may_start_at_candle_before_run():
    # textbook case (review M7): the gap runs from the OB candle's high to the second run candle's low
    cs = flat(100.0, 20) + [C(101, 101, 99.25, 99.25), up(99.25, 103.75),
                            C(103.75, 105.75, 103.2, 105.75), C(105.75, 109.9, 104, 109.9)]
    assert fvg_at(cs, 22, "long") is not None and fvg_at(cs, 23, "long") is None
    assert displacement(cs, 23, "long") == (21, 23)
    assert order_block(cs, 21, "long").high == 101
