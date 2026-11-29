"""Append-only JSONL event journal."""

import json
from pathlib import Path


class JsonlJournal:
    def __init__(self, path: str | Path) -> None:
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        self._f = open(p, "a", encoding="utf-8")

    def record(self, event: dict) -> None:
        self._f.write(json.dumps(event) + "\n")
        self._f.flush()  # a crashed replay must still leave its journal

    def close(self) -> None:
        self._f.close()

    def __enter__(self) -> "JsonlJournal":
        return self

    def __exit__(self, *exc) -> None:
        self.close()
