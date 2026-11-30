"""Cost-checked, cached Databento downloader."""

import hashlib
import json
import os
from datetime import date, timedelta
from pathlib import Path

DEFAULT_MAX_SPEND = 5.0


def _data_dir(data_dir) -> Path:
    if data_dir is None:
        data_dir = os.environ.get("LEVELS_BOT_DATA_DIR") or "~/.cache/levels-bot"
    return Path(data_dir).expanduser()


def _utc(t) -> str:
    """One spelling per instant, so `2024-01-02` and `2024-01-02T00:00Z` share a cache file."""
    import pandas as pd  # lazy, like databento below

    ts = pd.Timestamp(t)
    # Databento reads naive times as UTC.
    return (ts.tz_localize("UTC") if ts.tzinfo is None else ts.tz_convert("UTC")).isoformat()


def cache_path(dataset, symbols, schema, start, end, stype_in="continuous", data_dir=None) -> Path:
    # sorted so the same symbol set always hits the same cache file
    symbols = sorted([symbols] if isinstance(symbols, str) else symbols)
    params = [dataset, symbols, schema, _utc(start), _utc(end), stype_in]
    key = hashlib.sha256(json.dumps(params).encode()).hexdigest()[:16]
    return _data_dir(data_dir) / schema / f"{key}.dbn.zst"


def _check_cap(cost) -> None:
    cap = float(os.environ.get("LEVELS_BOT_MAX_SPEND", DEFAULT_MAX_SPEND))
    if not cost <= cap:  # fails closed when the cap is NaN
        raise RuntimeError(
            f"estimated cost ${cost:.2f} exceeds cap ${cap:.2f} "
            "(raise LEVELS_BOT_MAX_SPEND to allow it)"
        )


def _confirm(cost) -> None:
    try:
        answer = input(f"Download will cost ${cost:.2f}. Continue? [y/N] ")
    except EOFError:
        raise RuntimeError("no answer on stdin, nothing downloaded (pass --yes)") from None
    if answer.strip().lower() not in ("y", "yes"):
        raise RuntimeError("aborted by user, nothing downloaded")


def fetch(dataset, symbols, schema, start, end, stype_in="continuous", *,
          yes=False, client=None, data_dir=None) -> Path:
    """Return the cached file for this request, downloading it if needed.

    Raises RuntimeError if the cost is over LEVELS_BOT_MAX_SPEND (even with
    yes=True) or if the user declines the prompt.
    """
    path = cache_path(dataset, symbols, schema, start, end, stype_in, data_dir)
    if path.exists():
        return path
    symbols = sorted([symbols] if isinstance(symbols, str) else symbols)

    if client is None:
        import databento  # lazy: only a cache miss needs the API client

        client = databento.Historical()
    req = dict(dataset=dataset, symbols=symbols, schema=schema,
               start=start, end=end, stype_in=stype_in)

    cost = client.metadata.get_cost(**req)
    _check_cap(cost)
    if not yes:
        _confirm(cost)

    path.parent.mkdir(parents=True, exist_ok=True)
    # databento refuses to overwrite an existing file, so use a fresh name, not mkstemp.
    tmp = path.with_name(f"{path.name}.{os.getpid()}.part")
    try:
        client.timeseries.get_range(**req, path=tmp)
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)
    return path


# shortcut: 2026 CME equity holiday half-sessions, hand-listed; use a CME calendar for other years.
# Their thin morning ranges would become the next day's RTH levels, so they're neither bought nor traded.
HALF_DAYS = {date(2026, 1, 19), date(2026, 2, 16), date(2026, 5, 25), date(2026, 12, 24), date(2026, 6, 19), date(2026, 7, 3), date(2026, 9, 7), date(2026, 11, 26), date(2026, 11, 27)}


def weekdays(start_date, end_date):
    d = start_date
    while d <= end_date:
        if d.weekday() < 5 and d not in HALF_DAYS:
            yield d
        d += timedelta(days=1)


def rth_cache_path(dataset, symbols, day, data_dir=None) -> Path:
    from levels_bot.sessions import rth_bounds

    return cache_path(dataset, symbols, "trades", *rth_bounds(day), data_dir=data_dir)


def fetch_rth(dataset, symbols, start_date, end_date, *, yes=False, client=None, data_dir=None):
    """Per-day RTH trade files for each weekday in the range, one total quote and one prompt.

    Returns [(date, path)] for every day that is cached or downloaded; zero-cost days
    (holidays) are skipped.
    """
    from levels_bot.sessions import rth_bounds

    days = {d: rth_cache_path(dataset, symbols, d, data_dir) for d in weekdays(start_date, end_date)}
    todo = [d for d, p in days.items() if not p.exists()]
    quotes = {}
    if todo:
        if client is None:
            import databento

            client = databento.Historical()
        syms = sorted([symbols] if isinstance(symbols, str) else symbols)
        for d in todo:
            s, e = rth_bounds(d)
            quotes[d] = client.metadata.get_cost(dataset=dataset, symbols=syms, schema="trades",
                                                 start=s, end=e, stype_in="continuous")
        todo = [d for d in todo if quotes[d] != 0]
        total = sum(quotes[d] for d in todo)
        _check_cap(total)
        if todo and not yes:
            print(f"{len(todo)} days to download")
            _confirm(total)
    for d in todo:
        fetch(dataset, symbols, "trades", *rth_bounds(d), yes=True, client=client, data_dir=data_dir)
    return [(d, p) for d, p in days.items() if p.exists()]


def load(path):
    from databento import DBNStore

    return DBNStore.from_file(path)
