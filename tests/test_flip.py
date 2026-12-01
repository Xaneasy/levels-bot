"""Structure flip model tests (STRATEGY.md section 11). All prints are HAND-BUILT, not market data.

Seven 15m candles from 12:00 ET (Wed 2026-03-04, tick 0.25). Candle 4 is the swing high (110) and candle 2 the swing
low (96); it is confirmed only once candle 6 has closed, i.e. on the first print at 13:45 (inside the PM kill zone).
"""

import math
from datetime import date, datetime, timedelta

import pandas as pd
import pytest

from levels_bot import grid
from levels_bot.broker import SimBroker
from levels_bot.confidence import atr
from levels_bot.config import load_config
from levels_bot.engine import Engine, run
from levels_bot.flip import Flip, seed_window
from levels_bot.ict import swings
from levels_bot.sessions import ET
from levels_bot.types import Trade

from test_engine import FakeJournal, at

DAY = date(2026, 3, 4)
# (high, low, mid): mid is every 5m close inside the candle, so no 5m close breaks anything while building
CANDLES = [(101, 99, 100), (102, 98.5, 100), (103, 96, 100), (105, 99, 100), (110, 100, 101), (106, 100, 101),
           (106, 100, 101)]
NO_LOW = [(101, 99, 100), (102, 98.5, 100), (103, 98.5, 100), (105, 99, 100), (110, 100, 101), (106, 100, 101),
          (106, 100, 101)]  # candle 2 ties candle 1's low: no swing low, so the stop is the ATR floor


def cfg(**strategy):
    return load_config(None, {"strategy": {"setup": "flip", "bias_min": 0, "flow_min": 0, **strategy}})


def mk(**strategy):
    return Flip(cfg(**strategy).strategy, 0.25)


def build(candles, flip=False):
    """Prints for the candles; flip mirrors prices around 200 so the same shapes test the short side."""
    out = []
    for k, (hi, lo, mid) in enumerate(candles):
        m = 12 * 60 + 15 * k
        for off, p in ((0, mid), (1, hi), (2, lo), (3, mid), (5, mid), (10, mid)):
            out.append((m + off, 200 - p if flip else p))
    return out


def tr(pts):
    return [Trade(at(m // 60, m % 60, 0), p, 1, "N") for m, p in pts]


def play(m, trades):
    log, plans = [], []
    for t in trades:
        m.on_trade(t, DAY, log.append)
        if m.plan:
            plans.append(m.plan)
    return log, plans


def names(log):
    return [e["name"] for e in log]


T13_45 = 13 * 60 + 45


def run_flip(candles=CANDLES, tail=(), flip=False, m=None, start=T13_45):
    """Candles, then the tail (minute-of-day offsets from 13:45, price)."""
    m = m or mk()
    pts = build(candles, flip) + [(start + o, 200 - p if flip else p) for o, p in tail]
    return (m, *play(m, tr(pts)))


# 100 closes candle 6; 111 prints inside the 13:45 candle; the 13:50 print closes it at 111 and is the entry print
BREAK_UP = [(0, 100), (1, 111), (5, 111.5)]


def test_long_triggers_on_first_close_above_and_enters_at_market_next_print():
    m, log, plans = run_flip(tail=BREAK_UP)
    (p,) = plans
    assert (p.side, p.limit) == ("long", None)
    assert [e["name"] for e in log if e["phase"] == 1] == ["trigger"]
    trig = next(e for e in log if e["name"] == "trigger")
    assert trig["side"] == "long" and trig["swing"] == 110 and trig["ts_ns"] == at(13, 50)
    assert p.ctx["swing"] == 110
    assert log[-1]["name"] == "entry" and log[-1]["ts_ns"] == at(13, 50)


def test_short_mirror_triggers_on_first_close_below():
    m, log, plans = run_flip(tail=BREAK_UP, flip=True)
    (p,) = plans
    assert p.side == "short" and p.ctx["swing"] == 90


def test_wick_beyond_without_a_close_beyond_does_nothing():
    # the 13:45 candle wicks to 111 but closes back at 109.5
    m, log, plans = run_flip(tail=[(0, 100), (1, 111), (2, 109.5), (5, 109), (10, 109)])
    assert not plans and "trigger" not in names(log)


def test_each_swing_triggers_once():
    m, log, plans = run_flip(tail=BREAK_UP + [(6, 112), (10, 113), (11, 113.5), (15, 114), (20, 115)])
    assert len(plans) == 1 and names(log).count("trigger") == 1


def test_unconfirmed_swing_cannot_trigger():
    # candle 6 closes beyond 110 inside the 5m candle ending 13:40, while swing candle 4 still has an open right-hand
    # candle: it is no swing yet (and never becomes one, since candle 6 exceeds it)
    c = CANDLES[:6] + [(111, 100, 101)]
    pts = build(c[:6]) + [(13 * 60 + 30 + o, p) for o, p in ((0, 100), (1, 111), (5, 111), (10, 111), (15, 111), (20, 111))]
    m, log, plans = mk(), [], []
    log, plans = play(m, tr(pts))
    assert not plans and not log


def test_outside_a_kill_zone_nothing():
    m = mk()
    pts = build(CANDLES[:7])
    pts = [(mm - 90, p) for mm, p in pts]  # candles 10:30..: the break prints land 12:15, between the zones
    pts += [(T13_45 - 90 + o, p) for o, p in BREAK_UP]
    log, plans = play(m, tr(pts))
    assert not plans and "trigger" not in names(log)
    assert m.c15  # swings did form; only the zone blocked it


def test_close_beyond_outside_zone_spends_the_swing():
    m = mk()
    pts = [(mm - 90, p) for mm, p in build(CANDLES)] + [(T13_45 - 90 + o, p) for o, p in BREAK_UP]
    pts += [(T13_45 + o, p) for o, p in [(10, 112), (15, 113)]]  # later, in the zone: swing already broken once
    log, plans = play(m, tr(pts))
    assert not plans


def test_stop_is_structure_when_it_is_wider_than_half_atr():
    m, log, (p,) = run_flip(tail=BREAK_UP)
    entry = 111.5
    struct = entry - (96 - 0.5)  # 2 ticks beyond the swing low
    assert struct > 0.5 * atr(m.c15)
    assert p.stop == entry - struct and p.target == entry + struct  # exactly 1R


def test_short_stop_is_structure_mirror():
    m, log, (p,) = run_flip(tail=BREAK_UP, flip=True)
    entry = 88.5
    struct = (200 - 96 + 0.5) - entry
    assert p.stop == entry + struct and p.target == entry - struct


def test_stop_is_half_atr_when_it_is_wider_than_structure():
    # candle 0 spikes to 300 (not a swing: too close to the start), so ATR is large while the swing low is intact
    c = [(300, 99, 100)] + CANDLES[1:]
    m, log, (p,) = run_flip(candles=c, tail=BREAK_UP)
    struct = 111.5 - 95.5
    s = math.ceil(0.5 * atr(m.c15) / 0.25 - 1e-6) * 0.25
    assert s > struct
    assert p.stop == 111.5 - s and p.target == 111.5 + s


def test_short_stop_is_half_atr_mirror():
    c = [(300, 99, 100)] + CANDLES[1:]
    m, log, (p,) = run_flip(candles=c, tail=BREAK_UP, flip=True)
    assert p.stop - 88.5 == pytest.approx(0.5 * atr(m.c15), abs=0.25) and p.target == 88.5 - (p.stop - 88.5)


def test_no_opposite_swing_uses_atr_alone():
    m, log, (p,) = run_flip(NO_LOW, tail=BREAK_UP)
    s = math.ceil(0.5 * atr(m.c15) / 0.25 - 1e-6) * 0.25
    assert p.stop == 111.5 - s and p.target == 111.5 + s


def test_reset_clears_the_day():
    m, _, plans = run_flip(tail=BREAK_UP)
    assert plans
    m.reset()
    assert not m.c15
    assert run_flip(m=m, tail=BREAK_UP)[2]


def test_swing_n_is_wired():
    # n = 3 needs three closed candles right of the swing: candle 4 is not confirmed until candle 7 closes
    assert not run_flip(m=mk(swing_n=3), tail=BREAK_UP)[2]


def test_stop_buffer_ticks_is_wired():
    p = run_flip(tail=BREAK_UP, m=mk(stop_buffer_ticks=4))[2][0]
    assert p.stop == 111.5 - (111.5 - 95)


def test_killzones_am_only_blocks_the_pm_trigger():
    assert not run_flip(tail=BREAK_UP, m=mk(killzones="am"))[2]


def test_engine_selects_flip_and_sizes_150_risk():
    c = load_config(grid.MODELS_DIR / "flip.toml")
    j = FakeJournal()
    e = Engine(c, SimBroker(0.25, 5, 1, 0.75), j, None)
    assert isinstance(e.strat, Flip)
    pts = build(CANDLES) + [(T13_45 + o, p) for o, p in BREAK_UP]
    run(tr(pts), e)
    (entry,) = j.of("entry")
    S = 111.5 - 95.5  # engine snaps nothing here: stop 95.5 is on the tick grid
    assert entry["side"] == "long" and entry["stop"] == 95.5 and entry["target"] == 127.5
    assert entry["qty"] == math.floor(150 / (S * 5 + 2 * 0.25 * 5 + 1.5)) == 1


def test_contracts_formula_on_a_tight_stop():
    # S = 3 pts -> floor(150 / (15 + 2.5 + 1.5)) = 7 contracts
    c = load_config(grid.MODELS_DIR / "flip.toml")
    j = FakeJournal()
    e = Engine(c, SimBroker(0.25, 5, 1, 0.75), j, None)
    e._day = DAY
    assert e._enter(Trade(at(13, 50), 111.5, 1, "N"), "long", 108.5, 114.5)
    assert j.of("entry")[0]["qty"] == math.floor(150 / (3 * 5 + 2.5 + 1.5)) == 7


# -- T16.1b: gaps in the v1 tests (each pinned by a mutation of flip.py) ------------------------------------------

# two swing highs (110 then the NEWER, lower 108) and two swing lows (95 then the newer, higher 96); confirmed by 14:15
TWO = [(101, 99, 100), (102, 98.5, 100), (110, 95, 100), (103, 98.5, 100), (102, 99, 100), (104, 99, 100),
       (108, 96, 100), (105, 98.5, 100), (104, 98.5, 100)]
T14_15 = 14 * 60 + 15


def test_trigger_uses_the_most_recent_swing_not_an_older_higher_one():
    for flip in (False, True):
        m, log, (p,) = run_flip(TWO, tail=[(0, 100), (1, 109), (5, 109.5)], flip=flip, start=T14_15)
        assert p.ctx["swing"] == (92 if flip else 108)  # 109 is below the older 110 and must still trigger


def test_opposite_stop_uses_the_most_recent_swing():
    for flip, entry in ((False, 109.5), (True, 90.5)):
        m, log, (p,) = run_flip(TWO, tail=[(0, 100), (1, 109), (5, 109.5)], flip=flip, start=T14_15)
        S = 14  # 2 ticks beyond the newer opposite swing (96 / 104), not the older one (95 / 105 -> 15)
        d = -1 if flip else 1
        assert p.stop == entry - d * S and p.target == entry + d * S


def test_only_confirmed_swings_count_while_the_right_hand_candle_is_open():
    # 105 (idx 2) is confirmed; 110 (idx 6) still has candle 8 open at 14:00-14:05, so it is no swing yet. A 5m close
    # at 108 is beyond 105 and below 110: it triggers on 105 (a bug that counts the open candle would use 110: no trigger)
    c = [(101, 99, 100), (102, 98.5, 100), (105, 99, 100), (103, 98, 100), (102, 97.5, 100), (104, 98.5, 100),
         (110, 99, 100), (106, 100, 100)]
    pts = build(c) + [(14 * 60 + o, p) for o, p in ((0, 100), (1, 108), (5, 108.5))]
    log, plans = play(mk(), tr(pts))
    (p,) = plans
    assert p.ctx["swing"] == 105


@pytest.mark.parametrize("end,fires", [((13, 30), True), ((11, 0), False), ((15, 30), False), ((10, 55), True),
                                       ((15, 25), True)])
def test_kill_zone_is_judged_on_the_trigger_candle_end(end, fires):
    # the break 5m candle ends at `end`: 13:25-13:30, 10:50-10:55 and 15:20-15:25 count; 10:55-11:00 and 15:25-15:30 don't
    shift = end[0] * 60 + end[1] - 5 - T13_45
    pts = [(mm + shift, p) for mm, p in build(CANDLES)] + [(T13_45 + shift + o, p) for o, p in BREAK_UP]
    assert bool(play(mk(), tr(pts))[1]) is fires


# -- v2 (STRATEGY.md 11b): seeding from 1-minute bars ---------------------------------------------------------------

DAY2 = date(2026, 3, 5)


def ts(day, h, m):
    return pd.Timestamp(datetime(day.year, day.month, day.day, h, m, tzinfo=ET)).tz_convert("UTC")


def bars_1m(candles, day=DAY, start=(7, 30), extra=(), prior=True):
    """1-minute bars of consecutive 15m candles from `start` (ET): minute 1 prints the high, minute 2 the low.
    `prior` adds one flat bar at 15:59 of the previous day: it makes that day a trading day (seed_window) and forms
    one leading flat 15:45 candle."""
    t0, rows = ts(day, *start), []
    if prior:
        p = ts(day - timedelta(days=1), 15, 59)
        rows.append((p, 100, 100, 100, 100))
    for k, (hi, lo, mid) in enumerate(candles):
        for j in range(15):
            p = hi if j == 1 else lo if j == 2 else mid
            rows.append((t0 + timedelta(minutes=15 * k + j), mid, max(mid, p), min(mid, p), mid))
    rows += list(extra)
    df = pd.DataFrame(rows, columns=["ts", "open", "high", "low", "close"]).set_index("ts").sort_index()
    df["volume"] = 1
    return df


SEED = CANDLES + [(106, 100, 101)]  # eight 15m candles 07:30 -> 09:30


def mk2(bars, **kw):
    return Flip(cfg(flip_seed="overnight", **kw).strategy, 0.25, bars_1m=bars)


def open_prints(day=DAY, pts=((0, 100), (1, 111), (5, 111.5))):
    return [Trade(int(ts(day, 9, 30).value) + o * 60 * 10**9, p, 1, "N") for o, p in pts]


def play2(m, trades, day=DAY):
    log, plans = [], []
    for t in trades:
        m.on_trade(t, day, log.append)
        if m.plan:
            plans.append(m.plan)
    return log, plans


def test_seed_gives_confirmed_swings_and_atr_at_the_open():
    m = mk2(bars_1m(SEED))
    log, _ = play2(m, open_prints()[:1])  # the very first RTH print
    assert [c.high for c in m.c15[1:8]] == [h for h, _, _ in CANDLES]
    assert len(m.c15) == 9  # the flat prior-day candle + 8; the first RTH candle is still open
    assert {(s.kind, s.price) for s in swings(m.c15)} >= {("high", 110), ("low", 96)}
    assert atr(m.c15) is not None
    (e,) = [e for e in log if e["name"] == "seed"]
    assert e["c15"] == 9 and e["spent"] == 0


def test_v2_triggers_at_0935_on_a_seeded_swing():
    log, (p,) = play2(mk2(bars_1m(SEED)), open_prints())
    trig = next(e for e in log if e["name"] == "trigger")
    assert trig["ts_ns"] == int(ts(DAY, 9, 35).value) and p.ctx["swing"] == 110 and p.side == "long"
    assert p.stop == 111.5 - (111.5 - 95.5)  # structure stop off the seeded swing low


def test_v1_ignores_the_bars_and_does_not_trade_at_0935():
    log, plans = play2(Flip(cfg().strategy, 0.25, bars_1m=bars_1m(SEED)), open_prints())
    assert not plans and not [e for e in log if e["phase"] == 0]  # flip_seed off: the bars are ignored


def test_only_bars_closed_before_the_open_inside_the_window_are_used():
    prev = DAY - timedelta(days=1)
    px = lambda d, h, m, v: (ts(d, h, m), v, v, v, v)
    df = bars_1m([], prior=False, extra=[px(prev, 9, 29, 500), px(prev, 9, 30, 101), px(DAY, 9, 29, 102), px(DAY, 9, 30, 999)])
    m = mk2(df)
    play2(m, open_prints()[:1])
    assert [c.start_ns for c in m.c15] == [int(ts(prev, 9, 30).value), int(ts(DAY, 9, 15).value)]
    assert [c.high for c in m.c15] == [101, 102]  # 09:29 today closes at 09:30: in; 09:30 today and 09:29 prev day: out


def test_pre_open_5m_close_beyond_a_swing_spends_it_and_never_trades():
    # the 09:15-09:20 candle closes at 111, above the confirmed 110 swing, before the open
    m = mk2(bars_1m(CANDLES + [(111, 100, 111)]))
    log, plans = play2(m, open_prints())
    assert not plans and not [e for e in log if e["name"] in ("trigger", "entry")]
    assert [e for e in log if e["name"] == "seed"][0]["spent"] == 1


def test_seed_judges_each_close_against_the_swings_confirmed_at_that_time():
    # candle 6 exceeds 110, so swing 4 is never confirmed; its close at 111 must not spend anything
    m = mk2(bars_1m(CANDLES[:6] + [(111, 100, 111), (106, 100, 101)]))
    log, plans = play2(m, open_prints())
    assert [e for e in log if e["name"] == "seed"][0]["spent"] == 0 and not plans


def test_day_reset_rebuilds_the_seed_and_leaks_nothing():
    m = mk2(pd.concat([bars_1m(CANDLES + [(111, 100, 111)]), bars_1m(SEED, DAY2)]))
    assert not play2(m, open_prints())[1]  # day 1: swing spent pre-open
    m.reset()
    log, (p,) = play2(m, open_prints(DAY2), DAY2)
    assert p.ctx["swing"] == 110 and m._spent == {("high", m.c15[5].start_ns)}
    assert len(m.c15) == 9 and m.c15[1].start_ns == int(ts(DAY2, 7, 30).value)


@pytest.mark.parametrize("bars", [None, bars_1m(SEED, DAY2)])  # no frame at all / none inside today's window
def test_missing_1m_data_falls_back_to_v1_and_says_so(bars):
    m = mk2(bars)
    pts = build(CANDLES) + [(T13_45 + o, p) for o, p in BREAK_UP]
    log, plans = play2(m, tr(pts))
    assert len(plans) == 1 and plans[0].ctx["swing"] == 110  # exactly the v1 outcome
    (e,) = [e for e in log if e["name"] == "seed_missing"]
    assert e["reason"] == "no_1m_bars"


def sess(*bars):
    """Frame of one-bar sessions: (day, hour, minute) ET."""
    rows = [(ts(d, h, m), 1, 1, 1, 1, 1) for d, h, m in bars]
    return pd.DataFrame(rows, columns=["ts", "open", "high", "low", "close", "volume"]).set_index("ts").sort_index()


def test_seed_window_skips_the_weekend():
    lo, hi = seed_window(date(2026, 3, 9), sess((date(2026, 3, 6), 12, 0)))  # Monday
    assert (lo, hi) == (ts(date(2026, 3, 6), 9, 30), ts(date(2026, 3, 9), 9, 30))  # Friday (EST) -> Monday (EDT)


def test_seed_window_skips_a_holiday_with_no_bars():
    # 12-25 has no bars: the seed starts Wednesday 12-24 09:30, not the weekday 12-25
    lo, hi = seed_window(date(2025, 12, 26), sess((date(2025, 12, 24), 10, 0), (date(2025, 12, 23), 10, 0)))
    assert (lo, hi) == (ts(date(2025, 12, 24), 9, 30), ts(date(2025, 12, 26), 9, 30))


def test_seed_window_counts_an_abbreviated_session():
    half = sess((date(2025, 11, 28), 12, 59), (date(2025, 11, 26), 10, 0))  # 11-28 closes 13:00
    assert seed_window(date(2025, 12, 1), half)[0] == ts(date(2025, 11, 28), 9, 30)


def test_seed_window_is_bounded_and_needs_a_bar_inside_the_session():
    assert seed_window(DAY, sess((DAY - timedelta(days=8), 10, 0))) is None  # 8 days back: out of reach
    assert seed_window(DAY, sess((DAY - timedelta(days=1), 16, 0))) is None  # starts at the close: not a session
    assert seed_window(DAY, sess()) is None


def test_flip_v2_model_loads_and_the_engine_trades_the_seed():
    c = load_config(grid.MODELS_DIR / "flip_v2.toml")
    assert (c.strategy.setup, c.strategy.flip_seed) == ("flip", "overnight")
    assert load_config(grid.MODELS_DIR / "flip.toml").strategy.flip_seed == "off"
    j = FakeJournal()
    e = Engine(c, SimBroker(0.25, 5, 1, 0.75), j, None, bars_1m=bars_1m(SEED))
    for t in open_prints():
        e.on_trade(t)
    (entry,) = j.of("entry")
    assert entry["side"] == "long" and entry["stop"] == 95.5
    assert j.of("phase")[0]["name"] == "seed"


def test_run_model_requires_bars_1m_for_a_seeded_model():
    from levels_bot import analysis
    with pytest.raises(RuntimeError, match="--bars-1m"):
        analysis.run_model("flip_v2", DAY, DAY, "unused.dbn.zst")


def test_seed_judges_each_close_only_against_swings_confirmed_by_then():
    # 105 (idx 2) is confirmed when idx 5 closes at 107 (beyond it): spent. The 110 swing (idx 6) is not known yet
    # then; judging against the final swings instead would find 110 and spend nothing
    c = [(101, 99, 100), (102, 98.5, 100), (105, 99, 100), (103, 98, 100), (102, 97.5, 100), (108, 100, 107),
         (110, 99, 100), (106, 100, 100), (104, 99, 100)]
    log, plans = play2(mk2(bars_1m(c, start=(7, 15))), open_prints()[:1])
    assert [e for e in log if e["name"] == "seed"][0]["spent"] == 1


def test_run_model_reports_seed_missing_days_but_not_the_warmup_day(monkeypatch, tmp_path):
    from levels_bot import analysis
    days = [(DAY, DAY, 1), (DAY2, DAY2, 1)]  # day 1 is the contract's warm-up
    empty = bars_1m([], prior=False)
    empty["instrument_id"] = 1
    monkeypatch.setattr(analysis, "find_days", lambda *a, **k: (days, 0))
    monkeypatch.setattr(analysis, "load", lambda p: type("L", (), {"to_df": lambda self: empty})())
    monkeypatch.setattr(analysis, "day_trades", lambda d: open_prints(d))
    text, out = analysis.run_model("flip_v2", DAY, DAY2, "b", bars_1m="m", root=tmp_path)
    assert "seed_missing days: 1" in text and (out / "summary.txt").read_text() == text
    assert "seed_missing" not in analysis.run_model("flip", DAY, DAY2, "b", root=tmp_path)[0]  # v1: no such line


def test_agg_close_is_the_last_bars_close_and_buckets_are_clock_aligned():
    from levels_bot.candles import NS_PER_MIN
    from levels_bot.flip import _agg
    rows = [(i * NS_PER_MIN, o, h, l, c, v) for i, (o, h, l, c, v) in
            enumerate([(10, 12, 9, 11, 1), (11, 15, 8, 13, 2), (13, 14, 10, 12, 3), (12, 13, 11, 12.5, 4)])]
    a, b = _agg(rows, 3)
    assert (a.open, a.high, a.low, a.close, a.volume) == (10, 15, 8, 12, 6)  # last close, not first/max/min
    assert (b.start_ns, b.open, b.close, b.volume) == (3 * NS_PER_MIN, 12, 12.5, 4)


def test_a_15m_candle_closing_with_the_judged_5m_close_is_known_to_it():
    # swing B (110, idx 5) is confirmed only by the last 15m candle (09:15-09:30), which closes with the last 5m
    # candle. That 5m closes at 106.5: below B (nothing spent). Without the final 15m candle the latest known high is
    # the older swing A (105), which 106.5 would wrongly spend.
    c = [(101, 99, 100), (102, 98.5, 100), (105, 99, 100), (103, 98, 100), (104, 98, 100), (110, 100, 100),
         (106, 100, 100)]
    t = lambda h, m, o, hi, lo, cl: (ts(DAY, h, m), o, hi, lo, cl)
    last = [t(9, 15 + k, 100, 107 if k == 1 else 100, 100, 100) for k in range(14)] + [t(9, 29, 100, 106.5, 100, 106.5)]
    log, plans = play2(mk2(bars_1m(c, extra=last)), open_prints()[:1])
    (e,) = [e for e in log if e["name"] == "seed"]
    assert e["c15"] == 9 and e["spent"] == 0 and not plans


def test_replay_ignores_1m_bars_of_other_contracts(monkeypatch):
    from levels_bot import analysis
    b1 = bars_1m(SEED)
    b1["instrument_id"] = 1
    other = b1.iloc[[len(b1) // 2]].copy()  # a bar from another contract inside the window
    other["instrument_id"] = 2
    allbars = pd.DataFrame({"instrument_id": []}, index=pd.DatetimeIndex([], tz="UTC"))
    monkeypatch.setattr(analysis, "day_trades", lambda p: open_prints())
    _, ev = analysis.replay(analysis.model_config("flip_v2"), [(DAY, "p", 1)], allbars,
                            bars_1m=pd.concat([b1, other]).sort_index())
    (s,) = [e for e in ev if e.get("name") == "seed"]
    assert s["bars_1m"] == len(b1)
