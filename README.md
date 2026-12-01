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
- Strategy grid (in-sample only; both need `fetch-rth` data cached and the cached ES.FUT 1H bars file). `--strategy mmm` (32 combos, default) or `keylevel` (24 combos); results go to `out/grid-<strategy>/results.csv` (override with `--out`). It resumes if re-run with the same options, and refuses a results file from the other strategy. `--end` past 2026-11-27 is rejected (Dec 2026 is the final holdout). The split 2026-09-27 with end 2026-09-26 means every row is in-sample:
  ```sh
  uv run levels-bot grid --strategy mmm --symbols ES.v.0 --start 2026-05-27 --end 2026-09-26 --split 2026-09-27 --bars BARS.dbn.zst [--workers N] [--limit N]
  uv run levels-bot grid --strategy keylevel --symbols ES.v.0 --start 2026-05-27 --end 2026-09-26 --split 2026-09-27 --bars BARS.dbn.zst
  ```

## Notes
- `.venv` is a symlink to `.venv.nosync`, and market data lives in `~/.cache/levels-bot`. Both are outside iCloud sync on purpose.
- See `PLAN.md` for the current plan and status.
