# levels-bot plan archive

## M1: Cost-checked, cached downloader — done when: `uv run pytest -q` passes with no API key — done 2026-11-30
- [x] T1.1 `fetch()` with `get_cost` guard (refuse > `LEVELS_BOT_MAX_SPEND`, default $5, else y/n; `--yes` skips the prompt but never the cap), cache keyed by request (temp file + rename), `load()` → DBNStore, `levels-bot fetch` CLI. Confirm databento signatures from the installed package source. Tests: no network — files: `src/levels_bot/data.py`, `__init__.py`, `tests/test_data.py`
- Review round 1: no Critical/High. Fixed Mediums: NaN cap fails closed, EOFError on prompt gives a reason, `--symbols` trimmed and sorted for the cache key. Deferred: date normalization in cache key, `load()` test.

## M2: Levels and delta — done when: unit tests on hand-built inputs pass — done 2026-11-30
- [x] T2.1 `sessions.py` (trading_day 18:00 ET, is_rth, rth_bounds), `bars.py` (period_key, resample 4H/D/W/M by trading-day keys), `levels.py` (prior_levels, rth_levels), DST-week test 2026-03-08
- [x] T2.2 `swings.py` SwingTracker: zigzag pivots of N ticks, retired 1 tick through
- [x] T2.3 `delta.py` RollingDelta: strict N-second window, influx side with min-volume floor
- Review round 1: no Critical/High. Fixed Mediums: param validation (delta, swings), dedupe swing levels in chop, reject naive timestamps. 44 tests.

## M3: Engine, sim broker, backtest report — done when: engine/broker/report tests pass on hand-built trades and `levels-bot backtest --help` works — done 2026-11-30
- [x] T3.0 Lead: `Trade`, `Feed`, `Broker` interfaces + in-memory `ListFeed` for tests — files: `types.py`
- [x] T3.1 `HistoricalFeed` (DBN → Trade, speed pacing) + `SimBroker` (slippage, commission, stop/target fills). Test the record→Trade conversion as a pure function; if the installed `databento_dbn` can write a tiny DBN file, also test the feed end to end, else log it in Deferred — files: `feed.py`, `broker.py`, tests — parallel-safe
- [x] T3.2 Engine: checklist, stop past level, target next level (skip if none), risk rules, flatten 15:55, tomllib config — files: `engine.py`, `config.py`, `config.default.toml`, tests — parallel-safe
- [x] T3.3 JSONL journal + report (CSV, win rate, expectancy, max DD, net) — files: `journal.py`, `report.py`, tests — parallel-safe
- [x] T3.4 Lead: `backtest --data PATH` CLI wiring — files: `__init__.py`
- Review round 1: 2 Critical (sizing ignored slippage+commission; entry level could sit on the wrong side → 1-tick stop), 2 High (gap-through stop filled better than market; sizing ignored remaining daily budget) — fixed in d75be99 with regression tests. Mediums fixed: Engine.finish, journal truncates, CSV on feed error, exact prices, SimBroker integration test. Round 2 clean. 99 tests.

## M4: Replay paper trading (done 2026-11-30)
- [x] T4.1 `levels-bot replay --data PATH --speed N` on the same Feed/Engine/Broker; README usage — `__init__.py`, `feed.py` (`paced()`), `engine.py` (Ctrl-C), tests
- Review: no Crit/High. Fixed: Ctrl-C mid-replay dropped the open position; `--speed 0/nan` truncated the previous journal before failing.

## v1 plan as of 2026-12-01 (strategy wiped in 4478ced)

# levels-bot

## Status
Mode: interactive
Phase: build
Current milestone: M7 — strategy v2 (scoping)
Branch: feat/strategy-v2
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

### M1: Cost-checked, cached downloader — [done] (`data.py`, `fetch` CLI; details in PLAN-archive.md)

### M2: Levels and delta — [done] (`sessions.py`, `bars.py`, `levels.py`, `swings.py`, `delta.py`; details in PLAN-archive.md)
### M3: Engine, sim broker, backtest report — [done] (`types.py`, `feed.py`, `broker.py`, `engine.py`, `config.py`, `journal.py`, `report.py`, `backtest` CLI; details in PLAN-archive.md)

### M4: Replay paper trading — [done] (`replay` CLI, `paced()` feed wrapper, Ctrl-C closes out; details in PLAN-archive.md)

### M5: Real data (interactive, with the user — NOT overnight) — done when: real-fixture tests pass, one real RTH session replays, 3-month report exists — [in progress]
- [ ] T5.1 Pull fixtures with the user's key: ES trades 09:30–10:30 ET one day (<5 MB), ~10 weeks `ohlcv-1h` spanning 2026-03-08; `tests/fixtures/README.md` with cost
- [ ] T5.2 Add real-data tests for levels, delta, checklist, exits alongside the hand-built ones
- [ ] T5.3 Replay one real RTH session at `--speed 60`
- [ ] T5.4 Day-by-day multi-day backtest + roll rule; quote full 3-month cost; pull only after user OKs it; compare stop_ticks 2/4/8 (win rate, expectancy, DD)

### M6: 6-month strategy grid — done when: `levels-bot grid` runs all combos over cached days in parallel, writes in-sample/out-of-sample results, tests + review clean — [in progress]
Approved 2026-11-30: spend $60.75 (RTH trades 2026-05-27→11-27 $60.56, ES.FUT 1h bars $0.15, user runs the pull), 324-combo grid, pick on first 4 months, check top 10 on last 2.
Grid: influx window 5/10/30s × influx 60/65/70% × stop 2/4/8 ticks × reentry allow/dead_day × target nearest/past_band × median mid/vwap/poc. Risk fixed $500/$1000/5.
Roll rule: each day's contract = its trades' instrument_id; a new contract starts a fresh Engine and its first day is skipped; bars filtered to that contract (from ES.FUT parent pull).
- [x] T6.1 Strategy options: `[strategy]` reentry/target/median in config + engine; `load_config(path, overrides)`; `Engine(prior_cache=)` shared dict so prior_levels runs once per hour per process — files: config.py, config.default.toml, engine.py, levels.py, tests — parallel-safe
- [x] T6.2 `fetch-rth` (one total quote + one y/n for a date range, per-day cached files) + `grid` (day loader, roll segments, multiprocessing over combos, in/out-of-sample summaries incl. avg ticks/trade, results.csv) — files: data.py, grid.py, __init__.py, tests — parallel-safe
- [x] T6.3a Data pulled (128 RTH days 2026-05-27→11-27 + ES.FUT 1h bars); grid resume + progress bar (b2e74ed)
- [ ] T6.4 Exit plans (user 2026-12-01): stop fixed 4/8 | structure (2 past next level behind) | ratio2/ratio3 (stop = ½ or ⅓ of distance to next level); target next level | 1:2 | 1:3; min stop 4 ticks. Grid → 594 (drops 2-tick stop: −$67k on tuning data; drops past_band)
- [x] T6.5 User runs grid overnight (`--out out/grid2`); lead builds results page
Pass rules (user agreed 2026-12-01, set before results; is_* only): expectancy > $0 after costs; profit factor >= 1.3; max DD <= $5,000; neighbouring influx window/strength combos also expectancy > 0. No min trade count (user wants low vs high frequency): bucket by is_count <30 / 30-100 / >100, top 5 passing per bucket go to OOS check (oos still profitable after costs = pass); flag <30 as small sample. Also (user 2026-12-01): top 2% = 12 combos by is_net_pnl shown with full stats + per-rule pass/fail, and their oos revealed alongside the bucket picks. Survivors: stress test at 2-tick slippage, then final test on Dec 2026+.
Holdout rule (user agreed 2026-12-01): tune and explore on is_* (05-27→09-26) only; look at oos_* (09-27→11-27) once, for final candidates; final yes/no on Dec 2026+ data (pull or forward replay), looked at once, nothing changed after.

Defaults (config, trader tunes): influx 70% / 30s / min 100 contracts; at level = within 2 ticks; stop 2 ticks past level; slippage 1 tick; commission $2.50/side ES/NQ, $0.75 micros; risk $500/trade, $1,000/day, 5 trades/day; flatten 15:55 ET.

## Checkpoints
- M1 build: 34856aa — M1 reviewed: 4e6edd7
- M2 build: 7ea6b12 — M2 reviewed: 1ef3352
- M3 build: 9e3c501 — M3 reviewed: d75be99
- M4 build: ea41905 — M4 reviewed: 3ab60a8
- M6 build: a86b51c — M6 reviewed: a098541 (3 rounds: dead_day by price, roll flatten, half-days)

## Autonomy (filled in during prep, 2026-11-30)
- Approved dependencies: `databento` (pulls pandas/numpy; pandas OK for resampling), `pytest` (dev). Nothing else.
- Data spend: $0. NEVER call the Databento API, run `levels-bot fetch`, or read/create `.env` overnight. No API key exists.
- Tests: hand-built inputs (tiny trade/bar sequences written in the test, clearly labelled as hand-built, not market data). Real-data tests come in M5.
- Defaults: strategy defaults listed under Milestones; tick size 0.25 for ES/MES/NQ/MNQ; point values ES 50, MES 5, NQ 20, MNQ 2; times America/New_York.
- When stuck: log in Blockers, defer the task, carry on.
- Run through: M4. M5 is interactive only and is never started overnight. After M4 is done: run the step-5 finish on M1–M4 (full tests, final review of `main...HEAD`, fixes), then set Phase: build (M5 stays todo) and end.

## Blockers

## Deferred
- Exit-plan review mediums kept: r2/r3 measured from signal not fill (1 tick slippage → r2 ≈ 1.4R real); structure stop may anchor on a dead level; new-mode tests mostly long-only (reviewer checked shorts by hand)
- Next grid ideas: ATR stops (needs 5-min volatility), no entries before 10:00 (329/348 trades at the open), max-contracts cap — test on is_* only
- fetch_rth: quote phase has no retry; if Databento bills partial streams, retries can pay a day twice (unchecked); hard kill leaves .part files
- backtest/replay CLI don't skip HALF_DAYS (grid does): day after a half-day differs between the two
- Grid: `missing` weekday count doesn't list dates (with half-days skipped, any missing day in range is a real gap); multi-worker path has no test (reviewer ran workers=2 by hand)
- RTH median: range midpoint for now (user OK); compare POC/VWAP variants in backtests later
- Max-contracts cap: tight stops size up to 6-8 ES; add if the stop comparison keeps tight stops
- ML filter that scores checklist signals: after the rule-based backtest shows an edge
- Live feed (NinjaTrader / IBKR / Databento live): needs a paid real-time CME data plan
- Asia/London session levels: only if the trader's style differs by session
- `load()` + `HistoricalFeed` end-to-end test: databento_dbn has no DBN writer, needs a real fixture — add in M5
- Holidays/early closes (13:00): `rth_bounds` assumes 16:00, so the 15:55 flatten is late on those days — handle in M3 or M5 with a CME calendar
- Replay pacing drifts slow on busy sessions (per-trade sleeps) — `shortcut:` in feed.py; wall-clock anchor if timing matters (M5)
- `replay` and `backtest` share `--out out`, so one overwrites the other — use `--out` per run, or default per mode
- Config cross-checks: `flatten` must precede last RTH trade (16:00 flatten never fires on RTH-only data); `slippage_ticks > at_level_ticks` lets a target fill at/below entry — validate in `load_config` (M5, ask trader)
- Ctrl-C between `broker.submit` and the entry journal line leaves an exit with no entry — journal fill+entry atomically
- `prior_levels` regroups all bars hourly (~0.12s/call, ~30-60s on 3 months) — resample once and slice if M5 backtest is slow
- Graph refresh: `graphify update .` needs permission in unattended runs — allow it or run by hand

## Log
- 2026-11-30 Scope agreed; replay paper trading chosen ($0 data budget)
- 2026-11-30 Milestones, databento dep and defaults approved
- 2026-11-30 Prepped for overnight: M1–M4, $0 data, hand-built test inputs; M5 real data with user
- 2026-11-30 M1 done: cost-checked cached downloader; review found no Crit/High, fixed NaN cap, closed-stdin message, symbol trim/sort (12 tests)
- 2026-11-30 M2 done: sessions/bars/levels, swings, delta; review no Crit/High, fixed param validation, swing dedupe, naive-ts guard (44 tests); graphify update skipped (permission)
- 2026-11-30 M3 done: engine/broker/feed/journal/report + backtest CLI; review caught sizing ignoring slippage/commission, wrong-side entry levels, optimistic gap fills; all fixed (99 tests)
- 2026-11-30 M4 done: replay through the backtest path with paced(); review no Crit/High, fixed Ctrl-C losing open position, lazy/NaN speed check (106 tests)
- 2026-11-30 Finish M1–M4: 107 tests green, final review no Crit/High; fixed skip-dedupe hiding a new skip reason. M5 waits for the user
- 2026-11-30 M5 started (interactive): cache key on UTC instants; trader decisions: target needs trade-through, nearest level ahead is target (skip `no_room` if slippage eats it), median = range midpoint
- 2026-11-30 M6 built (3abf8ab, a86b51c); review: 0 Crit, 1 High (dead_day keyed by name not price) fixed; half-sessions skipped
- 2026-12-01 Grid 2 (594 combos) scored: 0 pass (best IS PF 1.09, min DD $7,183); top 12 by IS P&L all lose OOS. OOS window spent. Results page: https://claude.ai/artifact/PVmgiuv973SUU2XM94ejC4
- 2026-12-01 Grid 2 diagnosis (IS days only, 4 combos re-run with trade capture): entries have no directional edge (fwd move 10s–30m ≈ 0 ticks, ~50% up); ~2 ticks slippage + comm per round trip ≈ whole loss on tight stops; ~half of trades at 1H levels. Next: check rules vs trader on real trades
- 2026-12-01 v1 strategy wiped on feat/strategy-v2: delta/swings/exit modes/[strategy] config removed; engine keeps plumbing + empty `_checklist` hook and `_enter()` (risk, sizing, journal). 114 tests green. Next: scope v2 from the trader's ICT notes (Key Trading Points.md)
