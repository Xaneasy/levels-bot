"""scripts/analyze_trades.py on a hand-built journal + trades.csv: one clean trade, one with a wrong pnl and a C below the gate."""
import importlib.util
import json
from pathlib import Path

import pandas as pd

from levels_bot.analysis import model_config

spec = importlib.util.spec_from_file_location("analyze_trades", Path(__file__).parents[1] / "scripts" / "analyze_trades.py")
at = importlib.util.module_from_spec(spec)
spec.loader.exec_module(at)

ET = at.ET


def ns(day, hms):
    return int(pd.Timestamp(f"{day} {hms}", tz=ET).tz_convert("UTC").value)


def build(tmp_path, bad_pnl):
    """Two long trades, 1 contract: the first clean (stop-out), the second with a wrong csv pnl and C=0.1 (< 0.30)."""
    cfg = model_config("v5_blend")
    ev, rows = [], []
    for day, trig, fill, exit_, c, pnl_csv in (("2026-01-05", "09:40:00", "09:45:00", "10:00:00", 0.5, None),
                                               ("2026-01-06", "09:40:00", "09:45:00", "10:00:00", 0.1, 40.0)):
        t, f, x = ns(day, trig), ns(day, fill), ns(day, exit_)
        entry, stop, target, xpx = 6800.0, 6790.0, 6830.0, 6789.75  # stop exit: stop - 1 tick slippage
        pnl = round((xpx - entry) * 5 - 2 * 0.75, 2)
        ev += [{"type": "phase", "phase": 1, "name": "v3", "ts_ns": t, "side": "long", "swing": 6795.0, "S": 10.0, "strengths": {"h1": 1.0},
                "C": c, "fired": True, "reason": None},
               {"type": "phase", "phase": 2, "name": "entry", "ts_ns": t, "side": "long", "limit": entry, "stop": stop, "target": target},
               {"type": "signal", "ts_ns": t, "side": "long", "C": c, "S": 10.0, "price": entry, "stop": stop, "target": target, "qty": 2,
                "taken": True, "reason": None, "tp_index": None, "tp_level": None, "C_rel": 0.0},
               {"type": "entry", "ts_ns": f, "side": "long", "qty": 2, "price": entry, "stop": stop, "target": target},
               {"type": "exit", "ts_ns": x, "side": "long", "qty": 2, "entry_ts_ns": f, "entry_price": entry, "exit_ts_ns": x,
                "exit_price": xpx, "reason": "stop", "commission": 3.0, "pnl": pnl * 2}]
        p = pnl_csv if pnl_csv and bad_pnl else pnl * 2
        rows.append({"date": day, "entry_et": fill[:5], "side": "long", "entry": entry, "stop": stop, "target": target, "risk_ticks": 40.0,
                     "target_ticks": 120.0, "exit": "stop", "exit_et": exit_[:5], "qty": 2, "pnl": p, "partial_qty": 0, "partial_pnl": 0.0,
                     "entry_ns": f, "exit_ns": x, "mae_ticks": 41.0, "mfe_ticks": 4.0, "heat_before_1R_ticks": 41.0, "exit_ticks": -41.0})
    d = tmp_path / "v5_blend__own"
    d.mkdir()
    (d / "journal.jsonl").write_text("\n".join(json.dumps(e) for e in ev))
    pd.DataFrame(rows).to_csv(d / "trades.csv", index=False)
    return d, cfg


def test_clean_trade_has_no_findings_and_bad_one_trips_pnl_and_c_gate(tmp_path):
    d, _ = build(tmp_path, bad_pnl=True)
    m = at.Model(d)
    m.bars = None
    rows, counts = at.audit([m])
    n = lambda name: counts[(name, "v5_blend__own")]
    assert n("pnl_mismatch") == 1 and n("c_gate_violated") == 1
    assert {r["date"] for r in rows} == {"2026-01-06"}  # the clean 2026-01-05 trade trips nothing
    assert all(v == 0 for (name, _), v in counts.items() if name not in ("pnl_mismatch", "c_gate_violated")), counts


def test_dossier_and_summary_without_bars(tmp_path):
    d, _ = build(tmp_path, bad_pnl=False)
    m = at.Model(d)
    df = at.dossier(m, None)
    assert list(df["wait_mins"]) == [5.0, 5.0] and df["r_result"].iloc[0] < 0
    assert "by exit" in at.summarize(m.name, df)
