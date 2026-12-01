"""All trade sequences here are hand-built, not market data.

The engine has no strategy yet (M7), so these tests drive its plumbing through `Hook`: a test-only
strategy that goes long on any buy-aggressor trade and short on any sell-aggressor trade.
"""

from datetime import datetime

import pandas as pd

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


STOP, TARGET = 0.75, 2.75  # Hook's stop and target distance in points


def hook(self, trade, day):
    """Test strategy: long on "B", short on "A", fixed stop/target distances."""
    sign = {"B": 1, "A": -1}.get(trade.side)
    if sign:
        self._enter(trade, "long" if sign == 1 else "short", trade.price - sign * STOP,
                    trade.price + sign * TARGET, level="test")


class Hook(Engine):
    _checklist = hook


def cfg(**over):
    return load_config(None, {"min_stop_ticks": 0, **over})


def start(trades, cls=Hook, bars=None, **over):
    broker, journal = FakeBroker(), FakeJournal()
    eng = cls(cfg(**over), broker, journal, bars)
    feed(eng, trades)
    return eng, broker, journal


def feed(eng, trades):
    """Mid-session: on_trade only, so run()'s end-of-data flatten doesn't close positions."""
    for t in trades:
        eng.on_trade(t)


def buy(ss=20, price=100.25, hh=10, mm=0, day=(2026, 3, 4)):
    return Trade(at(hh, mm, ss, day), price, 10, "B")


def test_base_engine_has_no_strategy():
    _, broker, j = start([buy(), Trade(at(10, 0, 21), 100.0, 10, "A")], cls=Engine)
    assert not broker.orders and not j.events


def test_long_entry_stop_target_qty():
    _, broker, j = start([buy()])
    (o,) = broker.orders
    assert (o.side, o.stop, o.target) == ("long", 99.5, 103.0)
    assert o.qty == 7  # 500 // ((0.75 + 2 slips of 0.25) pt * $50 + $5 commission)
    (sig,) = j.of("signal")
    assert sig["taken"] and sig["level"] == "test"
    assert j.of("entry")[0]["price"] == 100.25 and j.of("entry")[0]["level"] == "test"


def test_short_entry_mirror():
    _, broker, _ = start([Trade(at(10, 0, 20), 99.75, 10, "A")])
    (o,) = broker.orders
    assert (o.side, o.stop, o.target, o.qty) == ("short", 100.5, 97.0, 7)


def quiet(ss=0):
    """A no-aggressor print: starts the trading day without triggering the hook."""
    return Trade(at(10, 0, ss), 100.25, 1, "N")


def test_skip_journalled_once_but_new_reason_is_news():
    eng, broker, j = start([quiet()])
    eng.trades_today = eng.cfg.risk.max_trades_per_day
    feed(eng, [buy(20), buy(21)])
    assert not broker.orders and [s["reason"] for s in j.of("signal")] == ["max_trades"]
    eng.trades_today, eng.day_pnl = 0, -eng.cfg.risk.max_daily_loss
    feed(eng, [buy(22)])
    assert [s["reason"] for s in j.of("signal")] == ["max_trades", "max_daily_loss"]


def test_risk_too_wide_skips():
    _, broker, j = start([buy()], risk={"max_loss_per_trade": 30})
    assert not broker.orders and j.of("signal")[0]["reason"] == "risk_too_wide"


def _two_signals(pnl, **risk):
    eng, broker, journal = start([buy()], risk=risk)
    broker.next_close = closed_trade(at(10, 0, 21), pnl)
    eng.on_trade(buy(21))  # closes, then the hook sees another buy
    return broker, journal


def test_max_trades_per_day():
    broker, j = _two_signals(100.0, max_trades_per_day=1)
    assert len(broker.orders) == 1
    assert [e["reason"] for e in j.of("signal")] == [None, "max_trades"]
    assert j.of("exit")[0]["pnl"] == 100.0


def test_max_daily_loss_stops_entries():
    broker, j = _two_signals(-150.0, max_daily_loss=100)
    assert len(broker.orders) == 1
    assert j.of("signal")[-1]["reason"] == "max_daily_loss"


def test_rollover_on_same_engine():
    eng, broker, _ = start([buy()], risk={"max_trades_per_day": 1})
    assert eng.trades_today == 1
    broker.position = None
    eng.on_trade(Trade(at(9, 0, 0, (2026, 3, 5)), 100.25, 1, "N"))
    assert eng.trades_today == 0 and eng.day_pnl == 0


def test_flatten_at_1555_then_no_entries():
    eng, broker, j = start([buy()])
    assert broker.position
    eng.on_trade(Trade(at(15, 54, 59), 100.25, 1, "N"))
    assert broker.flattens == 0
    eng.on_trade(Trade(at(15, 55), 100.25, 1, "N"))
    assert broker.flattens == 1 and j.of("exit")[0]["reason"] == "flatten"
    eng.on_trade(buy(hh=15, mm=56, ss=0))  # would qualify, but the day is over
    assert len(broker.orders) == 1


def test_no_entries_outside_rth():
    _, broker, j = start([buy(hh=8)])
    assert not broker.orders and not j.events


def test_open_position_is_flattened_at_trading_day_roll():
    # a long still open when the 18:00 ET roll arrives (e.g. after an early close)
    _, b, j = start([buy(), Trade(at(18, 0, 1), 100.5, 1, "N")])
    assert b.flattens == 1 and b.position is None and j.of("exit")


def test_run_flattens_open_position_at_feed_end():
    b, j = FakeBroker(), FakeJournal()
    run(ListFeed([buy()]), Hook(cfg(), b, j))
    assert b.flattens == 1 and j.of("exit")[-1]["reason"] == "flatten"


def test_finish_flattens_and_journals():
    eng, b, j = start([buy()])
    eng.finish(Trade(at(10, 0, 30), 100.0, 1, "N"))
    assert b.flattens == 1 and j.of("exit")[0]["reason"] == "flatten"


def _sized_after_loss(day_pnl):
    eng, b, j = start([quiet()])  # the day roll resets day_pnl, so start the day first
    eng.day_pnl = day_pnl
    feed(eng, [buy()])
    return b, j


def test_size_capped_by_remaining_daily_loss():
    b, _ = _sized_after_loss(-865.0)  # $135 left, $67.50 per contract
    assert b.orders[0].qty == 2


def test_no_entry_when_remaining_daily_loss_below_one_contract():
    b, j = _sized_after_loss(-950.0)
    assert not b.orders and j.of("signal")[0]["reason"] == "risk_too_wide"


def test_sim_broker_stop_out_within_max_loss():
    # real SimBroker (slippage + commission) through the engine, then a print at the stop
    c = cfg()
    broker = SimBroker(c.instrument.tick_size, c.instrument.point_value, c.slippage_ticks,
                       c.instrument.commission_per_side)
    run(ListFeed([buy(), Trade(at(10, 0, 30), 99.5, 1, "N")]), Hook(c, broker, FakeJournal()))
    (ct,) = broker.closed
    assert ct.reason == "stop" and -c.risk.max_loss_per_trade <= ct.pnl < 0


def test_target_inside_slippage_skips_no_room():
    class Near(Engine):
        def _checklist(self, trade, day):
            self._enter(trade, "long", trade.price - 1.0, trade.price + 0.25)  # 1 tick: slippage eats it
    _, broker, j = start([buy()], cls=Near)
    assert not broker.orders and j.of("signal")[0]["reason"] == "no_room"


def test_wrong_side_stop_skips():
    class Bad(Engine):
        def _checklist(self, trade, day):
            self._enter(trade, "long", trade.price + 1.0, trade.price + 3.0)
    _, broker, j = start([buy()], cls=Bad)
    assert not broker.orders and j.of("signal")[0]["reason"] == "bad_stop"


def test_too_tight_stop_skips():
    _, broker, j = start([buy()], min_stop_ticks=4)  # Hook's stop is 3 ticks away
    assert not broker.orders and j.of("signal")[0]["reason"] == "too_tight"


def test_off_grid_stop_snaps_away_from_entry_long_and_short():
    # a level between ticks (like RTH_mid) must not give an off-grid stop
    class OffGrid(Engine):
        def _checklist(self, trade, day):
            sign = 1 if trade.side == "B" else -1
            self._enter(trade, "long" if sign == 1 else "short", trade.price - sign * 0.65, trade.price + sign * 3)
    _, b, _ = start([buy()], cls=OffGrid)
    assert b.orders[0].stop == 99.5  # 100.25 - 0.65 = 99.6 -> 99.5
    _, b, _ = start([Trade(at(10, 0, 20), 99.75, 10, "A")], cls=OffGrid)
    assert b.orders[0].stop == 100.5  # 99.75 + 0.65 = 100.4 -> 100.5


def test_trading_false_tracks_state_but_never_enters():
    eng = Hook(cfg(), FakeBroker(), FakeJournal())
    eng.trading = False
    feed(eng, [buy()])
    assert not eng.broker.orders and not eng.journal.of("signal")
    assert eng._rth[eng._day][100.25] == 10
    eng.trading = True
    feed(eng, [buy(22)])
    assert len(eng.broker.orders) == 1


# Levels: prior RTH session and higher-timeframe highs/lows.

def _session(day, prices):
    return [Trade(at(10, 0, i, day), p, 1, "N") for i, p in enumerate(prices)]


THU, FRI, MON = (2026, 3, 5), (2026, 3, 6), (2026, 3, 9)


def _monday_levels(days):
    eng = Engine(cfg(), FakeBroker(), FakeJournal())
    for day, prices in days.items():
        feed(eng, _session(day, prices))
    t = Trade(at(10, 0, 0, MON), 4005.0, 1, "N")
    eng.on_trade(t)
    return dict(eng._levels(t, eng._day))


def test_prior_rth_session_is_friday_over_weekend():
    lv = _monday_levels({THU: [3900, 3950, 3925], FRI: [4000, 4010, 4005]})
    assert (lv["RTH_high"], lv["RTH_low"], lv["RTH_mid"]) == (4010, 4000, 4005)


def test_prior_rth_session_skips_day_without_trades():
    # No Friday trades (holiday): Monday must use Thursday, not nothing and not Monday itself.
    assert _monday_levels({THU: [4000, 4010, 4005]})["RTH_high"] == 4010


def _bars():
    idx = pd.date_range("2026-03-03 18:00", periods=30, freq="h", tz=ET)
    return pd.DataFrame({"open": 1.0, "high": 110.0, "low": 90.0, "close": 1.0, "volume": 1}, index=idx)


def _count_prior_calls(monkeypatch):
    calls = []
    real = engine_mod.prior_levels
    monkeypatch.setattr(engine_mod, "prior_levels", lambda df, now: calls.append(now) or real(df, now))
    return calls


def test_prior_levels_called_once_per_hour(monkeypatch):
    calls = _count_prior_calls(monkeypatch)
    eng = Engine(cfg(), FakeBroker(), FakeJournal(), _bars())
    for h, m in [(10, 0), (10, 10), (10, 59), (11, 0), (11, 30)]:
        eng._levels(Trade(at(h, m), 100.0, 1, "N"), eng._day)
    assert len(calls) == 2
    assert eng._prior["1H_high"] == 110.0


def test_prior_cache_shared_between_engines(monkeypatch):
    calls = _count_prior_calls(monkeypatch)
    cache = {}
    for _ in range(2):
        eng = Engine(cfg(), FakeBroker(), FakeJournal(), _bars(), cache)
        eng._levels(Trade(at(10, 0), 100.0, 1, "N"), eng._day)
        eng._levels(Trade(at(10, 1), 100.0, 1, "N"), eng._day)
        assert eng._prior["1H_high"] == 110.0
    assert len(calls) == 1


def test_context_cannot_overwrite_core_journal_fields():
    class Clash(Engine):
        def _checklist(self, trade, day):
            self._enter(trade, "long", trade.price - 1, trade.price + 3, price=1.0, qty=99, level="x")
    _, b, j = start([buy()], cls=Clash)
    assert j.of("signal")[0]["price"] == 100.25 and j.of("entry")[0]["qty"] == b.orders[0].qty != 99
    assert j.of("entry")[0]["level"] == "x"
