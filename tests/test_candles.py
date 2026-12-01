from datetime import datetime, timezone
from pathlib import Path

import pytest

from levels_bot.candles import NS_PER_MIN, CandleBuilder
from levels_bot.feed import HistoricalFeed
from levels_bot.types import Trade

FIXTURE = Path(__file__).parent / "fixtures" / "es_trades_2026-03-10_0930-1030.dbn.zst"


def tr(minute, price, size=1, side="B"):  # hand-built, not market data
    return Trade(minute * NS_PER_MIN, price, size, side)


def test_bad_minutes_rejected():
    for m in (0, -5, 7, 240):  # 240: 4H bins must start at 18:00 ET, which epoch alignment can't do
        with pytest.raises(ValueError):
            CandleBuilder(m)


def test_candle_closes_when_next_bucket_starts():  # hand-built, not market data
    b = CandleBuilder(5)
    assert [b.update(tr(0, 10)), b.update(tr(1, 12, 2)), b.update(tr(4, 9, side="A")), b.update(tr(4, 11, side="N"))] == [None] * 4
    c = b.update(tr(5, 20))
    assert (c.start_ns, c.open, c.high, c.low, c.close, c.volume) == (0, 10, 12, 9, 11, 5)
    last = b.flush()
    assert (last.start_ns, last.open, last.volume) == (5 * NS_PER_MIN, 20, 1)
    assert b.flush() is None


def test_gap_minutes_make_no_candle():  # hand-built, not market data
    b = CandleBuilder(1)
    b.update(tr(0, 1))
    assert b.update(tr(10, 2)).start_ns == 0  # minutes 1..9 skipped, nothing synthesised
    assert b.flush().start_ns == 10 * NS_PER_MIN


def test_out_of_order_trade_rejected():
    b = CandleBuilder(1)
    b.update(tr(5, 1))
    with pytest.raises(ValueError):
        b.update(tr(4, 1))


def test_real_data_5m_invariants():
    trades = list(HistoricalFeed(FIXTURE))
    b, candles = CandleBuilder(5), []
    for t in trades:
        if c := b.update(t):
            candles.append(c)
    if c := b.flush():
        candles.append(c)
    assert len(candles) == 12
    open_utc = datetime(2026, 3, 10, 13, 30, tzinfo=timezone.utc)  # 09:30 EDT
    assert candles[0].start_ns == int(open_utc.timestamp()) * 10**9
    assert all(c.high >= max(c.open, c.close) and c.low <= min(c.open, c.close) for c in candles)
    assert sum(c.volume for c in candles) == sum(t.size for t in trades)
