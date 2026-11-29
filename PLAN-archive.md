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
