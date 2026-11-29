# levels-bot

## Status
Mode: interactive
Phase: plan
Current milestone: none yet
Branch: feat/engine
Last updated: 2026-11-30

## Scope
- Idea: A Python engine that turns a day trader's discretionary checklist into rules for CME futures (ES/NQ, plus micros). It marks key levels, reads trade delta, and enters only when price is at a level and delta shows a one-sided influx. The backtester, a replay paper trader (historical days streamed as live, with a simulated broker) and a future live feed all drive the same engine.
- Must have:
  - Levels: M/W/D/4H/1H highs and lows; US RTH (9:30–16:00 ET) session high/low/median; swing-origin levels (a price where a move of 50+ ticks started, live until broken)
  - Delta: rolling aggressor buy vs sell volume; influx = one side ≥ X% of volume over N seconds (defaults 70% / 30s, configurable)
  - Entry checklist: price at a level AND influx in the trade direction
  - Exits: stop just past the entry level, target at the next marked level
  - Risk rules: max loss per trade, max daily loss, max trades per day
  - Backtest report: trade list, win rate, expectancy, max drawdown, after commissions and slippage
  - Journal: every signal and trade, with the levels and delta that triggered it
  - Data: Databento historical `trades` (GLBX.MDP3) using the $125 free credit, cached locally, with a cost check before every pull
- Out of scope (v1): ML signal filtering, real-money trading, live data feed (an interface only), Asia/London sessions (add if the trader's style needs them), order book (DOM) imbalance
- Stack: Python 3.12, uv, pytest; runs on macOS
- Done when:
  1. A backtest over 3+ months of ES produces the report above
  2. Replay paper trading runs a full RTH session through the same engine and journals its trades
  3. Level, delta, checklist and exit logic have unit tests on small slices of real data
- Size: large

## Milestones
Data rules: cache raw `.dbn.zst` (tests read it, no key needed); trades pulled RTH-only (~3x cheaper); higher-TF bars = `ohlcv-1h` resampled in ET (trading day starts 18:00 ET); contract `ES.v.0`, levels from the current contract only, skip roll day (shortcut, upgrade: back-adjust).

### M1: Cached, cost-checked data + real fixtures — done when: `uv run pytest -q` passes with no API key and fixtures are committed — [todo]
- [ ] T1.1 `fetch()` with `get_cost` guard (refuse > `LEVELS_BOT_MAX_SPEND`, default $5, else y/n), cache keyed by request, `levels-bot fetch` CLI — files: `src/levels_bot/data.py`, `__init__.py`, `pyproject.toml`
- [ ] T1.2 Lead pulls fixtures: ES trades 09:30–10:30 ET one day (<5 MB), ~10 weeks `ohlcv-1h` spanning the 2026-03-08 DST change, `tests/fixtures/README.md` with cost — files: `tests/fixtures/*`

### M2: Levels and delta — done when: unit tests on fixtures pass — [todo]
- [ ] T2.1 Sessions (RTH, 18:00 ET trading day), resample 1h→4H/D/W/M, prior M/W/D/4H/1H H/L, prior RTH H/L/median — files: `sessions.py`, `bars.py`, `levels.py`, tests — parallel-safe
- [ ] T2.2 Swing-origin levels (50+ tick move from an extreme; retired when traded through) — files: `swings.py`, `tests/test_swings.py` — parallel-safe
- [ ] T2.3 Rolling delta + influx side, min-volume floor — files: `delta.py`, `tests/test_delta.py` — parallel-safe

### M3: Engine, sim broker, backtest report — done when: `levels-bot backtest` on the fixture prints a report, tests pass — [todo]
- [ ] T3.0 Lead: `Trade`, `Feed`, `Broker` interfaces — files: `types.py`
- [ ] T3.1 `HistoricalFeed` (speed pacing) + `SimBroker` (slippage, commission, stop/target fills) — files: `feed.py`, `broker.py`, tests — parallel-safe
- [ ] T3.2 Engine: checklist, stop past level, target next level (skip if none), risk rules, flatten 15:55, tomllib config — files: `engine.py`, `config.py`, `config.default.toml`, tests — parallel-safe
- [ ] T3.3 JSONL journal + report (CSV, win rate, expectancy, max DD, net) + `backtest` CLI — files: `journal.py`, `report.py`, tests — parallel-safe

### M4: Replay paper trading — done when: one full RTH session replays at `--speed 60` and journals trades — [todo]
- [ ] T4.1 `levels-bot replay --date --speed` on the same Feed/Engine/Broker; lead pulls one session after cost check — files: `__init__.py`, `README.md`

### M5: 3-month ES backtest — done when: report covers 3+ months — [todo]
- [ ] T5.1 Day-by-day fetch, roll rule, multi-day backtest — files: `data.py`, `feed.py`, `levels.py`
- [ ] T5.2 Lead quotes full-range cost; pull only after user OKs the number

Defaults (config, trader tunes): influx 70% / 30s / min 100 contracts; at level = within 2 ticks; stop 2 ticks past level; slippage 1 tick; commission $2.50/side ES/NQ, $0.75 micros; risk $500/trade, $1,000/day, 5 trades/day; flatten 15:55 ET.

## Checkpoints

## Blockers

## Deferred
- ML filter that scores checklist signals: after the rule-based backtest shows an edge
- Live feed (NinjaTrader / IBKR / Databento live): needs a paid real-time CME data plan
- Asia/London session levels: only if the trader's style differs by session

## Log
- 2026-11-30 Scope agreed; replay paper trading chosen ($0 data budget)
