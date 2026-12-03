"""All trade sequences here are hand-built, not market data.

The engine has no strategy yet (M7), so these tests drive its plumbing through `Hook`: a test-only
strategy that goes long on any buy-aggressor trade and short on any sell-aggressor trade.
"""

from datetime import datetime

import pandas as pd
import pytest

from levels_bot import engine as engine_mod
from levels_bot.broker import SimBroker
from levels_bot.config import load_config
from levels_bot.engine import Engine, run
from levels_bot.mmm import Plan
from levels_bot.sessions import ET
from levels_bot.types import ClosedTrade, ListFeed, Trade


class FakeBroker:
    def __init__(self):
        self.position, self.orders, self.next_close, self.flattens = None, [], None, 0
        self.pending, self.fill = None, None

    def submit(self, order, trade):
        self.orders.append(order)
        if order.limit is not None:
            self.pending = order
            return order.limit
        self.position = order
        return trade.price

    def cancel(self):
        o, self.pending = self.pending, None
        return o

    def pop_fill(self):
        f, self.fill = self.fill, None
        return f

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
    # ES / $500 / $1000 / 5 trades: the sizing expectations below predate the MES / $400 defaults
    risk = {"max_loss_per_trade": 500, "max_daily_loss": 1000, "max_trades_per_day": 5, **over.pop("risk", {})}
    return load_config(None, {"symbol": "ES", "min_stop_ticks": 0, **over, "risk": risk})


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


def test_base_engine_without_bias_does_not_trade():
    # no 1H bars -> bias 0 -> the Market Maker Model stands aside; only the bias phase is journalled
    _, broker, j = start([buy(), Trade(at(10, 0, 21), 100.0, 10, "A")], cls=Engine)
    assert not broker.orders and [e["name"] for e in j.of("phase")] == ["bias"] and len(j.events) == 1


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


# --- M8: limit entries and account (hand-built sequences) ---

def limit_engine(limit=100.0, stop=99.0, target=103.0, side="long", mult=1.0, **over):
    """Sim broker + a strategy that places one limit order when it sees a 'N' print and nothing is pending."""
    c = cfg(**over)
    broker, j = SimBroker(0.25, 50, 1, 2.5), FakeJournal()

    class L(Engine):
        def _checklist(self, trade, day):
            if trade.side == "N":
                self._enter(trade, side, stop, target, limit=limit, risk_mult=mult, zone="fvg")
    return L(c, broker, j), broker, j


def px(price, ss, side="A"):
    return Trade(at(10, 0, ss), price, 1, side)


def test_limit_rests_then_fills_on_trade_through_and_journals_entry():
    eng, b, j = limit_engine()
    feed(eng, [px(101.0, 0, "N")])
    assert b.pending and not j.of("entry") and eng.trades_today == 0  # counted at fill
    feed(eng, [px(100.0, 1), px(99.75, 2)])  # touch, then through
    (e,) = j.of("entry")
    assert (e["price"], e["qty"], e["zone"], e["ts_ns"]) == (100.0, b.position.qty, "fvg", at(10, 0, 2))
    assert eng.trades_today == 1


def test_sizing_uses_limit_price_not_trade_price():
    eng, b, j = limit_engine(limit=100.0, stop=99.0)
    feed(eng, [px(105.0, 0, "N")])  # print is far above the limit
    assert j.of("signal")[0]["price"] == 100.0
    assert b.pending.qty == 500 // ((1.0 + 0.5) * 50 + 5)  # 6
    eng2, b2, j2 = limit_engine(limit=100.0, stop=99.0, target=100.0)  # no room from the LIMIT, though the print is above it
    feed(eng2, [px(101.0, 0, "N")])
    assert j2.of("signal")[0]["reason"] == "no_room"


def test_risk_mult_halves_size():
    eng, b, _ = limit_engine(mult=0.5)
    feed(eng, [px(101.0, 0, "N")])
    assert b.pending.qty == 250 // 80 == 3


def test_no_second_order_while_pending():
    eng, b, j = limit_engine()
    feed(eng, [px(101.0, 0, "N"), px(101.0, 1, "N")])
    assert len(j.of("signal")) == 1 and b.pending


def test_cancel_pending_journals_and_leaves_no_position():
    eng, b, j = limit_engine()
    feed(eng, [px(101.0, 0, "N")])
    eng.cancel_pending("invalidated")
    (c,) = j.of("cancel")
    assert (c["reason"], c["limit"], c["zone"]) == ("invalidated", 100.0, "fvg")
    assert b.pending is None and b.position is None
    eng.cancel_pending("again")
    assert len(j.of("cancel")) == 1


def test_pending_cancelled_at_flatten_and_day_roll():
    eng, b, j = limit_engine()
    feed(eng, [px(101.0, 0, "N"), Trade(at(15, 55), 101.0, 1, "A")])
    assert [c["reason"] for c in j.of("cancel")] == ["flatten"] and b.pending is None
    eng, b, j = limit_engine()
    feed(eng, [px(101.0, 0, "N"), Trade(at(9, 0, 0, (2026, 3, 5)), 101.0, 1, "A")])
    assert [c["reason"] for c in j.of("cancel")] == ["day_roll"] and b.pending is None


def test_balance_carries_across_engines_sharing_an_account():
    from levels_bot.engine import Account

    acct = Account(3000.0)
    for pnl in (-100.0, 50.0):
        b, j = FakeBroker(), FakeJournal()
        eng = Hook(cfg(), b, j, account=acct)
        feed(eng, [buy()])
        b.next_close = closed_trade(at(10, 0, 21), pnl)
        eng.on_trade(Trade(at(10, 0, 21), 100.25, 1, "N"))
    assert acct.balance == 2950.0 and acct.blown_on is None
    assert Hook(cfg(), FakeBroker(), FakeJournal()).account.balance == 3000.0  # default: own account


def test_start_balance_below_one_trade_is_blown():
    # review M8: blow-up was only checked after an exit, so a too-small start never counted as blown
    from levels_bot.engine import Account

    b, j = FakeBroker(), FakeJournal()
    eng = Hook(cfg(), b, j, account=Account(160.0))
    feed(eng, [buy()])
    assert not b.orders and j.of("signal")[0]["reason"] == "blown" and eng.account.blown_on == eng._day
    assert len(j.of("blown")) == 1


def test_blow_up_stops_entries_and_journals_once():
    from levels_bot.engine import Account

    acct = Account(850.0)
    b, j = FakeBroker(), FakeJournal()
    eng = Hook(cfg(risk={"max_trades_per_day": 9, "max_daily_loss": 9999}), b, j, account=acct)
    feed(eng, [buy()])
    b.next_close = closed_trade(at(10, 0, 21), -460.0)  # 390 left < 500
    eng.on_trade(buy(21))  # closes; the hook then tries to re-enter
    assert acct.blown_on == eng._day
    assert len(b.orders) == 1 and j.of("signal")[-1]["reason"] == "blown"
    (ev,) = j.of("blown")
    assert ev["balance"] == 390.0 and ev["date"] == str(eng._day)
    feed(eng, [buy(22), buy(23)])
    assert len(j.of("blown")) == 1 and len(b.orders) == 1


def test_blow_up_cancels_pending_order():
    from levels_bot.engine import Account

    eng, b, j = limit_engine()
    eng.account = Account(600.0)
    feed(eng, [px(101.0, 0, "N")])
    assert b.pending
    eng._exit(closed_trade(at(10, 0, 1), -300.0))
    assert b.pending is None and [c["reason"] for c in j.of("cancel")] == ["blown"]


def test_marketable_limit_is_skipped():
    # review M8: a long limit above the print would fill at once for real; the sim must not wait and fill worse
    eng, b, j = limit_engine(limit=100.0, stop=99.0)
    feed(eng, [px(98.0, 0, "N")])
    assert b.pending is None and j.of("signal")[0]["reason"] == "limit_marketable"
    eng, b, j = limit_engine(limit=100.0, stop=101.0, target=97.0, side="short")
    feed(eng, [px(100.0, 0, "N")])  # at the limit counts as marketable too
    assert b.pending is None and j.of("signal")[0]["reason"] == "limit_marketable"


def test_hook_runs_while_order_rests_so_strategy_can_cancel():
    # review M8: the hook was skipped while a limit rested, so "target hit first" could never cancel it
    seen = []

    class Manage(Engine):
        def _checklist(self, trade, day):
            seen.append(trade.price)
            if len(seen) == 1:
                assert self._enter(trade, "long", 99.0, 103.0, limit=100.0)
            elif self.broker.pending is not None and trade.price >= 103.0:
                self.cancel_pending("target_first")
            elif self.broker.pending is not None:
                assert not self._enter(trade, "long", 99.0, 103.0, limit=100.0)  # refused, not journalled

    b, j = SimBroker(0.25, 50, 1, 2.5), FakeJournal()
    feed(Manage(cfg(), b, j), [px(101.0, 0, "N"), px(102.0, 1, "N"), px(103.0, 2, "N"), px(99.5, 3)])
    assert seen[:3] == [101.0, 102.0, 103.0]
    assert [c["reason"] for c in j.of("cancel")] == ["target_first"] and not j.of("entry")
    assert len(j.of("signal")) == 1


@pytest.mark.parametrize("trading, position, reason", [(False, None, "warmup"), (True, object(), "position_open")])
def test_plan_the_engine_cannot_place_is_journalled_not_dropped(trading, position, reason):
    # Regression: a v3 trigger on a contract's warm-up day logged an `entry` phase and then nothing at all.
    class Strat:
        plan = Plan("short", None, 110.0, 90.0, {"strategy": "t"})
        released = False
        def reset(self): pass
        def on_trade(self, *a): pass
        def release(self): self.released, self.plan = True, None
    broker = FakeBroker()
    eng = Engine(cfg(), broker, FakeJournal())
    eng.trading = trading
    eng.on_trade(buy())  # first print rolls the day (which flattens), so open the position after it
    broker.position, eng.strat = position, Strat()
    eng.on_trade(buy(21))
    (sig,) = eng.journal.of("signal")
    assert (sig["taken"], sig["reason"], sig["side"], sig["stop"], sig["target"]) == (False, reason, "short", 110.0, 90.0)
    assert eng.strat.released and not broker.orders


# --- v3 high-C sizing ---

def _hi(mode, mult=2.0, balance=None, **risk):
    class H(Engine):
        def _checklist(self, trade, day):
            if trade.side == "B":
                self._enter(trade, "long", 99.5, 103.0, size_mult=mult, size_mode=mode)
    eng, b, j = start([buy()], cls=H, risk=risk, **({"account": {"start_balance": balance}} if balance else {}))
    return b, j


def test_size_mult_off_is_unchanged():
    _, b, j = start([buy()])
    assert b.orders[0].qty == 7 and "size_mult" not in j.of("signal")[0]


def test_hi_risk_mode_takes_a_trade_1x_skips_and_journals_mult():
    b, j = _hi("risk", max_loss_per_trade=60)  # 1x: 60 // 67.5 = 0; 2x: 1
    assert b.orders[0].qty == 1 and j.of("signal")[0]["size_mult"] == 2.0 and j.of("entry")[0]["size_mult"] == 2.0
    b, j = _hi("risk", mult=1.0, max_loss_per_trade=60)
    assert not b.orders and j.of("signal")[0]["reason"] == "risk_too_wide"


def test_hi_qty_mode_multiplies_qty_but_keeps_risk_too_wide():
    b, _ = _hi("qty")
    assert b.orders[0].qty == 14
    b, j = _hi("qty", max_loss_per_trade=60)  # 1x does not fit: qty mode never rescues it
    assert not b.orders and j.of("signal")[0]["reason"] == "risk_too_wide"


def test_hi_qty_mode_capped_by_remaining_daily_loss():
    eng, b, _ = start([quiet()], risk={"max_loss_per_trade": 200})
    eng.day_pnl = -600.0  # 1x = 2; x3 = 6 but 400 left // 67.5 = 5
    eng._enter(buy(), "long", 99.5, 103.0, size_mult=3.0, size_mode="qty")
    assert b.orders[0].qty == 5


def test_hi_qty_mode_fractional_mult_does_not_lose_a_contract_to_float_error():
    # 45 * 1.4 == 62.99999999999999, which int() alone truncates to 62.
    assert int(45 * 1.4) == 62
    b, j = _hi("qty", mult=1.4, balance=100000, max_loss_per_trade=3040, max_daily_loss=10000)
    assert b.orders[0].qty == 63 and j.of("entry")[0]["size_mult"] == 1.4


def test_checklist_places_the_plan_with_scaled_qty_and_journals_size_mult():
    class Strat:
        risk_mult = 1.0
        plan = Plan("long", None, 99.5, 103.0, {"strategy": "t", "size_mult": 2.0, "size_mode": "qty"})
        def reset(self): pass
        def on_trade(self, *a): pass
        def release(self): self.plan = None
    eng, b, j = start([quiet()], cls=Engine)
    eng.strat = Strat()
    eng.on_trade(buy(21))
    assert b.orders[0].qty == 14 and j.of("signal")[0]["size_mult"] == 2.0 and j.of("entry")[0]["size_mult"] == 2.0
    assert "size_mode" not in j.of("entry")[0]


def test_limit_plan_size_mult_rides_the_delayed_entry_and_the_cancel():
    c = cfg()
    b, j = SimBroker(0.25, 50, 1, 2.5), FakeJournal()

    class L(Engine):
        def _checklist(self, trade, day):
            if trade.side == "N":
                self._enter(trade, "long", 99.0, 103.0, limit=100.0, size_mult=2.0, size_mode="qty", zone="fvg")
    eng = L(c, b, j)
    feed(eng, [px(101.0, 0, "N"), px(100.0, 1), px(99.75, 2)])
    (e,) = j.of("entry")
    assert e["size_mult"] == 2.0 and e["qty"] == b.position.qty
    eng2 = L(cfg(), SimBroker(0.25, 50, 1, 2.5), j2 := FakeJournal())
    feed(eng2, [px(101.0, 0, "N")])
    eng2.cancel_pending("invalidated")
    assert j2.of("cancel")[0]["size_mult"] == 2.0


def test_unplaced_plan_signal_has_size_mult_but_not_size_mode():
    class Strat:
        plan = Plan("short", None, 110.0, 90.0, {"strategy": "t", "size_mult": 2.0, "size_mode": "qty"})
        def reset(self): pass
        def on_trade(self, *a): pass
        def release(self): self.plan = None
    eng = Engine(cfg(), FakeBroker(), FakeJournal())
    eng.trading = False
    eng.on_trade(buy())
    eng.strat = Strat()
    eng.on_trade(buy(21))
    (sig,) = eng.journal.of("signal")
    assert sig["size_mult"] == 2.0 and "size_mode" not in sig and sig["reason"] == "warmup"


def test_too_wide_stop_skips_and_is_off_by_default():
    _, broker, j = start([buy()], max_stop_ticks=2)  # Hook's stop is 3 ticks away
    assert not broker.orders and j.of("signal")[0]["reason"] == "too_wide"
    _, broker, j = start([buy()], max_stop_ticks=3)  # exactly at the cap is allowed
    assert broker.orders
    _, broker, j = start([buy()])
    assert broker.orders


def test_risk_pct_sizes_off_the_current_balance():
    # compounding at 10% of $6,000 sizes like a fixed $600 risk; at $3,000 like $300
    for bal in (3000, 6000):
        _, b_pct, _ = start([buy()], risk={"risk_pct": 0.1, "max_daily_loss": 10_000}, account={"start_balance": bal})
        _, b_fix, _ = start([buy()], risk={"max_loss_per_trade": 0.1 * bal, "max_daily_loss": 10_000}, account={"start_balance": bal})
        assert b_pct.orders[0].qty == b_fix.orders[0].qty
    assert start([buy()], risk={"risk_pct": 0.1, "max_daily_loss": 10_000}, account={"start_balance": 6000})[1].orders[0].qty \
        > start([buy()], risk={"risk_pct": 0.1, "max_daily_loss": 10_000}, account={"start_balance": 3000})[1].orders[0].qty


def test_risk_pct_daily_cap_scales_with_the_day_start_balance():
    eng, _, _ = start([buy()], risk={"risk_pct": 0.05, "max_daily_loss": 800}, account={"start_balance": 3000})
    eng.account.balance = 6000
    eng._reset_day()
    assert eng.day_cap == 1600
    eng, _, _ = start([buy()], risk={"max_daily_loss": 800}, account={"start_balance": 3000})
    eng.account.balance = 6000
    eng._reset_day()
    assert eng.day_cap == 800  # fixed risk: cap unchanged
