"""Key-level setup tests (STRATEGY.md section 4b). All sequences and 1H bars are HAND-BUILT, not market data,
except test_real_day_* which replays the 2026-03-10 ES fixture.

Scenario (Wed 2026-03-04, tick 0.25): 1H bars are (high 105, low 100) with a swing high 112 at 03:00 and a swing
low 88 at 06:00, so the 4H levels are 100 and 105 (plus 112 / 88 from bins that do not matter). Each 30m candle is
a path of prints at 1 minute spacing plus two flow prints at the candle's end (buy / sell volume).
"""

from datetime import date, time
from pathlib import Path

import pandas as pd
import pytest

from levels_bot import bias as bias_mod

from levels_bot import keylevel as kl_mod
from levels_bot.broker import SimBroker
from levels_bot.config import load_config
from levels_bot.data import load
from levels_bot.engine import Engine, run
from levels_bot.feed import HistoricalFeed
from levels_bot.keylevel import KeyLevel, key_levels
from levels_bot.mmm import Plan
from levels_bot.sessions import ET
from levels_bot.types import Trade

from test_engine import FakeJournal, at

DAY = date(2026, 3, 4)
FIX = Path(__file__).parent / "fixtures"


def bars_1h(bump=True, dip=True, extra=(), start="2026-03-03 18:00"):
    """Hourly bars `start` .. 03-04 15:00; `extra` = (ET time, hi, lo) overrides."""
    rows = {t: (105, 100) for t in pd.date_range(start, "2026-03-04 15:00", freq="h", tz=ET)}
    if bump:
        rows[pd.Timestamp("2026-03-04 03:00", tz=ET)] = (112, 100)
    if dip:
        rows[pd.Timestamp("2026-03-04 06:00", tz=ET)] = (105, 88)
    rows.update({pd.Timestamp(t, tz=ET): (h, lo) for t, h, lo in extra})
    idx = pd.DatetimeIndex(list(rows)).tz_convert("UTC")
    hi, lo = [h for h, _ in rows.values()], [lo for _, lo in rows.values()]
    return pd.DataFrame({"open": lo, "high": hi, "low": lo, "close": hi, "volume": 1}, index=idx).sort_index()


def cfg(**strategy):
    return load_config(None, {"strategy": {"setup": "keylevel", "kl_levels": "4h", "bias_min": 0, **strategy}}).strategy


def mk(bars=None, slip=1, **strategy):
    return KeyLevel(cfg(**strategy), 0.25, bars_1h() if bars is None else bars, None, slip)


def candle(hh, mm, path, buy=1, sell=1):
    """30m candle: `path` prices as 1-minute prints (size 1, no aggressor), then buy / sell flow at the last price."""
    out = [Trade(at(hh, mm, 0) + i * 60_000_000_000, p, 1, "N") for i, p in enumerate(path)]
    t = at(hh, mm, 0) + 29 * 60_000_000_000
    return out + [Trade(t, path[-1], buy, "B"), Trade(t + 1_000_000_000, path[-1], sell, "A")]


def drive(m, *candles, close=(10, 0)):
    """Feed candles, then one print in the next bucket to close the last. Returns (log, plans)."""
    log, plans = [], []
    for t in [t for c in candles for t in c] + [Trade(at(*close), candles[-1][-1].price, 1, "N")]:
        m.on_trade(t, DAY, log.append)
        if m.plan:
            plans.append(m.plan)
    return log, plans


def names(log):
    return [e["name"] for e in log if e["name"] != "bias"]


# -- levels -------------------------------------------------------------------------------------

def test_key_levels_4h_two_days_week_month_mid_and_no_lookahead():
    rows = {t: (110, 100) for t in pd.date_range("2026-02-01 18:00", "2026-03-04 15:00", freq="h", tz=ET)}
    for t, h, lo in [("2026-02-25 10:00", 150, 100), ("2026-02-26 10:00", 110, 60),  # prev week
                     ("2026-02-03 10:00", 170, 50),  # prev month, not prev week
                     ("2026-03-02 12:00", 999, 1),  # trading day 03-02: two days back
                     ("2026-03-03 15:00", 133, 100), ("2026-03-04 07:00", 140, 100),
                     ("2026-03-04 09:00", 777, 100)]:  # inside the 4H bin that is still open before 10:00
        rows[pd.Timestamp(t, tz=ET)] = (h, lo)
    idx = pd.DatetimeIndex(list(rows)).tz_convert("UTC")
    df = pd.DataFrame({"open": 1, "high": [h for h, _ in rows.values()], "low": [lo for _, lo in rows.values()],
                       "close": 1, "volume": 1}, index=idx).sort_index()

    at_10 = key_levels(df, pd.Timestamp("2026-03-04 10:00", tz=ET), "all")
    assert (at_10["W high"], at_10["W low"], at_10["W mid"]) == (150, 60, 105)
    assert (at_10["M high"], at_10["M low"], at_10["M mid"]) == (170, 50, 110)
    four_h = {k: v for k, v in at_10.items() if k.startswith("4H")}
    assert len(four_h) == 2 * (4 + 6)  # today 18,22,02,06 + previous day's six bins
    assert four_h["4H 03-04 06:00 high"] == 777 and four_h["4H 03-03 14:00 high"] == 133
    assert 999 not in at_10.values() and 1 not in at_10.values()

    at_0945 = key_levels(df, pd.Timestamp("2026-03-04 09:45", tz=ET), "4h")
    assert not any("03-04 06:00" in k for k in at_0945) and 777 not in at_0945.values() and "W high" not in at_0945
    assert key_levels(df, pd.Timestamp("2026-03-04 10:00", tz=ET), "wm").keys() == {
        f"{p} {k}" for p in "WM" for k in ("high", "low", "mid")}


# -- trigger: hit, respected / disrespected, long and short -------------------------------------

@pytest.mark.parametrize("path, side, kind, limit, stop, target", [
    ([102, 100.25, 99.5, 101], "long", "respected", 100, 99.0, 112),  # hit from above, close back above
    ([102, 100.25, 101, 99.5], "short", "disrespected", 100, 102.5, 88),  # from above, a full tick through
    ([103, 104.75, 105.5, 104], "short", "respected", 105, 106.0, 88),  # from below, back below
    ([103, 104.75, 103.5, 105.25], "long", "disrespected", 105, 102.5, 112),  # from below, through
])
def test_hit_then_trigger_gives_plan(path, side, kind, limit, stop, target):
    m = mk()
    flow = dict(buy=17, sell=10) if side == "long" else dict(buy=10, sell=17)  # ratio 1.7 in the trade direction
    log, plans = drive(m, candle(9, 30, path, **flow))
    assert names(log) == ["level_hit", "trigger", "entry"]
    assert log[2]["kind"] == kind and log[2]["side"] == side and log[2]["ratio"] == pytest.approx(1.7)
    (p,) = plans
    assert (p.side, p.limit, p.stop, p.target) == (side, limit, stop, target)
    assert p.ctx["strategy"] == "keylevel" and p.ctx["rr"] == pytest.approx(abs(target - limit) / abs(limit - stop))


def test_hit_needs_to_be_within_one_tick():
    m = mk()
    log, plans = drive(m, candle(9, 30, [102, 100.5, 101], buy=17, sell=10))
    assert names(log) == [] and not plans


AT_LEVEL = [102, 100.25, 100]  # hit from above, closes exactly on the level 100: not yet respected


def test_close_at_the_level_waits_then_respected_on_next_candle():
    m = mk()
    log, plans = drive(m, candle(9, 30, AT_LEVEL), candle(10, 0, [100, 100.5, 101], buy=17, sell=10), close=(10, 30))
    assert names(log) == ["level_hit", "trigger", "entry"] and log[2]["kind"] == "respected"
    (p,) = plans
    assert p.limit == 100 and p.limit < 101  # the limit rests below price, not on it


def test_close_at_the_level_then_disrespected_on_next_candle():
    m = mk()
    log, plans = drive(m, candle(9, 30, AT_LEVEL), candle(10, 0, [100, 99.5, 99.75], buy=10, sell=17), close=(10, 30))
    assert names(log) == ["level_hit", "trigger", "entry"] and log[2]["kind"] == "disrespected"
    assert plans[0].side == "short"


def test_confirm_window_expires_after_two_candles():
    m = mk()
    log, plans = drive(m, candle(9, 30, AT_LEVEL), candle(10, 0, [100, 100.25, 100]),
                       candle(10, 30, [101, 102, 101], buy=17, sell=10), close=(11, 0))
    assert names(log) == ["level_hit", "expired"] and not plans


@pytest.mark.parametrize("bars, trigger", [(1, False), (3, True)])
def test_kl_confirm_bars_is_wired(bars, trigger):
    m = mk(kl_confirm_bars=bars, am_end="12:00")  # the third candle closes at 11:00, so widen the zone
    log, _ = drive(m, candle(9, 30, AT_LEVEL), candle(10, 0, [100, 100.25, 100]),
                   candle(10, 30, [100, 100.5, 101], buy=17, sell=10), close=(11, 0))
    assert ("trigger" in names(log)) is trigger and ("expired" in names(log)) is not trigger


# -- config wiring (non-default values; each fails if the option is hardcoded) -----------------

WM_BARS = dict(start="2026-02-01 18:00", extra=[("2026-02-25 10:00", 150, 60)])  # prev week / month low 60
WM_PATH = [62, 60.25, 59.5, 61]  # hit from above, respected


@pytest.mark.parametrize("levels, hit", [("4h", False), ("wm", True)])
def test_kl_levels_is_wired(levels, hit):
    m = mk(bars_1h(**WM_BARS), kl_levels=levels)
    log, plans = drive(m, candle(9, 30, WM_PATH, buy=17, sell=10))
    assert bool(plans) is hit and (names(log) == ["level_hit", "trigger", "entry"] if hit else names(log) == [])
    assert not hit or log[1]["level"] == "W low"


@pytest.mark.parametrize("ticks, hit", [(1, False), (3, True)])
def test_kl_hit_ticks_is_wired(ticks, hit):
    m = mk(kl_hit_ticks=ticks)
    log, _ = drive(m, candle(9, 30, [102, 100.75, 99.5, 101], buy=17, sell=10))  # nearest print is 3 ticks off 100
    assert ("level_hit" in names(log)) is hit


@pytest.mark.parametrize("bars, target", [(5, None), (10, 112)])
def test_kl_target_bars_is_wired(bars, target):
    m = mk(kl_target_bars=bars)  # the 112 swing is 7 completed hours back
    log, plans = drive(m, candle(9, 30, LONG_PATH, buy=17, sell=10))
    assert (plans[0].target if plans else None) == target
    assert target or log[-1]["reason"] == "no_target"


@pytest.mark.parametrize("buffer, stop", [(4, 98.5), (8, 97.5)])
def test_stop_buffer_ticks_is_wired(buffer, stop):
    m = mk(stop_buffer_ticks=buffer)
    _, plans = drive(m, candle(9, 30, LONG_PATH, buy=17, sell=10))  # candle low 99.5
    assert plans[0].stop == stop


@pytest.mark.parametrize("n, target", [(1, 109), (2, 112)])
def test_swing_n_is_wired(n, target):
    # the 08:00 high is a swing for n=1 (09:00 is the one bar after it) but not yet for n=2
    m = mk(bars_1h(extra=[("2026-03-04 08:00", 109, 100)]), swing_n=n)
    _, plans = drive(m, candle(9, 30, LONG_PATH, buy=17, sell=10))
    assert plans[0].target == target


def test_kill_zone_uses_candle_start_with_ampm():
    # 13:00-13:30 candle closes on the 13:30 print: that print is in the pm zone but the candle began outside it
    m = mk(killzones="ampm")
    log, plans = drive(m, candle(13, 0, LONG_PATH, buy=17, sell=10), close=(13, 30))
    assert log[-1]["reason"] == "killzone" and not plans


# -- gates --------------------------------------------------------------------------------------

LONG_PATH = [102, 100.25, 99.5, 101]


@pytest.mark.parametrize("flow_min, ok", [(1.5, True), (2.0, False)])
def test_flow_threshold_is_wired(flow_min, ok):
    m = mk(flow_min=flow_min)
    log, plans = drive(m, candle(9, 30, LONG_PATH, buy=17, sell=10))  # ratio 1.7 sits between the two thresholds
    assert bool(plans) is ok
    assert names(log)[-1] == ("entry" if ok else "skip") and (ok or log[-1]["reason"] == "flow")


@pytest.mark.parametrize("bias_min, score, plan, risk, reason", [
    (0, 0, True, 1.0, None),  # filter off: full risk, any side
    (0, -4, True, 1.0, None),
    (2, 3, True, 0.5, None),
    (2, -3, False, 0.5, "bias"),  # long setup against a short bias
    (2, 1, False, 0.0, "bias"),  # below the minimum: no side
    (4, 3, False, 0.0, "bias"),
    (4, 4, True, 1.0, None),
])
def test_bias_filter(monkeypatch, bias_min, score, plan, risk, reason):
    monkeypatch.setattr(bias_mod, "daily_bias", lambda *a, **k: (score, {}))
    m = mk(bias_min=bias_min)
    log, plans = drive(m, candle(9, 30, LONG_PATH, buy=17, sell=10))
    assert log[0]["name"] == "bias" and m.risk_mult == risk
    assert bool(plans) is plan and (plan or log[-1]["reason"] == reason)


def test_outside_kill_zone_is_no_trade():
    m = mk(killzones="am")
    log, plans = drive(m, candle(12, 0, LONG_PATH, buy=17, sell=10), close=(12, 30))
    assert names(log) == ["level_hit", "trigger", "skip"] and log[-1]["reason"] == "killzone" and not plans
    # a candle that closes on the kill-zone end print is outside too
    m = mk(killzones="am")
    log, _ = drive(m, candle(10, 30, LONG_PATH, buy=17, sell=10), close=(11, 0))
    assert log[-1]["reason"] == "killzone"


def test_no_swing_target_skips():
    m = mk(bars_1h(bump=False))
    log, plans = drive(m, candle(9, 30, LONG_PATH, buy=17, sell=10))
    assert log[-1]["reason"] == "no_target" and not plans


def test_rr_below_min_skips():
    m = mk(min_rr=20.0)
    log, plans = drive(m, candle(9, 30, LONG_PATH, buy=17, sell=10))
    assert log[-1]["reason"] == "rr" and log[-1]["rr"] == pytest.approx(12.0) and not plans


def test_swing_is_not_a_future_bar():
    # a 1H high at 09:00 would make a higher swing only once it closes (10:00) and two bars follow it
    m = mk(bars_1h(extra=[("2026-03-04 09:00", 130, 100)]))
    _, plans = drive(m, candle(9, 30, LONG_PATH, buy=17, sell=10))
    assert plans[0].target == 112


def test_level_triggers_once_per_day_and_one_plan_at_a_time():
    m = mk()
    log, _ = drive(m, candle(9, 30, LONG_PATH, buy=1, sell=10), candle(10, 0, LONG_PATH, buy=17, sell=10),
                   close=(10, 30))
    assert names(log) == ["level_hit", "trigger", "skip"]  # first trigger spent the level; the revisit is ignored
    m = mk()
    log, plans = drive(m, candle(9, 30, LONG_PATH, buy=17, sell=10), candle(10, 0, [104.75, 105.25, 104]),
                       close=(10, 30))
    assert len(plans) == 1 and names(log).count("level_hit") == 1  # armed: 105 is not watched


# -- cancel reasons ----------------------------------------------------------------------------

@pytest.mark.parametrize("print_, reason", [
    (Trade(at(10, 5), 112.0, 1, "N"), "target_hit"),
    (Trade(at(11, 0), 101, 1, "N"), "killzone_end"),
    (Trade(at(10, 5), 101, 1, "N"), None),
])
def test_cancel_reason(print_, reason):
    m = mk()
    drive(m, candle(9, 30, LONG_PATH, buy=17, sell=10))
    m.on_trade(print_, DAY, lambda e: None)
    assert m.cancel_reason(print_) == reason


def test_cancelled_setup_frees_the_strategy():
    m = mk()
    drive(m, candle(9, 30, LONG_PATH, buy=17, sell=10))
    for t in (Trade(at(11, 0), 101, 1, "N"), Trade(at(11, 0, 1), 104, 1, "N")):
        m.on_trade(t, DAY, lambda e: None)
    assert m.state == "idle"


# -- through the Engine (real SimBroker) ------------------------------------------------------

def engine(bars=None, **strategy):
    c = load_config(None, {"strategy": {"setup": "keylevel", "kl_levels": "4h", "bias_min": 0, **strategy}})
    i, j = c.instrument, FakeJournal()
    return Engine(c, SimBroker(i.tick_size, i.point_value, 1, i.commission_per_side), j,
                  bars_1h() if bars is None else bars), j


def play(e, *extra):
    for t in candle(9, 30, LONG_PATH, buy=17, sell=10) + [Trade(at(10, 0), 101, 1, "N"), *extra]:
        e.on_trade(t)


def test_engine_picks_keylevel_and_places_limit():
    e, j = engine()
    assert isinstance(e.strat, KeyLevel)
    play(e)
    (sig,) = j.of("signal")
    assert sig["taken"] and sig["strategy"] == "keylevel" and sig["level"].startswith("4H") and sig["kind"] == "respected"
    assert e.broker.pending.limit == 100 and e.broker.pending.target == 112 and e.broker.pending.qty > 0
    assert [p["name"] for p in j.of("phase")] == ["bias", "level_hit", "trigger", "entry"]


def test_engine_limit_fills_on_trade_through():
    e, j = engine()
    play(e, Trade(at(10, 1), 99.75, 1, "N"))
    (entry,) = j.of("entry")
    assert entry["price"] == 100 and e.broker.position is not None


@pytest.mark.parametrize("print_, reason", [
    (Trade(at(10, 1), 112.25, 1, "N"), "target_hit"),
    (Trade(at(11, 0, 1), 99.75, 1, "N"), "killzone_end"),  # cancel beats the fill on the first print past the zone
])
def test_engine_cancels_resting_limit(print_, reason):
    e, j = engine()
    play(e, print_)
    (c,) = j.of("cancel")
    assert c["reason"] == reason and e.broker.pending is None and not j.of("entry")


def test_engine_mmm_is_still_the_default():
    c = load_config()
    i = c.instrument
    e = Engine(c, SimBroker(i.tick_size, i.point_value, 1, i.commission_per_side), FakeJournal(), None)
    assert type(e.strat).__name__ == "MMM"


def test_levels_cache_gives_identical_results():
    seq = (candle(9, 30, LONG_PATH, buy=17, sell=10), candle(10, 0, [101, 104.75, 105.5, 104], buy=10, sell=17))
    plain, _ = drive(mk(), *seq, close=(10, 30))
    memo = {}
    cached, _ = drive(KeyLevel(cfg(), 0.25, bars_1h(), memo), *seq, close=(10, 30))
    assert cached == plain and len([k for k in memo if k[0] == "kl"]) >= 2  # new bucket, new entry


# -- the strategy is told when its order is gone ---------------------------------------------

def feed(e, *candles, close=None):
    for t in [t for c in candles for t in c] + ([Trade(at(*close), 104, 1, "N")] if close else []):
        e.on_trade(t)


def test_engine_rejected_order_frees_the_strategy_for_a_second_level():
    e, j = engine()
    # candle 1 closes 100.25 (respected long at 100); the next print is 100 = the limit -> limit_marketable
    feed(e, candle(9, 30, [102, 100.25, 99.5, 100.25], buy=17, sell=10),
         candle(10, 0, [100, 104.75, 105.5, 104], buy=10, sell=17), close=(10, 30))
    assert [(s["taken"], s["reason"]) for s in j.of("signal")] == [(False, "limit_marketable"), (True, None)]
    assert e.broker.pending.limit == 105 and e.broker.pending.qty > 0


def test_engine_stop_out_frees_the_strategy_for_a_second_setup():
    e, j = engine(stop_buffer_ticks=2)  # long stop 99.0
    feed(e, candle(9, 30, LONG_PATH, buy=17, sell=10),
         candle(10, 0, [101, 99.75, 98.75, 104.75, 105.5, 104], buy=10, sell=17), close=(10, 30))
    assert len(j.of("entry")) == 1 and j.of("exit")[0]["reason"] == "stop"
    assert [s["taken"] for s in j.of("signal")] == [True, True] and e.broker.pending.limit == 105


def test_engine_cancel_frees_the_strategy():
    e, _ = engine()
    play(e)
    assert e.strat.state == "armed" and e.broker.pending is not None
    e.cancel_pending("manual")
    assert e.strat.state == "idle"


def test_engine_plan_dropped_while_position_open_does_not_lock_the_strategy():
    e, j = engine()
    play(e, Trade(at(10, 1), 99.75, 1, "N"))  # filled long at 100, state armed
    assert e.broker.position is not None
    assert e.strat.state == "armed"
    e.strat.on_trade = lambda *a: setattr(e.strat, "plan", object())  # a plan the engine cannot place now
    e.on_trade(Trade(at(10, 2), 100.5, 1, "N"))
    assert e.strat.state == "idle"


def test_levels_cache_does_not_mix_modes_on_a_shared_memo():
    memo = {}
    now = pd.Timestamp("2026-03-04 10:00", tz=ET).tz_convert("UTC")
    t = Trade(int(now.value), 100.0, 1, "N")
    got = {}
    for mode in ("4h", "wm"):
        m = KeyLevel(cfg(kl_levels=mode), 0.25, bars_1h(), memo)
        m.on_trade(t, DAY, lambda e: None)
        got[mode] = m._levels
    assert got["4h"] == key_levels(bars_1h(), now, "4h") and got["wm"] == key_levels(bars_1h(), now, "wm")
    assert got["4h"] != got["wm"]

@pytest.mark.parametrize("print_, reason", [(Trade(at(10, 31), 89.75, 1, "N"), "target_hit"),
                                            (Trade(at(11, 5), 96.0, 1, "N"), "killzone_end")])
def test_plan_made_on_the_print_that_stops_out_the_old_trade_is_still_cancelled(print_, reason):
    # strat.on_trade arms a new plan, then the same print stops the old long and _exit used to idle the strategy,
    # so the resting order had no cancel reason left (target / kill zone) and could fill outside the zone.
    e, j = engine()
    play(e, Trade(at(10, 1), 99.75, 1, "N"))
    k, orig = e.strat, e.strat.on_trade
    stop = e.broker.position.stop

    def arm_on_stop_print(t, day, log):
        orig(t, day, log)
        k.state, k._s, k._target, k._kz_end = "armed", -1, 90.0, time(11, 0)
        k.plan = Plan("short", 100.0, 102.0, 90.0, {"strategy": "keylevel"})

    k.on_trade = arm_on_stop_print
    e.on_trade(Trade(at(10, 30), stop - 0.25, 1, "N"))
    k.on_trade = orig
    assert [x["reason"] for x in j.of("exit")] and e.broker.pending is not None and k.state == "armed"
    e.on_trade(print_)
    (c,) = j.of("cancel")
    assert c["reason"] == reason and e.broker.pending is None
    e.on_trade(Trade(at(11, 6), 100.25, 1, "N"))
    assert len(j.of("entry")) == 1  # only the original long


# -- real data ----------------------------------------------------------------------------------

def real_day(**strategy):
    df = load(FIX / "es_ohlcv-1h_2026-01-05_2026-03-11.dbn.zst").to_df()
    if "instrument_id" in df:
        df = df[df["instrument_id"] == df["instrument_id"].value_counts().idxmax()]
    df = df.tz_convert("UTC") if df.index.tz else df.tz_localize("UTC")
    c = load_config(None, {"symbol": "ES", "strategy": {"setup": "keylevel", **strategy}})
    i, j = c.instrument, FakeJournal()
    e = Engine(c, SimBroker(i.tick_size, i.point_value, 1, i.commission_per_side), j, df)
    run(HistoricalFeed(FIX / "es_trades_2026-03-10_0930-1030.dbn.zst"), e)
    return j


def test_real_day_journals_hit_trigger_and_flow_skip():
    # 2026-03-10 09:30 opens just under the 03-09 22:00 4H high 6794.75; the first 30m candle closes a tick or more
    # below it (disrespected -> short) but its sell:buy ratio is 0.98 < 1.5, so the setup is skipped for flow.
    # The later hit of the 03-10 06:00 low is still pending when the fixture ends (10:30).
    ev = real_day(bias_min=0).events
    assert [(e["name"], e.get("reason")) for e in ev] == [
        ("bias", None), ("level_hit", None), ("trigger", None), ("skip", "flow"), ("level_hit", None)]
    assert (ev[1]["level"], ev[1]["from"]) == ("4H 03-09 22:00 high", "above")
    assert (ev[2]["kind"], ev[2]["side"]) == ("disrespected", "short") and ev[2]["ratio"] < 1.5


# -- v2.1 options: trend filter, flip, fixed stop, R target (all hand-built) -----------------------

def v21_play(m, path, buy=17, sell=10):
    return drive(m, candle(9, 30, path, buy=buy, sell=sell))


def v21_poke(m, *prices, hh=10, mm=1):
    """Feed single prints (one minute apart from hh:mm); returns the plans emitted."""
    out = []
    for i, p in enumerate(prices):
        m.on_trade(Trade(at(hh, mm + i, 0), p, 1, "N"), DAY, lambda e: None)
        if m.plan:
            out.append(m.plan)
    return out


@pytest.mark.parametrize("path, buy, sell, taken", [
    ([100.5, 100.25, 99.5, 101.5], 17, 10, True),  # long, close 101.5 > open 100.5
    ([102, 100.25, 99.5, 101], 17, 10, False),  # long, close 101 < open 102
    ([102, 100.25, 99.5, 102], 17, 10, False),  # long, close == open: skip
    ([102, 100.25, 101, 99.5], 10, 17, True),  # short, close 99.5 < open 102
    ([99, 99.75, 100.25, 99.5], 10, 17, False),  # short respected from below, close above the open 99
])
def test_trend_with_open(path, buy, sell, taken):
    log, plans = v21_play(mk(kl_trend="with_open"), path, buy, sell)
    assert bool(plans) is taken
    assert taken or (log[-1]["reason"] == "trend" and log[-1]["open"] == path[0])


def test_trend_off_takes_the_fade():
    assert v21_play(mk(), [102, 100.25, 99.5, 101])[1]


def test_flip_waits_for_the_through_print_then_enters_short_at_market():
    m = mk(kl_flip=True)
    log, plans = v21_play(m, LONG_PATH)  # would be a long limit at 100
    assert not plans and m.state == "await" and log[-1]["flip"] is True and log[-1]["limit"] is None
    assert not v21_poke(m, 100.5, 100.25, 100)  # touching the level is not through it
    (p,) = v21_poke(m, 99.75)
    assert (p.side, p.limit, p.stop, p.target) == ("short", None, 102.5, 88)  # candle high 102 + 2 ticks
    assert p.ctx["flip"] is True and m.state == "armed"
    assert not v21_poke(m, 99.5)  # one plan only


def test_flip_short_original_enters_long_on_a_print_above_the_level():
    m = mk(kl_flip=True)
    _, plans = v21_play(m, [103, 104.75, 105.5, 104], buy=10, sell=17)  # respected short, limit 105
    assert not plans and not v21_poke(m, 104.75, 105)
    (p,) = v21_poke(m, 105.25)
    assert (p.side, p.limit, p.stop, p.target) == ("long", None, 102.5, 112)  # candle low 103 - 2 ticks


@pytest.mark.parametrize("stop, target, exp_stop, exp_target", [
    # the through print 99.75 fills short at 99.5 (1 tick slippage): fixed stops and R targets measure from there
    ("candle", "1R", 102.5, 96.5), ("candle", "2R", 102.5, 93.5),
    ("8", "1R", 107.5, 91.5), ("8", "2R", 107.5, 83.5), ("16", "1R", 115.5, 83.5), ("16", "2R", 115.5, 67.5),
    ("candle", "swing", 102.5, 88),
])
def test_flip_stop_and_target_sides(stop, target, exp_stop, exp_target):
    m = mk(kl_flip=True, kl_stop=stop, kl_target=target)
    v21_play(m, LONG_PATH)
    (p,) = v21_poke(m, 99.75)
    assert (p.stop, p.target) == (exp_stop, exp_target)


@pytest.mark.parametrize("stop, target, exp_stop, exp_target", [
    ("8", "1R", 92, 108), ("16", "2R", 84, 132), ("candle", "1R", 99.0, 101),  # rr 1: no min_rr check on R targets
    ("candle", "2R", 99.0, 102),
])
def test_no_flip_fixed_stop_and_r_target_from_the_limit(stop, target, exp_stop, exp_target):
    _, (p,) = v21_play(mk(kl_stop=stop, kl_target=target), LONG_PATH)
    assert (p.limit, p.stop, p.target) == (100, exp_stop, exp_target)


def test_swing_target_still_checks_min_rr_with_a_fixed_stop():
    m, log = mk(kl_flip=True, kl_stop="8"), []
    v21_play(m, LONG_PATH)
    m.on_trade(Trade(at(10, 1, 0), 99.75, 1, "N"), DAY, log.append)  # short 99.5 -> 88 over 8 = 1.44R < 2
    assert not m.plan and log[-1]["reason"] == "rr" and m.state == "idle"


def test_stop_not_beyond_entry_is_skipped():
    log, plans = v21_play(mk(stop_buffer_ticks=-8), LONG_PATH)  # stop 101.5 above a long limit at 100
    assert not plans and log[-1]["reason"] == "stop"


def test_flip_cancels_when_the_original_target_side_is_reached_first():
    m = mk(kl_flip=True)
    v21_play(m, LONG_PATH)  # barrier = 100 + 12 = 112
    assert not v21_poke(m, 112.25, 99.5) and m.state == "idle"


def test_flip_cancels_when_the_kill_zone_ends_first():
    m = mk(kl_flip=True)
    v21_play(m, LONG_PATH)
    assert not v21_poke(m, 99.5, 99.25, hh=11, mm=0) and m.state == "idle"  # the through print at 11:00 is already too late


def test_flip_engine_enters_at_market_with_slippage():
    c = load_config(None, {"strategy": {"setup": "keylevel", "kl_levels": "4h", "bias_min": 0, "kl_flip": True,
                               "kl_stop": "16", "kl_target": "1R"}})
    j = FakeJournal()
    e = Engine(c, SimBroker(0.25, 5, 1, 0.75), j, bars_1h())
    prints = [t for t in candle(9, 30, LONG_PATH, buy=17, sell=10)] + [Trade(at(10, 0, 0), 101, 1, "N"),
                                                                       Trade(at(10, 1, 0), 99.75, 1, "N")]
    run(prints, e)
    (entry,) = [r for r in j.events if r["type"] == "entry"]
    assert (entry["side"], entry["price"], entry["stop"], entry["target"]) == ("short", 99.5, 115.5, 83.5)


@pytest.mark.parametrize("stop", ["candle", "8", "16"])
@pytest.mark.parametrize("target, mult", [("1R", 1), ("2R", 2)])
def test_flip_r_target_is_measured_from_the_engine_fill(stop, target, mult):
    c = load_config(None, {"strategy": {"setup": "keylevel", "kl_levels": "4h", "bias_min": 0, "kl_flip": True,
                                        "kl_stop": stop, "kl_target": target}})
    j = FakeJournal()
    e = Engine(c, SimBroker(0.25, 5, c.slippage_ticks, 0.75), j, bars_1h())
    run(candle(9, 30, LONG_PATH, buy=17, sell=10) + [Trade(at(10, 0, 0), 101, 1, "N"), Trade(at(10, 1, 0), 99.75, 1, "N")], e)
    (en,) = [r for r in j.events if r["type"] == "entry"]
    assert en["price"] == 99.75 - c.slippage_ticks * 0.25
    risk = en["stop"] - en["price"]
    assert risk > 0 and en["price"] - en["target"] == pytest.approx(mult * risk)
    if stop != "candle":
        assert risk == float(stop)


def test_flip_cancel_barrier_is_the_original_trades_own_target():
    m = mk(kl_flip=True, kl_stop="8", kl_target="1R")  # original long limit 100, stop 92: its 1R target is 108, not the flip's
    v21_play(m, LONG_PATH)
    assert not v21_poke(m, 108.25, 99.5) and m.state == "idle"
    m = mk(kl_flip=True, kl_stop="8", kl_target="1R")
    v21_play(m, LONG_PATH)
    assert not v21_poke(m, 107.75) and m.state == "await"  # the mirror (flip target distance) would have cancelled at 107.5
    assert v21_poke(m, 99.75)


def test_flip_with_trend_judges_the_final_flipped_side():
    # long respected, closes 101 under the open 102: an unflipped long fails the trend, the flipped short passes
    m = mk(kl_flip=True, kl_trend="with_open")
    v21_play(m, [102, 100.25, 99.5, 101])
    assert m.state == "await"
    # flipped short whose close 101.5 is above the open 100.5 trades against it: skipped
    log, _ = v21_play(mk(kl_flip=True, kl_trend="with_open"), [100.5, 100.25, 99.5, 101.5])
    assert log[-1]["reason"] == "trend"


def test_flip_position_cancels_on_its_own_target_not_the_original_side():
    m = mk(kl_flip=True)
    v21_play(m, LONG_PATH)
    (p,) = v21_poke(m, 99.75)
    log = []
    m.on_trade(Trade(at(10, 2, 0), 112.25, 1, "N"), DAY, log.append)  # the original side's target: irrelevant now
    assert m.cancel_reason(None) is None
    m.on_trade(Trade(at(10, 3, 0), p.target, 1, "N"), DAY, log.append)
    assert m.cancel_reason(None) == "target_hit"


def test_flip_logs_await_then_entry_or_cancel():
    m, log = mk(kl_flip=True), []
    for t in candle(9, 30, LONG_PATH, buy=17, sell=10) + [Trade(at(10, 0, 0), 101, 1, "N")]:
        m.on_trade(t, DAY, log.append)
    assert names(log) == ["level_hit", "trigger", "await"]
    m.on_trade(Trade(at(10, 1, 0), 99.75, 1, "N"), DAY, log.append)
    assert names(log)[-1] == "entry" and log[-1]["flip"] is True
    m, log = mk(kl_flip=True), []
    for t in candle(9, 30, LONG_PATH, buy=17, sell=10) + [Trade(at(10, 0, 0), 101, 1, "N"), Trade(at(10, 1, 0), 112.25, 1, "N")]:
        m.on_trade(t, DAY, log.append)
    assert names(log)[-2:] == ["await", "cancel"] and log[-1]["reason"] == "target_hit"
