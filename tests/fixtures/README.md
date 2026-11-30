# Real-data fixtures (Databento GLBX.MDP3, ES.v.0 = ESH6, instrument 42140878)

| File | Schema | Range | Cost |
|---|---|---|---|
| `es_trades_2026-03-10_0930-1030.dbn.zst` | trades | 2026-03-10 09:30–10:30 ET (121,449 trades, 6765–6806) | $0.15 |
| `es_ohlcv-1h_2026-01-05_2026-03-11.dbn.zst` | ohlcv-1h | 2026-01-05 → 2026-03-11 UTC (1,074 bars, spans the 2026-03-08 DST change) | $0.01 |

Pulled 2026-11-30 with `levels-bot fetch`. Databento flagged 2026-01-31 (a Saturday) as degraded quality.

CME data licence: no redistribution. Keep this repo private, or remove these files before making it public.
