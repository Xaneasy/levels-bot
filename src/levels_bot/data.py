"""Cost-checked, cached Databento downloader."""

import hashlib
import json
import os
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


def fetch(dataset, symbols, schema, start, end, stype_in="continuous", *,
          yes=False, client=None, data_dir=None) -> Path:
    """Return the cached file for this request, downloading it if needed.

    Raises RuntimeError if the cost is over LEVELS_BOT_MAX_SPEND (even with
    yes=True) or if the user declines the prompt.
    """
    # sorted so the same symbol set always hits the same cache file
    symbols = sorted([symbols] if isinstance(symbols, str) else symbols)
    params = [dataset, symbols, schema, _utc(start), _utc(end), stype_in]
    key = hashlib.sha256(json.dumps(params).encode()).hexdigest()[:16]
    path = _data_dir(data_dir) / schema / f"{key}.dbn.zst"
    if path.exists():
        return path

    if client is None:
        import databento  # lazy: only a cache miss needs the API client

        client = databento.Historical()
    req = dict(dataset=dataset, symbols=symbols, schema=schema,
               start=start, end=end, stype_in=stype_in)

    cost = client.metadata.get_cost(**req)
    cap = float(os.environ.get("LEVELS_BOT_MAX_SPEND", DEFAULT_MAX_SPEND))
    if not cost <= cap:  # fails closed when the cap is NaN
        raise RuntimeError(
            f"estimated cost ${cost:.2f} exceeds cap ${cap:.2f} "
            "(raise LEVELS_BOT_MAX_SPEND to allow it)"
        )
    if not yes:
        try:
            answer = input(f"Download will cost ${cost:.2f}. Continue? [y/N] ")
        except EOFError:
            raise RuntimeError("no answer on stdin, nothing downloaded (pass --yes)") from None
        if answer.strip().lower() not in ("y", "yes"):
            raise RuntimeError("aborted by user, nothing downloaded")

    path.parent.mkdir(parents=True, exist_ok=True)
    # databento refuses to overwrite an existing file, so use a fresh name, not mkstemp.
    tmp = path.with_name(f"{path.name}.{os.getpid()}.part")
    try:
        client.timeseries.get_range(**req, path=tmp)
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)
    return path


def load(path):
    from databento import DBNStore

    return DBNStore.from_file(path)
