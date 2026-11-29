from levels_bot.swings import SwingTracker

# All sequences below are hand-built, not market data. Tick 0.25, N = 4 ticks (1.00 pt).


def run(prices, n=4):
    s = SwingTracker(min_move_ticks=n, tick_size=0.25)
    for p in prices:
        s.update(p)
    return s.levels


def test_exact_n_ticks_up_confirms_low():  # hand-built, not market data
    assert run([100.0, 99.5, 100.5]) == [99.5]


def test_n_minus_1_ticks_does_not_confirm():  # hand-built, not market data
    assert run([100.0, 99.5, 100.25]) == []


def test_exact_n_ticks_down_confirms_high():  # hand-built, not market data
    assert run([100.0, 100.5, 99.5]) == [100.5]


def test_n_minus_1_down_does_not_confirm():  # hand-built, not market data
    assert run([100.0, 100.5, 99.75]) == []


def test_alternating_pivots():  # hand-built, not market data
    # low 100 -> high 102 -> low 100.5
    assert run([100.0, 101.0, 102.0, 101.0, 100.5, 101.5]) == [100.0, 102.0, 100.5]


def test_exact_touch_stays_live_one_tick_through_retires():  # hand-built, not market data
    base = [100.0, 101.0]  # support 100.0 confirmed
    # the return to 100 also confirms the 101 high (4-tick fall), which is expected
    assert run(base + [100.0]) == [100.0, 101.0]
    assert run(base + [99.75]) == [101.0]


def test_resistance_retired_one_tick_above():  # hand-built, not market data
    base = [101.0, 100.0]  # resistance 101.0 confirmed
    assert run(base + [101.0]) == [101.0, 100.0]
    assert run(base + [101.25]) == [100.0]


def test_multiple_live_levels_partial_retirement():  # hand-built, not market data
    seq = [100.0, 101.0, 103.0, 102.0, 101.5]  # support 100, resistance 103, then pivot continues
    assert run(seq) == [100.0, 103.0]
    assert run(seq + [99.75]) == [103.0]  # only the support is traded through


def test_chop_does_not_duplicate_levels():
    # hand-built, not market data: 100/101 chop re-confirms the same two pivots each swing
    assert sorted(run([100, 101, 100, 101, 100])) == [100.0, 101.0]


def test_rejects_bad_params():
    import pytest

    for n, tick in [(0, 0.25), (4, 0)]:
        with pytest.raises(ValueError):
            SwingTracker(min_move_ticks=n, tick_size=tick)
