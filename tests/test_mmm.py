"""Market Maker Model tests (STRATEGY.md section 4). All sequences and 1H bars are HAND-BUILT, not market
data, except test_real_day_* which replays the 2026-03-10 ES fixture.

Long scenario (overnight range 100-120, 5m candles from 09:30), mirrored for short with p -> 220 - p:
swing high 105 (c2) -> c5 sweeps 99.5 and closes back above 100 -> c6-c8 displace up, leaving the FVG
102-103.8 (CE 102.9, limit 102.75: snapped toward the better price) -> stop 99.0 (2 ticks below the sweep) -> target 120 = range high (RR 4.6).
"""

from datetime import date
from pathlib import Path

import pandas as pd
import pytest

from levels_bot import mmm as mmm_mod
from levels_bot.broker import SimBroker
from levels_bot.config import load_config
from levels_bot.data import load
from levels_bot.engine import Engine, run
from levels_bot.feed import HistoricalFeed
from levels_bot.mmm import MMM, ce_limit, consolidation_range, kill_zone
from levels_bot.sessions import ET
from levels_bot.types import ListFeed, Trade

from test_engine import FakeJournal, at

DAY = date(2026, 3, 4)
FIX = Path(__file__).parent / "fixtures"
LONG = [  # (open, high, low, close)
    (102.5, 103.5, 102, 103), (103, 104, 102.5, 103.5), (103.5, 105, 103, 104), (104, 104.5, 102, 102.5), (102.5, 103, 101, 101.5),
    (101.5, 102, 99.5, 101), (101, 104, 100.9, 103.9), (103.9, 108, 103.8, 107.8), (107.8, 111, 107.5, 110.8),
]


def mirror_rows(rows):
    return [(220 - o, 220 - l, 220 - h, 220 - c) for o, h, l, c in rows]


def bars_1h(extra=(), mirror=False):
    """Overnight 1H bars: range high 120, low 100; the 09:00 bar must be ignored; `extra` = (ET time, hi, lo)."""
    rows = [("2026-03-04 03:00", 120, 105), ("2026-03-04 08:00", 115, 100), ("2026-03-04 09:00", 999, 1), *extra]
    idx = pd.DatetimeIndex([pd.Timestamp(t, tz=ET) for t, *_ in rows]).tz_convert("UTC")
    hi = [220 - r[2] if mirror else r[1] for r in rows]
    lo = [220 - r[1] if mirror else r[2] for r in rows]
    return pd.DataFrame({"open": lo, "high": hi, "low": lo, "close": hi, "volume": 1}, index=idx).sort_index()


def cfg(**strategy):
    return load_config(None, {"strategy": strategy}).strategy


def mk(side="long", bars=None, **strategy):
    m = MMM(cfg(**strategy), 0.25, bars_1h(mirror=side == "short") if bars is None else bars)
    m.state, m.side, m.risk_mult = "range", side, 1.0  # bias is tested separately
    return m


def drive(m, rows, start=(9, 30), tail=None):
    """Feed candle rows as 4 prints each (o, l, h, c), then one print in the next bucket to close the last."""
    log, base = [], start[0] * 60 + start[1]
    for n, (o, h, l, c) in enumerate(rows):
        for k, p in enumerate((o, l, h, c)):
            t = base + 5 * n
            m.on_trade(Trade(at(t // 60, t % 60, k * 10), p, 1, "N"), DAY, log.append)
    t = base + 5 * len(rows)
    trig = Trade(at(t // 60, t % 60), rows[-1][3] if tail is None else tail, 1, "N")
    m.on_trade(trig, DAY, log.append)
    return log, trig


def names(log):
    return [e["name"] for e in log]


def scen(side):
    return (LONG if side == "long" else mirror_rows(LONG)), (lambda p: p if side == "long" else 220 - p)


def test_overnight_range_ignores_0900_bar_and_is_journalled():
    m = mk()
    log, _ = drive(m, LONG[:1])
    (r,) = log
    assert (r["name"], r["high"], r["low"], r["kind"]) == ("range", 120, 100, "overnight")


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
    assert (p.side, p.limit, p.stop, p.target) == (side, f(102.75), f(99), f(120))
    assert p.ctx["zone"] == "fvg" and p.ctx["rr"] == pytest.approx(4.6) and m.state == "armed"
    assert log[-1]["rr"] == pytest.approx(4.6) and log[2]["ts_ns"] == trig.ts_ns


@pytest.mark.parametrize("side", ["long", "short"])
def test_ob_zone_entry(side):
    rows, f = scen(side)
    m = mk(side, zone="ob")
    drive(m, rows)
    # OB = c5 (last down candle before the run, low 99.5 high 102); CE 100.75
    assert m.plan.limit == f(100.75) and m.plan.ctx["zone"] == "ob"


@pytest.mark.parametrize("side", ["long", "short"])
def test_sweep_without_reclaim_is_off(side):
    rows, _ = scen(side)
    down = [(101.5, 102, 99.5, 99.8)] * 5  # pierces and keeps closing below 100 for more than 15 minutes
    rows = (rows[:5] + (down if side == "long" else mirror_rows(down)))
    m = mk(side)
    log, _ = drive(m, rows)
    assert names(log) == ["range", "sweep_failed"] and m.state == "done" and m.plan is None


def test_no_displacement_no_plan():
    weak = [(101, 102, 100.9, 101.8), (101.8, 102.8, 101.7, 102.6), (102.6, 103.6, 102.5, 103.4)]  # strong but small
    m = mk()
    log, _ = drive(m, LONG[:6] + weak)
    assert names(log) == ["range", "sweep"] and m.plan is None and m.state == "mss"


def test_mss_after_window_times_out():
    m = mk(mss_window_minutes=10)  # displacement completes 15 minutes after the pierce
    log, _ = drive(m, LONG)
    assert names(log)[-1] == "mss_timeout" and m.plan is None


def test_rr_below_min_skips():
    m = mk(min_rr=5.0)  # RR is 4.6
    log, _ = drive(m, LONG)
    assert log[-1]["name"] == "skip" and log[-1]["reason"] == "rr" and m.plan is None


def test_entry_not_in_discount_skips():
    rows = list(LONG)
    rows[5] = (101.5, 102, 90, 101)  # deep sweep: sweep-to-high midpoint is 100.5, CE 103 is above it
    log, _ = drive(mk(), rows)
    assert log[-1]["reason"] == "not_in_discount"


@pytest.mark.parametrize("side", ["long", "short"])
def test_4h_target_is_nearest_completed_high(side):
    # 4H bins (ET): 18-22 high 108, 22-02 high 112, 02-06 high 120, 06-10 high 115 (done by the 10:15 MSS)
    extra = [("2026-03-03 19:00", 108, 101), ("2026-03-03 23:00", 112, 101)]
    rows, f = scen(side)
    m = mk(side, bars_1h(extra, mirror=side == "short"), target="4h", min_rr=1.0)
    log, _ = drive(m, rows)
    assert m.plan.target == f(108) and log[-1]["target_kind"] == "4h"


def test_4h_target_ignores_the_open_bin():
    b = bars_1h().iloc[:2]  # 03:00 (02-06 bin, high 120) and 08:00 (06-10 bin, high 115)
    c = cfg()
    assert mmm_mod.target_4h(b, pd.Timestamp("2026-03-04 09:55", tz=ET), "long", 103, c) == 120  # 06-10 still open
    assert mmm_mod.target_4h(b, pd.Timestamp("2026-03-04 10:15", tz=ET), "long", 103, c) == 115
    assert mmm_mod.target_4h(b, pd.Timestamp("2026-03-04 10:15", tz=ET), "short", 112, c) == 105  # nearest low below entry


def test_4h_target_none_above_entry_skips():
    b = bars_1h()
    b["high"] = b["high"].clip(upper=101)  # every completed 4H high is below the 103 entry
    m = mk(bars=b, target="4h", min_rr=1.0)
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
    m = mk(killzones="am")
    log, _ = drive(m, LONG, start=(13, 40))
    assert log[-1]["skip"] == "outside_killzone" and m.plan is None
    m = mk(killzones="ampm")
    drive(m, LONG, start=(13, 40))
    assert m.plan is not None and m._kz_end.hour == 15 and m._kz_end.minute == 30


@pytest.mark.parametrize("side", ["long", "short"])
def test_cancel_reasons_and_quiet_otherwise(side):
    rows, f = scen(side)
    for want, t, price in ((None, at(10, 16), 105), ("target_hit", at(10, 16), 120.25),
                           ("sweep_broken", at(10, 16), 99.25), ("killzone_end", at(11, 0, 1), 105)):
        m = mk(side)
        drive(m, rows)
        assert m.cancel_reason(Trade(t, f(price), 1, "N")) == want


@pytest.mark.parametrize("side", ["long", "short"])
def test_cancel_zone_invalidated(side):
    rows, f = scen(side)
    m = mk(side)
    drive(m, rows)
    # the next 5m candle closes beyond the far edge of the FVG (102): below for long, above for short
    for k, p in enumerate((f(104), f(101.5), f(101.5))):
        m.on_trade(Trade(at(10, 15, 10 + k), p, 1, "N"), DAY, lambda e: None)
    m.on_trade(Trade(at(10, 20), f(105), 1, "N"), DAY, lambda e: None)
    assert m.cancel_reason(Trade(at(10, 20, 1), f(105), 1, "N")) == "zone_invalidated"


def test_bias_gate_and_risk_mult(monkeypatch):
    out = {}
    for score, bias_min in ((1, 2), (3, 4), (2, 2), (-3, 2), (-4, 4), (5, 4)):
        monkeypatch.setattr(mmm_mod, "daily_bias", lambda *a, s=score, **k: (s, {}))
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
            out.append(Trade(at(t // 60, t % 60, k * 10), p, 1, "N"))
    return out


@pytest.fixture
def bias(monkeypatch):
    def set_(score):
        monkeypatch.setattr(mmm_mod, "daily_bias", lambda *a, **k: (score, {}))
    return set_


def test_engine_places_limit_with_context_and_half_risk(bias):
    qty = {}
    for score in (4, 2):
        bias(score)
        e, j = engine()
        for t in prints(LONG) + [Trade(at(10, 15), 110.5, 1, "N")]:
            e.on_trade(t)
        assert e.broker.pending.limit == 102.75
        (sig,) = j.of("signal")
        assert sig["taken"] and sig["zone"] == "fvg" and sig["sweep_extreme"] == 99.5 and sig["rr"] == pytest.approx(4.6)
        qty[score] = e.broker.pending.qty
        assert [p["name"] for p in j.of("phase")] == ["bias", "range", "sweep", "mss", "entry", "target"]
    assert qty[2] == qty[4] // 2 and qty[4] > 0


def test_engine_fill_then_no_second_setup_today(bias):
    bias(4)
    e, j = engine()
    for t in prints(LONG) + [Trade(at(10, 15), 110.5, 1, "N"), Trade(at(10, 16), 102.5, 1, "N")]:
        e.on_trade(t)
    (entry,) = j.of("entry")
    assert entry["price"] == 102.75 and entry["zone"] == "fvg" and e.broker.position is not None


@pytest.mark.parametrize("print_, reason", [
    (Trade(at(10, 16), 120.25, 1, "N"), "target_hit"),
    (Trade(at(11, 0, 1), 106.0, 1, "N"), "killzone_end"),
    (Trade(at(11, 0, 1), 102.5, 1, "N"), "killzone_end"),  # regression: first print past kz_end trades through the limit
])
def test_engine_cancels_resting_limit(bias, print_, reason):
    bias(4)
    e, j = engine()
    for t in prints(LONG) + [Trade(at(10, 15), 110.5, 1, "N"), print_]:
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
        monkeypatch.setattr(mmm_mod, "daily_bias", lambda *a, **k: (score, {}))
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
def test_real_day_forced_bias_stops_at_range(monkeypatch, score, side):
    # Bias is forced (labelled) to see how far the real 09:30-10:30 tape gets: overnight range 6762.5-6833.5 is
    # wider than the session (6765-6806), so price never pierces a side and nothing but bias + range fires.
    j = real_day(monkeypatch, score)
    assert [e["name"] for e in j.events] == ["bias", "range"]
    assert j.events[0]["side"] == side
    assert (j.events[1]["high"], j.events[1]["low"]) == (6833.5, 6762.5)
