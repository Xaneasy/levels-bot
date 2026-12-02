"""STRATEGY.md section 13 sweep. Strengths, days and results are HAND-BUILT; the engine is not run here."""

import csv
import random
from datetime import date, timedelta

import pytest

from levels_bot import sweep_weights as sw
from levels_bot.config import load_config
from levels_bot.grid import MODELS_DIR
from levels_bot.v3 import FACTORS, confidence_c


def rand_s(rng):
    return {k: rng.uniform(-1, 1) for k in FACTORS}


def test_factor_weights_are_normalised():
    s = {k: 1.0 for k in FACTORS}
    assert confidence_c(s, [0.4, 0.35, 0.25], [2] * 9) == pytest.approx(1.0)  # sum 18, not 1
    one = {k: 0.0 for k in FACTORS} | {"k3": 0.8}
    assert confidence_c(one, [0.4, 0.35, 0.25], [0] * 8 + [5]) == pytest.approx(0.8)


def test_no_factor_weights_is_exactly_the_old_layer_formula():
    rng = random.Random(1)
    w = [0.40, 0.35, 0.25]
    equal = [w[i // 3] / 3 for i in range(9)]
    for _ in range(50):
        s = rand_s(rng)
        mean = lambda ks: sum(s[k] for k in ks) / len(ks)  # the pre-sweep formula, verbatim
        old = w[0] * mean(FACTORS[:3]) + w[1] * mean(FACTORS[3:6]) + w[2] * mean(FACTORS[6:])
        assert confidence_c(s, w) == old and confidence_c(s, w, []) == old
        assert confidence_c(s, w, equal) == pytest.approx(old)
    assert load_config(MODELS_DIR / "v3_base.toml").strategy.v3_fw == []


@pytest.mark.parametrize("bad", [[0.1] * 8, [0.0] * 9, [-0.1] + [0.2] * 8])
def test_bad_factor_weights_are_rejected(bad):
    with pytest.raises(ValueError):
        load_config(MODELS_DIR / "v3_base.toml", {"strategy": {"v3_fw": bad}})


def test_generator_shape_and_determinism():
    s = sw.weight_sets()
    assert len(s) == 150 and s == sw.weight_sets()
    assert len({tuple(w.values()) for w in s.values()}) == 150
    assert all(sum(w.values()) == pytest.approx(1) and min(w.values()) >= 0 for w in s.values())
    assert list(s)[:1] == ["base"] and "rand_000" in s and "rand_124" in s and "rand_125" not in s
    base = s["base"]
    assert base["h1"] == pytest.approx(0.4 / 3) and base["k3"] == pytest.approx(0.25 / 3)
    heavy = s["heavy_h1"]  # factor i gets 3x its base share, then renormalise
    assert heavy["h1"] / heavy["h2"] == pytest.approx(3)
    assert s["drop_k3"]["k3"] == 0 and s["drop_k3"]["k2"] / s["drop_k3"]["k1"] == pytest.approx(1)
    lh = s["layer_heavy_L"]
    assert sum(lh[f] for f in FACTORS[3:6]) == pytest.approx(0.6) and sum(lh[f] for f in FACTORS[:3]) == pytest.approx(0.2)
    ld = s["layer_drop_H"]
    assert [ld[f] for f in FACTORS[:3]] == [0, 0, 0] and sum(ld[f] for f in FACTORS[3:]) == pytest.approx(1)
    assert ld["l1"] == ld["l3"] == ld["k2"]


def test_split_is_60_40_chronological_disjoint_and_covers_all():
    days = [(date(2026, 1, 1) + timedelta(i), None, 1) for i in range(251)]
    train, held = sw.split_days(days)
    assert len(train) == 150  # int(251 * 0.6)
    assert held[0] == train[-1]  # the warm-up day, trading off in the engine
    test = held[1:]
    assert len(test) == 101 and train + test == days
    assert {d[0] for d in train}.isdisjoint(d[0] for d in test) and train[-1][0] < test[0][0]


def row(name, net):
    return {"name": name, "net": str(net)}


def test_top_n_is_by_train_net_with_name_tiebreak():
    rows = [row("a", 10), row("b", 300), row("c", -5), row("d", 300), row("e", 99.5)]
    assert [r["name"] for r in sw.top_by_train_net(rows, 3)] == ["b", "d", "e"]


def test_resume_skips_done_rows_and_drops_a_torn_one(tmp_path, monkeypatch):
    days = [(date(2026, 1, 1) + timedelta(i), None, 1) for i in range(10)]
    monkeypatch.setattr(sw, "find_days", lambda *a: (days, 0))
    ran = []

    def fake_jobs(jobs, workers, bars, bars_1m, on_result):
        for name, _, windows, _ in jobs:
            ran.append(name)
            on_result(name, {w: dict.fromkeys(sw.STAT_COLS, 1) for w in windows})

    monkeypatch.setattr(sw, "_run_jobs", fake_jobs)
    args = ("train", "GLBX.MDP3", ["ES.v.0"], date(2026, 1, 1), date(2026, 1, 10), "b", "m", tmp_path)
    sw.run_sweep(*args, limit=3)
    assert ran == ["mkt__base", "mkt__heavy_h1", "mkt__heavy_h2"]
    assert len((tmp_path / "weights.csv").read_text().splitlines()) == 151
    with open(tmp_path / "train.csv", "a") as f:
        f.write("mkt__heavy_h3,0.1\n")  # torn by a crash
    ran.clear()
    sw.run_sweep(*args, limit=5)
    assert ran == ["mkt__heavy_h3", "mkt__heavy_l1"]
    with open(tmp_path / "train.csv", newline="") as f:
        assert [r["name"] for r in csv.DictReader(f)] == ["mkt__base", "mkt__heavy_h1", "mkt__heavy_h2", "mkt__heavy_h3", "mkt__heavy_l1"]
    with pytest.raises(RuntimeError, match="finish --stage train"):
        sw.run_sweep("final", *args[1:])


def test_13b_jobs_are_150_sets_times_5_types_with_the_right_config():
    j = sw.jobs()
    assert len(j) == 750 and len(set(j)) == 750
    w = j["mkt__base"]
    want = {"mkt": ("market", False, 0.30), "rt": ("retest", False, 0.30), "mkt_htf": ("market", True, 0.30),
            "rt_htf": ("retest", True, 0.30), "mkt_c40": ("market", False, 0.40)}
    for t, (entry, htf, cmin) in want.items():
        st = sw._cfg(f"{t}__base", w).strategy
        assert (st.v3_entry, st.v3_htf, st.v3_c_min) == (entry, htf, cmin)
        assert list(st.v3_fw) == [w[f] for f in sw.FACTORS]


def test_stats_on_hand_made_trades():
    rows = [{"pnl": p, "exit": x} for p, x in ((100, "target"), (-50, "stop"), (200, "target"), (-100, "flatten"))]
    s = sw.stats(rows, [])
    # wins 300, losses -150; equity 100, 50, 250, 150 so the deepest drop from a peak is 250 - 150
    assert (s["trades"], s["net"], s["pf"], s["expectancy"], s["max_dd"]) == (4, 150.0, 2.0, 37.5, 100.0)
    assert (s["win_pct"], s["avg_win"], s["avg_loss"], s["flatten"]) == (50.0, 150.0, -75.0, 1)
    assert s["passes"] and s["few"]  # 4 trades is under MIN_TRADES but the verdict itself holds
    assert not sw.stats(rows, [{"type": "blown"}])["passes"]  # a blown account never passes


def test_stats_no_loss_gives_infinite_pf_and_a_weak_pf_fails():
    s = sw.stats([{"pnl": 10, "exit": "target"}, {"pnl": 20, "exit": "target"}], [])
    assert s["pf"] == float("inf") and s["max_dd"] == 0 and s["passes"]
    weak = sw.stats([{"pnl": 100, "exit": "target"}, {"pnl": -90, "exit": "stop"}], [])
    assert weak["expectancy"] > 0 and weak["pf"] == 1.111 and not weak["passes"]  # PF under 1.3
    assert not sw.stats([], [])["passes"]  # no trades: expectancy 0, never a pass


def test_final_stage_runs_only_the_top_n_by_train_net_on_held_and_all_days_then_reports(tmp_path, monkeypatch):
    days = [(date(2026, 1, 1) + timedelta(i), None, 1) for i in range(10)]
    monkeypatch.setattr(sw, "find_days", lambda *a: (days, 0))
    sets = sw.jobs()
    names = list(sets)
    tcols = ["name", *sw.FACTORS, *sw.STAT_COLS]
    stat = lambda net: dict.fromkeys(sw.STAT_COLS, 1) | {"net": net, "passes": True, "few": False}
    # train net rises with the index, so the top 2 are the last two names
    sw._write(tmp_path / "train.csv", tcols, [{"name": n, **sets[n], **stat(i)} for i, n in enumerate(names)])
    seen = []

    def fake_jobs(jobs, workers, bars, bars_1m, on_result):
        for name, _, windows, _ in jobs:
            seen.append((name, {w: len(d) for w, d in windows.items()}))
            on_result(name, {w: stat(7) for w in windows})

    monkeypatch.setattr(sw, "_run_jobs", fake_jobs)
    args = ("final", "GLBX.MDP3", ["ES.v.0"], date(2026, 1, 1), date(2026, 1, 10), "b", "m", tmp_path)
    sw.run_sweep(*args, top=2)
    # held = last train day + the 40% held-out days; "all" is every day
    assert sorted(seen) == [(names[-2], {"held": 5, "all": 10}), (names[-1], {"held": 5, "all": 10})]
    with open(tmp_path / "final.csv", newline="") as f:
        out = list(csv.DictReader(f))
    assert {r["name"] for r in out} == set(names[-2:])
    assert all(r["train_net"] == str(names.index(r["name"])) and r["heldout_net"] == "7" and r["all_net"] == "7" for r in out)
    assert "2 of the top 2 also PASS" in (tmp_path / "report.txt").read_text()
    seen.clear()
    sw.run_sweep(*args, top=2)  # resume: nothing left to run
    assert seen == []
