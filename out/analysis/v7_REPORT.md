# M24: blend improvement variants (2026-12-03, unattended)
Control: v5_blend. Each v7 model changes ONE thing (models/v7_*.toml header says what). All 251 days, $150 risk, flatten 15:15.
Train = 2025-11-25 → 2026-07-06, held = 07-07 → 11-25. Data: out/analysis/v7_all, out/analysis/v7_r2 (per-trade CSVs, comparison.csv).

| model | change | all net | PF | DD | train net | held net | verdict |
|---|---|---|---|---|---|---|---|
| v5_blend | control | 3840 | 1.99 | 414 | 1926 | 1914 | baseline |
| v7_guard | skip stops <4 or >25 pts | 3728 | 2.19 | 414 | 1824 | 1904 | same profit, 14 fewer trades, cleaner: adopt candidate |
| v7_guard_run8 | guard + 8R + trail 2S after 2R | 4015 | 2.29 | 414 | 1379 | 2636 | best held, worse train: forward-test candidate |
| v7_run8 | 8R + trail 2S after 2R | 3916 | 1.99 | 414 | 1481 | 2436 | train worse, held better: inconclusive |
| v7_tp6 / tp8 | 6R / 8R target | 3893 / 3885 | 1.95 | 685 | 1520 / 1503 | 2373 / 2382 | same, more DD |
| v7_stop5m | 5m swing stop | 3241 | 1.66 | 604 | 1913 | 1328 | worse; 5m stops aren't tighter (median 17 vs 18 pts) |
| v7_buffer | stop 2 pts beyond swing | 2845 | 1.78 | 597 | 964 | 1882 | worse |
| v7_deep75 | limit 75% into FVG | 3088 | 1.79 | 891 | 1178 | 1910 | better price, misses the runners |
| v7_deep100 | limit at FVG far edge | 130 | 1.04 | 1564 | -261 | 390 | fails |
| v7_zone | stop just beyond entry zone (6.5 pts) | -1734 | 0.84 | 3357 | -1116 | -619 | fails: 25% win, 64/85 stops wicked out |
| v7_zone_tp6 / run8 | zone + 6R / 8R+trail | 961 / -542 | 1.09 / 0.94 | 2462 / 3092 | 426 / -1493 | 535 / 951 | fail |
