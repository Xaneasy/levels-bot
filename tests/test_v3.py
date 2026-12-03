"""v3 model tests (STRATEGY.md section 12). All prints and candles are HAND-BUILT, not market data.

The integration scenario is test_flip's seeded morning: the 09:35 print closes a 5m candle (open 100, high 111,
low 100, close 111) above the seeded 15m swing high 110; the structure stop is 95.5 (swing low 96 - 2 ticks).
"""

from datetime import date, timedelta

import pytest

from levels_bot import analysis, grid, v3
from levels_bot.broker import SimBroker
from levels_bot.candles import NS_PER_MIN, Candle
from levels_bot.config import load_config
from levels_bot.engine import Engine
from levels_bot.types import Order, Trade
from levels_bot.v3 import V3

from test_engine import FakeJournal
from test_flip import DAY, SEED, bars_1m, open_prints, play2, ts

T0 = int(ts(DAY, 9, 30).value)


def cfg(**kw):
    return load_config(grid.MODELS_DIR / "v3_base.toml", {"strategy": kw})


def mk(bars=None, **kw):
    return V3(cfg(**kw).strategy, 0.25, bars_1m=bars_1m(SEED) if bars is None else bars)


def pr(minute, price, side="N"):
    return Trade(T0 + int(minute * NS_PER_MIN), price, 1, side)


def engine(**kw):
    j = FakeJournal()
    return Engine(cfg(**kw), SimBroker(0.25, 5, 1, 0.75), j, None, bars_1m=bars_1m(SEED)), j


def play_engine(e, prints):
    for t in prints:
        e.on_trade(t)


# ---- the nine strengths -------------------------------------------------------------------------------------------

def test_h2_premarket_move_signed_clamped_and_missing():
    f = v3.premarket_strength
    assert f(1, 102, 100, 8) == 0.5 and f(-1, 102, 100, 8) == -0.5  # +2 pts is half of a half-range (4)
    assert f(1, 110, 100, 8) == 1.0 and f(-1, 110, 100, 8) == -1.0  # clamp edges
    assert f(1, 90, 100, 8) == -1.0 and f(-1, 90, 100, 8) == 1.0
    assert f(1, 102, None, 8) == 0.0 and f(1, 102, 100, 0) == 0.0  # no prior day / flat prior day


def test_h3_overnight_range_coiled_inside_and_opposite():
    f = v3.overnight_strength
    assert f(1, 105, 104, 100, 20) == 1.0  # beyond the high, coiled (4 <= 10)
    assert f(1, 105, 104, 100, 6) == 0.5  # beyond the high, not coiled (4 > 3)
    assert f(1, 105, 104, 100, None) == 0.5
    assert f(-1, 99, 104, 100, 20) == 1.0 and f(-1, 99, 104, 100, 6) == 0.5  # mirror
    assert f(1, 99, 104, 100, 20) == -1.0 and f(-1, 105, 104, 100, 20) == -1.0  # beyond the opposite side
    assert f(1, 103, 104, 100, 20) == pytest.approx(0.25)  # pos 0.75 -> (1.5 - 1) * 0.5
    assert f(-1, 103, 104, 100, 20) == pytest.approx(-0.25)
    assert f(1, 104, 104, 100, 20) == 0.5  # exactly on the high is inside: pos 1 -> +0.5
    assert f(1, 100, None, None, 20) == 0.0


def test_k1_candle_closed_through_a_key_level_in_the_trade_direction():
    c = Candle(0, 103, 106, 102, 105, 1, 0, 0)
    assert v3.keylevel_strength(1, c, [104]) == 1.0
    assert v3.keylevel_strength(1, c, [102.5, 110]) == 0.0  # opened above 102.5, never reached 110
    assert v3.keylevel_strength(-1, c, [104]) == 0.0  # it closed up through it: not a short signal
    d = Candle(0, 105, 106, 102, 103, 1, 0, 0)
    assert v3.keylevel_strength(-1, d, [104]) == 1.0


def test_c_is_the_weighted_layer_means():
    s = dict.fromkeys(v3.FACTORS, 0.0) | {"h1": 1, "h2": 0.5, "h3": -0.5, "l1": 1, "l2": 1, "l3": -1, "k1": 0.3, "k2": 0.3, "k3": 0.3}
    assert v3.confidence_c(s, [0.4, 0.35, 0.25]) == pytest.approx(0.4 * (1 / 3) + 0.35 * (1 / 3) + 0.25 * 0.3)
    s = dict.fromkeys(v3.FACTORS, 1.0)
    assert v3.confidence_c(s, [0.4, 0.35, 0.25]) == pytest.approx(1.0)
    assert v3.confidence_c({k: -1.0 for k in v3.FACTORS}, [0.6, 0.25, 0.15]) == pytest.approx(-1.0)


def _c(i, o, h, l, c, buy, sell):
    return Candle(T0 + i * 5 * NS_PER_MIN, o, h, l, c, buy + sell, buy, sell)


def _strengths(d, levels):
    """The strengths of a hand-built long (d = 1) or its price mirror (d = -1): same numbers, signs flipped."""
    f = (lambda p: p) if d == 1 else (lambda p: 200 - p)
    side = "long" if d == 1 else "short"
    bars = [(100, 101, 100, 101), (101, 103, 101, 103), (103, 105, 103, 105)]  # 3 strong candles, FVG 101-103
    buy, sell = (115, 100) if d == 1 else (100, 115)
    cs = [_c(i, f(o), max(f(h), f(l)), min(f(h), f(l)), f(c), buy, sell) for i, (o, h, l, c) in enumerate(bars)]
    m = mk()
    m.c5, m._trig, m._day = cs, cs[-1], DAY
    m._hi, m._lo = max(f(115), f(95)), min(f(115), f(95))
    m._ctx = {"score": 3 * d, "open": f(104), "close": f(100), "range": 8,
              "on_hi": max(f(104), f(98)), "on_lo": min(f(104), f(98))}
    return m._strengths(d, side, f(105), 2.0, [f(x) for x in levels], pr(15, f(105)))


@pytest.mark.parametrize("levels,want", [
    ([], {"l2": 0.0, "k1": 0.0, "k3": -1.0}),
    ([101], {"l2": 0.5, "k1": 0.0, "k3": -1.0}),  # pierced 4 ticks (window low 100), price back above; not crossed by the candle
    ([104], {"l2": 1.0, "k1": 1.0, "k3": -1.0}),  # 16 ticks caps at 1; the trigger candle (open 103) closed through it
    ([106, 110], {"l2": 0.0, "k1": 0.0, "k3": -0.25}),  # b1 = 1 pt / S 2 = 0.5 -> (0.5 - 1) / 2
])
@pytest.mark.parametrize("d", [1, -1])
def test_nine_strengths_long_and_its_mirror(d, levels, want):
    s = _strengths(d, levels)
    assert s["h1"] == pytest.approx(0.6)  # score 3 (long) / -3 (short) x d / 5
    assert s["h2"] == 1.0  # +4 pts from the prior close over half of an 8-pt range, clamped
    assert s["h3"] == pytest.approx(0.5)  # beyond the overnight high (long) / low (short); range 6 > 4 = not coiled
    assert s["l1"] == 1.0  # three strong candles with an FVG
    assert s["l3"] == pytest.approx(0.15 / 0.23)  # aggressor ratio 1.15 in the trade's direction
    assert s["k2"] == 0.0  # mid-range
    assert {k: s[k] for k in want} == pytest.approx(want)


def test_l1_without_displacement_is_half_and_k2_follows_the_day_range():
    weak = [_c(i, 100, 101, 99, 100.2, 100, 100) for i in range(3)]  # tiny bodies: no displacement
    m = mk()
    m.c5, m._trig, m._day, m._hi, m._lo = weak, weak[-1], DAY, 115, 95
    m._ctx = {"score": 0, "open": 100, "close": None, "range": None, "on_hi": None, "on_lo": None}
    s = m._strengths(1, "long", 100, 2.0, [], pr(15, 100))
    assert s["l1"] == 0.5 and s["k2"] == pytest.approx(0.5)  # a quarter up the day range: discount favours a long
    assert s["h2"] == 0.0 and s["h3"] == 0.0 and s["l3"] == 0.0  # no context scores 0; flat tape = ratio 1


# ---- target by confidence -------------------------------------------------------------------------------------------

def test_target_second_level_from_c_050_else_first_else_2r():
    lv = [105, 110, 103.5, 120]  # entry 100, S 4: 103.5 is beyond but under 1R, 105 is the first >= 1R
    assert v3.pick_target(1, 100, 4, 0.49, lv) == 105
    assert v3.pick_target(1, 100, 4, 0.50, lv) == 110
    assert v3.pick_target(1, 100, 4, 0.50, [105]) == 105  # only one candidate
    assert v3.pick_target(1, 100, 4, 0.80, []) == 108  # none: 2R
    assert v3.pick_target(1, 100, 4, 0.80, [102, 90]) == 108  # nothing >= 1R ahead
    assert v3.pick_target(-1, 100, 4, 0.50, [95, 90, 101]) == 90  # short mirror
    assert v3.pick_target(1, 100, 5, 0.6, [110, 110, 120]) == 120  # duplicate level (D high == a 4H high) is one level


# ---- gate, journal, htf ----------------------------------------------------------------------------------------------

def _trigger_event(log):
    (e,) = [e for e in log if e["name"] == "v3"]
    return e


def test_every_trigger_is_journalled_fired_or_not():
    m = mk(v3_c_min=1.0)  # unreachable here
    log, plans = play2(m, open_prints())
    e = _trigger_event(log)
    assert not plans and e["fired"] is False and e["reason"] == "c_min"
    assert set(e["strengths"]) == set(v3.FACTORS) and e["S"] == 16
    assert e["C"] == pytest.approx(v3.confidence_c(e["strengths"], [0.40, 0.35, 0.25]))
    assert e["C"] < 1.0


def test_trades_iff_c_at_least_c_min():
    log, _ = play2(mk(v3_c_min=1.0), open_prints())
    c = _trigger_event(log)["C"]
    for c_min, fires in ((c, True), (c + 1e-3, False), (-1.0, True)):  # exactly C passes
        log, plans = play2(mk(v3_c_min=c_min), open_prints())
        e = _trigger_event(log)
        assert e["fired"] is fires and bool(plans) is fires
        assert e["reason"] == (None if fires else "c_min")
    assert plans[0].ctx["C"] == pytest.approx(c) and plans[0].limit is None


@pytest.mark.parametrize("score,fires", [(3, True), (2, True), (1, False), (0, False), (-3, False)])
def test_htf_gate_needs_bias_agreeing_and_h2_not_negative(monkeypatch, score, fires):
    monkeypatch.setattr(v3, "day_bias", lambda *a: (score, {}))
    log, plans = play2(mk(v3_htf=True, v3_c_min=-1.0), open_prints())  # C gate wide open: only htf decides
    e = _trigger_event(log)
    assert e["fired"] is fires and e["reason"] == (None if fires else "htf") and bool(plans) is fires


def test_htf_gate_blocks_a_negative_premarket_move(monkeypatch):
    monkeypatch.setattr(v3, "day_bias", lambda *a: (4, {}))
    # prior close 120 with a 40-pt range, 09:30 price 100: -20 pts = -1 for a long
    extra = [(ts(DAY - timedelta(days=1), 9, 30), 100, 140, 100, 120), (ts(DAY - timedelta(days=1), 15, 59), 120, 120, 120, 120)]
    m = mk(bars_1m(SEED, extra=extra, prior=False), v3_htf=True, v3_c_min=-1.0)
    log, plans = play2(m, open_prints())
    e = _trigger_event(log)
    assert e["strengths"]["h2"] == -1.0 and e["reason"] == "htf" and not plans
    assert play2(mk(bars_1m(SEED, extra=extra, prior=False), v3_c_min=-1.0), open_prints())[1]  # base gate: still trades


def test_a_trigger_while_an_order_is_live_is_journalled_not_traded():
    m = mk(v3_c_min=-1.0)
    m._live = {"d": 1}
    log, plans = play2(m, open_prints())
    e = _trigger_event(log)
    assert e["reason"] == "position_open" and not plans and len(e["strengths"]) == 9


# ---- look-ahead guard -----------------------------------------------------------------------------------------------

def test_context_uses_only_data_before_the_open(monkeypatch):
    monkeypatch.setattr(v3, "day_bias", lambda b, day, *a: (seen.append(day) or 2, {}))
    seen = []
    prev = DAY - timedelta(days=1)
    row = lambda t, v: (t, v, v, v, v)
    extra = [(ts(prev, 9, 30), 100, 120, 80, 100), row(ts(prev, 15, 59), 104),
             row(ts(prev, 16, 0), 777),  # after the prior RTH close: not part of its range or close
             (ts(prev, 18, 0), 105, 112, 94, 105),  # overnight starts here
             row(ts(DAY, 9, 29), 101),  # closes at 09:30: counts
             row(ts(DAY, 9, 30), 999)]  # still open at 09:30: must not count
    m = mk(bars_1m(SEED, extra=extra, prior=False))
    play2(m, open_prints()[:1] + [Trade(open_prints()[0].ts_ns + 60 * 10**9, 150, 1, "N")])  # a later print at 150
    assert m._ctx == {"score": 2, "open": 100, "close": 104.0, "range": 40.0, "on_hi": 112.0, "on_lo": 94.0}
    assert seen == [DAY]


def test_missing_context_scores_zero_instead_of_failing():
    m = mk(bars_1m([], prior=False), v3_c_min=-1.0)
    log, plans = play2(m, open_prints())
    assert [e for e in log if e["name"] == "seed_missing"] and not plans  # no swings without the seed: no trigger
    assert m._ctx == {"score": 0, "open": 100, "close": None, "range": None, "on_hi": None, "on_lo": None}
    m = mk()
    play2(m, open_prints()[:1])
    assert (m._ctx["close"], m._ctx["range"], m._ctx["on_hi"], m._ctx["on_lo"]) == (100.0, 0.0, 110.0, 96.0)


# ---- target selection in the engine ---------------------------------------------------------------------------------

@pytest.mark.parametrize("c,target", [(0.49, 130.0), (0.50, 140.0)])
def test_engine_target_follows_c(monkeypatch, c, target):
    monkeypatch.setattr(v3, "d4h_levels", lambda *a: {"a": 130.0, "b": 140.0})
    monkeypatch.setattr(v3, "confidence_c", lambda *a: c)
    log, (p,) = play2(mk(v3_c_min=0.0), open_prints())
    assert p.target == target and p.stop == 95.5


def test_no_level_target_is_2r():
    _, (p,) = play2(mk(v3_c_min=-1.0), open_prints())
    assert p.target == 111.5 + 32


# ---- management -----------------------------------------------------------------------------------------------------

def test_modify_stop_on_the_sim_broker():
    b = SimBroker(0.25, 5, 1, 0.75)
    with pytest.raises(ValueError):
        b.modify_stop(1.0)
    b.submit(Order("long", 1, 95.0, 120.0), pr(0, 100))
    b.modify_stop(99.0)
    assert b.position.stop == 99.0
    c = b.on_trade(pr(1, 98.5))
    assert c.reason == "stop" and c.exit_price == 98.25  # filled at the market through the new stop, 1 tick slippage


def test_breakeven_at_plus_1r_in_the_engine():
    e, j = engine(v3_c_min=-1.0)
    play_engine(e, open_prints() + [pr(6, 125), pr(7, 128), pr(8, 111.0)])
    (entry,) = j.of("entry")
    assert entry["stop"] == 95.5
    assert j.of("stop_move") == [{"type": "stop_move", "ts_ns": T0 + 7 * NS_PER_MIN, "stop": 111.5}]  # 111.5 + 16 = 127.5 reached at 128
    (x,) = j.of("exit")
    assert x["reason"] == "stop" and x["exit_price"] == 110.75  # stopped at breakeven, not at 95.5


def test_no_breakeven_before_1r():
    e, j = engine(v3_c_min=-1.0)
    play_engine(e, open_prints() + [pr(6, 127.25), pr(7, 95.0)])
    assert not j.of("stop_move") and j.of("exit")[0]["exit_price"] < 95.5


def _c15(i, low):
    return Candle(T0 + i * 15 * NS_PER_MIN, low + 1, low + 1, low, low + 1, 1, 0, 0)


def _managed(d=1):
    m = mk()
    m._live = {"d": d, "entry": 100.0, "S": 4.0, "target": 120.0, "ts": 0, "be": False, "seen": set(), "n15": 0}
    m.c15 = [_c15(i, lo) for i, lo in enumerate([99, 98, 97, 98, 99, 103, 104])]  # swing low 97 already known
    return m


def test_trail_moves_to_2_ticks_beyond_each_new_swing_and_only_tightens():
    m, px = _managed(), pr(0, 104.5)
    assert m.manage(pr(0, 103.9), Order("long", 1, 96.0, 120.0)) is None  # under +1R
    assert m.manage(px, Order("long", 1, 96.0, 120.0)) == 100.0  # +1R: breakeven
    stop = 100.0
    for i, lo in ((7, 102), (8, 105)):
        m.c15.append(_c15(i, lo))
        assert m.manage(px, Order("long", 1, stop, 120.0)) is None  # swing 102 not confirmed yet
    m.c15.append(_c15(9, 106))  # confirms the swing low 102
    assert m.manage(px, Order("long", 1, stop, 120.0)) == 101.5
    stop = 101.5
    for i, lo in ((10, 100), (11, 107), (12, 108)):  # a lower swing low (100): would loosen
        m.c15.append(_c15(i, lo))
        assert m.manage(px, Order("long", 1, stop, 120.0)) is None
    for i, lo in ((13, 104.5), (14, 109), (15, 110)):  # swing 104.5 -> stop 104.0, but price is 104.5 -> allowed
        m.c15.append(_c15(i, lo))
    assert m.manage(px, Order("long", 1, stop, 120.0)) == 104.0
    for i, lo in ((16, 105), (17, 111), (18, 112)):  # swing 105 -> stop 104.5 = price: not placed
        m.c15.append(_c15(i, lo))
    assert m.manage(px, Order("long", 1, 104.0, 120.0)) is None


def test_trail_for_a_short_mirrors():
    m = mk()
    hi = lambda i, h: Candle(T0 + i * 15 * NS_PER_MIN, h - 1, h, h - 1, h - 1, 1, 0, 0)
    m._live = {"d": -1, "entry": 100.0, "S": 4.0, "target": 80.0, "ts": 0, "be": False, "seen": set(), "n15": 0}
    m.c15 = [hi(i, h) for i, h in enumerate([101, 102, 103, 102, 101, 97, 96])]
    assert m.manage(pr(0, 95.5), Order("short", 1, 104.0, 80.0)) == 100.0
    for i, h in ((7, 98), (8, 95), (9, 94)):  # swing high 98 confirmed -> stop 98.5
        m.c15.append(hi(i, h))
    assert m.manage(pr(0, 95.5), Order("short", 1, 100.0, 80.0)) == 98.5


# ---- retest entry ---------------------------------------------------------------------------------------------------

def test_retest_rests_a_limit_at_half_the_trigger_candle_when_no_fvg():
    e, j = engine(v3_c_min=-1.0, v3_entry="retest")
    play_engine(e, open_prints() + [pr(6, 111), pr(7, 105.0)])
    (sig,) = j.of("signal")
    assert sig["price"] == 105.5 and sig["stop"] == 95.5 and sig["target"] == 125.5  # S = 10 from the limit; 2R
    (en,) = j.of("entry")
    assert en["price"] == 105.5 and en["ts_ns"] == T0 + 7 * NS_PER_MIN  # a print through the limit fills at the limit


def test_retest_limit_is_the_fvg_ce():
    cs = [_c(i, o, h, l, c, 100, 100) for i, (o, h, l, c) in enumerate(
        [(100, 101, 100, 101), (101, 103, 101, 103), (103, 105, 103, 105)])]
    m = mk(v3_entry="retest")
    m.c5, m._trig = cs, cs[-1]
    assert m._limit(1, "long") == 102.0  # FVG 101-103
    short = [_c(i, 200 - o, 200 - l, 200 - h, 200 - c, 100, 100) for i, (o, h, l, c) in enumerate(
        [(100, 101, 100, 101), (101, 103, 101, 103), (103, 105, 103, 105)])]
    m.c5, m._trig = short, short[-1]
    assert m._limit(-1, "short") == 98.0


def test_retest_cancelled_after_30_minutes():
    e, j = engine(v3_c_min=-1.0, v3_entry="retest")
    play_engine(e, open_prints() + [pr(6, 111), pr(34, 111)])  # trigger at 09:35, 09:35 + 30 min = 10:05
    assert not j.of("cancel")
    play_engine(e, [pr(36, 111)])
    assert [c["reason"] for c in j.of("cancel")] == ["timeout"] and not j.of("entry")


def test_retest_cancelled_when_price_reaches_the_target_first():
    e, j = engine(v3_c_min=-1.0, v3_entry="retest")
    play_engine(e, open_prints() + [pr(6, 125.0)])
    assert not j.of("cancel")  # 125.5 not reached
    play_engine(e, [pr(7, 125.5), pr(8, 105.0)])  # the print AT the target pulls it; the later dip can't fill it
    assert [c["reason"] for c in j.of("cancel")] == ["target_first"] and not j.of("entry")


def test_timeout_wins_over_a_fill_on_the_same_print():
    e, j = engine(v3_c_min=-1.0, v3_entry="retest")
    play_engine(e, open_prints() + [pr(36, 105.0)])  # a real order is pulled at 30 min, before this print
    assert [c["reason"] for c in j.of("cancel")] == ["timeout"] and not j.of("entry")


# ---- config and summary ---------------------------------------------------------------------------------------------

@pytest.mark.parametrize("name,c_min,w,entry,htf", [
    ("v3_base", 0.30, [0.40, 0.35, 0.25], "market", False),
    ("v3_strict", 0.50, [0.40, 0.35, 0.25], "market", False),
    ("v3_htf", 0.30, [0.40, 0.35, 0.25], "market", True),
    ("v3_retest", 0.30, [0.40, 0.35, 0.25], "retest", False),
    ("v3_premarket", 0.30, [0.60, 0.25, 0.15], "market", False),
])
def test_presets_are_the_section_12_table(name, c_min, w, entry, htf):
    c = analysis.model_config(name)
    s = c.strategy
    assert (s.setup, s.flip_seed, s.killzones, s.model) == ("v3", "overnight", "ampm", name)
    assert (s.v3_c_min, s.v3_w, s.v3_entry, s.v3_htf) == (c_min, w, entry, htf)
    assert (c.risk.max_loss_per_trade, c.risk.max_trades_per_day, c.risk.max_daily_loss) == (150, 2, 800)
    assert str(c.flatten) == "15:55:00" and c.account.start_balance == 3000


@pytest.mark.parametrize("bad", [{"v3_entry": "limit"}, {"v3_w": [0.5, 0.5]}, {"v3_w": [0.5, -0.1, 0.5]},
                                 {"v3_c_min": 2}, {"v3_htf": "yes"}])
def test_bad_v3_settings_are_rejected(bad):
    with pytest.raises(ValueError):
        cfg(**bad)


def test_the_engine_runs_v3_and_the_trigger_is_journalled_as_a_phase():
    e, j = engine(v3_c_min=-1.0)
    play_engine(e, open_prints())
    names = [p["name"] for p in j.of("phase")]
    assert names[:2] == ["seed", "v3"] and j.of("entry")[0]["strategy"] == "v3" and "C" in j.of("entry")[0]


def test_verdict_pass_rules_and_the_small_sample_flag():
    rows = lambda *p: [{"pnl": x} for x in p]
    t = analysis.v3_verdict(rows(300, -100), [{"type": "x"}])
    assert "PASS" in t and "too few to trust yet" in t  # win rate 50% is irrelevant; PF 3
    assert "FAIL" in analysis.v3_verdict(rows(100, -100), [])  # expectancy 0
    assert "FAIL" in analysis.v3_verdict(rows(120, -100), [])  # PF 1.2 < 1.3
    assert "FAIL" in analysis.v3_verdict(rows(500, -100), [{"type": "blown", "date": "2026-03-04"}])
    big = analysis.v3_verdict(rows(*([400] + [-20] * 14)), [])  # 15 trades, 1 win in 15: still passes, no flag
    assert "PASS" in big and "too few" not in big
    assert "FAIL" in analysis.v3_verdict([], []) and "too few" in analysis.v3_verdict([], [])


def test_c_hi_stamps_size_on_the_plan_only_at_or_above_it():
    log, _ = play2(mk(v3_c_min=-1.0), open_prints())
    c = _trigger_event(log)["C"]
    for c_hi, hi in ((c, True), (c + 1e-3, False), ("off", False)):
        _, (p,) = play2(mk(v3_c_min=-1.0, v3_c_hi=c_hi, v3_hi_mult=2.0, v3_hi_mode="qty"), open_prints())
        assert ("size_mult" in p.ctx) is hi
        if hi:
            assert (p.ctx["size_mult"], p.ctx["size_mode"]) == (2.0, "qty")


# ---- high-C sizing end to end ------------------------------------------------------------------------------------

def test_high_c_plan_enters_with_scaled_qty_and_journals_size_mult():
    base, jb = engine(v3_c_min=-1.0)
    play_engine(base, open_prints() + [pr(6, 111)])
    e, j = engine(v3_c_min=-1.0, v3_c_hi=-1.0, v3_hi_mult=2.0, v3_hi_mode="qty")
    play_engine(e, open_prints() + [pr(6, 111)])
    (b1,), (en,) = jb.of("entry"), j.of("entry")
    assert en["qty"] == 2 * b1["qty"] and en["size_mult"] == 2.0 and j.of("signal")[0]["size_mult"] == 2.0
    assert "size_mult" not in b1 and "size_mode" not in en


def test_ladder_partial_closes_a_contract_only_with_qty_mode_doubling():
    def run(**strategy):
        e, j = engine(v3_c_min=-1.0, exit_mode="ladder", **strategy)
        play_engine(e, open_prints() + [pr(6, 125), pr(7, 128)])
        return j.of("entry")[0]["qty"], j.of("partial")[0]["qty"]
    assert run() == (1, 0)  # default risk: one contract, so the ladder only locks the stop
    assert run(v3_c_hi=-1.0, v3_hi_mult=2.0, v3_hi_mode="qty") == (2, 1)


# ---- v3_stop_tf / v3_limit_frac / trail_r ---------------------------------------------------------------------------

def _vee(pivot, n):
    """5m candles with one confirmed swing low at `pivot` (n higher lows each side)."""
    lows = [pivot + 5 + (n - i) for i in range(n)] + [pivot] + [pivot + 5 + i for i in range(1, n + 1)]
    return [Candle(T0 + i * 5 * NS_PER_MIN, lo + 1, lo + 1, lo, lo + 1, 1, 0, 0) for i, lo in enumerate(lows)]


def test_5m_stop_uses_the_5m_swing_and_falls_back_to_15m():
    m5, m15 = mk(v3_stop_tf="5m"), mk()
    n = m5.cfg.swing_n
    for m in (m5, m15):
        m.c15 = _managed().c15  # swing low 97 on 15m
    sw = v3.swings(m5.c15, n)
    old = m15._stop(1, 100.0, sw)
    assert m5._stop(1, 100.0, sw) == old and m5._stop_src == "15m"  # no 5m swing yet: the 15m rule
    m5.c5 = _vee(90.0, n)
    S = m5._stop(1, 100.0, sw)
    assert m5._stop_src == "5m" and S == 100.0 - (90.0 - 2 * 0.25) and S != old  # 2 ticks under the 5m swing
    assert m15._stop(1, 100.0, sw) == old and m15._stop_src == "15m"  # default never reads c5


@pytest.mark.parametrize("d,frac,want", [(1, 0.5, 102.0), (1, 1.0, 101.0), (1, 0.0, 103.0),
                                         (-1, 0.5, 98.0), (-1, 1.0, 99.0), (-1, 0.0, 97.0)])
def test_limit_frac_runs_from_the_near_edge_to_the_far_edge(d, frac, want):
    base = [(100, 101, 100, 101), (101, 103, 101, 103), (103, 105, 103, 105)]  # FVG 101-103
    cs = [_c(i, o if d == 1 else 200 - o, h if d == 1 else 200 - l, l if d == 1 else 200 - h,
             c if d == 1 else 200 - c, 100, 100) for i, (o, h, l, c) in enumerate(base)]
    m = mk(v3_entry="retest", v3_limit_frac=frac)
    m.c5, m._trig = cs, cs[-1]
    assert m._limit(d, "long" if d == 1 else "short") == want


def test_limit_frac_applies_to_the_trigger_candle_when_there_is_no_fvg():
    c = _c(0, 100, 110, 100, 105, 1, 1)
    m = mk(v3_entry="retest", v3_limit_frac=1.0)
    m.c5, m._trig = [c], c
    assert m._limit(1, "long") == 100.0 and m._limit(-1, "short") == 110.0


def _ladder(d=1, **kw):
    m = mk(exit_mode="ladder", **kw)
    m._live = {"d": d, "entry": 100.0, "S": 4.0, "target": 100 + d * 40.0, "ts": 0, "part": False}
    return m


def test_trail_r_moves_only_after_the_threshold_and_only_tightens():
    m = _ladder(trail_r_after=1.0, trail_r_dist=0.5)  # S = 4: arms at 104, sits 2 behind the best
    pos = lambda stop: Order("long", 1, stop, 140.0)
    assert m.manage(pr(0, 103.75), pos(96.0)) is None
    assert m.manage(pr(0, 106.0), pos(96.0)) == 104.0
    assert m.move_reason == "trail_r"
    assert m.manage(pr(0, 105.0), pos(104.0)) is None  # best stays 106: no loosening
    assert m.manage(pr(0, 108.3), pos(104.0)) == 106.25  # 106.3 snapped away from price
    assert m.manage(pr(0, 107.0), pos(106.25)) is None


def test_trail_r_short_mirrors_and_is_off_by_default():
    m = _ladder(-1, trail_r_after=1.0, trail_r_dist=1.0)
    assert m.manage(pr(0, 93.0), Order("short", 1, 104.0, 60.0)) == 97.0
    off = _ladder()
    assert off.manage(pr(0, 120.0), Order("long", 1, 96.0, 140.0)) is None


def test_zone_stop_sits_just_beyond_the_far_edge():
    c = _c(0, 100, 110, 100, 105, 1, 1)  # no FVG: the trigger candle 100-110 is the zone
    m = mk(v3_stop_tf="zone")
    m.c5, m._trig = [c], c
    sw = v3.swings(_managed().c15, m.cfg.swing_n)
    assert m._stop(1, 105.0, sw) == 105.0 - (100.0 - 2 * 0.25) and m._stop_src == "zone"
    assert m._stop(-1, 105.0, sw) == (110.0 + 2 * 0.25) - 105.0
    assert m._stop(1, 99.0, sw) != 99.0 - 99.5 and m._stop_src == "15m"  # entry below the zone: falls back to 15m
