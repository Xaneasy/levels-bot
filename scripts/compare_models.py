"""Side-by-side comparison of analysed model runs (outputs of scripts/analyze_trades.py), split at the train/held date.
Usage: python scripts/compare_models.py <analysis dir> [split date]"""
import sys
from pathlib import Path
import pandas as pd

def stats(x: pd.DataFrame) -> dict:
    p = x.pnl
    if p.empty:
        return {"tr": 0}
    eq = p.cumsum(); dd = (eq.cummax().clip(lower=0) - eq).max()
    g, l = p[p > 0].sum(), -p[p < 0].sum()
    mo = x.assign(m=x.date.str[:7]).groupby("m").pnl.sum()
    st = x[x.exit == "stop"]
    return {"tr": len(p), "net": round(p.sum()), "win%": round(100 * (p > 0).mean()), "PF": round(g / l, 2) if l else float("inf"),
            "DD": round(dd), "net/DD": round(p.sum() / dd, 1) if dd else float("inf"), "avgR": round(x.r_result.mean(), 2),
            "maxwin": round(p.max()), "maxR": round(x.r_result.max(), 1), "top10%": round(100 * p.nlargest(10).sum() / p.sum()) if p.sum() > 0 else None,
            "stops": len(st), "wickout": int(st.back_to_entry_60m_after_stop.sum()), "tgt": int((x.exit == "target").sum()),
            "medS": round(x.S.median(), 1), "lose_mo": int((mo < 0).sum())}

d = Path(sys.argv[1]); split = sys.argv[2] if len(sys.argv) > 2 else "2026-07-06"
rows = []
for f in sorted(d.glob("*_trades.csv")):
    t = pd.read_csv(f); name = f.name.replace("__own_trades.csv", "")
    for win, x in (("ALL", t), ("TRAIN", t[t.date <= split]), ("HELD", t[t.date > split])):
        rows.append({"model": name, "window": win, **stats(x)})
out = pd.DataFrame(rows)
for win in ("ALL", "TRAIN", "HELD"):
    print(f"\n== {win}"); print(out[out.window == win].drop(columns="window").to_string(index=False))
out.to_csv(d / "comparison.csv", index=False)
