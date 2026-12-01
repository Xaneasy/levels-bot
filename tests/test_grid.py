import csv
from datetime import date, datetime

import numpy as np
import pytest

from levels_bot import grid
from levels_bot.config import load_config
from levels_bot.sessions import ET

NS = 10**9


def ts(d, hh, mm):
    return int(datetime(d.year, d.month, d.day, hh, mm, tzinfo=ET).timestamp()) * NS


def make_day(path, d, iid, prices=(5000.0, 5001.0, 5000.5)):
    """Hand-built day (not market data): a few trades during RTH."""
    n = len(prices)
    np.savez(path, ts_ns=np.array([ts(d, 10, i) for i in range(n)], "int64"),
             price=np.array(prices, "float64"), size=np.full(n, 5, "int32"),
             side=np.full(n, ord("B"), "uint8"), instrument_id=np.full(n, iid, "uint32"))
    return path


def test_grid_axes_per_strategy():
    mmm, kl = grid.grid_for("mmm"), grid.grid_for("keylevel")
    for combos, n, keys in ((mmm, 32, ("setup", "flow_min", "target", "zone", "bias_min", "killzones")),
                            (kl, 36, ("setup", "kl_levels", "flow_min", "bias_min", "killzones",
                                  "kl_trend", "kl_stop", "kl_target"))):
        flat = [grid._key(grid._flat(c)) for c in combos]
        assert len(flat) == len(set(flat)) == n
        assert {k for c in combos for k in grid._flat(c)} == {f"strategy.{k}" for k in keys}
        for c in combos:
            load_config(None, c)  # every combo passes config validation
    assert {c["strategy"]["setup"] for c in mmm} == {"mmm"} and {c["strategy"]["setup"] for c in kl} == {"keylevel"}
    assert {c["strategy"]["bias_min"] for c in kl} == {0}


def test_barebone_grid_is_exactly_the_five_locked_models():
    combos = grid.grid_for("barebone")
    cfgs = [load_config(None, c).strategy for c in combos]  # all valid
    assert len({tuple(grid._flat(c)) for c in combos}) == 1  # one results.csv header
    got = [(s.model, s.setup, s.kl_side, s.kl_trend) for s in cfgs]
    assert got == [("bounce", "keylevel", "respected", "off"), ("break", "keylevel", "disrespected", "off"),
                   ("bounce_trend", "keylevel", "respected", "with_open"),
                   ("break_trend", "keylevel", "disrespected", "with_open"), ("sweep", "sweep", "both", "off")]
    for s in cfgs:
        assert (s.kl_levels, s.kl_stop, s.kl_target, s.flow_min, s.bias_min, s.killzones) == ("d4h", "8", "level", 0, 0, "ampm")
    cfg = load_config(None, combos[0])  # common risk/account settings stay at the locked defaults
    assert (cfg.account.start_balance, cfg.risk.max_loss_per_trade, cfg.risk.max_trades_per_day,
            cfg.risk.max_daily_loss, cfg.flatten.strftime("%H:%M")) == (3000, 400, 2, 800, "15:55")


def test_cli_strategy_flag(monkeypatch, capsys):
    from levels_bot import main
    seen = {}
    monkeypatch.setattr(grid, "find_days", lambda *a, **k: ([("d", "n", 1)], 0))
    monkeypatch.setattr("levels_bot.data.load", lambda p: type("L", (), {"to_df": lambda self: None})())
    monkeypatch.setattr(grid, "run_grid", lambda *a, **k: seen.update(out=a[3], strategy=k["strategy"]) or 0)
    base = ["grid", "--symbols", "ES.v.0", "--start", "2026-05-27", "--end", "2026-09-26", "--bars", "b", "--split", "2026-09-27"]
    assert main(base) == 0 and seen == {"out": "out/grid-mmm", "strategy": "mmm"}
    assert main(base + ["--strategy", "keylevel"]) == 0 and seen == {"out": "out/grid-keylevel", "strategy": "keylevel"}
    assert main(base + ["--strategy", "barebone"]) == 0 and seen == {"out": "out/grid-barebone", "strategy": "barebone"}
    with pytest.raises(SystemExit):
        main(base + ["--strategy", "nope"])
    assert main(base[:6] + ["2026-12-01"] + base[7:]) == 1  # past the holdout boundary


def test_keylevel_combo_row_and_resume_refuses_other_strategy(tmp_path):
    import shutil
    from pathlib import Path
    fx = Path(__file__).parent / "fixtures"
    src = tmp_path / "es_trades_2026-03-10_0930-1030.dbn.zst"
    shutil.copy(fx / src.name, src)
    npz = grid.prep_day(src)
    days = [(date(2026, 3, 10), npz, int(np.load(npz)["instrument_id"][0]))]
    kl, mmm = grid.grid_for("keylevel"), grid.grid_for("mmm")
    row = grid.run_combo(kl[0], days, None, date(2026, 3, 11))
    assert row["strategy.setup"] == "keylevel"
    out = tmp_path / "out"
    assert grid.run_grid(days, None, date(2026, 3, 11), out, workers=1, combos=kl[:1]) == 1
    with pytest.raises(RuntimeError, match="different grid"):
        grid.run_grid(days, None, date(2026, 3, 11), out, workers=1, combos=mmm[:1])
    out2 = tmp_path / "out2"
    grid.run_grid(days, None, date(2026, 3, 11), out2, workers=1, combos=mmm[:1])
    with pytest.raises(RuntimeError, match="different grid"):
        grid.run_grid(days, None, date(2026, 3, 11), out2, workers=1, combos=kl[:1])


G = load_config().grid


def stats(count, expectancy, pf):  # hand-built numbers, not market data
    return {"count": count, "expectancy": expectancy, "profit_factor": pf}


def test_pass_rules_hand_built():
    assert grid.pass_rules(stats(40, 12.0, 1.5), False, G)["is_pass"]
    r = grid.pass_rules(stats(40, 12.0, 1.5), True, G)  # blown run fails even with good stats
    assert not r["is_pass"] and not r["is_pass_no_blow"] and r["is_pass_expectancy"] and r["is_pass_pf"]
    assert not grid.pass_rules(stats(40, 0.0, 1.5), False, G)["is_pass_expectancy"]  # strictly above $0
    assert not grid.pass_rules(stats(40, 5.0, 1.29), False, G)["is_pass_pf"]
    assert grid.pass_rules(stats(40, 5.0, 1.3), False, G)["is_pass_pf"]  # boundary passes
    small = grid.pass_rules(stats(29, 12.0, 1.5), False, G)
    assert small["is_small_sample"] and small["is_pass"]  # flag only
    assert not grid.pass_rules(stats(30, 12.0, 1.5), False, G)["is_small_sample"]


def test_profit_factor_edges():
    from levels_bot.types import ClosedTrade
    ct = lambda p: ClosedTrade("long", 1, 0, 100.0, 1, 101.0, "target", 0.0, p)
    assert grid._half([ct(30.0), ct(-10.0)], 0.25)["profit_factor"] == 3.0
    assert grid._half([ct(30.0)], 0.25)["profit_factor"] == float("inf")
    assert grid._half([], 0.25)["profit_factor"] == 0.0


def test_end_to_end_real_fixtures(tmp_path):
    # Real ES trades + real 1H bars (tests/fixtures). One day = warm-up only, so no trades: this checks plumbing/columns.
    import shutil
    from pathlib import Path
    from levels_bot.data import load
    fx = Path(__file__).parent / "fixtures"
    src = tmp_path / "es_trades_2026-03-10_0930-1030.dbn.zst"
    shutil.copy(fx / src.name, src)
    npz = grid.prep_day(src)
    days = [(date(2026, 3, 10), npz, int(np.load(npz)["instrument_id"][0]))]
    bars = load(fx / "es_ohlcv-1h_2026-01-05_2026-03-11.dbn.zst").to_df()
    out = tmp_path / "out"
    assert grid.run_grid(days, bars, date(2026, 3, 11), out, workers=1, combos=grid.grid_for("mmm")[:3]) == 3
    rows = list(csv.DictReader(open(out / "results.csv")))
    want = {f"strategy.{k}" for k in ("setup", "flow_min", "target", "zone", "bias_min", "killzones")}
    for pre in ("is", "oos"):
        want |= {f"{pre}_{k}" for k in ("count", "win_rate", "expectancy", "profit_factor", "net_pnl", "max_drawdown", "end_balance", "blown")}
    want |= {"blown_on", "is_small_sample", "is_pass_no_blow", "is_pass_expectancy", "is_pass_pf", "is_pass"}
    assert len(rows) == 3 and want <= set(rows[0])
    assert rows[0]["is_small_sample"] == "True" and rows[0]["is_pass"] == "False"


# Hand-built combos for the runner tests: same keys in each, so results.csv columns match.
COMBOS = [{"min_stop_ticks": t, "risk": {"max_trades_per_day": 5}} for t in (2, 3, 4)]


class FakeEngine:
    made = []

    def __init__(self, cfg, broker, journal, bars, prior, account):
        self.bars, self.prior, self.trading, self.n, self.finished = bars, prior, True, 0, []
        self.broker, self.account = broker, account
        FakeEngine.made.append(self)

    def on_trade(self, t):
        self.n += 1

    def finish(self, t):
        self.finished.append(t.price)


def test_roll_segments_finish_and_warmup(tmp_path, monkeypatch):
    import pandas as pd

    FakeEngine.made = []
    monkeypatch.setattr(grid, "Engine", FakeEngine)
    days = [(date(2024, 1, 2 + i), make_day(tmp_path / f"{i}.npz", date(2024, 1, 2 + i), iid, (1.0, 2.0, 3.0 + i)), iid)
            for i, iid in enumerate([7, 7, 8])]
    bars = pd.DataFrame({"instrument_id": [7, 8, 8], "close": [1, 2, 3]})
    modes = []
    orig = FakeEngine.on_trade
    FakeEngine.on_trade = lambda self, t: (modes.append((self.bars["instrument_id"].iloc[0], self.trading)), orig(self, t))
    try:
        grid.run_combo({}, days, bars, date(2024, 2, 1))
    finally:
        FakeEngine.on_trade = orig
    a, b = FakeEngine.made
    assert len(FakeEngine.made) == 2  # id 7 then id 8: fresh engine on the roll
    assert list(a.bars["instrument_id"]) == [7] and list(b.bars["instrument_id"]) == [8, 8]
    assert a.finished == [3.0, 4.0] and b.finished == [5.0]  # finish after each day's last trade
    # warm-up: first day of each segment has trading False, the rest True
    assert [t for _, t in modes] == [False] * 3 + [True] * 3 + [False] * 3


def test_in_out_of_sample_split(tmp_path, monkeypatch):
    from levels_bot.types import ClosedTrade

    def ct(d, pnl, entry, exit_):
        return ClosedTrade("long", 1, ts(d, 10, 0), entry, ts(d, 11, 0), exit_, "target", 0.0, pnl)

    class E(FakeEngine):
        def on_trade(self, t):
            d = datetime.fromtimestamp(t.ts_ns / NS, ET).date()
            if self.trading and getattr(self, "_d", None) != d:  # one fake trade per traded day
                self._d = d
                self.broker.closed.append(ct(d, 10.0, 100.0, 101.0))  # +4 ticks
            super().on_trade(t)

    monkeypatch.setattr(grid, "Engine", E)
    d1, d2 = date(2024, 1, 3), date(2024, 1, 4)
    days = [(d, make_day(tmp_path / f"{d}.npz", d, 7), 7) for d in (date(2024, 1, 2), d1, d2)]
    row = grid.run_combo({"min_stop_ticks": 4}, days, None, d2)
    assert row["min_stop_ticks"] == 4
    assert (row["is_count"], row["oos_count"]) == (1, 1)  # d0 is warm-up; d1 in-sample, d2 >= split
    assert row["oos_avg_ticks"] == pytest.approx(4.0)


def test_resume_refuses_a_different_split_or_thresholds(tmp_path, monkeypatch):
    # regression: pass columns start with is_, so the column check let a resume mix two pass rules
    days = [(date(2024, 1, 2 + i), make_day(tmp_path / f"{i}.npz", date(2024, 1, 2 + i), 7), 7) for i in range(3)]
    out = tmp_path / "out"
    grid.run_grid(days, None, date(2024, 1, 4), out, workers=1, combos=COMBOS[:1])
    import pytest
    with pytest.raises(RuntimeError, match="different split"):
        grid.run_grid(days, None, date(2024, 1, 3), out, workers=1, combos=COMBOS[:2])
    real = grid.load_config
    monkeypatch.setattr(grid, "load_config", lambda path, o=None: real(path, {"grid": {"min_profit_factor": 1.5}}))
    with pytest.raises(RuntimeError, match="pass thresholds"):
        grid.run_grid(days, None, date(2024, 1, 4), out, workers=1, combos=COMBOS[:2])
    assert grid.run_grid(days, None, date(2024, 1, 4), tmp_path / "out2", workers=1, combos=COMBOS[:1]) == 1


def test_end_to_end_two_combos(tmp_path):
    days = [(date(2024, 1, 2 + i), make_day(tmp_path / f"{i}.npz", date(2024, 1, 2 + i), 7), 7) for i in range(3)]
    out = tmp_path / "out"
    n = grid.run_grid(days, None, date(2024, 1, 4), out, workers=1, combos=COMBOS[:2])
    assert n == 2
    rows = list(csv.DictReader(open(out / "results.csv")))
    assert len(rows) == 2
    assert {"min_stop_ticks", "risk.max_trades_per_day", "is_count", "oos_count", "is_avg_ticks", "oos_net_pnl"} <= set(rows[0])


def test_day_trades_roundtrip(tmp_path):
    p = make_day(tmp_path / "a.npz", date(2024, 1, 2), 7)
    t = grid.day_trades(p)
    assert [x.price for x in t] == [5000.0, 5001.0, 5000.5] and t[0].side == "B"


def test_prep_day_matches_historical_feed_on_real_fixture(tmp_path):
    # Real ES trades (tests/fixtures): the grid's .npz path must replay exactly what backtest/replay see.
    import shutil
    from pathlib import Path
    from levels_bot.feed import HistoricalFeed
    from levels_bot.grid import day_trades, prep_day
    src = Path(__file__).parent / "fixtures" / "es_trades_2026-03-10_0930-1030.dbn.zst"
    day = tmp_path / src.name
    shutil.copy(src, day)
    assert day_trades(prep_day(day)) == list(HistoricalFeed(day))


def test_rerun_resumes_and_drops_a_torn_row(tmp_path):
    days = [(date(2024, 1, 2 + i), make_day(tmp_path / f"{i}.npz", date(2024, 1, 2 + i), 7), 7) for i in range(3)]
    out = tmp_path / "out"
    assert grid.run_grid(days, None, date(2024, 1, 4), out, workers=1, combos=COMBOS[:2]) == 2
    with open(out / "results.csv", "a") as f:
        f.write("5,2")  # a crash mid-write leaves a partial line
    assert grid.run_grid(days, None, date(2024, 1, 4), out, workers=1, combos=COMBOS) == 1  # only the new combo runs
    rows = list(csv.DictReader(open(out / "results.csv")))
    assert len(rows) == 3 and len({grid._key({k: r[k] for k in ("min_stop_ticks", "risk.max_trades_per_day")}) for r in rows}) == 3


def test_resume_refuses_results_from_a_different_grid(tmp_path):
    out = tmp_path / "out"
    out.mkdir()
    (out / "results.csv").write_text("delta.window_s,stop_ticks,is_count,oos_count\n5,2,1,1\n")
    import pytest
    with pytest.raises(RuntimeError, match="different grid"):
        grid.run_grid([], None, date(2024, 1, 4), out, workers=1, limit=1)


def test_resume_refuses_results_with_the_old_range_axis(tmp_path):
    out = tmp_path / "out"
    out.mkdir()
    cols = "strategy.range,strategy.target,strategy.zone,strategy.bias_min,strategy.killzones,blown_on,is_count,oos_count"
    (out / "results.csv").write_text(cols + "\novernight,range,fvg,2,am,,1,1\n")
    with pytest.raises(RuntimeError, match="different grid"):
        grid.run_grid([], None, date(2024, 1, 4), out, workers=1)


def test_row_has_balance_and_blow_up_fields(tmp_path, monkeypatch):
    from levels_bot.engine import Account

    class E(FakeEngine):
        def __init__(self, cfg, broker, journal, bars, prior, account):
            super().__init__(cfg, broker, journal, bars, prior, account)
            self.account = account
            account.balance -= 100  # one fake loss per engine: proves the account is shared, not rebuilt

    FakeEngine.made = []
    monkeypatch.setattr(grid, "Engine", E)
    days = [(date(2024, 1, 2 + i), make_day(tmp_path / f"{i}.npz", date(2024, 1, 2 + i), iid), iid)
            for i, iid in enumerate([7, 8])]
    row = grid.run_combo({}, days, None, date(2024, 1, 4))
    assert row["oos_end_balance"] == 3000 - 200
    assert (row["blown_on"], row["is_blown"], row["oos_blown"]) == ("never", False, False)

    class B(FakeEngine):
        def on_trade(self, t):
            self.account.blown_on = self.account.blown_on or date(2024, 1, 4)
    monkeypatch.setattr(grid, "Engine", B)
    row = grid.run_combo({}, days, None, date(2024, 1, 4))
    assert (row["blown_on"], row["is_blown"], row["oos_blown"]) == ("2024-01-04", False, True)
    row = grid.run_combo({}, days, None, date(2024, 1, 5))
    assert (row["is_blown"], row["oos_blown"]) == (True, False)
    assert "" not in [str(v) for v in row.values()]  # _resume treats "" as a torn row


def test_resume_refuses_pre_account_results(tmp_path):
    # review M8: a results.csv without the account columns passed the check and got misaligned rows appended
    out = tmp_path / "out"
    out.mkdir()
    (out / "results.csv").write_text("min_stop_ticks,risk.max_trades_per_day,is_count,oos_count\n2,5,1,1\n")
    with pytest.raises(RuntimeError, match="different grid"):
        grid.run_grid([], None, date(2024, 1, 4), out, workers=1, combos=COMBOS[:1])


def test_resume_refuses_the_pre_v2_1_keylevel_csv(tmp_path):
    kl = grid.grid_for("keylevel")
    old = {k: v for k, v in grid._flat(kl[0]).items() if not k.startswith("strategy.kl_") or k == "strategy.kl_levels"}
    p = tmp_path / "results.csv"
    p.write_text(",".join([*old, "is_trades", "blown_on"]) + "\n" + ",".join([*map(str, old.values()), "0", "never"]) + "\n")
    with pytest.raises(RuntimeError, match="different grid"):
        grid._resume(p, kl)
