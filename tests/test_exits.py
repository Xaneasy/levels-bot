"""STRATEGY.md section 15 exit ladder, fractional research mode and the exit sweep. All inputs hand-built."""

import csv
from datetime import date, timedelta

import pytest

from levels_bot import analysis, exit_sweep as ex, grid, sweep_weights as sw
from levels_bot.broker import SimBroker
from levels_bot.candles import NS_PER_MIN, Candle
from levels_bot.config import load_config
from levels_bot.engine import Engine
from levels_bot.types import Order, Trade
from levels_bot.v3 import V3, c_rel, ladder_fp, ladder_target, partial_plan

from test_engine import FakeJournal
from test_flip import DAY, SEED, bars_1m, open_prints, ts
from test_v3 import T0, cfg, mk, pr


def tr(price, ts=0):
    return Trade(ts, price, 1, "B")


# ---- broker partial close ---------------------------------------------------------------------------------------------

def test_partial_close_pnl_commission_and_the_rest_stays_open():
    b = SimBroker(0.25, 50, 1, 2.5)
    b.submit(Order("long", 4, 99, 102), tr(100))  # fills 100.25
    c = b.partial_close(tr(101, ts=5), 2)  # market: 101 - 1 tick
    assert (c.reason, c.qty, c.exit_price, c.commission) == ("partial", 2, 100.75, 10)
    assert c.pnl == pytest.approx(0.5 * 2 * 50 - 10)
    assert b.position == Order("long", 2, 99, 102) and b.closed == [c]
    last = b.on_trade(tr(102.5, ts=9))
    assert last.reason == "target" and last.qty == 2 and last.pnl == pytest.approx(1.75 * 2 * 50 - 10)


@pytest.mark.parametrize("qty", [0, 3, 4])
def test_partial_close_must_leave_a_contract(qty):
    b = SimBroker(0.25, 50, 1, 2.5)
    with pytest.raises(ValueError):
        b.partial_close(tr(100), 1)  # nothing open
    b.submit(Order("long", 3, 99, 102), tr(100))
    with pytest.raises(ValueError):
        b.partial_close(tr(101), qty)


def test_short_partial_mirrors():
    b = SimBroker(0.25, 50, 1, 2.5)
    b.submit(Order("short", 2, 101, 98), tr(100))  # fills 99.75
    c = b.partial_close(tr(99), 1)  # buys back at 99.25
    assert c.exit_price == 99.25 and c.pnl == pytest.approx(0.5 * 50 - 5)


# ---- confidence scale, f / p, target ----------------------------------------------------------------------------------

def test_c_rel_endpoints_and_f_p_mapping():
    assert (c_rel(0.30, 0.30), c_rel(1.0, 0.30), c_rel(0.65, 0.30), c_rel(-0.5, 0.3), c_rel(0.9, 1.0)) == pytest.approx((0, 1, 0.5, 0, 0))
    st = cfg(f_lo=0.4, f_hi=0.8, p_lo=0.25, p_hi=0.75).strategy
    assert ladder_fp(st, 0) == (0.4, 0.75)  # lowest confidence: early trigger, close most
    assert ladder_fp(st, 1) == (0.8, 0.25)  # highest: wait longer, keep more on
    f, p = ladder_fp(st, 0.5)
    assert f == pytest.approx(0.6) and p == pytest.approx(0.5)


def test_partial_plan_rounds_and_always_leaves_one():
    assert [partial_plan(q, 0.5) for q in (1, 2, 3, 4, 5)] == [0, 1, 2, 2, 3]  # 1.5 -> 2, 2.5 -> 3 (half up)
    assert partial_plan(2, 0.9) == 1 and partial_plan(5, 0.0) == 1 and partial_plan(3, 1.0) == 2


def test_tiers_pick_by_c_rel_with_dedupe_and_fallback():
    st = cfg(tp_mode="tiers").strategy
    lv = [110.0, 110.0, 120.0, 130.0, 100.5, 90.0]  # long from 100, S 4: 100.5 is under 1R, 90 behind, 110 listed twice
    pick = lambda cr, levels=lv: ladder_target(1, 100.0, 4.0, 0.0, cr, st, levels)
    assert pick(0.0) == (110.0, 0, 110.0) and pick(0.34) == (120.0, 1, 120.0) and pick(0.9) == (130.0, 2, 130.0)
    assert pick(0.9, [110.0, 110.0, 120.0])[0] == 120.0  # fewer than 3: the farthest
    assert pick(0.5, []) == (108.0, None, None)  # no level: tp_fallback_r (2R)
    assert ladder_target(-1, 100.0, 4.0, 0.0, 0.0, st, [90.0, 96.0]) == (96.0, 0, 96.0)  # short: 96 is exactly 1R, nearest
    st2 = cfg(tp_mode="tiers", tp_min_r=2.0, tp_fallback_r=3.0).strategy
    assert ladder_target(1, 100.0, 4.0, 0.0, 0.0, st2, [105.0]) == (112.0, None, None)  # 105 is under 2R


def test_c50_matches_the_section_12_rule():
    st = cfg().strategy
    assert ladder_target(1, 100.0, 4.0, 0.6, 0.5, st, [110.0, 110.0, 120.0])[0] == 120.0
    assert ladder_target(1, 100.0, 4.0, 0.4, 0.5, st, [110.0, 120.0])[0] == 110.0
    assert ladder_target(1, 100.0, 4.0, 0.6, 0.5, st, [110.0, 110.0])[0] == 110.0  # equal prices are one level


# ---- partial trigger and trail ------------------------------------------------------------------------------------------

def ladder(d=1, **kw):
    m = mk(exit_mode="ladder", **kw)
    tgt = 100.0 + d * 20
    m._live = {"d": d, "entry": 100.0, "S": 4.0, "target": tgt, "ts": 0, "be": False, "seen": set(), "n15": 0,
               "part": False, "keys": [], "f_trig": 0.5, "p_close": 0.5}
    return m


def test_partial_fires_at_f_of_the_way_and_locks_the_stop_once():
    m = ladder(lock=0.5)
    assert m.partial(pr(0, 109.75), Order("long", 4, 96.0, 120.0)) is None
    r = m.partial(pr(1, 110.0), Order("long", 4, 96.0, 120.0))
    assert r == {"k": 2, "p": 0.5, "trigger": 110.0, "stop": 105.0}  # entry + 0.5 * (trigger - entry)
    assert m.partial(pr(2, 115.0), Order("long", 2, 105.0, 120.0)) is None  # once only


def test_qty_1_has_no_partial_close_only_the_lock():
    r = ladder(lock=0.0).partial(pr(0, 110.0), Order("long", 1, 96.0, 120.0))
    assert r["k"] == 0 and r["stop"] == 100.0


def test_negative_lock_cuts_risk_below_entry():
    # trigger 110, entry 100: lock -0.25 -> stop 97.5, above the original 96
    r = ladder(lock=-0.25).partial(pr(0, 110.0), Order("long", 1, 96.0, 120.0))
    assert r["stop"] == 97.5
    r = ladder(lock=-0.5).partial(pr(0, 110.0), Order("long", 1, 96.0, 120.0))
    assert r["stop"] == 96.0  # 95.0 would loosen: the stop stays put
    # short from 100, trigger 90: lock -0.3 -> 103.0; -0.33 -> 103.3 rounds up to 103.5 (toward the original stop)
    assert ladder(-1, lock=-0.3).partial(pr(0, 90.0), Order("short", 1, 104.0, 80.0))["stop"] == 103.0
    assert ladder(-1, lock=-0.33).partial(pr(0, 90.0), Order("short", 1, 104.0, 80.0))["stop"] == 103.5


def test_short_partial_mirrors_and_never_loosens():
    m = ladder(-1, lock=0.0)
    assert m.partial(pr(0, 90.25), Order("short", 2, 104.0, 80.0)) is None
    r = m.partial(pr(0, 90.0), Order("short", 2, 104.0, 80.0))
    assert r["stop"] == 100.0 and r["k"] == 1
    m2 = ladder(lock=0.0)
    assert m2.partial(pr(0, 110.0), Order("long", 2, 100.5, 120.0))["stop"] == 100.5  # already tighter than entry


def test_ladder_off_leaves_section_12_management_alone():
    m = mk()
    m._live = {"d": 1, "entry": 100.0, "S": 4.0, "target": 120.0, "ts": 0, "be": False, "seen": set(), "n15": 0}
    assert m.partial(pr(0, 119.0), Order("long", 1, 96.0, 120.0)) is None
    assert m.manage(pr(0, 104.0), Order("long", 1, 96.0, 120.0)) == 100.0  # +1R breakeven as before


def c15(i, low, mins=15):
    return Candle(T0 + i * mins * NS_PER_MIN, low + 1, low + 1, low, low + 1, 1, 0, 0)


@pytest.mark.parametrize("trail,mins,attr", [("swing15", 15, "c15"), ("swing5", 5, "c5")])
def test_swing_trails_move_2_ticks_beyond_new_swings_only_tightening_never_at_price(trail, mins, attr):
    m = ladder(trail=trail)
    setattr(m, attr, [c15(i, lo, mins) for i, lo in enumerate([99, 98, 97, 98, 99, 103, 104])])
    m.partial(pr(0, 110.0), Order("long", 2, 96.0, 120.0))  # swing low 97 is old news
    cs, order = getattr(m, attr), lambda stop: Order("long", 1, stop, 120.0)
    assert m.manage(pr(0, 110.0), order(100.0)) is None  # no new candle
    for i, lo in ((7, 102), (8, 105), (9, 106)):
        cs.append(c15(i, lo, mins))
    assert m.manage(pr(0, 110.0), order(100.0)) == 101.5 and m.move_reason == "swing"
    for i, lo in ((10, 100), (11, 107), (12, 108)):  # swing low 100 would loosen
        cs.append(c15(i, lo, mins))
    assert m.manage(pr(0, 110.0), order(101.5)) is None
    for i, lo in ((13, 109.75), (14, 111), (15, 112)):  # swing 109.75 -> 109.25 would be fine; price 109.25 is not
        cs.append(c15(i, lo, mins))
    assert m.manage(pr(0, 109.25), order(101.5)) is None


def test_level_trail_moves_past_a_level_by_trail_buf_and_only_tightens():
    m = ladder(trail="level", trail_buf=2)
    m._live["keys"] = [104.0, 108.0, 112.0]
    m.partial(pr(0, 110.0), Order("long", 2, 96.0, 120.0))
    order = lambda stop: Order("long", 1, stop, 120.0)
    assert m.manage(pr(0, 104.25), order(100.0)) is None  # only 1 tick beyond 104
    assert m.manage(pr(0, 104.5), order(100.0)) == 103.5 and m.move_reason == "level"  # 2 ticks beyond -> level - 2 ticks
    assert m.manage(pr(0, 104.5), order(103.5)) is None
    assert m.manage(pr(0, 108.5), order(103.5)) == 107.5  # the next level, level - 2 ticks
    assert m.manage(pr(0, 105.0), order(107.5)) is None  # never loosens
    assert m.manage(pr(0, 112.5), order(107.5)) == 111.5
    assert m.manage(pr(0, 112.5), order(111.75)) is None


def test_level_trail_short_mirrors():
    m = ladder(-1, trail="level")
    m._live["keys"] = [96.0]
    m.partial(pr(0, 90.0), Order("short", 2, 104.0, 80.0))
    assert m.manage(pr(0, 95.5), Order("short", 1, 100.0, 80.0)) == 96.5


# ---- the engine: partial, lock, journal, trades.csv -------------------------------------------------------------------

def run_ladder(prints, **kw):
    c = load_config(grid.MODELS_DIR / "v3_base.toml", {"strategy": {"v3_c_min": -1.0, "exit_mode": "ladder", **kw},
                                                      "risk": {"max_loss_per_trade": 1500}})
    j = FakeJournal()
    b = SimBroker(0.25, 50, 1, 2.5)
    e = Engine(c, b, j, None, bars_1m=bars_1m(SEED))
    for t in open_prints() + prints:
        e.on_trade(t)
    return e, j, b


def test_engine_partial_then_lock_stop_and_one_round_trip_row():
    e, j, b = run_ladder([pr(6, 125), pr(7, 128), pr(8, 111.0)])
    (entry,) = j.of("entry")
    assert entry["qty"] > 1 and {"C_rel", "tp_mode", "tp_index", "tp_level"} <= entry.keys()
    (p,) = j.of("partial")
    assert p["qty"] == partial_plan(entry["qty"], p["p"]) >= 1
    assert p["price"] == 128 and p["fill"] == 127.75 and p["stop"] > 0
    assert [(m["reason"], m["stop"]) for m in j.of("stop_move")] == [("lock", p["stop"])]
    (x,) = j.of("exit")
    assert x["reason"] == "stop" and x["qty"] == entry["qty"] - p["qty"]
    part, last = b.closed
    assert part.reason == "partial" and part.qty == p["qty"] and last.reason == "stop"


def test_engine_qty_1_only_locks():
    c = load_config(grid.MODELS_DIR / "v3_base.toml", {"strategy": {"v3_c_min": -1.0, "exit_mode": "ladder"}})
    j = FakeJournal()
    b = SimBroker(0.25, 50, 1, 2.5)
    e = Engine(c, b, j, None, bars_1m=bars_1m(SEED))
    for t in open_prints() + [pr(6, 125), pr(7, 128)]:
        e.on_trade(t)
    (en,) = j.of("entry")
    (p,) = j.of("partial")
    assert en["qty"] == 1 and p["qty"] == 0 and p["qty_open"] == 1 and not b.closed
    assert j.of("stop_move")[0]["reason"] == "lock"


# ---- trade rows and fractional research mode -----------------------------------------------------------------------

def test_trade_rows_fold_the_partial_into_one_round_trip(monkeypatch):
    from levels_bot.types import ClosedTrade
    part = ClosedTrade("long", 2, 10, 100.25, 20, 100.75, "partial", 10.0, 40.0)
    last = ClosedTrade("long", 2, 10, 100.25, 30, 102.0, "target", 10.0, 165.0)
    ev = [{"type": "entry", "ts_ns": 10, "stop": 99.0, "target": 102.0}]
    import numpy as np
    from levels_bot.sessions import ET  # noqa: F401
    tns = np.array([10, 20, 30]) + int(analysis.pd.Timestamp("2026-03-02 14:30", tz="UTC").value)
    part, last = (ClosedTrade(c.side, c.qty, int(tns[0]), c.entry_price, int(tns[i]), c.exit_price, c.reason, c.commission, c.pnl)
                  for c, i in ((part, 1), (last, 2)))
    ev[0]["ts_ns"] = int(tns[0])
    monkeypatch.setattr(analysis, "levels_at", lambda b, now: {})
    import pandas as pd
    bars = pd.DataFrame({"instrument_id": [1]})
    rows = analysis.trade_rows([part, last], ev, {date(2026, 3, 2): (tns, np.array([100.25, 100.75, 102.0]), 1)}, bars)
    (r,) = rows
    assert (r["qty"], r["pnl"], r["partial_qty"], r["partial_pnl"], r["exit"]) == (4, 205.0, 2, 40.0, "target")


def test_research_exit_is_the_qty_weighted_average_of_both_legs(monkeypatch):
    import numpy as np
    import pandas as pd
    from levels_bot.types import ClosedTrade
    t0 = int(pd.Timestamp("2026-03-02 14:30", tz="UTC").value)
    part = ClosedTrade("long", 1, t0, 100.25, t0 + 20, 100.75, "partial", 10.0, 20.0)
    last = ClosedTrade("long", 3, t0, 100.25, t0 + 30, 102.0, "lock", 10.0, 165.0)
    ev = [{"type": "entry", "ts_ns": t0, "stop": 99.0, "target": 103.0}]
    monkeypatch.setattr(analysis, "levels_at", lambda b, now: {})
    prints = {date(2026, 3, 2): (np.array([t0, t0 + 20, t0 + 30]), np.array([100.25, 100.75, 102.0]), 1)}
    (r,) = analysis.trade_rows([part, last], ev, prints, pd.DataFrame({"instrument_id": [1]}))
    assert r["exit_ticks"] == pytest.approx((0.5 * 1 + 1.75 * 3) / 4 / 0.25)  # not the last leg's 7 ticks
    (r2,) = analysis.trade_rows([last], ev, prints, pd.DataFrame({"instrument_id": [1]}))
    assert r2["exit_ticks"] == 7.0


def test_fractional_reprices_the_partial_as_if_p_times_qty_closed():
    row = {"side": "long", "qty": 3, "entry": 100.25, "entry_ns": 10, "exit_ns": 30, "pnl": 120.0, "partial_qty": 2,
           "partial_pnl": 40.0}
    ev = [{"type": "partial", "ts_ns": 20, "fill": 100.75, "p": 0.5, "qty": 2}]
    (r,) = analysis.fractional_rows([row], ev, 50, 2.5)
    part = 1.5 * (0.5 * 50 - 5)  # 1.5 contracts at 100.75, round-trip commission each
    rest = (120.0 - 40.0) / 1 * 1.5  # the 1 contract that ran on, scaled to the 1.5 that would be left
    assert r["pnl"] == pytest.approx(part + rest) and r["pnl_real"] == 120.0
    # qty 1 (lock only, no real partial) and a trade that never reached the trigger
    one = {**row, "qty": 1, "partial_qty": 0, "partial_pnl": 0.0, "pnl": 80.0}
    assert analysis.fractional_rows([one], ev, 50, 2.5)[0]["pnl"] == pytest.approx(0.5 * 20 + 0.5 * 80)
    assert analysis.fractional_rows([one], [], 50, 2.5)[0]["pnl"] == 80.0


def test_fractional_output_is_labelled_and_never_judged():
    c = cfg(fractional=True)
    text = analysis.report_text("m", [], [], c)
    assert all(l.startswith("FRACTIONAL (research)") for l in text.splitlines() if l) and "verdict: n/a" in text
    assert "FRACTIONAL" not in analysis.report_text("m", [], [], cfg())
    assert analysis.v3_verdict([{"pnl": 500}], [], fractional=True) == "v3 verdict: n/a\n"


# ---- presets unchanged, config validation -------------------------------------------------------------------------------

@pytest.mark.parametrize("name", ["v3_base", "v3_htf", "v3_premarket", "v3_retest", "v3_strict", "v4_blend", "v4_focus",
                                  "v4_robust"])
def test_presets_run_the_old_section_12_management(name):
    st = analysis.model_config(name).strategy
    assert (st.exit_mode, st.tp_mode, st.fractional, st.trail) == ("v3", "c50", False, "none")


@pytest.mark.parametrize("bad", [{"exit_mode": "x"}, {"trail": "x"}, {"lock": 1.0}, {"lock": -1.0}, {"f_lo": 0.0}, {"p_hi": 1.5}, {"p_lo": 0}, {"p_hi": 0},
                                 {"tp_min_r": 0}, {"trail_buf": -1}, {"tp_front": -1}, {"tp_r_hi": -1}, {"fractional": 1}])
def test_bad_ladder_settings_are_rejected(bad):
    with pytest.raises(ValueError):
        cfg(**bad)


# ---- exit sweep --------------------------------------------------------------------------------------------------------

def test_grid_file_validation(tmp_path):
    p = tmp_path / "g.toml"
    p.write_text('[[combo]]\nname = "a"\nlock = 0.5\n[[combo]]\nname = "b"\ntrail = "level"\n')
    assert [c["name"] for c in ex.load_grid(p)] == ["a", "b"]
    for body in ('[[combo]]\nname = "a"\nbogus = 1\n', '[[combo]]\nlock = 0.5\n', "", '[[combo]]\nname="a"\n[[combo]]\nname="a"\n'):
        p.write_text(body)
        with pytest.raises(ValueError):
            ex.load_grid(p)
    p.write_text('[[combo]]\nname = "a"\nfractional = true\n')
    with pytest.raises(ValueError, match="fractional-too"):
        ex.load_grid(p)
    assert ex.job_name("v4_blend", "x") == "v4_blend__x"


def test_exits_resume_skips_done_rows_and_rejects_an_edited_combo(tmp_path, monkeypatch):
    days = [(date(2026, 1, 1) + timedelta(i), None, 1) for i in range(10)]
    monkeypatch.setattr(ex, "find_days", lambda *a: (days, 0))
    ran = []

    def fake_jobs(jobs, workers, bars, bars_1m, on_result, work=None):
        assert work is ex._work
        for name, _, _, use, keep, _ in jobs:
            ran.append((name, len(use), keep))
            on_result(name, dict.fromkeys([*sw.STAT_COLS, *ex.EXTRA_COLS], 1))

    monkeypatch.setattr(sw, "_run_jobs", fake_jobs)
    g = tmp_path / "g.toml"
    g.write_text('[[combo]]\nname = "a"\n[[combo]]\nname = "b"\ntrail = "level"\nlock = 0.5\n')
    out = tmp_path / "o"
    args = (["v4_blend", "v4_focus"], g, "held", "GLBX.MDP3", ["ES.v.0"], date(2026, 1, 1), date(2026, 1, 10), "b", "m", out)
    ex.run_exits(*args, workers=1)
    assert [n for n, *_ in ran] == ["v4_blend__a", "v4_blend__b", "v4_focus__a", "v4_focus__b"]
    assert ran[0][1:] == (5, None)  # held-out = 4 days + the warm-up day
    with open(out / "results.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    assert rows[1]["trail"] == "level" and rows[1]["lock"] == "0.5" and rows[0]["trail"] == "none"
    with open(out / "results.csv", "a") as f:
        f.write("v4_blend,torn\n")
    g.write_text('[[combo]]\nname = "a"\n[[combo]]\nname = "b"\ntrail = "level"\nlock = 0.5\n[[combo]]\nname = "c"\n')
    ran.clear()
    ex.run_exits(*args, workers=1, keep=True)
    assert [(n, k) for n, _, k in ran] == [("v4_blend__c", out / "jobs"), ("v4_focus__c", out / "jobs")]
    g.write_text('[[combo]]\nname = "a"\nlock = 0.9\n')
    with pytest.raises(RuntimeError, match="differs"):
        ex.run_exits(*args, workers=1)
    old = (out / "results.csv").read_text().replace(",tp_front", "", 1)  # a file from before a new combo key
    (out / "results.csv").write_text(old)
    with pytest.raises(RuntimeError, match="columns differ"):
        ex.run_exits(*args, workers=1)
    assert (out / "results.csv").read_text() == old  # refused before rewriting anything


def test_ladder_is_refused_where_broker_closed_is_read_directly(tmp_path):
    from levels_bot import backtest
    c = tmp_path / "c.toml"
    c.write_text('[strategy]\nsetup = "v3"\nexit_mode = "ladder"\n')
    with pytest.raises(ValueError, match="levels-bot exits"):
        backtest(None, None, c, tmp_path / "out", feed=[])
    with pytest.raises(ValueError, match="levels-bot exits"):
        grid.run_combo({"strategy": {"setup": "v3", "exit_mode": "ladder"}}, [], None, date(2026, 3, 1))



def test_tp_front_places_a_level_target_before_the_level():
    st = cfg(tp_front=4).strategy
    assert ladder_target(1, 100.0, 4.0, 0.0, 0.0, st, [110.0]) == (109.0, 0, 110.0)
    assert ladder_target(-1, 100.0, 4.0, 0.0, 0.0, st, [90.0]) == (91.0, 0, 90.0)
    assert ladder_target(1, 100.0, 4.0, 0.0, 0.0, st, [])[0] == 108.0  # fallback R target is not a level: unchanged
    st2 = cfg(tp_front=4, tp_min_r=0.1).strategy
    assert ladder_target(1, 100.0, 4.0, 0.0, 0.0, st2, [100.75]) == (100.75, 0, 100.75)  # would cross entry: keep level


def test_tp_r_hi_scales_the_minimum_target_with_confidence():
    st = cfg(tp_min_r=2.0, tp_fallback_r=3.0, tp_r_hi=4.0).strategy
    lv = [110.0, 115.0]  # long from 100, S 4: 110 is 2.5R, 115 is 3.75R
    assert ladder_target(1, 100.0, 4.0, 0.0, 0.0, st, lv)[0] == 110.0  # C_rel 0: min 2R
    assert ladder_target(1, 100.0, 4.0, 0.0, 0.5, st, lv)[0] == 115.0  # C_rel .5: min 3R
    assert ladder_target(1, 100.0, 4.0, 0.0, 1.0, st, lv) == (120.0, None, None)  # min 4R: none, fallback 3 + 2 = 5R
    assert ladder_target(-1, 100.0, 4.0, 0.0, 1.0, st, []) == (80.0, None, None)


def test_tp_r_hi_below_tp_min_r_brings_targets_nearer_and_must_keep_the_fallback_beyond_entry():
    st = cfg(tp_min_r=3.0, tp_fallback_r=2.0, tp_r_hi=1.5).strategy
    lv = [94.0, 86.0]  # short from 100, S 4: 94 is 1.5R, 86 is 3.5R
    assert ladder_target(-1, 100.0, 4.0, 0.0, 0.0, st, lv)[0] == 86.0  # C_rel 0: min 3R
    assert ladder_target(-1, 100.0, 4.0, 0.0, 1.0, st, lv)[0] == 94.0  # C_rel 1: min 1.5R
    assert ladder_target(-1, 100.0, 4.0, 0.0, 1.0, st, []) == (98.0, None, None)  # fallback 2 - 1.5 = 0.5R
    with pytest.raises(ValueError, match="crosses entry"):
        cfg(tp_min_r=3.0, tp_fallback_r=2.0, tp_r_hi=0.5)


def test_late_trail_starts_at_its_time_ignores_older_swings_and_works_before_any_partial():
    m = ladder(late_trail="15:00")  # trail "none", no partial yet
    m._live["late_ns"] = T0 + 100
    m.c5 = [c15(i, lo, 5) for i, lo in enumerate([99, 98, 97, 98, 99])]  # swing low 97 predates the switch-on
    order = lambda stop: Order("long", 1, stop, 120.0)
    m.c5.append(c15(5, 103, 5))
    assert m.manage(pr(0, 105.0), order(96.0)) is None  # before 15:00
    assert m.manage(pr(200, 105.0), order(96.0)) is None  # switch-on print: old swings only
    for i, lo in ((6, 104), (7, 102), (8, 105), (9, 106)):  # new swing low 102 -> stop 101.5
        m.c5.append(c15(i, lo, 5))
    assert m.manage(pr(300, 107.0), order(96.0)) == 101.5 and m.move_reason == "late"
    assert ladder().manage(pr(300, 107.0), order(96.0)) is None  # off by default


def test_bad_late_trail_is_rejected():
    with pytest.raises(ValueError, match="late_trail"):
        cfg(late_trail="3pm")


def test_late_trail_plan_time_is_hh_mm_et_on_the_signal_date():
    e, j, _ = run_ladder([pr(6, 125)], late_trail="14:30")
    assert j.of("entry")
    want = ts(DAY, 14, 30)
    assert e.strat._live["late_ns"] == want.value
    e, _, _ = run_ladder([pr(6, 125)])
    assert e.strat._live["late_ns"] is None  # late_trail "off"


def test_manage_takes_the_tighter_of_ladder_and_late_trail_and_labels_late_only_when_strictly_tighter():
    def run(late_stop):
        m = ladder(trail="swing5", late_trail="15:00")
        m._live["late_ns"] = T0
        m._ladder_trail = lambda t, p: 101.5
        m._late_trail = lambda t, p: late_stop
        m.move_reason = None
        return m.manage(pr(1, 110.0), Order("long", 1, 96.0, 120.0)), m.move_reason

    assert run(102.0) == (102.0, "late")  # late tighter
    assert run(101.0) == (101.5, None)  # ladder tighter: its own reason is untouched by manage
    assert run(101.5) == (101.5, None)  # tie goes to the ladder trail
    assert run(None) == (101.5, None)
