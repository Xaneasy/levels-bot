"""Market Maker Model tests (STRATEGY.md section 4). All sequences and 1H bars are HAND-BUILT, not market
data, except test_real_day_* which replays the 2026-03-10 ES fixture.

Long scenario (1H consolidation range 100-120, 5m candles from 09:30, 15m = three 5m candles), mirrored for short
with p -> 220 - p: 15m swing high 106 (c7) -> c12 pierces to 99.5 -> c13 reclaims above 100 on buy flow -> c14-c16
displace up (closing above 106 at c16) and leave the FVG 100.8-103 (CE 101.9, limit 101.75: snapped toward the
better price) -> stop 99.0 (2 ticks below the sweep) -> target 120 = range high (RR 6.6). Every print has the
aggressor side of the trade direction (buy for long, sell for short) unless a test says otherwise.
"""

from datetime import date
from pathlib import Path

import pandas as pd
import pytest

from levels_bot import bias as bias_mod
from levels_bot import mmm as mmm_mod
from levels_bot.broker import SimBroker
from levels_bot.config import load_config
from levels_bot.data import load
from levels_bot.engine import Engine, run
from levels_bot.ict import mss
from levels_bot.feed import HistoricalFeed
from levels_bot.mmm import MMM, ce_limit, consolidation_range, kill_zone
from levels_bot.sessions import ET
from levels_bot.types import ListFeed, Trade

from test_engine import FakeJournal, at

DAY = date(2026, 3, 4)
FIX = Path(__file__).parent / "fixtures"
LONG = [  # (open, high, low, close)
    (103, 104, 102.5, 103.5), (103.5, 104.5, 103, 104), (104, 105, 103.5, 104.5),
    (104.5, 105, 103.5, 104), (104, 104.5, 103, 103.5), (103.5, 104, 102.5, 103),
    (103, 104, 102.5, 103.5), (103.5, 106, 103, 105), (105, 105.5, 104, 104.5),
    (104.5, 105, 103, 103.5), (103.5, 104, 101.5, 102), (102, 102.5, 100.5, 101),
    (101, 101.5, 99.5, 99.8), (99.8, 100.8, 99.6, 100.5),
    (100.5, 103, 100.5, 103), (103, 105.5, 103, 105.5), (105.5, 108, 105.5, 108),
]  # c12 pierces, c13 reclaims, c14-c16 displace; g2 (c6-c8) holds the 15m swing high 106


RR = (120 - 101.75) / (101.75 - 99)


def mirror_rows(rows):
    return [(220 - o, 220 - l, 220 - h, 220 - c) for o, h, l, c in rows]


def bars_1h(extra=(), mirror=False):
    """Hourly bars 03-03 18:00 .. 03-04 15:00, all (high 120, low 100); `extra` = (ET time, hi, lo) overrides."""
    rows = {t: (120, 100) for t in pd.date_range("2026-03-03 18:00", "2026-03-04 15:00", freq="h", tz=ET)}
    rows.update({pd.Timestamp(t, tz=ET): (h, lo) for t, h, lo in extra})
    idx = pd.DatetimeIndex(list(rows)).tz_convert("UTC")
    hi = [220 - lo if mirror else h for h, lo in rows.values()]
    lo = [220 - h if mirror else lo for h, lo in rows.values()]
    return pd.DataFrame({"open": lo, "high": hi, "low": lo, "close": hi, "volume": 1}, index=idx).sort_index()


def cfg(**strategy):
    return load_config(None, {"strategy": strategy}).strategy


def mk(side="long", bars=None, **strategy):
    m = MMM(cfg(**strategy), 0.25, bars_1h(mirror=side == "short") if bars is None else bars)
    m.state, m.side, m.risk_mult = "range", side, 1.0  # bias is tested separately
    return m


def drive(m, rows, start=(9, 30), tail=None, agg="B", qty=None):
    """Feed candle rows as 4 prints each (o, l, h, c), then one print in the next bucket to close the last.

    `agg`: aggressor sides of the 4 prints, for all candles or a per-candle list (cycled; "B"/"A" are swapped
    for a short so the same string means "with the trade"). The closing print is "N".
    """
    log, base = [], start[0] * 60 + start[1]
    flip = str.maketrans("BA", "AB") if m.side == "short" else {}
    for n, (o, h, l, c) in enumerate(rows):
        sides = (agg[n] if isinstance(agg, list) else agg).translate(flip)
        for k, p in enumerate((o, l, h, c)):
            t = base + 5 * n
            m.on_trade(Trade(at(t // 60, t % 60, k * 10), p, (qty or {}).get(n, (1,) * 4)[k], sides[k % len(sides)]), DAY, log.append)
    t = base + 5 * len(rows)
    trig = Trade(at(t // 60, t % 60), rows[-1][3] if tail is None else tail, 1, "N")
    m.on_trade(trig, DAY, log.append)
    return log, trig


def names(log):
    return [e["name"] for e in log]


def scen(side):
    return (LONG if side == "long" else mirror_rows(LONG)), (lambda p: p if side == "long" else 220 - p)


def test_range_is_the_1h_consolidation_and_is_journalled():
    m = mk()
    log, _ = drive(m, LONG[:1])
    (r,) = log
    assert (r["name"], r["high"], r["low"]) == ("range", 120, 100) and "kind" not in r


def test_consolidation_range_tight_vs_wide():
    def df(ranges):
        idx = pd.date_range("2026-03-04 00:00", periods=len(ranges), freq="h", tz=ET).tz_convert("UTC")
        return pd.DataFrame({"high": [100 + r for r in ranges], "low": 100, "open": 100, "close": 100, "volume": 1}, index=idx)

    now = pd.Timestamp("2026-03-04 09:30", tz=ET)
    c = cfg()
    assert consolidation_range(df([5] * 6 + [2, 2, 2]), now, c) == (102, 100)  # avg ~4, range 2 <= 1.5 x avg
    assert consolidation_range(df([2] * 6 + [5, 5, 5]), now, c) is None  # range 5 > 1.5 x avg(2..5)
    assert consolidation_range(df([2, 2]), now, c) is None  # fewer than 3 bars


@pytest.mark.parametrize("side", ["long", "short"])
def test_sweep_then_full_plan(side):
    rows, f = scen(side)
    m = mk(side)
    log, trig = drive(m, rows)
    assert names(log) == ["range", "sweep", "mss", "entry", "target"]
    sweep = log[1]
    assert sweep["extreme"] == f(99.5) and sweep["level"] == f(100)
    p = m.plan
    assert (p.side, p.limit, p.stop, p.target) == (side, f(101.75), f(99), f(120))
    assert p.ctx["zone"] == "fvg" and p.ctx["rr"] == pytest.approx(RR) and m.state == "armed"
    assert log[-1]["rr"] == pytest.approx(RR) and log[2]["ts_ns"] == trig.ts_ns


@pytest.mark.parametrize("side", ["long", "short"])
def test_ob_zone_entry(side):
    rows, f = scen(side)
    m = mk(side, zone="ob")
    drive(m, rows)
    # OB = c12 (last down candle before the run: low 99.5, high 101.5); CE 100.5
    assert m.plan.limit == f(100.5) and m.plan.ctx["zone"] == "ob"


@pytest.mark.parametrize("side", ["long", "short"])
def test_pierce_outside_any_kill_zone_is_off(side):
    rows, _ = scen(side)
    m = mk(side)
    log, _ = drive(m, rows[:13], start=(10, 0))  # c12 starts 11:00: between the zones
    assert names(log) == ["range", "sweep_failed"] and log[-1]["reason"] == "killzone" and m.state == "done"


@pytest.mark.parametrize("side", ["long", "short"])
def test_reclaim_after_kill_zone_end_fails(side):
    rows, _ = scen(side)
    wait = [(99.8, 100, 99.5, 99.8)] * 6  # c12 (pierce, 10:30) .. c17 (10:55) all close below 100
    wait = wait if side == "long" else mirror_rows(wait)
    m = mk(side)
    log, _ = drive(m, rows[:12] + wait + [rows[13]])  # reclaim candle starts 11:00, after the AM zone
    assert names(log) == ["range", "sweep_failed"] and log[-1]["reason"] == "killzone" and m.plan is None


@pytest.mark.parametrize("side", ["long", "short"])
def test_reclaim_needs_flow(side):
    rows, _ = scen(side)
    for sides, ok in (("BBBA", True), ("BBAA", False), ("A", False), ("N", False)):  # ratio 3, 1, 0, 0/0
        agg = ["B"] * 17
        agg[13] = sides
        m = mk(side)
        log, _ = drive(m, rows, agg=agg)
        assert ("sweep" in names(log)) == ok, sides
        if not ok:
            assert log[-1]["name"] == "sweep_failed" and log[-1]["reason"] == "flow" and m.state == "done"


@pytest.mark.parametrize("side", ["long", "short"])
def test_reclaim_flow_threshold_follows_config(side):
    rows, _ = scen(side)
    agg = ["B"] * 17
    agg[13] = "BBBA"  # buy 5 / sell 3 = 1.67: between the two grid thresholds
    qty = {13: (2, 2, 1, 3)}
    m = mk(side, flow_min=1.5)
    drive(m, rows, agg=agg, qty=qty)
    assert m.plan is not None
    m = mk(side, flow_min=2.0)
    log, _ = drive(m, rows, agg=agg, qty=qty)
    assert m.plan is None and log[-1]["name"] == "sweep_failed" and log[-1]["reason"] == "flow"


@pytest.mark.parametrize("side", ["long", "short"])
def test_displacement_flow_threshold_follows_config(side):
    rows, _ = scen(side)
    agg = ["B"] * 14 + ["BBBA"] * 3  # reclaim candle stays one-sided; only the displacement run is mid-ratio
    qty = {n: (2, 2, 1, 3) for n in (14, 15, 16)}  # buy 5 / sell 3 = 1.67 per candle: between 1.5 and 2.0
    m = mk(side, flow_min=1.5)
    log, _ = drive(m, rows, agg=agg, qty=qty)
    assert "mss" in names(log) and m.plan is not None
    m = mk(side, flow_min=2.0)
    log, _ = drive(m, rows, agg=agg, qty=qty)
    assert "mss" not in names(log) and m.plan is None


@pytest.mark.parametrize("side", ["long", "short"])
def test_displacement_without_flow_no_plan(side):
    rows, _ = scen(side)
    agg = ["B"] * 17
    agg[14:] = ["BBAA"] * 3  # strong bodies and an FVG, but buyers only match sellers (ratio 1.0)
    m = mk(side)
    log, _ = drive(m, rows, agg=agg)
    assert names(log) == ["range", "sweep"] and m.plan is None and m.state == "mss"


def test_two_candle_run_no_plan():
    m = mk()
    log, _ = drive(m, LONG[:16])
    assert names(log) == ["range", "sweep"] and m.plan is None


def _high_15m_rows(last_close):
    """15m swing high 108 (c7) while a lower 5m swing high 105 (c10) sits between it and the displacement."""
    rows = list(LONG)
    rows[7], rows[8], rows[9], rows[10] = (103.5, 108, 103, 105), (105, 104.5, 104, 104.2), (104.2, 104.6, 103, 103.5), (103.5, 105, 101.5, 102)
    rows[16] = (105.5, last_close, 105.5, last_close)
    return rows


def test_mss_uses_15m_swings_not_5m():
    # c15 closes 105.5, above the 5m swing (105) but not the 15m swing (108): not an MSS
    m = mk()
    log, _ = drive(m, _high_15m_rows(108))  # c16 closes exactly at the 15m swing: still no break
    assert names(log) == ["range", "sweep"] and m.plan is None and m.state == "mss"
    m = mk()
    drive(m, _high_15m_rows(108.5))
    assert m.plan is not None


def test_mss_ignores_15m_swings_not_yet_confirmed_at_the_break():
    # H1 = 106 (g2) is the swing in force when c22 closes 107. H2 = 107.5 (g5, c15's spike) only becomes a swing
    # when g7 (c21-c23) closes, AFTER c22. Judged with hindsight c22 would not break H2; judged live it breaks H1.
    rows = list(LONG[:14]) + [
        (100.5, 101, 100.3, 100.6), (100.6, 107.5, 100.6, 104), (104, 104.5, 102, 102.5), (102.5, 103, 101.5, 102),  # c14-c17
        (102, 103, 101.5, 102), (102, 102.5, 101, 101.5), (101.5, 101.5, 100.8, 101),  # c18-c20 (g6)
        (101, 103, 101, 103), (103, 107.1, 103, 107), (106.8, 107.4, 106.8, 107.4)]  # c21-c23: run, c22 is the break
    m = mk(am_end="12:00", mss_window_minutes=90)
    log, _ = drive(m, rows)
    assert names(log) == ["range", "sweep", "mss", "entry", "target"] and m.plan is not None
    assert not mss(m.candles, 22, "long", m.cfg.swing_n, m.candles15)  # hindsight: H2 is the swing, c22 is below it
    assert m._mss15(22) and not any(m._mss15(k) for k in (21, 23))  # c22 only; c23 closes below H2


def test_mss_after_window_times_out():
    m = mk(mss_window_minutes=10)  # displacement completes 15 minutes after the pierce
    log, _ = drive(m, LONG)
    assert names(log)[-1] == "mss_timeout" and m.plan is None


def test_rr_below_min_skips():
    m = mk(min_rr=7.0)  # RR is 6.6
    log, _ = drive(m, LONG)
    assert log[-1]["name"] == "skip" and log[-1]["reason"] == "rr" and m.plan is None


def test_entry_not_in_discount_skips():
    rows = list(LONG)
    rows[12] = (101, 101.5, 90, 99.8)  # deep sweep: sweep-to-high midpoint is 99, CE 101.9 is above it
    log, _ = drive(mk(), rows)
    assert log[-1]["reason"] == "not_in_discount"


@pytest.mark.parametrize("side", ["long", "short"])
def test_4h_session_target_is_nearest_completed_high(side):
    # today's 4H bins (ET): 18-22 high 108, 22-02 high 112, 02-06 and 06-10 high 120 (10-14 is still open at the MSS)
    extra = [(f"2026-03-03 {h}:00", 108, 101) for h in (18, 19, 20, 21)] + [
        (f"2026-03-0{d} {h:02d}:00", 112, 101) for d, h in ((3, 22), (3, 23), (4, 0), (4, 1))]
    rows, f = scen(side)
    m = mk(side, bars_1h(extra, mirror=side == "short"), target="4h_session", min_rr=1.0)
    log, _ = drive(m, rows)
    assert m.plan.target == f(108) and log[-1]["target_kind"] == "4h_session"


def _session_bars():
    rows = [("2026-03-03 10:00", 130, 90),  # previous session (trading day 03-03): its high/low are the fallback
            ("2026-03-03 19:00", 108, 101), ("2026-03-03 23:00", 112, 101), ("2026-03-04 03:00", 110, 95)]
    idx = pd.DatetimeIndex([pd.Timestamp(t, tz=ET) for t, *_ in rows]).tz_convert("UTC")
    return pd.DataFrame({"open": 100, "high": [r[1] for r in rows], "low": [r[2] for r in rows], "close": 100, "volume": 1}, index=idx)


@pytest.mark.parametrize("side, entry, want", [
    ("long", 103, 108), ("long", 111, 112),  # nearest completed 4H high above the entry
    ("long", 120, 130),  # none above among today's bars -> previous session high
    ("short", 100, 95), ("short", 94, 90),  # same, mirrored
])
def test_target_4h_session_nearest_then_previous_session(side, entry, want):
    now = pd.Timestamp("2026-03-04 10:15", tz=ET)
    assert mmm_mod.target_4h_session(_session_bars(), now, side, entry) == want


def test_target_4h_session_ignores_the_open_bin_and_prior_session_bars():
    b, now = _session_bars(), pd.Timestamp("2026-03-04 09:55", tz=ET)
    assert mmm_mod.target_4h_session(b, pd.Timestamp("2026-03-03 19:30", tz=ET), "long", 103) == 130  # 18-22 still open
    assert mmm_mod.target_4h_session(b, now, "long", 125) == 130  # 03-03 10:00 bin (high 130) is not "today"


@pytest.mark.parametrize("side, entry", [("long", 140), ("short", 85)])
def test_4h_session_target_beyond_neither_is_no_trade(side, entry):
    m = mk(side, bars=_session_bars(), target="4h_session")
    m._range = (120, 100)
    assert m._pick_target(entry, Trade(at(10, 15), 100, 1, "N"), DAY) is None  # prior session 130/90 is not beyond


def test_4h_session_no_target_skips_the_plan():
    b = bars_1h()
    b["high"] = b["high"].clip(upper=101)  # every completed 4H high and the prior session sit below the 101.75 entry
    m = mk(bars=b, target="4h_session", min_rr=1.0)
    log, _ = drive(m, LONG)
    assert log[-1]["reason"] == "no_target" and m.plan is None


def test_ce_limit_snaps_half_ticks_toward_better_price():
    # regression: round() went half-to-even, so 100.125 -> 100.0 but 100.375 -> 100.5
    assert [ce_limit(x, 0.25, 1) for x in (100.125, 100.375, 100.25)] == [100.0, 100.25, 100.25]
    assert [ce_limit(x, 0.25, -1) for x in (100.125, 100.375, 100.25)] == [100.25, 100.5, 100.25]


def test_kill_zones():
    am, pm = cfg(killzones="am"), cfg(killzones="ampm")
    from datetime import time
    assert kill_zone(am, time(9, 30)) and kill_zone(am, time(10, 59)) and not kill_zone(am, time(11, 0))
    assert not kill_zone(am, time(14, 0)) and kill_zone(pm, time(14, 0)) and not kill_zone(pm, time(15, 30))


def test_mss_outside_kill_zone_is_no_trade_and_pm_needs_ampm():
    # start 09:45: pierce 10:45 and reclaim 10:50 are inside AM, but the MSS candle (11:00-11:05) is not
    m = mk(killzones="ampm")
    log, _ = drive(m, LONG, start=(9, 45))
    assert log[-1]["skip"] == "outside_killzone" and m.plan is None
    # a pierce in the PM zone only counts when PM is enabled
    m = mk(killzones="am")
    log, _ = drive(m, LONG, start=(13, 30))
    assert names(log)[-1] == "sweep_failed" and m.plan is None
    m = mk(killzones="ampm")
    drive(m, LONG, start=(13, 30))
    assert m.plan is not None and m._kz_end.hour == 15 and m._kz_end.minute == 30


@pytest.mark.parametrize("side", ["long", "short"])
def test_cancel_reasons_and_quiet_otherwise(side):
    rows, f = scen(side)
    for want, t, price in ((None, at(10, 56), 105), ("target_hit", at(10, 56), 120.25),
                           ("sweep_broken", at(10, 56), 99.25), ("killzone_end", at(11, 0, 1), 105)):
        m = mk(side)
        drive(m, rows)
        assert m.cancel_reason(Trade(t, f(price), 1, "N")) == want


@pytest.mark.parametrize("side", ["long", "short"])
def test_cancel_zone_invalidated(side):
    rows, f = scen(side)
    m = mk(side)
    drive(m, rows)
    # the next 5m candle closes beyond the far edge of the FVG (100.8): below for long, above for short
    for k, p in enumerate((f(104), f(100.5), f(100.5))):
        m.on_trade(Trade(at(10, 55, 10 + k), p, 1, "N"), DAY, lambda e: None)
    m.on_trade(Trade(at(11, 0), f(105), 1, "N"), DAY, lambda e: None)
    assert m.cancel_reason(Trade(at(11, 0, 1), f(105), 1, "N")) == "zone_invalidated"


def test_bias_gate_and_risk_mult(monkeypatch):
    out = {}
    for score, bias_min in ((1, 2), (3, 4), (2, 2), (-3, 2), (-4, 4), (5, 4)):
        monkeypatch.setattr(bias_mod, "daily_bias", lambda *a, s=score, **k: (s, {}))
        m = MMM(cfg(bias_min=bias_min), 0.25, bars_1h())
        log = []
        m.on_trade(Trade(at(9, 30), 103, 1, "N"), DAY, log.append)
        out[(score, bias_min)] = (m.side, m.risk_mult, m.state)
        assert names(log) == ["bias"] and log[0]["score"] == score
    assert out == {(1, 2): (None, 0.0, "done"), (3, 4): (None, 0.0, "done"), (2, 2): ("long", 0.5, "range"),
                   (-3, 2): ("short", 0.5, "range"), (-4, 4): ("short", 1.0, "range"), (5, 4): ("long", 1.0, "range")}


def test_bias_memo_matches_uncached_and_is_per_day():
    from datetime import timedelta
    bars, memo, logs = bars_1h(), {}, []
    for d in (DAY, DAY - timedelta(days=1)):
        cached = MMM(cfg(), 0.25, bars, memo=memo)
        plain = MMM(cfg(), 0.25, bars)
        for m in (cached, plain):
            m._bias(Trade(at(9, 30), 100, 1, "N"), d, logs.append)
        assert logs[-2]["score"] == logs[-1]["score"] and logs[-2]["factors"] == logs[-1]["factors"]
    assert len(memo) == 2  # one entry per day, never shared across days


def test_no_bars_means_no_trade():
    m = MMM(cfg(), 0.25, None)
    m.on_trade(Trade(at(9, 30), 103, 1, "N"), DAY, lambda e: None)
    assert m.state == "done" and m.side is None


def test_bad_strategy_option_rejected():
    with pytest.raises(ValueError, match="strategy.zone"):
        cfg(zone="breaker")


# -- through the Engine (real SimBroker) ------------------------------------------------------------

def engine(score=4, rows=LONG, **strategy):
    c = load_config(None, {"strategy": strategy})
    i, j = c.instrument, FakeJournal()
    return Engine(c, SimBroker(i.tick_size, i.point_value, 1, i.commission_per_side), j, bars_1h()), j


def prints(rows, start=(9, 30)):
    base, out = start[0] * 60 + start[1], []
    for n, (o, h, l, c) in enumerate(rows):
        for k, p in enumerate((o, l, h, c)):
            t = base + 5 * n
            out.append(Trade(at(t // 60, t % 60, k * 10), p, 1, "B"))
    return out


@pytest.fixture
def bias(monkeypatch):
    def set_(score):
        monkeypatch.setattr(bias_mod, "daily_bias", lambda *a, **k: (score, {}))
    return set_


def test_engine_places_limit_with_context_and_half_risk(bias):
    qty = {}
    for score in (4, 2):
        bias(score)
        e, j = engine()
        for t in prints(LONG) + [Trade(at(10, 55), 110.5, 1, "N")]:
            e.on_trade(t)
        assert e.broker.pending.limit == 101.75
        (sig,) = j.of("signal")
        assert sig["taken"] and sig["zone"] == "fvg" and sig["sweep_extreme"] == 99.5 and sig["rr"] == pytest.approx(RR)
        qty[score] = e.broker.pending.qty
        assert [p["name"] for p in j.of("phase")] == ["bias", "range", "sweep", "mss", "entry", "target"]
    assert qty[2] == qty[4] // 2 and qty[4] > 0


def test_engine_fill_then_no_second_setup_today(bias):
    bias(4)
    e, j = engine()
    for t in prints(LONG) + [Trade(at(10, 55), 110.5, 1, "N"), Trade(at(10, 56), 101.5, 1, "N")]:
        e.on_trade(t)
    (entry,) = j.of("entry")
    assert entry["price"] == 101.75 and entry["zone"] == "fvg" and e.broker.position is not None


@pytest.mark.parametrize("print_, reason", [
    (Trade(at(10, 56), 120.25, 1, "N"), "target_hit"),
    (Trade(at(11, 0, 1), 106.0, 1, "N"), "killzone_end"),
    (Trade(at(11, 0, 1), 101.5, 1, "N"), "killzone_end"),  # regression: first print past kz_end trades through the limit
])
def test_engine_cancels_resting_limit(bias, print_, reason):
    bias(4)
    e, j = engine()
    for t in prints(LONG) + [Trade(at(10, 55), 110.5, 1, "N"), print_]:
        e.on_trade(t)
    (c,) = j.of("cancel")
    assert c["reason"] == reason and e.broker.pending is None and not j.of("entry")


# -- real data ----------------------------------------------------------------------------------

def real_day(monkeypatch=None, score=None):
    df = load(FIX / "es_ohlcv-1h_2026-01-05_2026-03-11.dbn.zst").to_df()
    if "instrument_id" in df:
        df = df[df["instrument_id"] == df["instrument_id"].value_counts().idxmax()]
    df = df.tz_convert("UTC") if df.index.tz else df.tz_localize("UTC")
    if score is not None:
        monkeypatch.setattr(bias_mod, "daily_bias", lambda *a, **k: (score, {}))
    c = load_config(None, {"symbol": "ES"})
    i, j = c.instrument, FakeJournal()
    e = Engine(c, SimBroker(i.tick_size, i.point_value, 1, i.commission_per_side), j, df)
    run(HistoricalFeed(FIX / "es_trades_2026-03-10_0930-1030.dbn.zst"), e)
    return j


def test_real_day_bias_blocks_trading():
    # 2026-03-10: the 5-point score is +1 (weekly structure -1, weekly P/D +1, flow -1, liquidity +1, close +1)
    j = real_day()
    (b,) = j.events
    assert (b["name"], b["score"], b["side"]) == ("bias", 1, None)


@pytest.mark.parametrize("score, side", [(4, "long"), (-4, "short")])
def test_real_day_forced_bias_has_no_consolidation_range(monkeypatch, score, side):
    # Bias is forced (labelled). The real 1H bars before 09:30-10:30 are not a tight sideways range (last 3 bars
    # wider than 1.5x the average), so no range forms, nothing can be swept and only the bias event fires.
    j = real_day(monkeypatch, score)
    assert [e["name"] for e in j.events] == ["bias"]
    assert j.events[0]["side"] == side
