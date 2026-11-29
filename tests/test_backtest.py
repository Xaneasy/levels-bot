"""Hand-built trades, not market data: wires feed -> engine -> SimBroker -> journal/report."""

import csv
import json

from levels_bot import backtest, main
from levels_bot.types import ListFeed, Trade

from test_engine import at, long_trades


def test_backtest_writes_journal_csv_and_summary(tmp_path):
    cfg = tmp_path / "c.toml"
    cfg.write_text("[delta]\nmin_volume = 5\n[swing]\nmin_move_ticks = 8\n")
    # hand-built: entry at 100.25 near support 100, then price runs to resistance 103
    trades = long_trades() + [Trade(at(10, 0, 30), 103.0, 1, "B")]
    summary = backtest(None, None, cfg, tmp_path / "out", feed=ListFeed(trades))
    rows = list(csv.DictReader(open(tmp_path / "out" / "trades.csv")))
    assert len(rows) == 1 and rows[0]["reason"] == "target"
    events = [json.loads(line) for line in open(tmp_path / "out" / "journal.jsonl")]
    assert [e["type"] for e in events if e["type"] != "signal"] == ["entry", "exit"]
    assert summary


def test_backtest_help(capsys):
    try:
        main(["backtest", "--help"])
    except SystemExit as e:
        assert e.code == 0
    assert "--data" in capsys.readouterr().out
