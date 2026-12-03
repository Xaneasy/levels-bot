"""One-shot out-of-sample check of the in-sample passers (PLAN M13 T13.2). Run once; do not tune after."""
import csv, warnings
from datetime import date
import pandas as pd
from multiprocessing import Pool
warnings.filterwarnings("ignore")
from levels_bot.grid import find_days, run_combo, _nest
from levels_bot.data import load

ins = pd.read_csv("out/grid-keylevel/results.csv")
keys = [c for c in ins.columns if c.startswith("strategy.")]
passers = ins[ins.is_pass][keys].to_dict("records")
days, _ = find_days("GLBX.MDP3", ["ES.v.0"], date(2026, 9, 27), date(2026, 11, 27))
bars = load(__import__("os").path.expanduser("~/.cache/levels-bot/ohlcv-1h/64bf34745acff747.dbn.zst")).to_df()

def one(flat):
    flat = {k: (bool(v) if k.endswith("kl_flip") else str(v) if k.endswith(("kl_stop",)) else v) for k, v in flat.items()}
    return run_combo(_nest(flat), days, bars, date(2026, 9, 27))

if __name__ == "__main__":
    print(len(passers), "passers,", len(days), "out-of-sample days")
    with Pool(7) as p:
        rows = p.map(one, passers)
    with open("out/oos/results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
