"""Structure flip model tests (STRATEGY.md section 11). All prints are HAND-BUILT, not market data.

Seven 15m candles from 12:00 ET (Wed 2026-03-04, tick 0.25). Candle 4 is the swing high (110) and candle 2 the swing
low (96); it is confirmed only once candle 6 has closed, i.e. on the first print at 13:45 (inside the PM kill zone).
"""

import math
from datetime import date

import pytest

from levels_bot import grid
from levels_bot.broker import SimBroker
from levels_bot.confidence import atr
from levels_bot.config import load_config
from levels_bot.engine import Engine, run
from levels_bot.flip import Flip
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
