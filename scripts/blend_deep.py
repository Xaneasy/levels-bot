"""Blend deep-dive: replays each saved trade's day on 1m bars to measure what the move offered vs what we took,
and tests simple alternative exits. Research only: 1m bars, and a bar that touches both stop and target counts as the stop."""
import sys, math
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from analyze_trades import Bars, DEFAULT_1M, ET  # noqa: E402

T = pd.read_csv(sys.argv[1]); out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
B = Bars(DEFAULT_1M); PV, TICK, COST = 5.0, 0.25, 1.5 + 2 * 0.25 * 5  # $/pt, tick, commission + 1 tick slip each side

def ts(d, hm): return int(pd.Timestamp(f"{d} {hm}", tz=ET).tz_convert("UTC").value)

def sim(path_hi, path_lo, s, entry, S, target_r=None, trail_after=None, trail_dist=None, end=None):
    """Return R. Walk 1m bars: stop first if a bar hits both. trail: once MFE >= trail_after*S, stop = best - trail_dist*S."""
    stop = entry - s * S; best = entry
    for i in range(end):
        hi, lo = path_hi[i], path_lo[i]
        adverse, fav = (lo, hi) if s == 1 else (hi, lo)
        if s * (adverse - stop) <= 0: return s * (stop - entry) / S
        best = max(best, fav) if s == 1 else min(best, fav)
        if target_r and s * (fav - entry) >= target_r * S: return target_r
        if trail_after and s * (best - entry) >= trail_after * S:
            stop = (max if s == 1 else min)(stop, best - s * trail_dist * S)
    return None  # still open at end

rows = []
for _, t in T.iterrows():
    ns, w = B.day(t.date)
    s = 1 if t.side == "long" else -1; S = abs(t.entry - t.stop); risk_pts = S
    i0 = np.searchsorted(ns, t.entry_ns - 60 * 10**9, "right")  # bar containing the fill
    i1515, i1555 = np.searchsorted(ns, ts(t.date, "15:15")), np.searchsorted(ns, ts(t.date, "15:55"))
    hi, lo, cl = w["high"].values, w["low"].values, w["close"].values
    rth = w.iloc[np.searchsorted(ns, ts(t.date, "09:30")):i1555 + 5]
    seg_hi, seg_lo = hi[i0:], lo[i0:]
    def exit_at(i):  # close of the last bar before index i
        return s * (cl[max(i - 1, i0)] - t.entry) / S
    def run(n_end, **k):
        r = sim(seg_hi, seg_lo, s, t.entry, S, end=max(n_end - i0, 0), **k)
        return r if r is not None else exit_at(n_end)
    # what the day offered after the fill, before the original stop was touched
    fav = seg_hi if s == 1 else seg_lo; adv = seg_lo if s == 1 else seg_hi
    n = max(i1555 - i0, 1); stopped = np.where(s * (adv[:n] - (t.entry - s * S)) <= 0)[0]
    upto = stopped[0] if len(stopped) else n
    mfe_untouched = s * ((fav[:upto].max() if s == 1 else fav[:upto].min()) - t.entry) / S if upto else 0.0
    mfe_to_1555 = s * ((fav[:n].max() if s == 1 else fav[:n].min()) - t.entry) / S
    rows.append({
        "date": t.date, "side": t.side, "entry_et": t.entry_et, "exit": t.exit, "qty": t.qty, "pnl": t.pnl,
        "S_pts": S, "r_actual": t.r_result, "rth_range_pts": rth["high"].max() - rth["low"].min(),
        "range_in_S": (rth["high"].max() - rth["low"].min()) / S,
        "best_r_before_stop_to_1555": mfe_untouched, "mfe_r_to_1555_ignoring_stop": mfe_to_1555,
        "alt_hold_1555_no_tp": run(i1555), "alt_tp6": run(i1515, target_r=6), "alt_tp8": run(i1515, target_r=8),
        "alt_trail2_after2_to_1555": run(i1555, trail_after=2, trail_dist=2),
        "alt_trail1_after1_to_1555": run(i1555, trail_after=1, trail_dist=1),
        "alt_be_at1_hold_1555": run(i1555, trail_after=1, trail_dist=1.0) if False else None,
    })
D = pd.DataFrame(rows).drop(columns=["alt_be_at1_hold_1555"])
D.to_csv(out / "blend_trade_potential.csv", index=False)
r_cols = [c for c in D if c.startswith("alt_")] + ["r_actual"]
risk_usd = T.risk_usd.values
print("Alternative exits (1m approx; $ = R x this trade's actual risk, minus no extra cost):")
for c in r_cols:
    r = D[c].values; usd = r * risk_usd
    print(f"  {c:28s} sumR {r.sum():+7.1f}  avgR {r.mean():+.2f}  win {100*(r>0).mean():3.0f}%  max {r.max():5.1f}R  approx ${usd.sum():+8.0f}  >=6.7R: {(r>=6.7).sum()}")
b = D.best_r_before_stop_to_1555
print("\nBest exit available before the stop (to 15:55):", {k: int((b >= k).sum()) for k in (1, 2, 3, 4, 5, 6.7, 8, 10)}, f"of {len(D)}")
print("RTH range in stop units: median %.1f, p90 %.1f; stop median %.1f pts; RTH range median %.0f pts" % (
    D.range_in_S.median(), D.range_in_S.quantile(.9), D.S_pts.median(), D.rth_range_pts.median()))
