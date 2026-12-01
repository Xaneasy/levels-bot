# Handoff — levels-bot, 2026-12-01

**Resume with:** `/dev-kit:project continue` (PLAN.md is the source of truth; this file is the short version).

## Where we are
- Branch `feat/strategy-v2`, all local (pushing was blocked by the permission check; the user pushes: `git push -u origin feat/strategy-v2`).
- v1 (level + delta influx) failed its grid and was wiped. v2 = ICT **intraday Market Maker Model**, spec in `STRATEGY.md` (from the trader's "Key Trading Points.md" in ~/Downloads; don't re-read the 95 KB doc, STRATEGY.md is the distilled spec).
- M7 (candles.py, ict.py, bias.py) done and reviewed; only waits on the trader signing off STRATEGY.md §8 (7 questions; [lead] items are guesses).
- M8 (limit entries, $3k account, blow-up, grid balance columns) done and reviewed. 194 tests green.

## Next: M9 — the strategy in `Engine._checklist`
Implement STRATEGY.md §4 (phases 1-5) + §3 bias + kill zones, as a new `mmm.py` used by the engine, settings in config (`[strategy]`: range = overnight|consolidation, target = range|4h, zone = fvg|ob, bias_min = 2|4, killzones = am|ampm). Build 1m/5m candles via CandleBuilder inside the engine; daily bias at 09:00 from bars_1h; cancel the resting limit on target-first / zone invalidated / sweep low broken / kill-zone end. Hand-built tests per phase + one real fixture replay (tests/fixtures/es_trades_2026-03-10_0930-1030.dbn.zst + es_ohlcv-1h fixture) that journals each phase. Then M10: grid axes (32 combos), pass rules (STRATEGY.md §7), user runs grid, results page.

## Decisions to remember
- MES instruments, $400/trade (half on bias 2-3), $800/day, 2 trades/day, start $3,000, blown when balance < $400.
- Holdout: tune on 05-27→09-26, check finalists once on 09-27→11-27, final on Dec 2026+.
- Limit fills only on trade-through, at the limit, no slippage; marketable limits are skipped.
