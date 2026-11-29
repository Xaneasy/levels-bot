"""Trade feeds: cached Databento files -> Trade objects (backtest unpaced, replay paced)."""

import time
from collections.abc import Callable, Iterable, Iterator
from pathlib import Path

from levels_bot.types import Trade

_PRICE_SCALE = 1e9  # Databento fixed-point: 1 unit = 1e-9; divide, since *1e-9 is inexact


def record_to_trade(ts_event: int, price_raw: int, size: int, side: str) -> Trade:
    side = getattr(side, "value", side)  # tolerate an enum
    if isinstance(side, int):  # DBN stores the ASCII code
        side = chr(side)
    return Trade(ts_event, price_raw / _PRICE_SCALE, size, side if side in ("A", "B") else "N")


def paced(
    trades: Iterable[Trade], speed: float | None, sleep: Callable[[float], None] = time.sleep
) -> Iterator[Trade]:
    """Replay pacing: sleep the real gap between trade timestamps / speed (None = no pacing)."""
    if speed is not None and speed <= 0:
        raise ValueError("speed must be > 0")
    prev = None
    for t in trades:
        if speed is not None and prev is not None and t.ts_ns > prev:
            sleep((t.ts_ns - prev) / 1e9 / speed)
        prev = t.ts_ns
        yield t


class HistoricalFeed:
    def __init__(
        self, path: str | Path, speed: float | None = None, sleep: Callable[[float], None] = time.sleep
    ) -> None:
        if speed is not None and speed <= 0:
            raise ValueError("speed must be > 0")
        self.path, self.speed, self._sleep = path, speed, sleep

    def _records(self) -> Iterator[tuple[int, int, int, str]]:
        from databento import DBNStore  # lazy, like data.py

        for r in DBNStore.from_file(self.path):
            yield r.ts_event, r.price, r.size, r.side

    def __iter__(self) -> Iterator[Trade]:
        return paced((record_to_trade(*rec) for rec in self._records()), self.speed, self._sleep)
