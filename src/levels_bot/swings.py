"""Swing-origin levels: prices where a move of N+ ticks started, live until traded through."""


class SwingTracker:
    def __init__(self, min_move_ticks: int, tick_size: float) -> None:
        self.min_move = min_move_ticks
        self.tick_size = tick_size
        # Integer ticks avoid float drift in the exact-N-ticks comparisons.
        self._live: list[tuple[int, bool]] = []  # (tick, is_support)
        self._up: bool | None = None  # None until the first move is confirmed
        self._lo = self._hi = 0
        self._started = False

    @property
    def levels(self) -> list[float]:
        return [t * self.tick_size for t, _ in self._live]

    def update(self, price: float) -> None:
        t = round(price / self.tick_size)
        # Retire first so a level confirmed on this trade is never judged against it.
        self._live = [
            (lv, sup) for lv, sup in self._live if not (t <= lv - 1 if sup else t >= lv + 1)
        ]
        if not self._started:
            self._lo = self._hi = t
            self._started = True
            return
        n = self.min_move
        if self._up is not False:  # unknown or up: watch the high, and the low until up is known
            if self._up is None:
                self._lo = min(self._lo, t)
            if t > self._hi:
                self._hi = t
            if self._up is None and t - self._lo >= n:
                self._live.append((self._lo, True))
                self._up = True
                return
            if self._hi - t >= n:
                self._live.append((self._hi, False))
                self._up, self._lo = False, t
                return
        if self._up is False:
            if t < self._lo:
                self._lo = t
            elif t - self._lo >= n:
                self._live.append((self._lo, True))
                self._up, self._hi = True, t
