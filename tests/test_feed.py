import pytest

from levels_bot.feed import HistoricalFeed, record_to_trade

S = 1_000_000_000


def test_record_to_trade_scales_price():
    t = record_to_trade(5, 5_000_250_000_000, 3, "B")  # hand-built, not market data
    assert (t.ts_ns, t.price, t.size, t.side) == (5, 5000.25, 3, "B")


def test_quarter_tick_price_is_exact():
    assert record_to_trade(0, 4500250000000, 1, "B").price == 4500.25  # hand-built, not market data


@pytest.mark.parametrize("side,want", [("A", "A"), ("B", "B"), ("N", "N"), ("x", "N"), (ord("A"), "A"), (0, "N")])
def test_side_normalised(side, want):
    assert record_to_trade(0, 1, 1, side).side == want


def test_bad_speed_rejected():
    for s in (0, -1):
        with pytest.raises(ValueError):
            HistoricalFeed("x.dbn.zst", speed=s)


class Fake(HistoricalFeed):  # hand-built records; no DBN writer exists in databento_dbn
    def _records(self):
        yield 0, 1_000_000_000, 1, "B"
        yield 2 * S, 1_000_000_000, 1, "A"
        yield 2 * S, 1_000_000_000, 1, "A"  # same timestamp: no sleep
        yield 6 * S, 1_000_000_000, 1, "N"


def test_pacing_scaled_by_speed():
    slept = []
    trades = list(Fake("x", speed=2, sleep=slept.append))
    assert len(trades) == 4 and slept == [1.0, 2.0]


def test_no_pacing_by_default():
    slept = []
    assert len(list(Fake("x", sleep=slept.append))) == 4 and slept == []


def test_paced_works_on_any_trade_iterable():  # hand-built trades, not market data
    from levels_bot.feed import paced
    from levels_bot.types import ListFeed, Trade

    slept = []
    ts = [Trade(0, 1.0, 1, "B"), Trade(3 * S, 1.0, 1, "A")]
    assert list(paced(ListFeed(ts), 3, slept.append)) == ts and slept == [1.0]
