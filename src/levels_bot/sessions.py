from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")
_RTH_OPEN, _RTH_CLOSE = time(9, 30), time(16, 0)


def trading_day(ts: datetime) -> date:
    """CME trading day: starts 18:00 ET the evening before, so 18:00+ belongs to the next date."""
    # Shift the ET *wall* time, not the instant, so DST changes can't move the boundary.
    return (ts.astimezone(ET).replace(tzinfo=None) + timedelta(hours=6)).date()


def is_rth(ts: datetime) -> bool:
    et = ts.astimezone(ET)
    return et.weekday() < 5 and _RTH_OPEN <= et.time() < _RTH_CLOSE


def rth_bounds(day: date) -> tuple[datetime, datetime]:
    def utc(t: time) -> datetime:
        return datetime.combine(day, t, tzinfo=ET).astimezone(timezone.utc)

    return utc(_RTH_OPEN), utc(_RTH_CLOSE)
