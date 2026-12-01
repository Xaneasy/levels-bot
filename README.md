# levels-bot

A rule-based CME futures (ES/NQ) bot. It marks key price levels and runs a trader's entry checklist. The same engine drives a backtester and a replay paper trader. Paper only, no real money. The v1 strategy (level + delta influx) was removed after it failed testing; the v2 strategy is being rebuilt (see PLAN.md).

## Setup
```sh
uv sync
cp .env.example .env   # add your DATABENTO_API_KEY
```

## Commands
- Test: `uv run pytest -q`
- Run: `uv run levels-bot`
- Backtest a cached trades file: `uv run levels-bot backtest --data FILE.dbn.zst [--bars 1H.dbn.zst] [--config my.toml] [--out out]`
- Replay paper trading (same engine, trades streamed at real pace / speed): `uv run levels-bot replay --data FILE.dbn.zst --speed 60` (60 = one minute of market per second). The journal (`out/journal.jsonl`) is written as it goes, so `tail -f` it to watch.
- Both write `out/journal.jsonl` (every signal, entry and exit) and `out/trades.csv`, then print the report.

## Notes
- `.venv` is a symlink to `.venv.nosync`, and market data lives in `~/.cache/levels-bot`. Both are outside iCloud sync on purpose.
- See `PLAN.md` for the current plan and status.
