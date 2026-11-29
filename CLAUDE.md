# levels-bot

A rule-based CME futures bot (levels + trade delta + checklist), with a backtester and a replay paper trader. Built by two students: one programmer, one day trader.

## Stack
- Language / runtime: Python 3.12, managed with uv
- Key libraries: pytest (more get added per milestone with approval, see PLAN.md)
- Data: Databento historical CME (GLBX.MDP3) `trades` schema, cached locally

## Commands
- Install: `uv sync`
- Run: `uv run levels-bot`
- Test: `uv run pytest -q`

## Layout
- `src/levels_bot/`: the engine
- `tests/`: pytest

## Conventions in this repo
- One engine code path: backtest, replay paper trading and any future live feed all feed the same engine. Never fork strategy logic per mode.
- Strategy parameters (influx %, window, ticks, risk limits) live in config, never hard-coded, because the trader tunes them.
- Tests use small slices of real data (`tests/fixtures`). Until fixtures exist, tiny hand-built inputs written inside the test are OK; label them as hand-built, never pass them off as market data.
- Never spend Databento credit without checking the cost first (`metadata.get_cost`).

## Gotchas
- ~/Desktop syncs to iCloud. Keep heavy dirs out of it: `.venv` → `.venv.nosync`, and the data cache goes in `~/.cache/levels-bot` (`LEVELS_BOT_DATA_DIR`).

## Current focus
- See PLAN.md → Status.

## Code graph
`graphify-out/graph.json` maps the code. For "where does X live" or "what depends on Y", (read `graphify-out/GRAPH_REPORT.md` too if it exists and) run `graphify query "<question>"`, `graphify explain "<name>"` or `graphify path "<A>" "<B>"` before grepping. The graph is refreshed with `graphify update .` after each milestone save.
