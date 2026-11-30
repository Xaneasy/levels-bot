"""All trade sequences here are hand-built, not market data."""

from datetime import datetime

import pandas as pd
import pytest

from levels_bot import engine as engine_mod
from levels_bot.broker import SimBroker
from levels_bot.config import load_config
from levels_bot.engine import Engine, run
from levels_bot.sessions import ET
from levels_bot.types import ClosedTrade, ListFeed, Trade


class FakeBroker:
    def __init__(self):
        self.position, self.orders, self.next_close, self.flattens = None, [], None, 0

    def submit(self, order, trade):
        self.orders.append(order)
        self.position = order
        return trade.price

    def on_trade(self, trade):
        closed, self.next_close = self.next_close, None
        if closed:
            self.position = None
        return closed

    def flatten(self, trade):
        if self.position is None:
            return None
        self.flattens += 1
        self.position = None
        return closed_trade(trade.ts_ns, -10.0, "flatten")


class FakeJournal:
    def __init__(self):
        self.events = []

    def record(self, event):
        self.events.append(event)

    def of(self, kind):
        return [e for e in self.events if e["type"] == kind]


def closed_trade(ts_ns, pnl, reason="stop"):
    return ClosedTrade("long", 1, ts_ns, 100.0, ts_ns, 100.0, reason, 5.0, pnl)


def at(hh, mm, ss=0, day=(2026, 3, 4)):  # Wed 2026-03-04, EST
    return int(datetime(*day, hh, mm, ss, tzinfo=ET).timestamp() * 1e9)


def cfg(tmp_path, **sections):
    sections.setdefault("delta", {}).setdefault("min_volume", 5)
    sections.setdefault("swing", {}).setdefault("min_move_ticks", 8)  # 2 points
    p = tmp_path / "c.toml"
    # hand-built fixtures pin 2-tick stops (default is 4) and no floor; too_tight has its own tests
    p.write_text("min_stop_ticks = 0\nstop_ticks = 2\n" + "".join(f"[{s}]\n" + "".join(f"{k} = {v}\n" for k, v in kv.items())
                         for s, kv in sections.items()))
    return load_config(p)


def setup(prices, start=(10, 0, 0), day=(2026, 3, 4)):
    """Side-"N" trades one second apart: move the swing tracker, leave delta empty."""
    h, m, s = start
    return [Trade(at(h, m, s + i, day), p, 1, "N") for i, p in enumerate(prices)]


# Long setup: support 100.00 and resistance 103.00 alive; the final trade arrives at 100.25.
LONG = [100, 101, 102, 103, 101]
SHORT = [100, 98, 97, 99]  # resistance 100.00 and support 97.00 alive


def long_trades(final_side="B", final_price=100.25, final_size=10):
    t = setup(LONG)
    return t + [Trade(at(10, 0, 20), final_price, final_size, final_side)]


def start(tmp_path, trades, bars=None, **sections):
    broker, journal = FakeBroker(), FakeJournal()
    eng = Engine(cfg(tmp_path, **sections), broker, journal, bars)
    feed(eng, trades)
    return eng, broker, journal


def feed(eng, trades):
    """Mid-session: on_trade only, so run()'s end-of-data flatten doesn't close positions."""
    for t in trades:
        eng.on_trade(t)


def test_long_entry_stop_target_qty(tmp_path):
    _, broker, j = start(tmp_path, long_trades())
    (o,) = broker.orders
    assert (o.side, o.stop, o.target) == ("long", 99.5, 103.0)
    assert o.qty == 7  # 500 // ((0.75 + 2 slips of 0.25) pt * $50 + $5 commission)
    (sig,) = j.of("signal")
    assert sig["taken"] and sig["level"] == "swing" and sig["level_price"] == 100.0
    assert (sig["buy_volume"], sig["sell_volume"], sig["delta"]) == (10, 0, 10)
    assert j.of("entry")[0]["price"] == 100.25


def test_short_entry_mirror(tmp_path):
    trades = setup(SHORT) + [Trade(at(10, 0, 20), 99.75, 10, "A")]
    _, broker, j = start(tmp_path, trades)
    (o,) = broker.orders
    assert (o.side, o.stop, o.target, o.qty) == ("short", 100.5, 97.0, 7)
    assert j.of("signal")[0]["delta"] == -10


def test_no_entry_without_influx(tmp_path):
    trades = setup(LONG) + [Trade(at(10, 0, 20), 100.25, 3, "B"), Trade(at(10, 0, 21), 100.25, 3, "A")]
    _, broker, j = start(tmp_path, trades)
    assert not broker.orders and not j.events


def test_no_entry_away_from_level(tmp_path):
    _, broker, j = start(tmp_path, long_trades(final_price=101.5))
    assert not broker.orders and not j.events


def test_no_target_skips_and_journals_once(tmp_path):
    trades = setup([100, 101, 102, 100.25]) + [
        Trade(at(10, 0, 20), 100.25, 10, "B"), Trade(at(10, 0, 21), 100.25, 10, "B")]
    _, broker, j = start(tmp_path, trades)
    assert not broker.orders
    (sig,) = j.of("signal")  # second identical skip is not journalled again
    assert not sig["taken"] and sig["reason"] == "no_target"


def test_same_setup_skipped_for_new_reason_is_journalled(tmp_path):
    trades = setup([100, 101, 102, 100.25]) + [Trade(at(10, 0, 20), 100.25, 10, "B")]
    eng, _, j = start(tmp_path, trades)
    eng.trades_today = eng.cfg.risk.max_trades_per_day  # later the same day the trade cap is hit
    eng.on_trade(Trade(at(10, 0, 21), 100.25, 10, "B"))
    assert [s["reason"] for s in j.of("signal")] == ["no_target", "max_trades"]


def test_risk_too_wide_skips(tmp_path):
    _, broker, j = start(tmp_path, long_trades(), risk={"max_loss_per_trade": 30})
    assert not broker.orders and j.of("signal")[0]["reason"] == "risk_too_wide"


def _two_signals(tmp_path, pnl, **risk):
    broker, journal = FakeBroker(), FakeJournal()
    eng = Engine(cfg(tmp_path, risk=risk), broker, journal)
    feed(eng, long_trades())
    broker.next_close = closed_trade(at(10, 0, 21), pnl)
    eng.on_trade(Trade(at(10, 0, 21), 100.25, 10, "B"))  # closes, then checklist sees the same setup
    return broker, journal


def test_max_trades_per_day(tmp_path):
    broker, j = _two_signals(tmp_path, 100.0, max_trades_per_day=1)
    assert len(broker.orders) == 1
    assert [e["reason"] for e in j.of("signal")] == [None, "max_trades"]
    assert j.of("exit")[0]["pnl"] == 100.0


def test_max_daily_loss_stops_entries(tmp_path):
    broker, j = _two_signals(tmp_path, -150.0, max_daily_loss=100)
    assert len(broker.orders) == 1
    assert j.of("signal")[-1]["reason"] == "max_daily_loss"


def test_rollover_on_same_engine(tmp_path):
    broker, journal = FakeBroker(), FakeJournal()
    eng = Engine(cfg(tmp_path, risk={"max_trades_per_day": 1}), broker, journal)
    feed(eng, long_trades())
    assert eng.trades_today == 1
    broker.position = None
    eng.on_trade(Trade(at(9, 0, 0, (2026, 3, 5)), 100.25, 1, "N"))
    assert eng.trades_today == 0 and eng.day_pnl == 0


def test_flatten_at_1555_then_no_entries(tmp_path):
    eng, broker, j = start(tmp_path, long_trades())
    assert broker.position
    eng.on_trade(Trade(at(15, 54, 59), 100.25, 1, "N"))
    assert broker.flattens == 0
    eng.on_trade(Trade(at(15, 55), 100.25, 1, "N"))
    assert broker.flattens == 1 and j.of("exit")[0]["reason"] == "flatten"
    eng.on_trade(Trade(at(15, 56), 100.25, 10, "B"))  # would qualify, but the day is over
    assert len(broker.orders) == 1


def test_no_entries_outside_rth(tmp_path):
    trades = setup(LONG, start=(8, 0, 0)) + [Trade(at(8, 0, 20), 100.25, 10, "B")]
    _, broker, j = start(tmp_path, trades)
    assert not broker.orders and not j.events


def _monday(tmp_path, days, price=4005.25, **sections):
    """Prior RTH days (Thu 03-05 3900-3950, Fri 03-06 4000-4010) then Monday 03-09 at Friday's mid."""
    trades = []
    for day, prices in days.items():
        trades += setup(prices, day=day)
    trades.append(Trade(at(10, 0, 0, (2026, 3, 9)), price, 10, "B"))
    return start(tmp_path, trades, swing={"min_move_ticks": 100000}, **sections)


THU, FRI = (2026, 3, 5), (2026, 3, 6)


def test_prior_rth_session_is_friday_over_weekend(tmp_path):
    _, broker, j = _monday(tmp_path, {THU: [3900, 3950, 3925], FRI: [4000, 4010, 4005]})
    sig = j.of("signal")[0]
    assert (sig["level"], sig["level_price"], sig["target"]) == ("RTH_mid", 4005.0, 4010.0)
    assert broker.orders[0].stop == 4004.5


def test_prior_rth_session_skips_day_without_trades(tmp_path):
    # No Friday trades (holiday): Monday must use Thursday, not nothing and not Monday itself.
    _, broker, j = _monday(tmp_path, {THU: [4000, 4010, 4005]})
    assert j.of("signal")[0]["level"] == "RTH_mid"


def test_prior_levels_called_once_per_hour(tmp_path, monkeypatch):
    calls = []
    real = engine_mod.prior_levels
    monkeypatch.setattr(engine_mod, "prior_levels", lambda df, now: calls.append(now) or real(df, now))
    idx = pd.date_range("2026-03-03 18:00", periods=30, freq="h", tz=ET)
    bars = pd.DataFrame({"open": 1.0, "high": 110.0, "low": 90.0, "close": 1.0, "volume": 1}, index=idx)
    eng, *_ = start(tmp_path, [Trade(at(h, m), 100.0, 1, "N") for h, m in
                               [(10, 0), (10, 10), (10, 59), (11, 0), (11, 30)]], bars)
    assert len(calls) == 0  # lazily computed only when the checklist needs levels
    for h, m in [(10, 0), (10, 10), (10, 59), (11, 0), (11, 30)]:
        eng.on_trade(Trade(at(h, m), 100.0, 10, "B"))
    assert len(calls) == 2
    assert eng._prior["1H_high"] == 110.0


def test_run_flattens_open_position_at_feed_end(tmp_path):
    # hand-built, not market data: the entry is the last trade, so only run() can close it
    b, j = FakeBroker(), FakeJournal()
    run(ListFeed(long_trades()), Engine(cfg(tmp_path), b, j))
    assert b.flattens == 1 and j.of("exit")[-1]["reason"] == "flatten"


class _Levels(Engine):  # hand-built, not market data: fixed levels instead of swings
    def _levels(self, trade, day):
        return [("resist", 100.5), ("support", 100.0), ("far", 103.0)]


def test_long_ignores_resistance_above_price(tmp_path):
    j = FakeJournal()
    _Levels(cfg(tmp_path), FakeBroker(), j).on_trade(Trade(at(10, 0, 20), 100.25, 10, "B"))
    assert j.of("signal")[0]["level"] == "support"


def test_short_ignores_support_below_price(tmp_path):
    class Mirror(Engine):
        def _levels(self, trade, day):
            return [("support", 99.75), ("resist", 100.0), ("far", 97.0)]
    j = FakeJournal()
    Mirror(cfg(tmp_path), FakeBroker(), j).on_trade(Trade(at(10, 0, 20), 99.75 + 0.0, 10, "A"))
    assert j.of("signal")[0]["level"] == "support"  # level == px counts for both sides


def _sized_after_loss(tmp_path, day_pnl):
    b, j = FakeBroker(), FakeJournal()
    eng = Engine(cfg(tmp_path), b, j)
    feed(eng, setup(LONG))
    eng.day_pnl = day_pnl
    eng.on_trade(Trade(at(10, 0, 20), 100.25, 10, "B"))
    return b, j


def test_size_capped_by_remaining_daily_loss(tmp_path):
    b, _ = _sized_after_loss(tmp_path, -865.0)  # $135 left, $67.50 per contract
    assert b.orders[0].qty == 2


def test_no_entry_when_remaining_daily_loss_below_one_contract(tmp_path):
    b, j = _sized_after_loss(tmp_path, -950.0)
    assert not b.orders and j.of("signal")[0]["reason"] == "risk_too_wide"


def test_sim_broker_stop_out_within_max_loss(tmp_path):
    # hand-built: real SimBroker (slippage + commission) through the engine, then a print at the stop (a true gap can exceed the cap)
    c = cfg(tmp_path)
    broker = SimBroker(c.instrument.tick_size, c.instrument.point_value, c.slippage_ticks,
                       c.instrument.commission_per_side)
    run(ListFeed(long_trades() + [Trade(at(10, 0, 30), 99.5, 1, "N")]), Engine(c, broker, FakeJournal()))
    (ct,) = broker.closed
    assert ct.reason == "stop" and -c.risk.max_loss_per_trade <= ct.pnl < 0


def test_finish_flattens_and_journals(tmp_path):
    eng, b, j = start(tmp_path, long_trades())
    eng.finish(Trade(at(10, 0, 30), 100.0, 1, "N"))
    assert b.flattens == 1 and j.of("exit")[0]["reason"] == "flatten"


def test_target_is_nearest_level_ahead_even_inside_band(tmp_path):
    # Friday RTH 4000-4001: mid 4000.5 sits 2 ticks above a long at the 4000 low.
    _, broker, j = _monday(tmp_path, {FRI: [4000, 4001, 4000.5]}, price=4000.0)
    assert broker.orders[0].target == 4000.5


def test_target_inside_slippage_skips_no_room(tmp_path):
    # Friday RTH 4000-4000.5: a long at the 4000.25 mid has the high 1 tick ahead, all eaten by slippage.
    _, broker, j = _monday(tmp_path, {FRI: [4000, 4000.5, 4000.25]}, price=4000.25)
    assert not broker.orders and j.of("signal")[0]["reason"] == "no_room"


def _engine(tmp_path, strategy=None, **kw):
    cfg(tmp_path)  # writes tmp_path/c.toml
    c = load_config(tmp_path / "c.toml", {"strategy": strategy or {}})
    b, j = FakeBroker(), FakeJournal()
    return Engine(c, b, j, **kw), b, j


def test_dead_day_blocks_reentry_at_stopped_level_allow_does_not(tmp_path):
    # hand-built: long at swing support 100, stopped out, then the same setup again
    def run_two(reentry):
        eng, b, j = _engine(tmp_path, {"reentry": reentry})
        feed(eng, long_trades())
        b.next_close = closed_trade(at(10, 0, 21), -50.0, "stop")
        feed(eng, [Trade(at(10, 0, 21), 100.25, 1, "N")])
        feed(eng, [Trade(at(10, 0, 22), 100.25, 10, "B")])
        return len(b.orders)
    assert run_two("allow") == 2
    assert run_two("dead_day") == 1


def test_past_band_target_skips_level_inside_band(tmp_path):
    # Friday RTH 4000-4001: mid 4000.5 is inside the band of a long at 4000.
    for target, expect in [("nearest", 4000.5), ("past_band", 4001.0)]:
        sub = tmp_path / target
        sub.mkdir()
        _, broker, _ = _monday(sub, {FRI: [4000, 4001, 4000.5]}, price=4000.0, strategy={"target": f'"{target}"'})
        assert broker.orders[0].target == expect


def test_vwap_and_poc_levels_from_prior_session(tmp_path):
    # hand-built Friday: 3 @ 4000 (size 1 each), 4010 once -> poc 4000, vwap 4002.5
    for med, expect in [("vwap", 4002.5), ("poc", 4000.0)]:
        sub = tmp_path / med
        sub.mkdir()
        eng, _, _ = _monday(sub, {FRI: [4000, 4000, 4000, 4010]}, price=4000.0, strategy={"median": f'"{med}"'})
        assert dict(eng._levels(Trade(at(10, 0, 0, (2026, 3, 9)), 4000.0, 1, "N"), eng._day))[f"RTH_{med}"] == expect


def test_prior_cache_shared_between_engines(tmp_path, monkeypatch):
    calls = []
    real = engine_mod.prior_levels
    monkeypatch.setattr(engine_mod, "prior_levels", lambda df, now: calls.append(now) or real(df, now))
    idx = pd.date_range("2026-03-03 18:00", periods=30, freq="h", tz=ET)
    bars = pd.DataFrame({"open": 1.0, "high": 110.0, "low": 90.0, "close": 1.0, "volume": 1}, index=idx)
    cache = {}
    for _ in range(2):
        eng, *_ = _engine(tmp_path, bars_1h=bars, prior_cache=cache)
        eng.on_trade(Trade(at(10, 0), 100.0, 10, "B"))
        eng.on_trade(Trade(at(10, 1), 100.0, 10, "B"))
        assert eng._prior["1H_high"] == 110.0
    assert len(calls) == 1


def test_trading_false_tracks_state_but_never_enters(tmp_path):
    eng, b, j = _engine(tmp_path)
    eng.trading = False
    feed(eng, long_trades())
    assert not b.orders and not j.of("signal")
    assert eng._rth[eng._day][100.25] == 10
    eng.trading = True
    feed(eng, [Trade(at(10, 0, 22), 100.25, 10, "B")])
    assert len(b.orders) == 1


def test_dead_day_blocks_same_price_under_another_name(tmp_path):
    # hand-built: D_low and RTH_low share 100; a stop at one kills the price, not just the name
    eng, b, j = _engine(tmp_path, {"reentry": "dead_day"})
    feed(eng, long_trades())
    b.next_close = closed_trade(at(10, 0, 21), -50.0, "stop")
    feed(eng, [Trade(at(10, 0, 21), 100.25, 1, "N")])
    eng._levels = lambda trade, day: [("D_low", 100.0), ("RTH_low", 100.0), ("R", 103.0)]
    feed(eng, [Trade(at(10, 0, 22), 100.25, 10, "B")])
    assert len(b.orders) == 1


def test_open_position_is_flattened_at_trading_day_roll(tmp_path):
    # hand-built: a long still open when the 18:00 ET roll arrives (e.g. after an early close)
    eng, b, j = _engine(tmp_path, {"reentry": "dead_day"})
    feed(eng, long_trades())
    assert b.position is not None
    feed(eng, [Trade(at(18, 0, 1), 100.5, 1, "N")])  # first trade of the next trading day
    assert b.flattens == 1 and b.position is None and j.of("exit")


# Hand-built Friday 4000-4010: a long at 4005.25 uses RTH_mid 4005, target RTH_high 4010, support RTH_low 4000.
_FRI = {FRI: [4000, 4010, 4005]}


@pytest.mark.parametrize("strategy, stop, target", [
    ({"stop": '"structure"'}, 3999.5, 4010.0),                      # RTH_low 4000 minus 2-tick pad
    ({"stop": '"ratio2"'}, 4002.75, 4010.0),                        # 4.75/2 = 9.5 ticks -> 10 (away)
    ({"stop": '"ratio3"'}, 4003.5, 4010.0),                         # 4.75/3 = 6.33 ticks -> 7 (away)
    ({"target": '"r2"'}, 4004.5, 4006.75),                          # fixed stop 0.75 away, 2R
    ({"target": '"r3"'}, 4004.5, 4007.5),
    ({"stop": '"structure"', "target": '"r2"'}, 3999.5, 4016.75),
])
def test_stop_and_target_modes(tmp_path, strategy, stop, target):
    _, broker, _ = _monday(tmp_path, _FRI, strategy=strategy)
    assert (broker.orders[0].stop, broker.orders[0].target) == (stop, target)


def test_r_target_rounds_toward_entry(tmp_path):
    # hand-built: prior vwap 4000.2 is off the tick grid; stop 3999.7 snaps to 3999.5 (3 ticks), 2R = 6 ticks
    _, broker, _ = _monday(tmp_path, {FRI: [4000, 4000, 4000, 4000, 4001]}, price=4000.25,
                           strategy={"median": '"vwap"', "target": '"r2"'})
    assert (broker.orders[0].stop, broker.orders[0].target) == (3999.5, 4001.75)


def test_structure_stop_without_level_beyond_skips(tmp_path):
    # LONG setup: only support 100 and resistance 103, nothing below the entry level
    _, broker, j = start(tmp_path, long_trades(), strategy={"stop": '"structure"'})
    assert not broker.orders and j.of("signal")[0]["reason"] == "no_stop_level"


def test_ratio_stop_without_target_skips(tmp_path):
    _, broker, j = start(tmp_path, setup([100, 101, 102, 100.25]) + [Trade(at(10, 0, 20), 100.25, 10, "B")],
                         strategy={"stop": '"ratio2"'})
    assert not broker.orders and j.of("signal")[0]["reason"] == "no_target"


def test_too_tight_stop_skips(tmp_path):
    cfg(tmp_path)
    c = load_config(tmp_path / "c.toml", {"min_stop_ticks": 4})
    broker, j = FakeBroker(), FakeJournal()
    feed(Engine(c, broker, j), long_trades())  # stop 99.5 is 3 ticks from 100.25
    assert not broker.orders and j.of("signal")[0]["reason"] == "too_tight"


def test_off_grid_level_stop_snaps_away_from_entry_long_and_short(tmp_path):
    # hand-built: a level between ticks (like RTH_mid/vwap) must not give an off-grid stop
    eng, b, _ = _engine(tmp_path)
    eng._levels = lambda trade, day: [("mid", 100.1), ("t", 103.0)]
    feed(eng, long_trades())
    assert b.orders[0].stop == 99.5  # 100.1 - 2 ticks = 99.6 -> 99.5
    eng, b, _ = _engine(tmp_path)
    eng._levels = lambda trade, day: [("mid", 99.9), ("t", 97.0)]
    feed(eng, setup(SHORT) + [Trade(at(10, 0, 20), 99.75, 10, "A")])
    assert b.orders[0].stop == 100.5  # 99.9 + 2 ticks = 100.4 -> 100.5
