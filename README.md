# levels-bot

A rule-based CME futures (ES/NQ) bot. It marks key price levels, reads trade delta (order flow) and runs a trader's entry checklist. The same engine drives a backtester and a replay paper trader. Paper only, no real money.

## Setup
```sh
uv sync
cp .env.example .env   # add your DATABENTO_API_KEY
```

## Commands
- Test: `uv run pytest -q`
- Run: `uv run levels-bot`

## Notes
- `.venv` is a symlink to `.venv.nosync`, and market data lives in `~/.cache/levels-bot`. Both are outside iCloud sync on purpose.
- See `PLAN.md` for the current plan and status.
