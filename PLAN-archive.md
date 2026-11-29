# levels-bot plan archive

## M1: Cost-checked, cached downloader — done when: `uv run pytest -q` passes with no API key — done 2026-11-30
- [x] T1.1 `fetch()` with `get_cost` guard (refuse > `LEVELS_BOT_MAX_SPEND`, default $5, else y/n; `--yes` skips the prompt but never the cap), cache keyed by request (temp file + rename), `load()` → DBNStore, `levels-bot fetch` CLI. Confirm databento signatures from the installed package source. Tests: no network — files: `src/levels_bot/data.py`, `__init__.py`, `tests/test_data.py`
- Review round 1: no Critical/High. Fixed Mediums: NaN cap fails closed, EOFError on prompt gives a reason, `--symbols` trimmed and sorted for the cache key. Deferred: date normalization in cache key, `load()` test.

## M2: Levels and delta — done when: unit tests on hand-built inputs pass — done 2026-11-30
- [x] T2.1 `sessions.py` (trading_day 18:00 ET, is_rth, rth_bounds), `bars.py` (period_key, resample 4H/D/W/M by trading-day keys), `levels.py` (prior_levels, rth_levels), DST-week test 2026-03-08
- [x] T2.2 `swings.py` SwingTracker: zigzag pivots of N ticks, retired 1 tick through
- [x] T2.3 `delta.py` RollingDelta: strict N-second window, influx side with min-volume floor
- Review round 1: no Critical/High. Fixed Mediums: param validation (delta, swings), dedupe swing levels in chop, reject naive timestamps. 44 tests.
