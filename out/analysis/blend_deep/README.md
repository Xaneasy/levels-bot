# v5_blend full-year deep dive (2026-12-03)
Run: out/exits/v5_final_all/jobs/v5_blend__own (251 RTH days 2025-11-25 → 2026-11-25, flat $150, flatten 15:15).
Files:
- ../v5_final/v5_blend__own_trades.csv — every trade: trigger/fill/exit, C + 9 factors, stop/target, MFE/MAE, lead-up/after (scripts/analyze_trades.py)
- ../v5_final/discrepancies.csv — audit (only 2 post-11:00 retest fills)
- blend_trade_potential.csv — per trade on 1m bars: day range in stops, best R available before the stop, alternative exits (scripts/blend_deep.py)
Headline: 96 tr, +$3,840, 53% win, PF 1.99, DD $414, max win $474 (3.9R), top 10 trades = 98% of net.
Why no 6.7R ($300 → $2,000) trades: median RTH range 55 pts = 3.3 of our median 18-pt stops; only 2/96 trades ever offered ≥ 6.7R before the stop by 15:55.
Alt exits (1m approx, in-sample, no extra costs): hold to 15:55 no TP 35.1R; TP 6R 44.4R; TP 8R 43.8R; trail 2S after 2R 37.8R; trail 1S after 1R 22.0R; actual 37.8R.
