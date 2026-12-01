#!/usr/bin/env bash
# v3 weight sweep (STRATEGY.md sections 13 + 13b: 150 weight sets x 5 model types), unattended. Safe to re-run: both stages resume from out/sweep/*.csv.
# Uses cached data only (no Databento call, no .env). caffeinate -i keeps the Mac awake while it runs.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p out/sweep
BARS="$HOME/.cache/levels-bot/ohlcv-1h/28e1b0671e819f6b.dbn.zst"
BARS1M="$HOME/.cache/levels-bot/ohlcv-1m/2cfaf2dff8144056.dbn.zst"
for f in "$BARS" "$BARS1M"; do [ -f "$f" ] || { echo "missing cached file $f" >&2; exit 1; }; done
{
  for stage in train final; do
    echo "$(date '+%F %T') start stage $stage"
    caffeinate -i uv run --frozen --offline levels-bot sweep --stage "$stage" --bars "$BARS" --bars-1m "$BARS1M" --workers 8 --top 75 2>&1 \
      | while IFS= read -r line; do echo "$(date '+%F %T') $line"; done
    echo "$(date '+%F %T') end stage $stage"
  done
} >> out/sweep/log.txt 2>&1
