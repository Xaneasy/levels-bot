import json

from levels_bot.journal import JsonlJournal


def test_writes_jsonl_and_creates_dirs(tmp_path):
    p = tmp_path / "a" / "b" / "j.jsonl"
    j = JsonlJournal(p)
    j.record({"type": "entry", "price": 100.25, "qty": 1, "note": None})
    # flushed before close: a crash must leave the line on disk
    assert len(p.read_text().splitlines()) == 1
    j.record({"type": "exit", "pnl": -3.5})
    j.close()
    lines = [json.loads(line) for line in p.read_text().splitlines()]
    assert lines == [{"type": "entry", "price": 100.25, "qty": 1, "note": None}, {"type": "exit", "pnl": -3.5}]


def test_context_manager_appends(tmp_path):
    p = tmp_path / "j.jsonl"
    with JsonlJournal(p) as j:
        j.record({"n": 1})
    with JsonlJournal(p) as j:
        j.record({"n": 2})
    assert [json.loads(x)["n"] for x in p.read_text().splitlines()] == [1, 2]
