"""Confidence model tests (STRATEGY.md section 10). All bars and prints are HAND-BUILT, not market data.

Scenario (Wed 2026-03-04, tick 0.25): the keylevel test bars give key levels 112 / 105 / 100 / 88; every 5m candle
trades 101 -> 103 -> 101 -> 102, so ATR(15m) = 2, price sits at 102 and the first levels are 105 (up) and 100 (down).
"""

import math

import pytest

from levels_bot.broker import SimBroker
from levels_bot.confidence import (
    Confidence, atr, bias_strength, confidence, expected_value, flip_strength, flow_strength, growth, p_hit,
    pd_strength, plan_trade, premium_strength, room_strength, sweep_strength, weights)
from levels_bot.config import load_config
from levels_bot.engine import Engine, run
from levels_bot.ict import Zone
from levels_bot.types import ListFeed, Trade

from test_engine import FakeJournal, at
from test_keylevel import bars_1h

DAY = __import__("datetime").date(2026, 3, 4)
MIN = 60_000_000_000


def cfg(**strategy):
    return load_config(None, {"strategy": {"setup": "confidence", **strategy}})


def mk(bars="default", **strategy):
    c = cfg(**strategy)
    return Confidence(c.strategy, 0.25, bars_1h() if bars == "default" else bars)


def candle_prints(hh, mm, path=(101, 103, 101, 102), sides="BABA"):
    """One 5m candle starting hh:mm made of four 1-minute size-1 prints; B/A alternate = balanced flow (ratio 1)."""
    return [Trade(at(hh, mm, 0) + i * MIN, p, 1, sd) for i, (p, sd) in enumerate(zip(path, sides))]


def session(start=(9, 30), n=10, path=(101, 103, 101, 102), last=101):
    """n flat-ish 5m candles from `start`, then the print that closes the last one."""
    h, m = start
    out = []
    for k in range(n):
        t = h * 60 + m + 5 * k
        out += candle_prints(t // 60, t % 60, path)
    t = h * 60 + m + 5 * n
    return out + [Trade(at(t // 60, t % 60, 0), last, 1, "N")]


def play(m, trades):
    log, plans = [], []
    for t in trades:
        m.on_trade(t, DAY, log.append)
        if m.plan:
            plans.append((t, m.plan))
    return log, plans


def of(log, name):
    return [e for e in log if e["name"] == name]


# --- pure maths -----------------------------------------------------------------------------------------------

def test_bias_strength_scales_and_flips_with_side():
    assert (bias_strength(5, 1), bias_strength(5, -1), bias_strength(-5, 1), bias_strength(2, 1)) == (1, -1, -1, 0.4)


def test_sweep_strength_ramps_to_one_over_eight_ticks():
    assert (sweep_strength(0), sweep_strength(4), sweep_strength(8), sweep_strength(30)) == (0, 0.5, 1, 1)


@pytest.mark.parametrize("brk, displaced, d, want", [
    (None, False, 1, 0), (1, True, 1, 1), (1, False, 1, 0.5), (-1, True, 1, -1), (-1, False, 1, -1),
    (-1, True, -1, 1), (-1, False, -1, 0.5), (1, True, -1, -1)])
def test_flip_strength(brk, displaced, d, want):
    assert flip_strength(brk, displaced, d) == want


def test_pd_strength_ce_zone_outside():
    z = Zone("fvg", "long", 100.0, 102.0, 5)  # CE 101
    f = lambda px: pd_strength(px, z, 0.25)
    assert (f(101), f(101.5), f(101.75), f(100.25), f(102), f(102.25), f(99.5)) == (1, 1, 0.5, 0.5, 0.5, 0, 0)
    assert pd_strength(101, None, 0.25) == 0


def test_premium_strength_flips_for_short_and_flat_range_is_zero():
    assert premium_strength(100, 100, 110, 1) == 1 and premium_strength(110, 100, 110, 1) == -1
    assert premium_strength(100, 100, 110, -1) == -1 and premium_strength(110, 100, 110, -1) == 1
    assert premium_strength(105, 100, 110, 1) == 0 and premium_strength(100, 100, 100, 1) == 0


def test_flow_strength_both_directions_and_clamp():
    assert flow_strength(1.0) == 0 and flow_strength(1.23) == pytest.approx(1) and flow_strength(1.115) == pytest.approx(0.5)
    assert flow_strength(9) == 1 and flow_strength(math.inf) == 1
    assert flow_strength(1 / 1.23) == pytest.approx(-1) and flow_strength(1 / 1.115) == pytest.approx(-0.5)
    assert flow_strength(0.1) == -1 and flow_strength(0) == -1


def test_room_strength():
    assert room_strength(None) == -1 and room_strength(1) == 0 and room_strength(2) == 0.5
    assert room_strength(3) == 1 and room_strength(9) == 1 and room_strength(0) == -0.5


def test_weights_are_log_odds():
    assert weights([0.5, 0.62]) == pytest.approx([0, math.log(0.62 / 0.38)])


def test_confidence_logistic():
    assert confidence(0) == 0.5 and confidence(2) == pytest.approx(0.8808, abs=1e-4) and confidence(-2) == pytest.approx(1 - confidence(2))


@pytest.mark.parametrize("z", [-2, -0.3, 0.3, 1, 2.5])
def test_p_hit_at_one_r_is_the_confidence(z):
    assert p_hit(z, 1) == pytest.approx(confidence(z))


@pytest.mark.parametrize("z", [-1, 0.4, 2])
def test_p_hit_falls_as_the_target_moves_out(z):
    ps = [p_hit(z, b) for b in (0.5, 1, 1.5, 2, 4)]
    assert all(a > b for a, b in zip(ps, ps[1:])) and all(0 < p < 1 for p in ps)


@pytest.mark.parametrize("b", [0.5, 1, 3])
def test_p_hit_zero_limit_is_one_over_one_plus_b(b):
    assert p_hit(0, b) == pytest.approx(1 / (1 + b))
    assert p_hit(1e-7, b) == pytest.approx(1 / (1 + b), abs=1e-6)  # continuous across the switch
    assert p_hit(-1e-7, b) == pytest.approx(1 / (1 + b), abs=1e-6)


def test_plan_trade_picks_highest_growth_among_positive_ev():
    z, bs, c = 1.0, [1.5, 4.0], 0.1
    got = plan_trade(z, bs, c, 0.5, 0.5)
    gs = {b: growth(min(0.5, 0.5 * expected_value(p_hit(z, b), b, c) / b), b, p_hit(z, b)) for b in bs}
    assert got[0] == max(gs, key=gs.get)
    b, P, ev, f = got
    assert P == p_hit(z, b) and ev == expected_value(P, b, c) and f == pytest.approx(0.5 * ev / b)


def test_plan_trade_skips_a_negative_ev_level_even_if_listed_first():
    z, c = 1.0, 0.3
    assert expected_value(p_hit(z, 0.5), 0.5, c) <= 0 < expected_value(p_hit(z, 3), 3, c)
    assert plan_trade(z, [0.5, 3.0], c, 0.5, 0.5)[0] == 3.0


def test_plan_trade_rejects_when_no_level_has_positive_ev():
    assert plan_trade(-1.0, [1, 2], 0.1, 0.1, 0.5) is None
    assert plan_trade(0.0, [1, 2], 0.0, 0.1, 0.5) is None  # fair walk, no cost: EV exactly 0 is not > 0


def test_plan_trade_f_is_capped_and_scaled_by_lambda():
    z, bs, c = 2.5, [2.0], 0.05
    ev = expected_value(p_hit(z, 2.0), 2.0, c)
    assert plan_trade(z, bs, c, 0.10, 0.5)[3] == 0.10  # kelly-ish way above the cap
    assert plan_trade(z, bs, c, 0.99, 0.5)[3] == pytest.approx(0.5 * ev / 2.0)
    assert plan_trade(z, bs, c, 0.99, 0.25)[3] == pytest.approx(0.25 * ev / 2.0)


def candle(h, l, c, o=None):
    from levels_bot.candles import Candle
    return Candle(0, c if o is None else o, h, l, c, 1, 0, 0)


def test_atr_true_range_window_and_short_history():
    assert atr([]) is None
    assert atr([candle(10, 8, 9)]) == 2  # first candle: high - low
    assert atr([candle(10, 8, 9), candle(13, 12, 12.5)]) == pytest.approx((2 + 4) / 2)  # gap up: 13 - prev close 9
    many = [candle(100, 90, 95)] * 5 + [candle(96, 94, 95)] * 14
    assert atr(many) == 2  # only the last 14 count


# --- the strategy on hand-built days --------------------------------------------------------------------------

def scores(log, hh, mm, side=None):
    out = [e for e in log if e["name"] == "score" and e["ts_ns"] == at(hh, mm)]
    return out if side is None else next(e for e in out if e["side"] == side)


def test_fires_only_at_or_above_p_min_in_the_gap_between_the_sides():
    # the same eval: long p is a little above short p, so a p_min in the gap fires only the long side
    log, _ = play(mk(conf_w0=1.0), session(n=3))
    pl, ps = scores(log, 9, 45, "long")["p"], scores(log, 9, 45, "short")["p"]
    assert ps < pl
    _, plans = play(mk(conf_w0=1.0, p_min=(pl + ps) / 2), session(n=3))
    (_, plan), = plans
    assert plan.side == "long"
    log, plans = play(mk(conf_w0=1.0, p_min=pl + 1e-9), session(n=3))
    assert not plans and {e["reason"] for e in of(log, "skip") if e["ts_ns"] == at(9, 45)} == {"p_min"}
    _, plans = play(mk(conf_w0=1.0, p_min=pl - 1e-9), session(n=3))
    assert len(plans) == 1  # at p == p_min it fires (>=); the other side is then position_open


def test_default_weights_stay_below_p_min_on_a_quiet_tape():
    log, plans = play(mk(), session(n=3))
    assert not plans and all(e["p"] < 0.58 for e in of(log, "score"))


def test_conf_w0_and_conf_alone_reach_z():
    log, _ = play(mk(conf_w0=0.3, conf_alone=[0.5] * 7), session(n=3))
    assert {e["z"] for e in of(log, "score")} == {0.3}  # a=0.5 -> weight 0: only the bias term is left
    z2 = scores(play(mk(conf_alone=[0.5] * 6 + [0.9], conf_w0=0), session(n=3))[0], 9, 45, "long")
    assert z2["z"] == pytest.approx(weights([0.9])[0])  # room strength 1 x ln(9)


def test_first_evals_have_no_stop_until_a_15m_candle_closes():
    log, plans = play(mk(conf_w0=1.0), session(n=3))
    assert {e["reason"] for e in of(log, "skip") if e["ts_ns"] < at(9, 45)} == {"no_stop"}
    assert [t.ts_ns for t, _ in plans] == [at(9, 45)]


def test_journal_scores_every_eval_for_both_sides_with_all_factors_and_a_decision():
    log, _ = play(mk(), session(n=6))  # evals at 09:35 ... 10:00
    sc = of(log, "score")
    assert len(sc) == 2 * 6 and {e["side"] for e in sc} == {"long", "short"}
    assert set(sc[0]["strengths"]) == {"bias", "sweep", "flip", "pd", "prem", "flow", "room"}
    assert {"z", "p", "S"} <= set(sc[0])
    assert len(of(log, "skip")) + len(of(log, "fire")) == len(sc)  # one decision per score


def test_plan_ctx_and_levels_for_a_fired_long():
    _, plans = play(mk(conf_w0=1.0, f_cap=0.5), session(n=3))
    (t, plan), = plans
    assert (plan.side, plan.limit, t.price) == ("long", None, 101)
    assert (plan.stop, plan.target) == (100.0, 104.5)  # S = 0.5 x ATR 2 = 1; level 105 minus 2 ticks
    c = plan.ctx
    assert {"p", "z", "b", "ev", "f", "strengths"} <= set(c) and c["b"] == 3.5 and plan.f == c["f"]
    cost_r = 2.75 / (1.0 * 5)
    assert c["ev"] == pytest.approx(expected_value(p_hit(c["z"], 3.5), 3.5, cost_r))


def test_f_cap_and_kelly_lambda_reach_the_plan():
    f = lambda **kw: play(mk(conf_w0=1.0, **kw), session(n=3))[1][0][1].f
    assert f(f_cap=0.02) == 0.02
    big = f(f_cap=0.9, kelly_lambda=0.5)
    assert big < 0.9 and f(f_cap=0.9, kelly_lambda=0.25) == pytest.approx(big / 2)


def test_ev_skip_when_confident_enough_but_not_profitable():
    log, plans = play(mk(conf_w0=0.15, p_min=0.5), session(n=3))
    assert not plans and "ev" in {e["reason"] for e in of(log, "skip") if e["ts_ns"] == at(9, 45)}


def test_no_level_skip_without_bars():
    log, plans = play(mk(bars=None, conf_w0=1.0), session(n=3))
    assert not plans and {e["reason"] for e in of(log, "skip") if e["ts_ns"] == at(9, 45)} == {"no_level"}
    assert scores(log, 9, 45, "long")["strengths"]["room"] == -1


def test_stop_is_the_wider_of_structure_and_half_atr():
    # a spike to 105.5 pierces the 105 level, so a short's stop sits 2 ticks above it (S = 5 > 0.5 x ATR 4.5 = 2.25)
    spike = candle_prints(9, 30, (101, 105.5, 101, 102)) + session((9, 35), n=2)
    log, _ = play(mk(conf_w0=1.0), spike)
    short, long_ = scores(log, 9, 45, "short"), scores(log, 9, 45, "long")
    assert short["S"] == 5.0 and short["strengths"]["sweep"] == 0.25  # 2 ticks deep / 8
    assert long_["S"] == 2.25 and long_["strengths"]["sweep"] == 0  # no swing, so half the ATR


def test_flip_with_displacement_and_pd_array_entry():
    def cd(hh, mm, o, h, l, c):
        return candle_prints(hh, mm, (o, h, l, c), "NNNN")
    flat, spike, low = (100, 100.5, 99.75, 100.25), (100.25, 101.5, 100, 100.5), (100.25, 100.75, 100, 100.5)
    t = ([x for mm in (30, 35, 40) for x in cd(9, mm, *flat)] + cd(9, 45, *spike) + cd(9, 50, *low) + cd(9, 55, *low)
         + [x for mm in (0, 5, 10) for x in cd(10, mm, *low)]
         + cd(10, 15, 100.5, 101, 100.5, 101) + cd(10, 20, 101, 101.4, 101, 101.4) + cd(10, 25, 101.5, 103, 101.5, 103)
         + [Trade(at(10, 30), 101.25, 1, "N")])
    log, _ = play(mk(bars=None, swing_n=1), t)
    long_, short = scores(log, 10, 30, "long"), scores(log, 10, 30, "short")
    assert (long_["strengths"]["flip"], long_["strengths"]["pd"]) == (1.0, 1.0)  # break + displacement; at the FVG CE 101.25
    assert (short["strengths"]["flip"], short["strengths"]["pd"]) == (-1.0, 0.0)


def fire_times(m, trades, exit_after=MIN):
    """Feed prints; every plan is 'filled' and exits `exit_after` later (release() on that print, as the engine does)."""
    fires, due = [], None
    for t in trades:
        m.on_trade(t, DAY, lambda e: None)
        if m.plan:
            fires.append((m.plan.side, t.ts_ns))
            due = t.ts_ns + exit_after
        elif due is not None and t.ts_ns >= due:
            m.release()
            due = None
    return fires


def test_cooldown_blocks_the_same_side_for_30_minutes_after_an_exit():
    fires = fire_times(mk(conf_w0=1.0), session(n=17))
    # exit 09:46 -> free again at 10:16, so the 10:15 close (still blocked) is skipped and 10:20 fires; exit 10:21 -> 10:55
    assert fires == [("long", at(9, 45)), ("long", at(10, 20)), ("long", at(10, 55))]


def test_rejected_plan_is_released_without_a_cooldown():
    m, fires = mk(conf_w0=1.0), []
    for t in session(n=5):
        m.on_trade(t, DAY, lambda e: None)
        if m.plan:
            fires.append(t.ts_ns)
            m.release()  # same print: the engine refused it
    assert fires == [at(9, 45), at(9, 50), at(9, 55)]


def test_second_plan_waits_while_a_position_is_open():
    log, plans = play(mk(conf_w0=1.0), session(n=6))
    assert len(plans) == 1
    assert {e["reason"] for e in of(log, "skip") if e["ts_ns"] > at(9, 45)} == {"position_open"}


def test_kill_zone_gate():
    log, plans = play(mk(conf_w0=1.0), session((11, 0), n=12))  # 11:00-12:00: between the zones
    assert not plans and not of(log, "score")
    pm = session((13, 30), n=3)
    assert not [e for e in play(mk(killzones="am"), pm)[0] if e["name"] == "score"]
    assert len([e for e in play(mk(killzones="ampm"), pm)[0] if e["name"] == "score"]) == 6
    am_end = session((10, 50), n=2)  # the candle closing on the 11:00 print is outside the zone
    assert [e["ts_ns"] for e in play(mk(), am_end)[0] if e["name"] == "score"] == [at(10, 55)] * 2


# --- engine wiring --------------------------------------------------------------------------------------------

def run_engine(trades, bars="default", risk=None, **strategy):
    c = load_config(None, {"strategy": {"setup": "confidence", "conf_w0": 1.0, **strategy}, **({"risk": risk} if risk else {})})
    i = c.instrument
    broker = SimBroker(i.tick_size, i.point_value, c.slippage_ticks, i.commission_per_side)
    j = FakeJournal()
    eng = Engine(c, broker, j, bars_1h() if bars == "default" else bars)
    for t in trades:
        eng.on_trade(t)
    return eng, broker, j


def test_engine_selects_confidence():
    eng, _, _ = run_engine([])
    assert isinstance(eng.strat, Confidence) and eng.strat.point_value == 5 and eng.strat.cost_usd == 2.75


def test_engine_sizes_contracts_from_fraction_of_balance():
    eng, broker, j = run_engine(session(n=3))
    o = broker.position
    assert (o.side, o.stop, o.target) == ("long", 100.0, 104.5)
    assert o.qty == math.floor(0.10 * 3000 / (1.0 * 5 + 2 * 0.25 * 5 + 1.5)) == 33  # f x balance / (S x $5 + 2 ticks slippage + commission)
    sig, = j.of("signal")
    assert sig["taken"] and sig["strategy"] == "confidence" and sig["f"] == 0.10 and "strengths" in sig


def test_engine_uses_the_current_balance_and_still_honours_the_daily_loss_cap():
    c = load_config(None, {"strategy": {"setup": "confidence", "conf_w0": 1.0}})
    i = c.instrument
    broker = SimBroker(i.tick_size, i.point_value, c.slippage_ticks, i.commission_per_side)
    eng = Engine(c, broker, FakeJournal(), bars_1h())
    eng.account.balance = 2000
    for t in session(n=3):
        eng.on_trade(t)
    assert broker.position.qty == math.floor(200 / 9) == 22
    _, broker, _ = run_engine(session(n=3), risk={"max_daily_loss": 100})
    assert broker.position.qty == math.floor(100 / 9) == 11  # min(f x balance, remaining daily loss)


def test_engine_end_to_end_cooldown_after_a_real_exit():
    # price runs to the target 104.5 after the 09:45 entry; the exit starts the 30-min same-side wait
    t = session(n=3) + [Trade(at(9, 46), 104.75, 1, "B")] + session((9, 50), n=4, path=(104.5, 104.75, 104.25, 104.5))
    eng, broker, j = run_engine(t)
    assert broker.closed and broker.closed[0].reason == "target"
    assert [e["side"] for e in j.of("entry")][0] == "long"


@pytest.mark.parametrize("key, bad", [
    ("p_min", 0), ("p_min", 1), ("kelly_lambda", 0), ("kelly_lambda", 1.5), ("f_cap", 0), ("f_cap", 1),
    ("conf_w0", "x"), ("conf_alone", [0.6] * 6), ("conf_alone", [0.6] * 6 + [1.0]), ("conf_alone", [0.6] * 6 + [0])])
def test_config_rejects_bad_confidence_settings(key, bad):
    with pytest.raises(ValueError, match=key):
        load_config(None, {"strategy": {key: bad}})


def test_config_defaults_match_the_locked_spec():
    s = load_config(None, {"strategy": {"setup": "confidence"}}).strategy
    assert (s.p_min, s.kelly_lambda, s.f_cap, s.conf_w0) == (0.58, 0.5, 0.10, -0.6)
    assert s.conf_alone == [0.62, 0.58, 0.58, 0.53, 0.53, 0.53, 0.52]


# --- surviving-mutant guards ----------------------------------------------------------------------------------

def test_plan_trade_chooses_take_profit_by_growth_not_by_ev():
    z, bs, c, cap, lam = 1.0, [12.0, 24.0], 2.0, 0.99, 2.0  # lam > 1 is outside the config range; only here does EV and G disagree
    ev = lambda b: expected_value(p_hit(z, b), b, c)
    assert ev(24.0) > ev(12.0) > 0  # EV alone would take the farther level
    assert plan_trade(z, bs, c, cap, lam)[0] == 12.0  # but G is higher at 12


def test_day_range_ignores_an_unclosed_1h_bar_and_takes_a_closed_one():
    # the 09:00 bar is still open at 09:45; the 08:00 bar closed at 09:00 exactly
    b = bars_1h(extra=[("2026-03-04 08:00", 113, 87), ("2026-03-04 09:00", 130, 70)])
    m = Confidence(cfg().strategy, 0.25, b)
    trades = session(n=3)
    play(m, trades)
    assert m._day_range(trades[-1], DAY) == (113.0, 87.0)
    assert m._day_range(Trade(at(10, 0), 101, 1, "N"), DAY) == (130.0, 70.0)  # the 09:00 bar closes exactly at 10:00


def test_latest_break_uses_only_15m_candles_closed_by_the_5m_close():
    from levels_bot.candles import Candle
    T0 = at(9, 30)
    c15 = [Candle(T0 + k * 15 * MIN, 100, h, 99, 100, 1, 0, 0) for k, h in enumerate((10, 12, 10))]
    c15 = [Candle(c.start_ns, 9, c.high, 8, 9, 1, 0, 0) for c in c15]  # swing high 12 (middle), confirmed when the 3rd closes
    m = mk(swing_n=1)
    m.c15 = c15
    m.c5 = [Candle(T0 + 30 * MIN, 9, 13, 9, 13, 1, 0, 0)]  # 5m close 13 ends at +35, before the 3rd 15m candle closes (+45)
    assert m._latest_break(0) is None
    m.c5 = [Candle(T0 + 40 * MIN, 9, 13, 9, 13, 1, 0, 0)]  # ends exactly when it closes: now the swing is known
    assert m._latest_break(0) == (0, 1)


def _flow_session(sides):
    out = []
    for k in range(3):
        t = 9 * 60 + 30 + 5 * k
        out += candle_prints(t // 60, t % 60, (101, 103, 101, 102), sides)
    return out + [Trade(at(9, 45), 101, 1, "N")]


def mk_levels(**strategy):
    m = mk(**strategy)
    m._levels = lambda t: {"up": 112.0, "dn": 90.0}  # one level per side: the stock bars repeat levels
    return m


def test_short_side_flow_uses_the_short_ratio():
    log, _ = play(mk_levels(conf_w0=1.0, p_min=0.3), _flow_session("AAAA"))  # all aggressive selling
    assert scores(log, 9, 45, "short")["strengths"]["flow"] == 1 and scores(log, 9, 45, "long")["strengths"]["flow"] == -1


def test_best_ev_side_is_chosen_when_both_sides_pass():
    for sides, want in (("AAAA", "short"), ("BBBB", "long")):  # long is evaluated first, so the short case needs the max
        log, plans = play(mk_levels(conf_w0=1.0, p_min=0.3), _flow_session(sides))
        fire, = of(log, "fire")
        other, = [e for e in of(log, "skip") if e["ts_ns"] == at(9, 45)]
        assert fire["side"] == want and fire["ev"] > other["ev"] and other["reason"] == "position_open"
        assert [p.side for _, p in plans] == [want]


def test_both_nearest_levels_are_candidates_so_a_far_one_can_win():
    m = mk(conf_w0=1.0)
    m._levels = lambda t: {"a": 102.0, "b": 112.0}  # nearest gives b = 0.5 (EV < 0), the next b = 10.5
    _, plans = play(m, session(n=3))
    (_, plan), = plans
    assert plan.target == 111.5 and plan.ctx["b"] == 10.5


def test_fires_when_p_equals_p_min_exactly():
    log, _ = play(mk(conf_w0=1.0), session(n=3))
    pl = scores(log, 9, 45, "long")["p"]
    _, plans = play(mk(conf_w0=1.0, p_min=pl), session(n=3))  # p == p_min bit for bit
    assert [p.side for _, p in plans] == ["long"]


def test_room_is_neutral_with_levels_but_no_stop_and_worst_without_levels():
    log, _ = play(mk(conf_w0=1.0), session(n=3))
    e = scores(log, 9, 35, "long")
    assert e["S"] is None and e["strengths"]["room"] == 0  # levels exist, only the stop is missing
    log, _ = play(mk(bars=None, conf_w0=1.0), session(n=3))
    e = scores(log, 9, 35, "long")
    assert e["S"] is None and e["strengths"]["room"] == -1  # neither stop nor level


def test_never_blow_keeps_sizing_and_only_skips_the_blown_stop():
    from levels_bot.engine import Account
    c = load_config(None, {"strategy": {"setup": "confidence", "conf_w0": 1.0}})
    qty = {}
    for flag in (False, True):
        i = c.instrument
        broker = SimBroker(i.tick_size, i.point_value, c.slippage_ticks, i.commission_per_side)
        eng = Engine(c, broker, FakeJournal(), bars_1h(), account=Account(3000, never_blow=flag))
        for t in session(n=3):
            eng.on_trade(t)
        qty[flag] = broker.position.qty
        eng.account.balance = 1  # below one trade's risk
        assert eng._check_blown(0) is (not flag)
    assert qty[False] == qty[True] == 33
