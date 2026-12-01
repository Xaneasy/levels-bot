"""Clock-aligned OHLCV candles built one trade at a time (same path for backtest, replay and live)."""

from dataclasses import dataclass

from .types import Trade

NS_PER_MIN = 60_000_000_000


@dataclass(frozen=True, slots=True)
class Candle:
    start_ns: int  # UTC epoch ns of the bucket start
    open: float
    high: float
    low: float
    close: float
    volume: int
    buy_vol: int  # aggressive buying: trades with side "B"; side "N" counts in neither
    sell_vol: int


class CandleBuilder:
    """Feed trades in time order; `update` returns the candle a trade just closed, if any."""

    def __init__(self, minutes: int) -> None:
        if minutes <= 0 or 60 % minutes:
            raise ValueError(f"minutes must divide 60 (1, 5, 15, 30, 60), got {minutes}")
        # ET offsets are whole hours, so UTC epoch alignment equals ET clock alignment when minutes divides 60.
        # 4H/daily bins start at 18:00 ET: use bars.resample for those.
        self._width = minutes * NS_PER_MIN
        self._cur: list | None = None  # [start, open, high, low, close, volume, buy_vol, sell_vol]

    def update(self, trade: Trade) -> Candle | None:
        start = trade.ts_ns // self._width * self._width
        p, cur = trade.price, self._cur
        if cur is not None and start < cur[0]:
            raise ValueError("trade is older than the open candle; trades must arrive in time order")
        if cur is not None and start == cur[0]:
            cur[2], cur[3], cur[4], cur[5] = max(cur[2], p), min(cur[3], p), p, cur[5] + trade.size
            cur[6] += trade.size * (trade.side == "B")
            cur[7] += trade.size * (trade.side == "A")
            return None
        closed = self.flush()
        self._cur = [start, p, p, p, p, trade.size, trade.size * (trade.side == "B"), trade.size * (trade.side == "A")]  # empty buckets are skipped, never filled in
        return closed

    def flush(self) -> Candle | None:
        """Close and return the open candle (end of data)."""
        cur, self._cur = self._cur, None
        return Candle(*cur) if cur else None
