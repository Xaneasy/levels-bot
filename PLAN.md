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
(pending planner)

## Checkpoints

## Blockers

## Deferred
- ML filter that scores checklist signals: after the rule-based backtest shows an edge
- Live feed (NinjaTrader / IBKR / Databento live): needs a paid real-time CME data plan
- Asia/London session levels: only if the trader's style differs by session

## Log
- 2026-11-30 Scope agreed; replay paper trading chosen ($0 data budget)
