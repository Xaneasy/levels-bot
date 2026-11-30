"""Simulated broker: market entries with slippage, resting stop/target exits."""

from levels_bot.types import ClosedTrade, Order, Trade


class SimBroker:
    def __init__(self, tick_size: float, point_value: float, slippage_ticks: int, commission_per_side: float) -> None:
        self._slip = tick_size * slippage_ticks
        self._pv = point_value
        self._comm = commission_per_side
        self.position: Order | None = None
        self._entry_ts = 0
        self._entry_price = 0.0
        self.closed: list[ClosedTrade] = []

    def submit(self, order: Order, trade: Trade) -> float:
        if self.position is not None:
            raise ValueError("position already open")
        self._entry_price = trade.price + (self._slip if order.side == "long" else -self._slip)
        self._entry_ts = trade.ts_ns
        self.position = order
        return self._entry_price

    def on_trade(self, trade: Trade) -> ClosedTrade | None:
        o = self.position
        if o is None:
            return None
        sign = 1 if o.side == "long" else -1
        # stop first: if both could hit, assume the worse outcome
        if (trade.price - o.stop) * sign <= 0:
            # a gap through the stop fills at the market, not at the stop
            return self._close(trade, (min if sign == 1 else max)(trade.price, o.stop) - sign * self._slip, "stop")
        # A touch may not reach a resting limit at the back of the queue: need a trade through it.
        if (trade.price - o.target) * sign > 0:
            return self._close(trade, o.target, "target")  # resting limit, no slippage
        return None

    def flatten(self, trade: Trade) -> ClosedTrade | None:
        if self.position is None:
            return None
        sign = 1 if self.position.side == "long" else -1
        return self._close(trade, trade.price - sign * self._slip, "flatten")

    def _close(self, trade: Trade, exit_price: float, reason: str) -> ClosedTrade:
        o = self.position
        sign = 1 if o.side == "long" else -1
        comm = self._comm * 2 * o.qty
        pnl = (exit_price - self._entry_price) * sign * o.qty * self._pv - comm
        ct = ClosedTrade(o.side, o.qty, self._entry_ts, self._entry_price, trade.ts_ns, exit_price, reason, comm, pnl)
        self.closed.append(ct)
        self.position = None
        return ct
