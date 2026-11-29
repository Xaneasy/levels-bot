import csv

from levels_bot.report import format_summary, summarize, write_trades_csv
from levels_bot.types import ClosedTrade

NS = 1_700_000_000_000_000_000


def T(pnl, commission=1.0, i=0):  # hand-built, not market data
    return ClosedTrade("long", 1, NS + i, 100.0, NS + i + 60_000_000_000, 101.0, "target", commission, pnl)


def test_basic_math():
    s = summarize([T(100), T(-50), T(30), T(-10)])
    assert (s["count"], s["wins"], s["losses"]) == (4, 2, 2)
    assert s["win_rate"] == 0.5
    assert s["net_pnl"] == 70
    assert s["expectancy"] == 17.5
    assert s["avg_win"] == 65
    assert s["avg_loss"] == -30
    assert s["total_commission"] == 4.0


def test_max_drawdown():
    # equity 100, -200, -150, -350: peak 100 -> trough -350
    assert summarize([T(100), T(-300), T(50), T(-200)])["max_drawdown"] == 450


def test_drawdown_from_start_equity():
    assert summarize([T(-80), T(20)])["max_drawdown"] == 80


def test_empty():
    s = summarize([])
    assert s["count"] == 0 and s["win_rate"] == 0.0 and s["expectancy"] == 0.0
    assert s["max_drawdown"] == 0.0
    format_summary(s)


def test_zero_pnl_not_a_win():
    s = summarize([T(0.0), T(10)])
    assert s["wins"] == 1 and s["losses"] == 0 and s["win_rate"] == 0.5


def test_csv_round_trip(tmp_path):
    trades = [T(12.5, i=0), T(-3.0, i=1)]
    p = tmp_path / "sub" / "t.csv"
    write_trades_csv(trades, p)
    rows = list(csv.DictReader(p.open()))
    assert len(rows) == 2
    assert float(rows[0]["pnl"]) == 12.5
    assert int(rows[1]["entry_ts_ns"]) == NS + 1
    assert rows[0]["entry_time"] == "2023-11-14T22:13:20+00:00"
    assert rows[0]["exit_time"] == "2023-11-14T22:14:20+00:00"
