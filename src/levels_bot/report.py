"""Trade statistics and CSV export."""

import csv
from dataclasses import asdict, fields
from datetime import datetime, timezone
from pathlib import Path

from levels_bot.types import ClosedTrade


def summarize(trades: list[ClosedTrade]) -> dict:
    pnls = [t.pnl for t in trades]
    wins = [p for p in pnls if p > 0]
    losses = [p for p in pnls if p < 0]  # zero-pnl trades are neither
    n = len(trades)
    equity = peak = dd = 0.0
    for p in pnls:
        equity += p
        peak = max(peak, equity)
        dd = max(dd, peak - equity)
    return {
        "count": n,
        "wins": len(wins),
        "losses": len(losses),
        "win_rate": len(wins) / n if n else 0.0,
        "net_pnl": sum(pnls),
        "total_commission": sum(t.commission for t in trades),
        "expectancy": sum(pnls) / n if n else 0.0,
        "avg_win": sum(wins) / len(wins) if wins else 0.0,
        "avg_loss": sum(losses) / len(losses) if losses else 0.0,
        "max_drawdown": dd,
    }


def _iso(ts_ns: int) -> str:
    return datetime.fromtimestamp(ts_ns / 1e9, tz=timezone.utc).isoformat()


def write_trades_csv(trades: list[ClosedTrade], path: str | Path) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    cols = [f.name for f in fields(ClosedTrade)] + ["entry_time", "exit_time"]
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols)
        w.writeheader()
        for t in trades:
            w.writerow(asdict(t) | {"entry_time": _iso(t.entry_ts_ns), "exit_time": _iso(t.exit_ts_ns)})


def format_summary(s: dict) -> str:
    return (
        f"Trades: {s['count']}  (W {s['wins']} / L {s['losses']}, win rate {s['win_rate']:.1%})\n"
        f"Net P&L: ${s['net_pnl']:,.2f}  (commission ${s['total_commission']:,.2f})\n"
        f"Expectancy: ${s['expectancy']:,.2f}/trade  avg win ${s['avg_win']:,.2f}  avg loss ${s['avg_loss']:,.2f}\n"
        f"Max drawdown: ${s['max_drawdown']:,.2f}"
    )
