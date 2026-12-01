"""Hand-built trades, not market data: wires feed -> engine -> SimBroker -> journal/report."""

import csv
import json

import pytest

from levels_bot import backtest, main
from levels_bot.types import ListFeed, Trade

from levels_bot.engine import Engine
from test_engine import at, buy, hook


@pytest.fixture(autouse=True)
def strategy(monkeypatch):
    """backtest() builds its own Engine; give it the test strategy (the real one comes in M7)."""
    monkeypatch.setattr(Engine, "_checklist", hook)


def test_backtest_writes_journal_csv_and_summary(tmp_path):
    cfg = tmp_path / "c.toml"
    cfg.write_text("min_stop_ticks = 0\n")
    # hand-built: long at 100.25 (target 103), then a print through the target
    trades = [buy(), Trade(at(10, 0, 30), 103.25, 1, "N")]
    summary = backtest(None, None, cfg, tmp_path / "out", feed=ListFeed(trades))
    rows = list(csv.DictReader(open(tmp_path / "out" / "trades.csv")))
    assert len(rows) == 1 and rows[0]["reason"] == "target"
    assert "End balance: $" in summary and "Blown: never" in summary
    events = [json.loads(line) for line in open(tmp_path / "out" / "journal.jsonl")]
    assert [e["type"] for e in events if e["type"] not in ("signal", "phase")] == ["entry", "exit"]
    assert summary


def test_backtest_writes_csv_when_feed_raises(tmp_path):
    cfg = tmp_path / "c.toml"
    cfg.write_text("min_stop_ticks = 0\n")

    def broken():  # hand-built: one completed trade, then the feed dies
        yield from [buy(), Trade(at(10, 0, 30), 103.25, 1, "N")]
        raise RuntimeError("feed died")

    with pytest.raises(RuntimeError):
        backtest(None, None, cfg, tmp_path / "out", feed=broken())
    assert len(list(csv.DictReader(open(tmp_path / "out" / "trades.csv")))) == 1


def test_backtest_help(capsys):
    try:
        main(["backtest", "--help"])
    except SystemExit as e:
        assert e.code == 0
    assert "--data" in capsys.readouterr().out


def test_replay_paces_listfeed_and_journals(tmp_path):
    cfg = tmp_path / "c.toml"
    cfg.write_text("min_stop_ticks = 0\n")
    trades = [buy(), Trade(at(10, 0, 30), 103.25, 1, "N")]  # hand-built session, not market data
    slept = []
    summary = backtest(None, None, cfg, tmp_path / "out", feed=ListFeed(trades), speed=60, sleep=slept.append)
    gaps = [(b.ts_ns - a.ts_ns) / 1e9 / 60 for a, b in zip(trades, trades[1:]) if b.ts_ns > a.ts_ns]
    assert slept == pytest.approx(gaps) and slept
    events = [json.loads(line) for line in open(tmp_path / "out" / "journal.jsonl")]
    assert [e["type"] for e in events if e["type"] not in ("signal", "phase")] == ["entry", "exit"]
    # same engine path: replay and unpaced backtest give the same result
    assert summary == backtest(None, None, cfg, tmp_path / "out2", feed=ListFeed(trades))


def test_replay_cli_missing_file_is_an_error(tmp_path, capsys):
    assert main(["replay", "--data", str(tmp_path / "nope.dbn.zst"), "--speed", "60", "--out", str(tmp_path)]) == 1
    assert "error:" in capsys.readouterr().err


@pytest.mark.parametrize("speed", [0, -1, float("nan")])
def test_bad_speed_leaves_previous_output_alone(tmp_path, speed):
    (tmp_path / "journal.jsonl").write_text("previous run\n")
    with pytest.raises(ValueError):
        backtest(None, None, None, tmp_path, feed=ListFeed([Trade(0, 1.0, 1, "B")]), speed=speed)
    assert (tmp_path / "journal.jsonl").read_text() == "previous run\n"


def test_ctrl_c_mid_replay_closes_position_and_reports(tmp_path):
    cfg = tmp_path / "c.toml"
    cfg.write_text("min_stop_ticks = 0\n")

    def stopped():  # hand-built: enters a long, then the user hits Ctrl-C
        yield from [buy()]
        raise KeyboardInterrupt

    assert backtest(None, None, cfg, tmp_path / "out", feed=stopped(), speed=1e9, sleep=lambda s: None)
    assert len(list(csv.DictReader(open(tmp_path / "out" / "trades.csv")))) == 1
    events = [json.loads(line) for line in open(tmp_path / "out" / "journal.jsonl")]
    assert "interrupted" in [e["type"] for e in events]
