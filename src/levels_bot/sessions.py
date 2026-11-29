from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")
_RTH_OPEN, _RTH_CLOSE = time(9, 30), time(16, 0)


def _et(ts: datetime) -> datetime:
    # Naive times would be read as the machine's local zone: right on an ET Mac, wrong on CI.
    if ts.tzinfo is None:
        raise ValueError(f"timestamp must be tz-aware: {ts!r}")
    return ts.astimezone(ET)


def trading_day(ts: datetime) -> date:
    """CME trading day: starts 18:00 ET the evening before, so 18:00+ belongs to the next date."""
    # Shift the ET *wall* time, not the instant, so DST changes can't move the boundary.
    return (_et(ts).replace(tzinfo=None) + timedelta(hours=6)).date()


def is_rth(ts: datetime) -> bool:
    et = _et(ts)
    return et.weekday() < 5 and _RTH_OPEN <= et.time() < _RTH_CLOSE


def rth_bounds(day: date) -> tuple[datetime, datetime]:
    def utc(t: time) -> datetime:
        return datetime.combine(day, t, tzinfo=ET).astimezone(timezone.utc)

    return utc(_RTH_OPEN), utc(_RTH_CLOSE)
