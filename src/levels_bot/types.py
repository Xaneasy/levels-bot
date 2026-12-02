"""Shared interfaces: every mode (backtest, replay, future live) feeds the same Engine through these."""

from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Protocol


@dataclass(frozen=True, slots=True)
class Trade:
    ts_ns: int  # UTC epoch nanoseconds (Databento ts_event)
    price: float
    size: int
    side: str  # aggressor: "B" buy, "A" sell, "N" none

    @property
    def ts(self) -> datetime:
        return datetime.fromtimestamp(self.ts_ns / 1e9, tz=timezone.utc)


@dataclass(frozen=True, slots=True)
class Order:
    side: str  # "long" | "short"
    qty: int
    stop: float
    target: float
    limit: float | None = None  # None = market entry; else a resting limit entry


@dataclass(frozen=True, slots=True)
class ClosedTrade:
    side: str  # "long" | "short"
    qty: int
    entry_ts_ns: int
    entry_price: float  # after slippage
    exit_ts_ns: int
    exit_price: float  # after slippage
    reason: str  # "stop" | "target" | "flatten" | "partial"
    commission: float  # total $, both sides
    pnl: float  # net $ after commission


class Feed(Protocol):
    def __iter__(self) -> Iterator[Trade]: ...


class Broker(Protocol):
    @property
    def position(self) -> Order | None: ...

    @property
    def pending(self) -> Order | None: ...

    def submit(self, order: Order, trade: Trade) -> float:
        """Market entry against `trade` (returns the fill price), or rest a limit order (returns its limit)."""
        ...

    def cancel(self) -> Order | None:
        """Drop the resting limit order; returns it, or None if nothing was pending."""
        ...

    def pop_fill(self) -> tuple[Order, float] | None:
        """The limit order that filled on the last `on_trade` with its fill price, once."""
        ...

    def on_trade(self, trade: Trade) -> ClosedTrade | None:
        """Check the open position's stop/target against `trade`."""
        ...

    def modify_stop(self, stop: float) -> None:
        """Move the open position's stop (trade management)."""
        ...

    def partial_close(self, trade: Trade, qty: int) -> ClosedTrade:
        """Market-close `qty` of the open contracts (reason "partial"); the rest stays open."""
        ...

    def flatten(self, trade: Trade) -> ClosedTrade | None:
        """Close any open position at `trade`'s price."""
        ...


class Journal(Protocol):
    def record(self, event: dict) -> None: ...


class ListFeed:
    """In-memory feed for tests and hand-built sessions."""

    def __init__(self, trades: Iterable[Trade]) -> None:
        self._trades = list(trades)

    def __iter__(self) -> Iterator[Trade]:
        return iter(self._trades)
