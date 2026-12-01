"""All trade sequences here are hand-built, not market data."""

import pytest

from levels_bot.broker import SimBroker
from levels_bot.types import Order, Trade


def tr(price, ts=0):
    return Trade(ts, price, 1, "B")


def es(slip=1):
    return SimBroker(0.25, 50, slip, 2.5)


def test_long_target():
    b = es()
    assert b.submit(Order("long", 2, 99, 102), tr(100)) == 100.25
    assert b.on_trade(tr(101)) is None
    c = b.on_trade(tr(102.5, ts=9))
    assert (c.reason, c.exit_price, c.exit_ts_ns) == ("target", 102, 9)
    assert c.commission == 10 and c.pnl == pytest.approx(1.75 * 2 * 50 - 10)
    assert b.position is None and b.closed == [c]


def test_long_stop_slips():
    b = es()
    b.submit(Order("long", 1, 99, 102), tr(100))
    c = b.on_trade(tr(98.5))  # gapped through the stop: fills at the print minus slippage
    assert (c.reason, c.exit_price) == ("stop", 98.25)
    assert c.pnl == pytest.approx(-2 * 50 - 5)
    b.submit(Order("long", 1, 99, 102), tr(100))
    assert b.on_trade(tr(99)).exit_price == 98.75  # touch exactly: stop minus slippage


def test_target_touch_does_not_fill():
    b = es()
    b.submit(Order("long", 1, 99, 102), tr(100))
    assert b.on_trade(tr(102)) is None  # touch only: a resting limit may not fill
    assert b.on_trade(tr(102.25)).reason == "target"


def test_short_stop_gap_fills_at_market():
    b = es()
    b.submit(Order("short", 1, 101, 98), tr(100))
    assert b.on_trade(tr(101.5)).exit_price == 101.75


def test_short_mirrors():
    b = es()
    assert b.submit(Order("short", 1, 101, 98), tr(100)) == 99.75
    assert b.on_trade(tr(100.5)) is None
    c = b.on_trade(tr(97.9))
    assert (c.reason, c.exit_price) == ("target", 98)
    b.submit(Order("short", 1, 101, 98), tr(100))
    c = b.on_trade(tr(101))
    assert (c.reason, c.exit_price) == ("stop", 101.25)
    assert c.pnl == pytest.approx((101.25 - 99.75) * -50 - 5)


def test_flatten_and_flat_noop():
    b = es()
    assert b.flatten(tr(100)) is None and b.on_trade(tr(100)) is None
    b.submit(Order("long", 1, 90, 110), tr(100))
    c = b.flatten(tr(101))
    assert (c.reason, c.exit_price) == ("flatten", 100.75)
    assert b.position is None


def test_double_submit_raises():
    b = es()
    b.submit(Order("long", 1, 90, 110), tr(100))
    with pytest.raises(ValueError):
        b.submit(Order("short", 1, 110, 90), tr(100))


def test_zero_slippage_round_trip_cost_only():
    b = es(slip=0)
    b.submit(Order("long", 3, 99, 101), tr(100))
    c = b.on_trade(tr(101.25))  # trades through the 101 target
    assert c.pnl == pytest.approx(150 - 15)


def lim(side="long", limit=100.0, stop=99.0, target=103.0, qty=2):
    return Order(side, qty, stop, target, limit)


def test_long_limit_fills_only_when_traded_through():
    b = es()
    assert b.submit(lim(), tr(101)) == 100.0
    assert b.position is None and b.pending is not None  # resting, not a position
    assert b.on_trade(tr(100.0)) is None and b.position is None  # touch: no fill
    assert b.on_trade(tr(99.75, ts=5)) is None
    o, price = b.pop_fill()
    assert price == 100.0 and o.qty == 2 and b.pending is None and b.position is o  # no slippage
    assert b.pop_fill() is None
    c = b.on_trade(tr(103.25, ts=9))
    assert (c.entry_price, c.entry_ts_ns, c.reason) == (100.0, 5, "target")


def test_short_limit_fills_only_when_traded_through():
    b = es()
    b.submit(lim("short", 100.0, 101.0, 97.0), tr(99))
    assert b.on_trade(tr(100.0)) is None and b.pending
    b.on_trade(tr(100.25))
    assert b.pop_fill()[1] == 100.0 and b.position.side == "short"


def test_limit_fill_print_through_stop_is_filled_then_stopped():
    b = es()
    b.submit(lim(), tr(101))
    c = b.on_trade(tr(98.5, ts=3))  # one print through both the limit and the stop
    assert (c.entry_price, c.exit_price, c.reason) == (100.0, 98.25, "stop")
    assert b.pop_fill() is not None and b.position is None


def test_cancel_and_one_order_at_a_time():
    b = es()
    assert b.cancel() is None
    b.submit(lim(), tr(101))
    with pytest.raises(ValueError):
        b.submit(lim(), tr(101))
    assert b.cancel().limit == 100.0 and b.pending is None
    assert b.on_trade(tr(90)) is None and b.position is None
