# Handoff: levels-bot, 2026-12-02

**Resume with:** `/dev-kit:project continue`. PLAN.md is the source of truth; STRATEGY.md §11 / §11b hold the locked flip models.

## Where we are
- Branch `feat/strategy-v2`, pushed, 497 tests green.
- M16: structure flip v1 (§11) and v2 (§11b, swings/ATR seeded from overnight + prior-day 1m bars) are built and reviewed clean. Both are LOCKED; do not change rules.
- Every earlier model (v1 delta, MMM, key-level, barebone 5, confidence) failed honest testing; results are in PLAN.md Log and `out/`.

## Waiting on data
1. Unseen RTH trades 2025-11-24 → 2026-05-26 ($58.65, user-approved) are downloading via a background `levels-bot fetch-rth` (was at 13/129 days). If the process died, re-run (it resumes from cache):
   `cd ~/Developer/levels-bot && set -a && . ./.env && set +a && uv run levels-bot fetch-rth --dataset GLBX.MDP3 --symbols ES.v.0 --start 2025-11-24 --end 2026-05-26 --yes`
2. ES 1-minute bars ($1.39, user-approved) failed twice with "connection broken". Before retrying, ask the user to check the Databento usage page for partial charges. Then:
   `uv run levels-bot fetch --dataset GLBX.MDP3 --symbols ES.v.0 --stype-in continuous --schema ohlcv-1m --start 2025-11-01 --end 2026-11-28 --yes`
   (auto mode blocked a download once; the user approved these two purchases on 2026-12-02.) Budget: the user added $60 total; about $1 is left after these.

## Next (once both downloads are complete)
Run each model ONCE on the unseen days, no changes after:
```
uv run levels-bot run --model flip    --start 2025-11-24 --end 2026-05-26 --bars ~/.cache/levels-bot/ohlcv-1h/28e1b0671e819f6b.dbn.zst
uv run levels-bot run --model flip_v2 --start 2025-11-24 --end 2026-05-26 --bars ~/.cache/levels-bot/ohlcv-1h/28e1b0671e819f6b.dbn.zst --bars-1m <ohlcv-1m file>
```
Pass (§11): never blown, expectancy > 0 after costs, PF >= 1.3, >= 30 trades, AND win rate >= 55%. Check the `seed_missing days` line for v2. Report per model, then analyse every trade (trades.csv, journal.jsonl under out/models/<name>/...).

Context for reading results: the v1 sanity run on seen data (05-27 → 11-27) gave 54 trades, 48% win, +$164, 39/54 flattened at 15:55 (stops/targets ~19 pts), only 1 trade before 11:00.
