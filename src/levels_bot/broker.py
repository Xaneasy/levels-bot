"""Simulated broker: market entries with slippage, resting limit entries, resting stop/target exits."""

from dataclasses import replace

from levels_bot.types import ClosedTrade, Order, Trade


class SimBroker:
    def __init__(self, tick_size: float, point_value: float, slippage_ticks: int, commission_per_side: float) -> None:
        self._slip = tick_size * slippage_ticks
        self._pv = point_value
        self._comm = commission_per_side
        self.position: Order | None = None
        self.pending: Order | None = None  # resting limit entry, not yet a position
        self._fill: tuple[Order, float] | None = None
        self._entry_ts = 0
        self._entry_price = 0.0
        self.closed: list[ClosedTrade] = []

    def submit(self, order: Order, trade: Trade) -> float:
        if self.position is not None or self.pending is not None:
            raise ValueError("position or order already open")
        if order.limit is not None:
            self.pending = order
            return order.limit
        self._entry_price = trade.price + (self._slip if order.side == "long" else -self._slip)
        self._entry_ts = trade.ts_ns
        self.position = order
        return self._entry_price

    def cancel(self) -> Order | None:
        o, self.pending = self.pending, None
        return o

    def pop_fill(self) -> tuple[Order, float] | None:
        f, self._fill = self._fill, None
        return f

    def on_trade(self, trade: Trade) -> ClosedTrade | None:
        p = self.pending
        if p is not None:
            s = 1 if p.side == "long" else -1
            # Only a print through the limit fills it (a touch may not reach the back of the queue);
            # the fill is at the limit, no slippage. Then the same print is checked against the stop below.
            if (p.limit - trade.price) * s > 0:
                self.pending, self.position = None, p
                self._entry_price, self._entry_ts, self._fill = p.limit, trade.ts_ns, (p, p.limit)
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

    def modify_stop(self, stop: float) -> None:
        """Move the open position's resting stop; the next print is checked against the new level."""
        if self.position is None:
            raise ValueError("no open position")
        self.position = replace(self.position, stop=stop)

    def partial_close(self, trade: Trade, qty: int) -> ClosedTrade:
        """Market-close `qty` of the open contracts (slippage, round-trip commission on those contracts); the rest
        stays open with its stop and target."""
        o = self.position
        if o is None or not 0 < qty < o.qty:
            raise ValueError(f"partial close of {qty} needs an open position with more contracts")
        sign = 1 if o.side == "long" else -1
        px = trade.price - sign * self._slip
        comm = self._comm * 2 * qty
        ct = ClosedTrade(o.side, qty, self._entry_ts, self._entry_price, trade.ts_ns, px, "partial", comm,
                         (px - self._entry_price) * sign * qty * self._pv - comm)
        self.closed.append(ct)
        self.position = replace(o, qty=o.qty - qty)
        return ct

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
