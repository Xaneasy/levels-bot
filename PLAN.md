# levels-bot

## Status
Mode: interactive
Phase: build
Current milestone: none — M25 done (unseen test weak); next: user decides fine-tuning vs forward test
Branch: feat/v5-sizing
Last updated: 2026-12-03

## Scope (v2: ICT Market Maker Model + key-level 30m close; v1 scope and history in PLAN-archive.md)
- Idea: Replace the failed v1 entry (level + delta influx) with the trader's ICT method, written up in `STRATEGY.md` (source: the trader's "Key Trading Points.md"). First setup: the intraday Market Maker Model: a range forms, one side is swept, a displacement flips structure (MSS) and leaves an FVG/OB, enter on the retest at its 50% (CE), target the other side of the range or the recent 4H high/low. Only in the direction of the doc's 5-point daily bias. Same plumbing, grid and holdout rules as v1. Re-scope 2026-12-01: add the trader's key-level 30m-close setup alongside MMM (STRATEGY.md §4b); order flow = aggressor buy:sell ratio from our trades; RTH-only, $0 new data.
- Must have:
  - Candles built from trades (1m/5m/15m) plus the cached 1H bars; swings, BOS/CHoCH-MSS, displacement, FVG, OB with mitigation/invalidation
  - Daily bias: 5-point score (weekly structure, weekly premium/discount, daily order flow, draw on liquidity, prior-day close); |score| 4-5 full risk, 2-3 half risk, 0-1 no trade
  - MMM setup: Phase 1 range (recent 1H consolidation; overnight dropped 2026-12-01), Phase 2 sweep, Phase 3 MSS with displacement, Phase 4 limit entry at FVG CE or OB CE, stop beyond the sweep extreme, Phase 5 target; skip if reward:risk < 2:1
  - Limit-order entries in SimBroker (fill only when traded through; cancel on window end or invalidation)
  - Account model: $3,000 start, $400 risk per trade, trading stops when the balance can't cover a trade (reported as a blow-up)
  - Key-level setup: 4H / prior week / prior month levels, 30m close respected/disrespected, aggressor-ratio filter, limit retest at the level
  - Grids: MMM 32 combos, key-level 24 combos; journal records every phase that fired
- Out of scope (v2.0): MBP-10/DOM book data, full-session trades, SMT divergence (needs NQ), Silver Bullet, breaker/mitigation-block setups, OTE fib entries, news calendar, London/Asia trading, live feed
- Defaults (lead's call, change if wrong): instrument MES (ES prices, $5/pt, $0.75/side) since one ES contract caps a $400 stop at ~7 pts; swing = higher high/lower low than the 2 candles on each side (5m); displacement = 3+ same-direction candles, body >= 70% of range, leaves an FVG; kill zones for entries 9:30-11:00 and 13:30-15:30 ET; max daily loss $800, max 2 trades/day; slippage 1 tick, flat 15:55
- Data: cached ES RTH trades 2026-05-27 -> 11-27 + ES.FUT 1H bars ($0 new spend)
- Holdout (user 2026-12-01): tune on is_* (05-27 -> 09-26); finalists checked once on oos_* (09-27 -> 11-27); final yes/no on Dec 2026+ data
- Pass rules (confirmed by user 2026-12-01): never blows up; expectancy > $0 after costs; profit factor >= 1.3; flag < 30 in-sample trades as small sample
- Done when:
  1. `STRATEGY.md` states every rule with numbers, signed off by the user/trader
  2. Detectors (swings, MSS, displacement, FVG, OB, bias) pass hand-built tests and a check on a real fixture day
  3. `levels-bot grid` runs both v2 grids (MMM, key-level) over the cached days and writes results.csv with in/out-of-sample columns and blow-up flags
  4. Results page shows each combo against the pass rules; replay of one real session journals every MMM phase
- Size: medium (M7-M12)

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

### M10: MMM rules update — done when: 15m swings, flow-ratio displacement (3x5m, no 1.5x rule), flow-ratio sweep reclaim, 1H-consolidation range only, trader target rule; grid axes swapped (range → flow 1.5/2.0); tests green — [done]
- (T10.1 old grid built 0dd526d/5fd7978, never run; reused here)
- [x] T10.1 Candles carry aggressive buy/sell volume; 30m candles; aggressor-ratio helper — files: candles.py, ict.py, tests
- [x] T10.3 Review round 2 High: test that _flip's displacement uses cfg.flow_min (in-gap ratio, 1.5 → mss, 2.0 → none) — files: tests/test_mmm.py (after M11 coder finishes)
- [x] T10.2 MMM: 15m swings for MSS, displacement + flow, reclaim + flow, drop overnight range, target per §4 Phase 5; grid axes per §6 — files: mmm.py, grid.py, config.default.toml, tests

### M11: Key-level strategy — done when: levels (4H, prev week/month H/L/mid), 30m respected/disrespected trigger with flow filter, limit retest, stop, 1H-swing target per §4b; hand-built tests; one real session journals each phase — [done]
- [x] T11.1 keylevel.py strategy + config + engine hook — files: keylevel.py, levels.py?, engine.py, config, tests

### M12: Grids and results — done when: `levels-bot grid --strategy mmm|keylevel` writes results.csv with pass columns; user runs both; results page shows each combo vs pass rules — [todo]
- [x] T12.1 Key-level grid (24 combos) + --strategy flag — files: grid.py, cli, tests
- [x] T12.2 Grids run 2026-12-01 (in-sample, 85 days). Results page: pending user's next-step decision. T12.2 was: User runs both grids (in-sample only); lead builds results page

### M13: Key-level v2.1: trend filter, flip, fixed exits — done when: grid axes below work with tests; in-sample grid run; passers (if any) checked once out-of-sample — [done: failed OOS]
- Why: per-trade analysis 2026-12-01 (out/analysis/): 29/44 trades faded the move since the open (28% closed our way vs 67% with it); flipped entries with 8-16 pt stops were profitable on the same 44 trades (in-sample, must be confirmed)
- [x] T13.1 keylevel: trend filter (off | with move since RTH open), flip (enter opposite side at market when price trades through the level), stop (candle | 8 pts | 16 pts), target (1H swing w/ min_rr | 1R | 2R); grid 72 combos — files: keylevel.py, config.py, config.default.toml, grid.py, tests
- [x] T13.2 Run in-sample grid; out-of-sample once for passers; report to user

### M14: Barebone models — done when: flip removed; 5 locked models run once on 2026-07-28 → 11-27; every trade analysed per model — [done: all 5 lose]
- User 2026-12-01: strip to basics, remove reversed trades; 5 models locked BEFORE the run, no changes after seeing results.
- Common to all 5 (locked): MES, $3,000 account, $400 risk, kill zones 9:30-11:00 + 13:30-15:30 ET, max 2 trades/day, $800 daily loss cap, flat 15:55. Levels = prior trading day high/low + 4H highs/lows (current + previous trading day). Stop = 8 pts from entry (sweep: 2 ticks beyond the sweep extreme). Target = 2 ticks before the next key level in the trade's direction that is >= 4 ticks beyond the entry; no level → no trade. No flip, no flow ratio, no bias score, no R:R filter.
  1. Bounce: price hits a level, a 30m candle closes >= 1 tick back on the near side within 2 candles → limit at the level.
  2. Break: price hits a level, a 30m candle closes >= 1 tick through it within 2 candles → limit at the level (retest).
  3. Bounce + trend: model 1, only if the trade side agrees with price vs the day's RTH open.
  4. Break + trend: model 2, same trend rule.
  5. Sweep: price trades >= 1 tick beyond the prior day's high (low), then a 5m candle closes back inside → enter short (long) at market on the next print; stop 2 ticks beyond the sweep extreme; once per side per day.
- [x] T14.1 Remove flip; add prior-day levels, bounce/break side option, next-level target; sweep strategy; `grid --strategy barebone` = exactly these 5 — files: keylevel.py, sweep.py (new), engine.py, config.py, config.default.toml, grid.py, __init__.py, tests, STRATEGY.md
- [x] T14.2 Run once on 07-28 → 11-27; per-trade analysis per model

### M15: Separate models + confidence model — done when: every model is its own preset file with its own output folder; confidence model (STRATEGY §10, locked) built, tested, reviewed, ready to run — [done: model doesn't predict]
- [x] T15.1 Model presets: models/<name>.toml for bounce, break, bounce_trend, break_trend, sweep, mmm, keylevel, confidence; `levels-bot run --model <name> --start --end` writes out/models/<name>/<start>_<end>/ (trades.csv, journal.jsonl, summary.txt), porting out/analysis/model_trades.py into src — files: models/*.toml, src/levels_bot/analysis.py, __init__.py, tests
- [x] T15.2 Confidence strategy per §10; engine accepts a per-trade $ risk from the strategy — files: confidence.py, engine.py, config.py, config.default.toml, tests
- [x] T15.3a Reviewed (2 rounds: sizing slippage, noblow balance) — 0f29aa3
- [x] T15.3 One run on 2026-05-27 → 11-27 once the user says go

### M16: Structure flip model — done when: STRATEGY §11 model built + reviewed; sanity run on seen data; one locked run on newly bought unseen data (2025-06 → 2026-05) — [done: both fail unseen]
- [x] T16.1 flip.py (fc7d739, reviewed clean; kill zone = trigger candle end time) strategy + models/flip.toml per §11 — files: src/levels_bot/flip.py, engine.py, config.py, config.default.toml, models/flip.toml, tests
- [x] T16.2 Bought (user OK): RTH trades 2025-11-24→2026-05-26 $58.65, 1H bars 28e1b067 (Sep 2025→Nov 2026), 1m bars Nov 2025→Nov 2026 $1.39. Was: Buy unseen data (user OK on cost: ~$120 RTH trades 2025-06→2026-05 + $0.39 1H bars) — lead
- [x] T16.1b v2 per §11b (3918d3e; review fixes 7aa3fe2, re-review clean) (seed 15m swings/ATR from 1m bars) + review test gaps (two swings, newer lower; close beyond while right-hand 15m open; kill-zone end-time test) — files: flip.py, data loading for 1m bars, models/flip_v2.toml, tests
- [x] T16.3 Sanity run (v1 done: 54 tr, 48% win, 39/54 flattened at 15:55, +$164) (seen) → one locked run (unseen); report. v1 unseen FAIL; v2 unseen FAIL (PF 1.10, 52% win)

### M17: v3 confidence score — done when: §12 trigger + 9 factors + C + gate as a strategy (market entry, §11 stop, 1R placeholder target); every trigger journalled with strengths and C; hand-built tests per factor — [done]
- [x] T17.1 (covers M18 too) v3.py strategy (reuse flip.py trigger/seed, confidence.py factors 2/5/6/7, bias.py) + [v3] config + models/v3_base.toml — files: src/levels_bot/v3.py, config.py, config.default.toml, engine.py (hook), models/v3_base.toml, tests/test_v3.py

### M18: v3 trade management + variants — done when: confidence target, BE at +1R, 15m-swing trail, limit retest with 30-min/target cancel; 5 presets per §12; tests — [done]
- [x] T18.1 Broker/engine stop modification (BE, trail); target from key levels by C; retest limit — files: v3.py, engine.py, broker.py, tests
- [x] T18.2 models/v3_{base,strict,htf,retest,premarket}.toml — files: models/

### M19: v3 run — done when: all 5 run once on 2025-11-24 → 2026-11-27 (seen, exploratory); per-model report vs §12 rules; trades analysed; direction recommended — [done: htf leads]

### M20: v3 weight sweep — done when: per-factor weights in v3 (§12 output unchanged by default); 150 weight sets per §13; `levels-bot sweep` train → top 10% → held-out + all; scripts/overnight_weights.sh; tests; user runs it overnight — [in progress]
- [x] T20.2 §13b: 5 model types × 150 weights (750), top 75 (lead, quick build). Deferred to after the run: per-weight robustness section in report, trade context files (built from finalists' journals + 1m cache, no rerun) — files: sweep_weights.py, __init__.py, scripts/overnight_weights.sh, tests
- [x] T20.1 per-factor weights + sweep command + overnight script — files: v3.py, config.py, config.default.toml, src/levels_bot/sweep_weights.py (new), __init__.py, scripts/overnight_weights.sh, tests

### M21: §15 exit ladder — done when: user stops the loop; each round logged below — [done: v5 + flatten 15:15 adopted 2026-12-03]
- [x] T21.1 ladder + exit sweep built b9bfb42; reviewed clean (no Critical/High), Mediums fixed e53a430 (611 tests). Market-entry lock measured from planned price (not fill): no effect on v4 (retest limit fills at limit)
- [x] Round 1: grids/exits_r1.toml (29 combos × 3 models, train) → out/exits/r1. v3 exits (BE@1R + 15m swing trail) best on blend +$1296 PF1.64 and focus +$1153 PF2.23; ladder half@50% + swing5 best on robust +$724 PF1.70 (v3 +$642). Early partials (f .25-.5) and level trail lose; lock 0 at ≤50% of TP locks ~half of trades at entry. c50 == tiers (third level rarely reached)
- [x] Round 2 (train): half partial at f .75 beats v3 exits on all 3 models. Best: blend tp1.0_f75_level_b4 +$1531 PF1.75 (v3 1296); robust tp2.0_f75_swing5 +$888 (v3 642); focus tp2.0_f75_swing15 +$1472 PF2.55 (v3 1153). Shared tp2.0_f75_swing15: 1406/883/1472. tp_min_r 1.5 oddly worst (noise warning). f .5→.8 scaling worse than flat .75
- [x] Round 3: grids/exits_r3.toml (31: tp 1/2 × f .75/.85 × lock 0/−.25/−.5 × swing15/level4, + tp_front 2, tp 2.5, f .9) → out/exits/r3; held-out second look grids/exits_r2_held.toml → out/exits/r2_held. HELD result: tp2.0_f75_half_swing15 vs v3 — blend +$808 vs +$851, robust +$336 PF1.34 PASS vs +$101 FAIL, focus −$174 vs −$353 (both FAIL); sum +$970 vs +$599. tp1.0_f75: 842/132/−362
- Round 3 result (train): later is better: tp2.0_f85_swing15 sum +$4426 (blend 1801/robust 918/focus 1707) vs v3 +$3090; f90 4419. Negative lock ≈ no effect (locks happen near TP). tp_front 2 helps blend tp1.0 level (+$1604) only. Level vs swing15 trail ≈ equal at f85
- [x] Round 4: grids/exits_r4.toml (19: tp 2/2.5/3 × f .85/.9/.95/1.0, p .33/.67, tiers, swing5, fallback 2R) → out/exits/r4; held check grids/exits_r3_held.toml → out/exits/r3_held. HELD: tp2.0_f90 blend +$921 / robust +$398 PF1.40 PASS / focus −$147 = +$1172 vs v3 +$599 (f85: 886/378/−157). Beats v3 on all 3 unseen
- Round 4 result (train): further = better. tp3.0_f95 sum +$5284 (blend 1998 PF1.76 / robust 1158 PF1.88 / focus 2128 PF3.24) vs v3 +$3090; tp3.0_f100 (pure bracket) 4939; fallback 2R worse (3702). p .33 ≈ +$100; tiers ≈ c50
- [x] Round 5: grids/exits_r5.toml (15: tp 3-5R × f .9/.95, fb 3/6, hold_to_close control, p33, level4, front2, tiers @tp3) → out/exits/r5; held check grids/exits_r4_held.toml → out/exits/r4_held. HELD: tp3.0_f95 blend +$1408 PF1.80 / robust +$731 PF1.73 / focus +$62 PF1.07 = +$2201 vs v3 +$599 (tp2.5_f100: 1264/602/−27)
- Round 5 result (train): sharp peak at tp3.0/fb4 (+$5284); tp3.5+ ≈ +$3200, fb3 4386, fb6 3077, hold_to_close 3378 (still > v3 3090). Partial/trail/tiers/level4 identical at f .95 (≈ no trade reaches 95%) → the working exit is fixed stop + far level/4R target + 15:55 flatten. Peak is fragile; plateau tp2-2.5 ≈ 4400-4700
- [x] tp_r_hi built 5dab1f0 (min target R scales with C_rel; 617 tests)
- [x] Round 6: grids/exits_r6.toml (15: tp_r_hi pairs incl. inverse, fb robustness 3.5/4.5, tp 2.75/3.25) → out/exits/r6, 10 workers
- Round 6 result (train): tp3.0_f95 still top +$5284; tp_r_hi 2→4 +$5063 and inverse 3→2 +$5060 ≈ equal → confidence adds no info to target distance. Plateau below the peak (fb3.5 4985, tp2.75 4905), cliff above (fb4.5 2960, tp3.25 3663). tp_r_hi review High (fallback crossing entry) fixed ff439b6
- [x] Stability: grids/exits_stability.toml (v3, tp3.0_f95, tp2.75_fb3.75, tp2.0_hi4.0) --window all --keep → out/exits/stability, month-by-month
- Stability result (all 251 days): tp3.0_f95 total +$7485 vs v3 +$3689 (blend 3405/2147, robust 1890/742, focus 2190/800); beats v3 in most months, losing months equal or fewer. tp2.75_fb3.75 +$6918, tp2.0_hi4.0 +$6638
- [x] late_trail built 258af5a (620 tests)
- [x] Round 7: grids/exits_r7.toml (2 finalists × late_trail off/13:30/14:30/15:00/15:30) → out/exits/r7
- Round 7 result (train): late_trail 14:30 best on both: tp3.0_f95_late1430 +$5938 (blend 2284 PF1.92 dd370 / robust 1487 PF2.26 dd283 / focus 2167 PF3.46) vs +$5284 off; 13:30 5459, 15:00 5304, 15:30 5244. DD down on all
- [x] Round 8: grids/exits_r8.toml (late 14:00/14:15/14:45) → out/exits/r8; held check grids/exits_r7_held.toml → out/exits/r7_held
- Round 8 + held result: late_trail plateau on train (14:00 6083, 14:15 5760, 14:30 5938, 14:45 5738) but HELD tp3.0_f95_late1430 +$2003 vs +$2200 without → train-only gain, NOT adopted. Recommendation stays tp3.0_f95
- Skip study (all days, tp3.0_f95): blend took 105, skipped 63 risk_too_wide (C passed, 1 MES > $150); robust 58/29; focus 47/31
- [x] Risk research: grids/exits_risk.toml, temp model copies max_loss 200/300 (not committed; test pins model list) → out/exits/risk, train — in R (net/risk): blend 13.3R@150 → 14.2R@200 → 10.0R@300; robust 7.7 → 6.5 → 5.5; focus 14.2 → 15.3 → 16.5. PF falls on all (blend 1.76→1.66→1.36), DD at $300 up to $1859 on a $3k account. Not adopted; risk size is the user's call
- C vs run size (all days, tp3.0_f95): corr(C, MFE R) blend 0.01 / robust 0.17 / focus −0.05 → C is a gate, not a TP signal. Summary written to STRATEGY §15b
- Per-factor vs MFE (109 unique trades): all |corr| ≤ 0.17 (k3 −0.17 vs pnl) → no factor predicts run size
- [x] models/v5_{blend,robust,focus}.toml = v4 entries + tp3.0_f95 exit; held repro via grids/v5_check.toml matches (+$1407.5/+$731/+$61.75). Run with `levels-bot exits --models v5_* --grid grids/v5_check.toml` (backtest/grid CLI refuse ladder mode; `levels-bot run --model v5_*` works)
- Slippage stress (all days, temp copies): 1/2/3 ticks → blend 3405/3312/3028, robust 1890/1880/1714, focus 2190/2234/2056; PF 1.74-2.28, all pass. Robust to fills
- Earlier flatten (engine `flatten`, also stops entries; temp copies): 15:00 train 1945/1586/2117 = 5648 vs 5284; HELD 1665 PF2.08/799 PF2.00/279 PF1.40 = +$2742 vs +$2201, DD lower on all (319/433/479 vs 400/560/616), focus passes PF bar. 15:30 train 5414. Generalizes (unlike late_trail). §5 rule → user's call. Smoothness run 14:30/15:15 → out/exits/v5_flat2(_held). RESULT smooth hump: train 14:30 5143 / 15:00 5648 / 15:15 5867 / 15:30 5414 / 15:55 5284; HELD 14:30 2649 / 15:00 2742 / 15:15 3400 (blend 1915 PF2.27, robust 1024 PF2.32, focus 461 PF1.67, all pass) / 15:55 2201. Recommend flatten 15:15 (user decides, §5)
- 15:15 full year (out/exits/v5_f1515_all, --keep): blend 3405→3840, robust 1890→2712, focus 2190→2714 = +$9266 vs +$7485; better in 9/9/8 of 13 months; losing months 2→3 / 5→3 / 5→3. Split: entries ≥15:15 (15:55 run) blend +259 / robust −137 / focus −143 ≈ 0 → the gain is from closing open trades before the last 40 min, an exit effect
- [x] Round 9 (train, flatten 15:15, grids/exits_r9.toml): tp3.0_f95 still best +$5866 (blend 1926 PF1.82 / robust 1688 PF2.56 / focus 2253 PF3.90); tp2.0_hi4.0 5428, fb3.5 5417, tp2.5 5058, tp3.5 4322 → target choice unchanged by the earlier flatten
- Train-half check (from stability --keep, split 2026-03-17): v3 1756/1334; tp3.0_f95 2498/2786; tp2.75_fb3.75 2071/2834; tp2.0_hi4.0 2502/2561 → every far-target exit beats v3 in both halves; order among them shifts (shape robust, exact 3.0 not unique)
- Exit search converged (2026-12-03). Open decisions for the user: adopt v5 (tp3.0_f95); flatten 15:15 vs 15:55 (§5); risk size stays $150
- Focus threshold retest under tp3.0_f95 (train; temporary copies of v4_focus with only v3_c_min changed, removed after: test_model_files_present pins the list): 0.55 → 40 tr +$1603 PF1.98, 0.50 → 55 tr +$1470 PF1.62, vs 0.60 29 tr +$2128 PF3.24. Keep 0.60
- Trade study (train, tp2.0_f90 --keep → out/exits/best_keep): flatten@15:55 is the profit engine (blend 32 tr +$1724, robust +$745, focus +$1251); targets hit 9/5/4. Flattened trades peak ~0.95R median and give back ~0.5R; median target 3R (mostly fallback, no level ≥2R). Stops rarely saw +1R first (4/21 blend) → old BE@1R only cut slow trend days

### M22: v5 adopted + C-scaled size test — done when: v5 flatten 15:15; strategy option sizes up when C >= v3_c_hi (modes: risk = max loss x mult, qty = qty x mult); exits grid can sweep it; tests; held-out run vs flat $150 reported — [done: scaling not adopted, user decides]
- [x] T22.1 models/v5_*.toml flatten = "15:15"
- [x] T22.2 (4720219, review clean, fixes+tests 27bc3f5, 640 tests) v3_c_hi / v3_hi_mult / v3_hi_mode in config + v3.py + COMBO_KEYS; tests — files: src/levels_bot/{config,v3,engine,exit_sweep}.py, tests
- [x] T22.3 cutoffs (train top third, ≤07-06): blend 0.443, robust 0.426, focus 0.800; held trades above: 9/5/5 (thin); held run (risk vs qty, x2) vs flat; report

### M24: blend improvement variants — done when: options built + tested; one v7_* model per change (v5_blend = control); all run on 251 days; comparison with train/held split + per-trade analysis — [done: guard = adopt candidate, guard_run8 = forward-test candidate; tight stops fail]
- [x] T24.1 (84ecd30, review clean; zone stop + trail_r validation b09b832) options: v3_stop_tf 5m, v3_limit_frac, trail_r_after/dist, max_stop_ticks (coder) + review
- [x] T24.2 (+ round 2: zone, zone_tp6, zone_run8, guard_run8) models/v7_*.toml: stop5m, deep, tp6, tp8, run8 (TP 8R + trail 2S after 2R), guard (min 4 / max 25 pts), buffer (8-tick stop buffer)
- [x] T24.3 → out/analysis/v7_REPORT.md run all + analyze_trades + comparison; combined model only from train-window evidence

### M25: unseen older-data test — done when: 2025-08-04 → 11-21 bought (user: $40 budget); main models run ONCE on it, locked, no changes after; results + per-trade analysis reported — [done: FAIL by §7 (PF 1.22-1.26, 25 trades) but positive, never blown]
- Locked before the run (2026-12-03): models v8_guard, v8_guard_run8 (compounding 5%, $3,000 start) + v7_guard, v7_guard_run8 (fixed $150) + v5_blend (control), files as of commit cba859e. Pass = §7: never blown, expectancy > 0, PF >= 1.3, >= 30 trades. First day = warm-up. Databento flags 2025-09-17 and 09-24 degraded.
- [x] bars: 1H 14db3e33 (2025-04-01 → 11-26), 1m d89292a4 (2025-07-31 → 11-26) ~$0.40
- [x] RTH trades: credit ran out after 54 days (2025-08-04 → 10-17, 10-16 missing); 26 later days not bought (402 insufficient funds)
- [x] one run 08-04 → 10-15 (out/exits/m25_unseen, out/analysis/m25_unseen)

## Checkpoints
- M24 build: 84ecd30, b09b832 — reviewed clean (Mediums: trail_r outside ladder fixed; test gaps deferred)
- M22 build: 4720219 — reviewed: 27bc3f5 (Mediums: size_mode journal leak, float floor)
- M20 build: c960ccc — reviewed: (next commit) (clean; Mediums: offline uv, report verdict); 18-day end-to-end smoke OK
- M17+M18 build: f8f36b9 — reviewed: (this commit) (1 round: duplicate key levels made 'second level' the first; silent warm-up plan drop journalled 62ea09a)
- v1 (M1-M6): see PLAN-archive.md; v2 grid results: cbc8a78; v1 wiped: 4478ced
- M11 build: 730e0ff — reviewed: 60bba9d (3 rounds: strategy stuck armed, close-on-level waits, same-print release race)
- M12 grid: 56d6c77, flow change cc86494 — reviewed clean (no Critical/High)
- M10 build: da4c4e9 — review fixes: 0fce912
- old M10 grid build: 0dd526d — reviewed: 5fd7978 (resume meta check, memo test)
- M9 build: 17f90da — M9 reviewed: 360797b (1 round: kill-zone cancel before fill, CE snap direction)
- M8 build: 1526ca5 — M8 reviewed: 0d30d83 (2 rounds: resume guard, hook while pending, marketable limits)
- M7 build: 2a0e0c2 — M7 reviewed: 4e7a912 (2 rounds: displacement FVG may start before the run).

## Blockers
- none (2026-12-01 re-scope questions answered; see STRATEGY.md)

## Deferred
- M24 review (Medium): tests missing for 5m-stop retest re-measure, R-trail never-through-price guard, R-trail vs swing trail tie, resting order not moving best; limit_frac near 0 mostly limit_marketable; 5m ATR on few early RTH candles
- v3 S floor: 0.5xATR on quiet days gives 2.5-3.5 pt stops → 6-9 MES; consider min S or max qty (user)
- l2 sweep factor ~always +1 at a flip (dense 4H levels): adds a constant to C, not information (user/trader)
- late_trail: plan-time late_ns tested in EST only (no summer date)
- Sweep review (Medium): gate_passes counts warm-up-day triggers (diagnostic only, not P&L/ranking); one set failing every time stops the script (re-run resumes)
- v3 review (Medium): BE/+1R use the signal price, not the fill (market BE exits lose ~1 tick + commission); retest order not pulled at kill-zone end (literal §12); resting retest skip logged as position_open; opening triggers can't score l1=+1 (RTH-only 5m); --noblow verdict always "never blown"
- tests/test_models.py noblow replay test can't catch a regression (fixture never blows); engine-level test is the real guard
- Confidence ATR / 15m swings reset daily (RTH prints only), so S is larger and structure absent until ~10:45-13:00
- Confidence sweep factor ignores event order: a trend through a level within the hour scores as a sweep (flag to trader)
- Confidence cooldown is keyed on the exit timestamp (the print that releases the order), not the entry
- M14 review (clean, results valid): test gaps for keylevel refresh-before-close order, sweep 4-tick target threshold, reclaim `<`, kill zone at entry print, target levels at entry time, once-per-side-per-day. First day of each contract in a run is warm-up only (Jul 28 and the Sep roll day trade nothing)
- M12 review (clean): no test pins the flow-off boundary (keylevel `<`→`<=`, mmm `>=`→`>` survive) or --end 2026-11-27 being accepted
- aggressor_ratio is inf when the other side is 0 (1 lot vs 0 passes); add a min candle volume if the grid shows thin-candle triggers. mmm._pierce_kz is redundant (kept as the spec's same-zone rule)
- MMM 15m swings come from RTH trades only, so the first swing confirms ~10:45 and the AM zone (to 11:00) barely trades; fix = seed swings from 1H/overnight bars if the grid shows AM starved. 'Previous session' = prior 18:00-18:00 day
- grid CLI doesn't stop --end past 2026-11-27 (Dec data is the final holdout): run with --end 2026-11-27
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
- 2026-12-01 Re-scoped: key-level setup alongside MMM, aggressor ratio as DOM, RTH-only, limit retest, displacement = 3x5m + flow, pass rules confirmed; M10-M12 re-planned
- 2026-12-01 M10 done: MMM on 15m swings + aggressor-ratio flow, consolidation range, session 4H target (292 tests); M11 built 730e0ff, in review
- 2026-12-01 M11 done (318 tests). Real flow ratios ~1.0-1.2 so 1.5/2.0 blocked every trade; user chose flow axis off vs top-10% (5m 1.23, 30m 1.10). 20-day check: key-level flow-off 12 trades, MMM ranges rare
- 2026-12-01 Grids run in-sample: key-level 0/24 pass (all lose; best 4h/flow off/bias off/ampm: 44 trades, 20% win, PF 0.87, -$1,567; 2 blown); MMM 0 trades in all 32 combos. Nothing goes to out-of-sample
- 2026-12-01 M13: 72-combo in-sample grid 7 pass (all trend with_open + fixed 8/16 pt stop + 1R/2R). One-shot OOS (09-27→11-27, out/oos/): all 7 lose, 3 blown; best in-sample (+$4,610) went 0/7. Sep 27-Nov 27 is now spent for these ideas; only Dec 2026+ is clean
- 2026-12-01 M14: 5 locked barebone models run once 07-28→11-27 (out/analysis/barebone/): all lose. bounce 17 tr -$2,603; break 11 -$688; bounce_trend 10 -$866; break_trend 6 -$801; sweep 35 tr 71% win -$382 (reward:risk 0.19). Lead found after the fact (not locked): sweep with day move 15 tr 93% win +$424
- 2026-12-01 Barebone 5 run on all 6 months, trades + journals saved in out/trades/ (normal account and _noblow). No blow-up stop: bounce 51 tr +$99 (PF 1.01, one $1,629 trade); break 17 -$702; bounce_trend 18 -$423; break_trend 11 -$430; sweep 58 tr 69% win -$1,869. Sweep with day move 19/20 won +$652 (both windows). All models: better entry within 30 min on every trade; winners keep 16-39% of the move
- 2026-12-01 M15 built + reviewed: models/*.toml + `levels-bot run`, confidence model §10 (448 tests). Ready to run on user's go
- 2026-12-01 M15 run (05-27→11-27, out/models/confidence/): 10,496 evaluations, p max 0.59, 1 fire (0 contracts), 0 trades. Calibration over all evaluations (+1S before -1S): ~50% in every p bucket, corr -0.01. Per factor (exploratory, seen data): flip +0.5 → 61% (n=511), flip -1 → 45%; bias/prem/flow slightly contrarian (flow against → 57%); sweep, room ~0; pd never scored (displacement-with-flip only 3 times)
- 2026-12-02 M16: flip v1 (§11) + v2 (§11b overnight seed) built and reviewed (497 tests). Bought unseen RTH trades 2025-11-24→2026-05-26 ($58.65, downloading slowly) and 1H bars 28e1b067. 1m bars ($1.39) failed twice (connection broken): retry after trades finish; check Databento usage for partial billing first
- 2026-12-02 Unseen trades complete (126 days). flip v1 locked run 2025-11-24→2026-05-26 (out/models/flip/): FAIL. 56 tr, 41% win, PF 0.84, -$344, not blown; 32/56 flattened 15:55, R:R 0.97; better entry within 30 min on 56/56
- 2026-12-02 1m bars bought (2cfaf2df). flip_v2 locked unseen run: FAIL. 108 tr, 52% win, PF 1.10, +$433; 09h 38 tr 63% +$948, 10h -$670; with day move 86 tr 55% +$690 (post-hoc, seen now)
- 2026-12-02 §12 locked (win-rate rule dropped, user). v3 scoped with user: rules-only top-down confidence on the flip trigger, 5 variants differing in strictness, confidence sets target + BE/trail, no min trades (flag <15). Run on the owned year as exploratory; confirm winner on fresh data. Draft STRATEGY §12
- 2026-12-02 M17+M18 done: v3.py, 5 presets, BE/trail, retest (554 tests); review High fixed (duplicate target levels)
- 2026-12-02 M19 v3 year run (seen, exploratory, out/models/v3_*): htf 17 tr PF 1.84 +$486 PASS (small); retest 51 PF 1.18 +$359; premarket 73 PF 1.10 +$282; base 70 PF 1.08 +$214; strict 0 (C max 0.499, so the C>=0.50 target never used). All 5 expectancy > 0. ~37% of gate passes skipped risk_too_wide at $150; ~40% of trades flattened 15:55
- 2026-12-02 User: weight sweep instead (§13): 150 weight sets, rank on first 60%, top 10% to held-out 40% + all months
- 2026-12-02 Sweep train done (750). Top-10% analysis: h3 overnight + l3 flow help in all types; h1 bias, k2, k3 hurt; retest best. Final stage stopped by user (7 held-out rows unopened). v4 (§14) held-out: blend PASS 44 tr +$851 PF 1.52; robust 24 tr +$101 PF 1.10; focus 18 tr -$353 PF 0.59
- 2026-12-03 M21 done: user adopted v5 (tp3.0_f95) + flatten 15:15 (models/v5_*.toml). Risk: user asked to size by C; v5 thirds by C (all days, seen): blend/robust top third ~2x avg R, focus not → test on held-out (M22)
- 2026-12-03 M22 held (out/exits/size_*): net/PF/DD flat vs qty2 vs risk2 — blend 1915/2.27/347 · 2366/2.20/551 · 2847/2.25/763; robust 1024/2.32/384 · 1581/2.51/653 · 2360/3.26/653; focus 461/1.67/356 · 528/1.48/764 · 509/1.46/783. Extra $/scaled trade vs avg (qty2): blend 45 vs 46, robust 111 vs 45, focus 13 vs 27 → C edge holds on robust only (5 trades); rest is just bigger size. Recommend flat $150 until Dec data
- 2026-12-03 v5 final run, all 251 days (out/exits/v5_final_all, analysis out/analysis/v5_final via scripts/analyze_trades.py): blend 96 tr +$3,840 PF1.99 DD414; robust 54 +$2,712 PF2.46; focus 46 +$2,714 PF2.85; none blown. Audit: 0 pnl/fill/size/gate/overlap/cross-model errors. Flags: 2 retest fills after 11:00 (both lose); 2 blend trades with 2.5-3.5 pt stops sized 6-9 MES (stopped in 1-3 min, -$259); l2 sweep = +1 on 227/228 fired (near-constant, also l1, k1); flatten exits = all the profit, stops avg -1R; S 25-30 pts weakest bucket
- 2026-12-03 v6_fused (models/v6_fused.toml: mean of v5 factor weights; c_min 0.40 picked on train via grids/v6_cmin.toml): all 63 tr +$3,055 PF2.49 DD282; TRAIN 36 +$1,897 PF2.59; HELD 27 +$1,158 PF2.35 DD268 (blend held +$1,914 PF2.27 DD347; robust +$1,024; focus +$461). Smoother than blend, not more profitable; v5 untouched
- 2026-12-03 Blend deep dive (out/analysis/blend_deep, scripts/blend_deep.py): top 10 trades = 98% of net; median day range = 3.3 stops so 6.7R days are ~2/96; 30/31 stops hit at the original stop; TP 6R/8R ≈ +6R vs actual on 1m approx (in-sample lead, not tested in engine)
- 2026-12-03 M24 (out/analysis/v7_REPORT.md): 12 one-change variants vs v5_blend. guard (4-25 pt stops) = same net, PF 2.19, adopt candidate; guard_run8 best held (+$2,636 PF 2.99) but train -$547 vs control; tight zone stops fail (25% win, 64/85 stops wicked out); deeper limits miss runners; 5m stops not tighter
- 2026-12-03 User adopted v7_guard + v7_guard_run8 as main; compounding added (risk.risk_pct, daily cap scales with day-start balance) → v8_guard / v8_guard_run8 (5%). All 251 days from $3,000: v8_guard $10,222 (+241%) DD $923 (15.7%) PF 2.10; v8_guard_run8 $11,304 (+277%) DD $784 (15.8%) PF 2.37; fixed-risk v7: $6,728 / $7,015. Audit (now compounding-aware) clean
- 2026-12-03 M25 unseen 2025-08-04 → 10-15 (one locked run): v5_blend = v7_guard 25 tr +$328 32% win PF 1.22; v7_guard_run8 +$392 PF 1.26; v8_guard $3,005 (low $2,283, -24%); v8_guard_run8 $3,062. FAIL §7 (PF < 1.3, < 30 tr), not blown. 3 targets = +$1,384; 13 stops -$1,411; flatten median R 0.03 (year: 0.53). 9h +$1,119 PF 4.0 again best; 10h -$521; high-C third lost again
