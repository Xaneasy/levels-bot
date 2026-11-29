"""All trade sequences here are hand-built, not market data."""

from levels_bot.delta import RollingDelta

S = 1_000_000_000


def make(min_volume=100):
    return RollingDelta(window_s=30, influx_pct=0.70, min_volume=min_volume)


def test_exactly_at_threshold_counts():
    d = make()  # hand-built, not market data
    d.update(0, 70, "B")
    d.update(1, 30, "A")
    assert d.influx() == "buy"


def test_just_below_threshold_is_none():
    d = make()  # hand-built, not market data
    d.update(0, 69, "B")
    d.update(1, 31, "A")
    assert d.influx() is None


def test_sell_side_and_delta():
    d = make()  # hand-built, not market data
    d.update(0, 20, "B")
    d.update(1, 80, "A")
    assert d.influx() == "sell"
    assert (d.buy_volume, d.sell_volume, d.delta) == (20, 80, -60)


def test_min_volume_floor():
    d = make()  # hand-built, not market data
    d.update(0, 99, "B")
    assert d.influx() is None
    d.update(1, 1, "B")
    assert d.influx() == "buy"


def test_window_boundary_is_strict():
    d = make()  # hand-built, not market data
    d.update(0, 100, "B")
    d.update(30 * S - 1, 1, "A")  # trade at t=0 is still inside the window
    assert d.buy_volume == 100
    d.update(30 * S, 1, "A")  # exactly 30s old: evicted
    assert d.buy_volume == 0
    assert d.sell_volume == 2


def test_none_side_ignored():
    d = make()  # hand-built, not market data
    d.update(0, 500, "N")
    assert (d.buy_volume, d.sell_volume) == (0, 0)
    assert d.influx() is None


def test_empty_is_none_even_with_zero_floor():
    assert make(min_volume=0).influx() is None


def test_rejects_bad_params():
    import pytest

    # 70 instead of 0.70 is the likely config typo
    for args in [(30, 70, 100), (30, 0.5, 100), (0, 0.7, 100), (30, 0.7, -1)]:
        with pytest.raises(ValueError):
            RollingDelta(*args)
