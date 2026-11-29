"""Rolling aggressor-volume delta and one-sided influx detection."""

from collections import deque


class RollingDelta:
    def __init__(self, window_s: float, influx_pct: float, min_volume: int) -> None:
        # Fail loudly on config typos: 70 instead of 0.70 would silently never fire.
        if not 0.5 < influx_pct <= 1:
            raise ValueError(f"influx_pct must be a fraction in (0.5, 1], got {influx_pct}")
        if not window_s > 0 or min_volume < 0:
            raise ValueError(f"need window_s > 0 and min_volume >= 0, got {window_s}, {min_volume}")
        self.window_ns = int(window_s * 1_000_000_000)
        self.influx_pct = influx_pct
        self.min_volume = min_volume
        self._trades: deque[tuple[int, int, str]] = deque()
        self.buy_volume = 0
        self.sell_volume = 0

    def update(self, ts_ns: int, size: int, side: str) -> None:
        """Add a trade. side is the aggressor: "B" buy, "A" sell, "N" none (ignored)."""
        if side in ("B", "A"):
            self._trades.append((ts_ns, size, side))
            if side == "B":
                self.buy_volume += size
            else:
                self.sell_volume += size
        # Strict window: keep trades with ts > now - window, so a trade exactly N s old is out.
        cutoff = ts_ns - self.window_ns
        while self._trades and self._trades[0][0] <= cutoff:
            _, old_size, old_side = self._trades.popleft()
            if old_side == "B":
                self.buy_volume -= old_size
            else:
                self.sell_volume -= old_size

    @property
    def delta(self) -> int:
        return self.buy_volume - self.sell_volume

    def influx(self) -> str | None:
        total = self.buy_volume + self.sell_volume
        if total < self.min_volume or total == 0:
            return None
        if self.buy_volume / total >= self.influx_pct:
            return "buy"
        if self.sell_volume / total >= self.influx_pct:
            return "sell"
        return None
