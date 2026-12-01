"""Key-level setup tests (STRATEGY.md section 4b). All sequences and 1H bars are HAND-BUILT, not market data,
except test_real_day_* which replays the 2026-03-10 ES fixture.

Scenario (Wed 2026-03-04, tick 0.25): 1H bars are (high 105, low 100) with a swing high 112 at 03:00 and a swing
low 88 at 06:00, so the 4H levels are 100 and 105 (plus 112 / 88 from bins that do not matter). Each 30m candle is
a path of prints at 1 minute spacing plus two flow prints at the candle's end (buy / sell volume).
"""

from datetime import date
from pathlib import Path

import pandas as pd
import pytest

from levels_bot import keylevel as kl_mod
from levels_bot.broker import SimBroker
from levels_bot.config import load_config
from levels_bot.data import load
from levels_bot.engine import Engine, run
from levels_bot.feed import HistoricalFeed
from levels_bot.keylevel import KeyLevel, key_levels
from levels_bot.sessions import ET
from levels_bot.types import Trade

from test_engine import FakeJournal, at

DAY = date(2026, 3, 4)
FIX = Path(__file__).parent / "fixtures"


def bars_1h(bump=True, dip=True, extra=()):
    """Hourly bars 03-03 18:00 .. 03-04 15:00; `extra` = (ET time, hi, lo) overrides."""
    rows = {t: (105, 100) for t in pd.date_range("2026-03-03 18:00", "2026-03-04 15:00", freq="h", tz=ET)}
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


def mk(bars=None, **strategy):
    return KeyLevel(cfg(**strategy), 0.25, bars_1h() if bars is None else bars)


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
    assert at_10["W high"], at_10["W low"] == (150, 60) and at_10["W mid"] == 105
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


def test_close_in_the_last_tick_waits_then_second_candle_triggers():
    m = mk()
    log, plans = drive(m, candle(9, 30, [102, 100.25, 99.9]), candle(10, 0, [100, 100.5, 101], buy=17, sell=10),
                       close=(10, 30))
    assert names(log) == ["level_hit", "trigger", "entry"] and plans


def test_confirm_window_expires_after_two_candles():
    m = mk()
    log, plans = drive(m, candle(9, 30, [102, 100.25, 99.9]), candle(10, 0, [99.9, 99.8, 99.9]),
                       candle(10, 30, [101, 102, 101], buy=17, sell=10), close=(11, 0))
    assert names(log) == ["level_hit", "expired"] and not plans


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
    monkeypatch.setattr(kl_mod, "daily_bias", lambda *a, **k: (score, {}))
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
