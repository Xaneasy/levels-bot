# levels-bot

## Status
Mode: unattended
Phase: build
Current milestone: M1 — downloader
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
  3. Level, delta, checklist and exit logic have unit tests on small slices of real data (hand-built inputs first, real fixtures in M5)
- Size: large

## Milestones
Data rules: cache raw `.dbn.zst` (tests read it, no key needed); trades pulled RTH-only (~3x cheaper); higher-TF bars = `ohlcv-1h` resampled in ET (trading day starts 18:00 ET); contract `ES.v.0`, levels from the current contract only, skip roll day (shortcut, upgrade: back-adjust).

### M1: Cost-checked, cached downloader — done when: `uv run pytest -q` passes with no API key — [in progress]
- [ ] T1.1 `fetch()` with `get_cost` guard (refuse > `LEVELS_BOT_MAX_SPEND`, default $5, else y/n; `--yes` skips the prompt but never the cap), cache keyed by request (temp file + rename), `load()` → DBNStore, `levels-bot fetch` CLI. Confirm databento signatures from the installed package source. Tests: no network — files: `src/levels_bot/data.py`, `__init__.py`, `pyproject.toml`, `tests/test_data.py`

### M2: Levels and delta — done when: unit tests on hand-built inputs pass — [todo]
- [ ] T2.1 Sessions (RTH, 18:00 ET trading day, DST via zoneinfo), resample 1h→4H/D/W/M, prior M/W/D/4H/1H H/L, prior RTH H/L/median; include a DST-week test (2026-03-08) — files: `sessions.py`, `bars.py`, `levels.py`, tests — parallel-safe
- [ ] T2.2 Swing-origin levels (50+ tick move from an extreme; retired when traded through) — files: `swings.py`, `tests/test_swings.py` — parallel-safe
- [ ] T2.3 Rolling delta + influx side, min-volume floor — files: `delta.py`, `tests/test_delta.py` — parallel-safe

### M3: Engine, sim broker, backtest report — done when: engine/broker/report tests pass on hand-built trade sequences and `levels-bot backtest --help` works — [todo]
- [ ] T3.0 Lead: `Trade`, `Feed`, `Broker` interfaces + in-memory `ListFeed` for tests — files: `types.py`
- [ ] T3.1 `HistoricalFeed` (DBN → Trade, speed pacing) + `SimBroker` (slippage, commission, stop/target fills). Test the record→Trade conversion as a pure function; if the installed `databento_dbn` can write a tiny DBN file, also test the feed end to end, else log it in Deferred — files: `feed.py`, `broker.py`, tests — parallel-safe
- [ ] T3.2 Engine: checklist, stop past level, target next level (skip if none), risk rules, flatten 15:55, tomllib config — files: `engine.py`, `config.py`, `config.default.toml`, tests — parallel-safe
- [ ] T3.3 JSONL journal + report (CSV, win rate, expectancy, max DD, net) + `backtest --data PATH` CLI — files: `journal.py`, `report.py`, tests — parallel-safe

### M4: Replay paper trading — done when: `levels-bot replay` runs a hand-built session through ListFeed with pacing and journals trades; tests pass — [todo]
- [ ] T4.1 `levels-bot replay --data PATH --speed N` on the same Feed/Engine/Broker; README usage — files: `__init__.py`, `README.md`, tests

### M5: Real data (interactive, with the user — NOT overnight) — done when: real-fixture tests pass, one real RTH session replays, 3-month report exists — [todo]
- [ ] T5.1 Pull fixtures with the user's key: ES trades 09:30–10:30 ET one day (<5 MB), ~10 weeks `ohlcv-1h` spanning 2026-03-08; `tests/fixtures/README.md` with cost
- [ ] T5.2 Add real-data tests for levels, delta, checklist, exits alongside the hand-built ones
- [ ] T5.3 Replay one real RTH session at `--speed 60`
- [ ] T5.4 Day-by-day multi-day backtest + roll rule; quote full 3-month cost; pull only after user OKs it

Defaults (config, trader tunes): influx 70% / 30s / min 100 contracts; at level = within 2 ticks; stop 2 ticks past level; slippage 1 tick; commission $2.50/side ES/NQ, $0.75 micros; risk $500/trade, $1,000/day, 5 trades/day; flatten 15:55 ET.

## Checkpoints

## Autonomy (filled in during prep, 2026-11-30)
- Approved dependencies: `databento` (pulls pandas/numpy; pandas OK for resampling), `pytest` (dev). Nothing else.
- Data spend: $0. NEVER call the Databento API, run `levels-bot fetch`, or read/create `.env` overnight. No API key exists.
- Tests: hand-built inputs (tiny trade/bar sequences written in the test, clearly labelled as hand-built, not market data). Real-data tests come in M5.
- Defaults: strategy defaults listed under Milestones; tick size 0.25 for ES/MES/NQ/MNQ; point values ES 50, MES 5, NQ 20, MNQ 2; times America/New_York.
- When stuck: log in Blockers, defer the task, carry on.
- Run through: M4. M5 is interactive only and is never started overnight. After M4 is done: run the step-5 finish on M1–M4 (full tests, final review of `main...HEAD`, fixes), then set Phase: done (M5 stays todo) and end.

## Blockers

## Deferred
- ML filter that scores checklist signals: after the rule-based backtest shows an edge
- Live feed (NinjaTrader / IBKR / Databento live): needs a paid real-time CME data plan
- Asia/London session levels: only if the trader's style differs by session

## Log
- 2026-11-30 Scope agreed; replay paper trading chosen ($0 data budget)
- 2026-11-30 Milestones, databento dep and defaults approved
- 2026-11-30 Prepped for overnight: M1–M4, $0 data, hand-built test inputs; M5 real data with user
