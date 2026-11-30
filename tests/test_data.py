import pytest

from levels_bot import main
from levels_bot.data import fetch

ARGS = ("GLBX.MDP3", ["ES.v.0"], "trades", "2024-01-02", "2024-01-03")


# FAKE client (hand-written, no network): mimics the two databento calls we use.
class FakeClient:
    def __init__(self, cost=1.0, fail=False):
        self.cost, self.fail = cost, fail
        self.cost_calls = self.range_calls = 0
        self.metadata = self
        self.timeseries = self

    def get_cost(self, **kw):
        self.cost_calls += 1
        return self.cost

    def get_range(self, path, **kw):
        self.range_calls += 1
        with open(path, "wb") as f:
            f.write(b"fake")
        if self.fail:
            raise OSError("boom")


def test_miss_then_hit(tmp_path):
    c = FakeClient()
    p = fetch(*ARGS, yes=True, client=c, data_dir=tmp_path)
    assert p.read_bytes() == b"fake" and p.parent == tmp_path / "trades"
    assert p.name.endswith(".dbn.zst")
    assert fetch(*ARGS, client=None, data_dir=tmp_path) == p  # hit: no client needed
    assert (c.cost_calls, c.range_calls) == (1, 1)


def test_cost_over_cap_raises_even_with_yes(tmp_path):
    c = FakeClient(cost=5.01)
    with pytest.raises(RuntimeError, match="exceeds cap"):
        fetch(*ARGS, yes=True, client=c, data_dir=tmp_path)
    assert c.range_calls == 0 and not list(tmp_path.rglob("*.zst"))


def test_env_cap_override(tmp_path, monkeypatch):
    monkeypatch.setenv("LEVELS_BOT_MAX_SPEND", "20")
    assert fetch(*ARGS, yes=True, client=FakeClient(cost=10), data_dir=tmp_path).exists()
    monkeypatch.setenv("LEVELS_BOT_MAX_SPEND", "0.5")
    with pytest.raises(RuntimeError):
        fetch(*ARGS[:3], "2025-01-01", "2025-01-02", yes=True, client=FakeClient(cost=1), data_dir=tmp_path)


def test_nan_cap_fails_closed(tmp_path, monkeypatch):
    monkeypatch.setenv("LEVELS_BOT_MAX_SPEND", "nan")
    with pytest.raises(RuntimeError, match="exceeds cap"):
        fetch(*ARGS, yes=True, client=FakeClient(cost=500), data_dir=tmp_path)


def test_closed_stdin_aborts_with_reason(tmp_path, monkeypatch):
    def eof(_):
        raise EOFError

    c = FakeClient()
    monkeypatch.setattr("builtins.input", eof)
    with pytest.raises(RuntimeError, match="--yes"):
        fetch(*ARGS, client=c, data_dir=tmp_path)
    assert c.range_calls == 0


def test_symbol_order_shares_cache(tmp_path):
    a = fetch(*ARGS[:1], ["NQ.v.0", "ES.v.0"], *ARGS[2:], yes=True, client=FakeClient(), data_dir=tmp_path)
    c = FakeClient()
    assert fetch(*ARGS[:1], ["ES.v.0", "NQ.v.0"], *ARGS[2:], yes=True, client=c, data_dir=tmp_path) == a
    assert c.cost_calls == 0


@pytest.mark.parametrize("start", ["2024-01-02T00:00", "2024-01-02T00:00:00Z", "2024-01-01T19:00-05:00"])
def test_same_instant_shares_cache(tmp_path, start):
    a = fetch(*ARGS, yes=True, client=FakeClient(), data_dir=tmp_path)
    c = FakeClient()
    assert fetch(*ARGS[:3], start, ARGS[4], yes=True, client=c, data_dir=tmp_path) == a
    assert c.cost_calls == 0


def test_prompt_no_aborts_yes_downloads(tmp_path, monkeypatch):
    c = FakeClient()
    monkeypatch.setattr("builtins.input", lambda _: "n")
    with pytest.raises(RuntimeError, match="aborted"):
        fetch(*ARGS, client=c, data_dir=tmp_path)
    assert c.range_calls == 0
    monkeypatch.setattr("builtins.input", lambda _: "y")
    assert fetch(*ARGS, client=c, data_dir=tmp_path).exists()
    assert c.range_calls == 1


def test_different_params_different_file(tmp_path):
    a = fetch(*ARGS, yes=True, client=FakeClient(), data_dir=tmp_path)
    b = fetch(*ARGS[:4], "2024-01-04", yes=True, client=FakeClient(), data_dir=tmp_path)
    assert a != b


def test_failed_download_leaves_nothing(tmp_path):
    with pytest.raises(OSError):
        fetch(*ARGS, yes=True, client=FakeClient(fail=True), data_dir=tmp_path)
    assert not [p for p in tmp_path.rglob("*") if p.is_file()]


def test_cli_help_exits_zero(capsys):
    with pytest.raises(SystemExit) as e:
        main(["fetch", "--help"])
    assert e.value.code == 0
    assert "--dataset" in capsys.readouterr().out


def test_cli_error_is_message_not_traceback(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("LEVELS_BOT_DATA_DIR", str(tmp_path))
    monkeypatch.delenv("DATABENTO_API_KEY", raising=False)
    rc = main(["fetch", "--dataset", "D", "--symbols", "ES.v.0", "--schema", "trades",
               "--start", "a", "--end", "b", "--yes"])
    assert rc == 1 and "error:" in capsys.readouterr().err


# --- fetch_rth (FakeClient, hand-built) ---
from datetime import date

from levels_bot.data import fetch_rth


class DayClient(FakeClient):
    """Costs per call from a list (default 1.0 each)."""

    def __init__(self, costs=()):
        super().__init__()
        self.costs = list(costs)

    def get_cost(self, **kw):
        self.cost_calls += 1
        return self.costs.pop(0) if self.costs else 1.0


def test_fetch_rth_one_prompt_skips_zero_and_weekends_returns_cached(tmp_path, monkeypatch):
    prompts = []
    monkeypatch.setattr("builtins.input", lambda m: prompts.append(m) or "y")
    c = DayClient(costs=[1.0, 0.0, 1.0])
    got = fetch_rth("GLBX.MDP3", ["ES.v.0"], date(2024, 1, 5), date(2024, 1, 9), client=c, data_dir=tmp_path)
    assert len(prompts) == 1 and "$2.00" in prompts[0]
    assert [d for d, _ in got] == [date(2024, 1, 5), date(2024, 1, 9)]
    assert c.range_calls == 2 and all(p.exists() for _, p in got)
    # second run: only the zero-cost day is re-quoted (free); no prompt, no download
    c2 = DayClient(costs=[0.0])
    assert fetch_rth("GLBX.MDP3", ["ES.v.0"], date(2024, 1, 5), date(2024, 1, 9), client=c2, data_dir=tmp_path) == got
    assert len(prompts) == 1 and c2.range_calls == 0


def test_fetch_rth_total_cap(tmp_path):
    c = DayClient(costs=[3.0, 3.0])  # each under the $5 cap, total over
    with pytest.raises(RuntimeError, match="exceeds cap"):
        fetch_rth("GLBX.MDP3", ["ES.v.0"], date(2024, 1, 8), date(2024, 1, 9), yes=True, client=c, data_dir=tmp_path)
    assert c.range_calls == 0


def test_fetch_rth_decline(tmp_path, monkeypatch):
    monkeypatch.setattr("builtins.input", lambda m: "n")
    c = DayClient()
    with pytest.raises(RuntimeError, match="aborted"):
        fetch_rth("GLBX.MDP3", ["ES.v.0"], date(2024, 1, 8), date(2024, 1, 8), client=c, data_dir=tmp_path)
    assert c.range_calls == 0


def test_weekdays_skip_2026_half_sessions():
    from datetime import date
    from levels_bot.data import weekdays
    assert list(weekdays(date(2026, 11, 25), date(2026, 11, 30))) == [date(2026, 11, 25), date(2026, 11, 30)]
