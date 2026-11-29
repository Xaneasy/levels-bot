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


def fetch(dataset, symbols, schema, start, end, stype_in="continuous", *,
          yes=False, client=None, data_dir=None) -> Path:
    """Return the cached file for this request, downloading it if needed.

    Raises RuntimeError if the cost is over LEVELS_BOT_MAX_SPEND (even with
    yes=True) or if the user declines the prompt.
    """
    symbols = [symbols] if isinstance(symbols, str) else list(symbols)
    params = [dataset, symbols, schema, str(start), str(end), stype_in]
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
    if cost > cap:
        raise RuntimeError(
            f"estimated cost ${cost:.2f} exceeds cap ${cap:.2f} "
            "(raise LEVELS_BOT_MAX_SPEND to allow it)"
        )
    if not yes:
        answer = input(f"Download will cost ${cost:.2f}. Continue? [y/N] ")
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
