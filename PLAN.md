# levels-bot

## Status
Mode: interactive
Phase: scope
Current milestone: none: re-scoping after the trader's 2026-12-01 answers (STRATEGY.md §8a-8c). M10 grid built but NOT run
Branch: feat/strategy-v2
Last updated: 2026-12-01

## Scope (v2: ICT Market Maker Model; v1 scope and history in PLAN-archive.md)
- Idea: Replace the failed v1 entry (level + delta influx) with the trader's ICT method, written up in `STRATEGY.md` (source: the trader's "Key Trading Points.md"). First setup: the intraday Market Maker Model: a range forms, one side is swept, a displacement flips structure (MSS) and leaves an FVG/OB, enter on the retest at its 50% (CE), target the other side of the range or the recent 4H high/low. Only in the direction of the doc's 5-point daily bias. Same plumbing, grid and holdout rules as v1.
- Must have:
  - Candles built from trades (1m/5m/15m) plus the cached 1H bars; swings, BOS/CHoCH-MSS, displacement, FVG, OB with mitigation/invalidation
  - Daily bias: 5-point score (weekly structure, weekly premium/discount, daily order flow, draw on liquidity, prior-day close); |score| 4-5 full risk, 2-3 half risk, 0-1 no trade
  - MMM setup: Phase 1 range (overnight 18:00-09:00 from 1H bars, or a recent 1H consolidation), Phase 2 sweep, Phase 3 MSS with displacement, Phase 4 limit entry at FVG CE or OB CE, stop beyond the sweep extreme, Phase 5 target; skip if reward:risk < 2:1
  - Limit-order entries in SimBroker (fill only when traded through; cancel on window end or invalidation)
  - Account model: $3,000 start, $400 risk per trade, trading stops when the balance can't cover a trade (reported as a blow-up)
  - Grid of ~32 combos; journal records every phase that fired
- Out of scope (v2.0): SMT divergence (needs NQ), Silver Bullet, breaker/mitigation-block setups, OTE fib entries, news calendar, London/Asia trading, live feed
- Defaults (lead's call, change if wrong): instrument MES (ES prices, $5/pt, $0.75/side) since one ES contract caps a $400 stop at ~7 pts; swing = higher high/lower low than the 2 candles on each side (5m); displacement = 3+ same-direction candles, body >= 70% of range, leaves an FVG; kill zones for entries 9:30-11:00 and 13:30-15:30 ET; max daily loss $800, max 2 trades/day; slippage 1 tick, flat 15:55
- Data: cached ES RTH trades 2026-05-27 -> 11-27 + ES.FUT 1H bars ($0 new spend). Shortcut: overnight range from 1H bars ends at 09:00 (09:00-09:30 not in it)
- Holdout (user 2026-12-01): tune on is_* (05-27 -> 09-26); finalists checked once on oos_* (09-27 -> 11-27); final yes/no on Dec 2026+ data
- Pass rules (to confirm before the grid runs): never blows up; expectancy > $0 after costs; profit factor >= 1.3; flag < 30 in-sample trades as small sample
- Done when:
  1. `STRATEGY.md` states every rule with numbers, signed off by the user/trader
  2. Detectors (swings, MSS, displacement, FVG, OB, bias) pass hand-built tests and a check on a real fixture day
  3. `levels-bot grid` runs the v2 grid over the cached days and writes results.csv with in/out-of-sample columns and blow-up flags
  4. Results page shows each combo against the pass rules; replay of one real session journals every MMM phase
- Size: medium (4 milestones)

## Milestones
- M1-M6 done (v1: downloader, levels, engine/broker/report, replay, real data, strategy grid); details in PLAN-archive.md

### M7: ICT primitives — done when: STRATEGY.md signed off; bars/swings/MSS/displacement/FVG/OB/bias are pure functions with tests — [in progress]
- [ ] T7.1 Write STRATEGY.md from the trader's doc (lead) — written 9877857; waiting for trader sign-off (§8 questions)
- [x] T7.2 Candles from trades (1m/5m/15m) — files: candles.py, tests
- [x] T7.3 Structure: swings, BOS/MSS, displacement, FVG, OB + mitigation — files: ict.py, tests
- [x] T7.4 Daily bias score from 1H bars — files: bias.py, tests

### M8: Broker and account — done when: limit entries fill/cancel correctly; balance and blow-up tracked; report shows them — [done]
- [x] T8.1 SimBroker limit orders (trade-through fill, cancel) — files: broker.py, types.py, tests
- [x] T8.2 Account balance, $400 risk sizing, blow-up stop; bias half-risk — files: engine.py, config, report.py, tests

### M9: Market Maker Model strategy — done when: `_checklist` runs all 5 phases; hand-built tests per phase; one real session replays and journals each phase — [done]
- Engine API for M9: `_checklist` runs every RTH print while flat (also while a limit rests); `_enter(trade, side, stop, target, limit=, risk_mult=, **ctx)`; `cancel_pending(reason)`; `broker.pending`; `_levels()`; ict.py/bias.py/candles.py pure helpers. Pass ict.order_block only the session's candles.
- [x] T9.1 Range (overnight / 1H consolidation), sweep, MSS, PD-array entry, stop, targets, kill zones — files: mmm.py, engine.py, config, tests

### M10: v2 grid and results — done when: grid axes set, pass rules confirmed, user runs grid, results page built — [in progress]
- [x] T10.1 Grid axes: range def x target x entry zone (FVG/OB CE) x bias threshold x kill zones (~32) — files: grid.py, tests
- [ ] T10.2 User confirms pass rules (§7, [grid] config), runs grid; lead builds results page. Waiting on user; lead builds results page against the pass rules

## Checkpoints
- v1 (M1-M6): see PLAN-archive.md; v2 grid results: cbc8a78; v1 wiped: 4478ced
- M10 grid build: 0dd526d — reviewed: 5fd7978 (resume meta check, memo test)
- M9 build: 17f90da — M9 reviewed: 360797b (1 round: kill-zone cancel before fill, CE snap direction)
- M8 build: 1526ca5 — M8 reviewed: 0d30d83 (2 rounds: resume guard, hook while pending, marketable limits)
- M7 build: 2a0e0c2 — M7 reviewed: 4e7a912 (2 rounds: displacement FVG may start before the run).

## Blockers
- 2026-12-01 Trader answered §8 and added a new key-level/30m-close setup (STRATEGY.md §8a-8b). This changes scope. Before any build, the next session interviews the user (AskUserQuestion, max 4 per round) on:
  1. Does the key-level setup replace the Market Maker Model, or sit next to it? The trader's priority is "great entries".
  2. DOM: is the buy:sell ratio of aggressive trades (free, from the data we have) enough, or do we buy MBP-10 book data (cost check first)?
  3. Overnight session: buy full-session trades (cost check), or stay RTH-only? (The ES hours haven't changed; see §8c)
  4. Key-level setup gaps: stop placement, entry type (market at the 30m close or a limit), which 1H high/low is the target, what counts as "hitting" a level
  5. §8a ambiguities: what "displacement bodies to 5" means; a numeric reclaim rule "by order flow"; the range definition if not overnight
  6. Pass rules (§7) and the unreachable sweep_broken/zone_invalidated cancels (user said they want to clarify both)

## Deferred
- grid CLI doesn't stop --end past 2026-11-27 (Dec data is the final holdout): run with --end 2026-11-27
- MMM sweep_broken/zone_invalidated cancels can't fire in sim (trade-through fills first); only target_hit/killzone_end do — user to confirm OK
- MMM: one setup per day; 5m candles only (no 1m); daily_bias/target_4h regroup all 1H bars per call (cache if M10 grid is slow)
- Skip-dedupe key omits limit price (journal detail only); a start balance < one trade's risk is only marked blown on the first signal
- ict.order_block search has no floor (caller passes session candles); CandleBuilder accepts float minutes like 2.5 (no caller does)
- SMT divergence, Silver Bullet, breakers, OTE, NQ: after MMM is measured
- fetch_rth: quote phase has no retry; partial-stream billing unchecked; hard kill leaves .part files
- backtest/replay CLI don't skip HALF_DAYS (grid does)
- Replay pacing drifts slow on busy sessions (`shortcut:` in feed.py)
- `replay` and `backtest` share `--out out`
- Ctrl-C between `broker.submit` and the entry journal line leaves an exit with no entry
- Entry fill: market entry adds 1 tick on top of the aggressor price (likely double-counts the spread)
- Graph refresh: `graphify update .` needs permission in unattended runs

## Log
- 2026-12-01 v1 failed grid 2 (0/594 pass, no entry edge); v1 wiped (4478ced); v2 scoped from the trader's ICT notes: intraday Market Maker Model on MES, 5-point bias, $3k/$400 account
- 2026-12-01 Scope v2 + M7-M10 approved by user
- 2026-12-01 M7 built: candles.py, ict.py, bias.py (174 tests); in review
- 2026-12-01 M7 code reviewed clean (4e7a912); STRATEGY.md awaits trader sign-off (§8, 7 questions); M8 started
- 2026-12-01 M8 done: limit entries, shared account + blow-up, grid balance columns (194 tests); next M9
- 2026-12-01 M9 done: mmm.py Market Maker Model + [strategy] config; real 03-10 day: bias +1 → no trade (228 tests); next M10
- 2026-12-01 M10 T10.1 grid built + reviewed (233 tests); waiting on user: pass rules, cancel question, grid run
- 2026-12-01 Trader answered §8 + added key-level 30m-close notes (STRATEGY.md §8a-8c); phase back to scope; questions in Blockers
