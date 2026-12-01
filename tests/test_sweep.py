"""Sweep model tests (STRATEGY.md section 9, model 5). All bars and prints are HAND-BUILT, not market data.

Scenario (Wed 2026-03-04, tick 0.25): prior trading day (03-03) high 120 / low 80 from one 11:00 hour; today the 4H
levels add 112 (03:00 bump) and 88 (06:00 dip), plus 105 / 100 from every other hour.
"""

from datetime import date

import pytest

from levels_bot.broker import SimBroker
from levels_bot.config import load_config
from levels_bot.engine import Engine, run
from levels_bot.sweep import Sweep
from levels_bot.types import Trade

from test_engine import FakeJournal, at
from test_keylevel import bars_1h

DAY = date(2026, 3, 4)
BARS = bars_1h(start="2026-03-02 18:00", extra=[("2026-03-03 11:00", 120, 80)])


def cfg(**strategy):
    return load_config(None, {"strategy": {"setup": "sweep", "bias_min": 0, "flow_min": 0, **strategy}})


def mk(bars=BARS, **strategy):
    return Sweep(cfg(**strategy).strategy, 0.25, bars)


def prints(*pts, hh=9, mm=30):
    """(minute offset, price) pairs from hh:mm as size-1 prints."""
    return [Trade(at(hh, mm + o, 0), p, 1, "N") for o, p in pts]


def play(m, trades):
    log, plans = [], []
    for t in trades:
        m.on_trade(t, DAY, log.append)
        if m.plan:
            plans.append(m.plan)
    return log, plans


def names(log):
    return [e["name"] for e in log]


# 120.25 pierces the high; 5m candle 09:30-09:35 closes 119.5 (inside); the 09:36 print is the entry
HIGH_SWEEP = [(0, 119), (1, 120.25), (2, 121), (3, 119.5)]


def test_no_entry_without_a_pierce():
    log, plans = play(mk(), prints((0, 119), (1, 120), (2, 119.5), (6, 119)))  # 120 touches the high, no tick beyond
    assert not plans and not log


def test_pierce_without_a_reclaim_close_does_nothing():
    log, plans = play(mk(), prints((0, 119), (1, 120.25), (4, 120.5), (6, 120.25)))  # candle closes 120.5, above
    assert not plans and names(log) == ["sweep"]


def test_reclaim_close_enters_short_at_market_on_the_next_print():
    log, plans = play(mk(), prints(*HIGH_SWEEP, (4, 119.75), (6, 119.25)))
    (p,) = plans
    assert (p.side, p.limit, p.stop, p.target) == ("short", None, 121.5, 112.5)  # extreme 121 + 2 ticks; 112 + 2 ticks
    assert names(log) == ["sweep", "reclaim", "entry"] and log[-1]["ts_ns"] == at(9, 36)


def test_later_candle_reclaim_uses_the_extreme_since_the_pierce():
    log, plans = play(mk(), prints((0, 119), (1, 120.25), (4, 120.5), (6, 122), (8, 119.75), (11, 119.5)))
    (p,) = plans  # candle 1 closed above (nothing), candle 2 closes 119.75 inside; extreme 122
    assert p.stop == 122.5 and plans[0].side == "short"


def test_low_sweep_enters_long_with_stop_below_the_extreme_and_target_at_the_next_level():
    log, plans = play(mk(), prints((0, 81), (1, 79.75), (2, 79), (3, 80.5), (4, 80.75), (6, 80.5)))
    (p,) = plans
    assert (p.side, p.limit, p.stop, p.target) == ("long", None, 78.5, 99.5)  # nearest level >= 1 pt up is 100 (the 88 low is in a 4H bin still open at 09:30)


def test_outside_a_kill_zone_is_skipped():
    log, plans = play(mk(), prints(*HIGH_SWEEP, (4, 119.75), (6, 119.25), hh=12, mm=0))
    assert not plans and log[-1]["name"] == "skip" and log[-1]["reason"] == "killzone"


def test_am_only_kill_zones_skip_the_pm_reclaim():
    log, plans = play(mk(killzones="am"), prints(*HIGH_SWEEP, (4, 119.75), (6, 119.25), hh=13, mm=30))
    assert not plans and log[-1]["reason"] == "killzone"
    assert plays_pm(mk(killzones="ampm"))


def plays_pm(m):
    return play(m, prints(*HIGH_SWEEP, (4, 119.75), (6, 119.25), hh=13, mm=30))[1]


def test_no_level_in_the_trade_direction_skips_no_target():
    bars = bars_1h(start="2026-03-02 18:00", bump=False, dip=False)  # levels: only 105 / 100
    log, plans = play(mk(bars), prints((0, 104), (1, 105.25), (2, 105.5), (3, 104.75), (4, 104.5), (6, 100.25)))
    assert not plans and log[-1]["reason"] == "no_target"  # entry 100.25: nothing >= 4 ticks below


def test_once_per_side_per_day_but_both_sides_allowed():
    m = mk()
    _, plans = play(m, prints(*HIGH_SWEEP, (4, 119.75), (6, 119.25), (7, 120.5), (8, 121), (10, 119.5), (12, 119)))
    assert len(plans) == 1  # second high sweep ignored
    _, plans = play(m, prints((20, 80.5), (21, 79.75), (22, 80.5), (26, 80.75)))
    assert [p.side for p in plans] == ["long"]


def test_skipped_side_is_also_used_up():
    m = mk()
    play(m, prints(*HIGH_SWEEP, (4, 119.75), (6, 119.25), hh=12, mm=0))  # skipped: killzone
    _, plans = play(m, prints((30, 120.25), (31, 119.5), (36, 119.25), hh=12, mm=0))
    assert not plans


def test_reset_clears_the_day():
    m = mk()
    play(m, prints(*HIGH_SWEEP, (4, 119.75), (6, 119.25)))
    m.reset()
    assert play(m, prints(*HIGH_SWEEP, (4, 119.75), (6, 119.25)))[1]


def test_pierce_ticks_is_wired():
    t = prints((0, 119), (1, 120.25), (2, 119.5), (6, 119.25))  # 1 tick beyond
    assert play(mk(sweep_pierce_ticks=1), t)[1] and not play(mk(sweep_pierce_ticks=2), t)[1]


def test_stop_buffer_ticks_is_wired():
    (p,) = play(mk(stop_buffer_ticks=4), prints(*HIGH_SWEEP, (4, 119.75), (6, 119.25)))[1]
    assert p.stop == 122


def test_engine_selects_sweep_and_enters_at_market():
    c = cfg()
    j = FakeJournal()
    e = Engine(c, SimBroker(0.25, 5, 1, 0.75), j, BARS)
    assert isinstance(e.strat, Sweep)
    run(prints(*HIGH_SWEEP, (4, 119.75), (6, 119.25)), e)
    (entry,) = [r for r in j.events if r["type"] == "entry"]
    assert (entry["side"], entry["stop"], entry["target"]) == ("short", 121.5, 112.5)
    assert entry["price"] == 119.0  # market fill: print 119.25 less one tick of slippage


def test_config_allows_sweep_with_bias_off_and_rejects_it_for_mmm():
    assert cfg().strategy.setup == "sweep"
    with pytest.raises(ValueError, match="bias_min 0"):
        load_config(None, {"strategy": {"setup": "mmm", "bias_min": 0}})
