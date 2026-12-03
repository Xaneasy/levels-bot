"""Replay the 44 key-level entries with different stops/targets; what happened after each stop-out."""
import pickle, sys
import numpy as np, pandas as pd

P = pickle.load(open(sys.argv[1], "rb"))
TICK_USD, COMM, RISK = 1.25, 1.50, 400.0  # MES $/tick, round-trip commission/contract, $ risk per trade


def outcome(f, stop, target):
    """ticks won/lost on one path: first of stop / target, else flat at 15:55."""
    hs = np.nonzero(f <= -stop)[0]
    ht = np.nonzero(f >= target)[0] if target else np.array([], int)
    s, t = (hs[0] if len(hs) else None), (ht[0] if len(ht) else None)
    if s is not None and (t is None or s <= t):
        return -stop - 1, "stop"  # 1 tick stop slippage
    if t is not None:
        return target, "target"
    return f[-1], "flat"


def dollars(ticks, stop):
    q = int(RISK // ((stop + 1) * TICK_USD + COMM))
    return q * (ticks * TICK_USD - COMM) if q else 0.0


def run(stop_fn, tgt_fn):
    pnl, res = [], []
    for p in P:
        st = stop_fn(p)
        tg = tgt_fn(p, st)
        tk, r = outcome(p["fav"], st, tg)
        pnl.append(dollars(tk, st)); res.append(r)
    pnl = np.array(pnl); w = pnl > 0
    gl = -pnl[pnl < 0].sum()
    return dict(net=round(pnl.sum()), win=round(w.mean() * 100), pf=round(pnl[w].sum() / gl, 2) if gl else np.inf,
                stops=res.count("stop"), targets=res.count("target"), flat=res.count("flat"))


def next_lvl(p, st, beyond=0):
    lv = [t for t, *_ in p["levels"] if t >= 4]
    return (lv[beyond] - 2) if len(lv) > beyond else None


stops = {"orig": lambda p: p["risk"], "orig x1.5": lambda p: round(p["risk"] * 1.5), "orig x2": lambda p: p["risk"] * 2,
         "orig x3": lambda p: p["risk"] * 3, **{f"{t // 4} pts": (lambda t: lambda p: t)(t) for t in (8, 16, 24, 32, 48, 64, 80)}}
targets = {"1R": lambda p, s: s, "2R": lambda p, s: 2 * s, "3R": lambda p, s: 3 * s,
           "next lvl": lambda p, s: next_lvl(p, s), "2nd lvl": lambda p, s: next_lvl(p, s, 1),
           "+20 pts": lambda p, s: 80, "hold 15:55": lambda p, s: None}
rows = []
for sn, sf in stops.items():
    for tn, tf in targets.items():
        rows.append({"stop": sn, "target": tn, **run(sf, tf)})
t = pd.DataFrame(rows)
pd.set_option("display.width", 200)
print("NET $ (rows = stop, cols = target), 44 trades, $400 risk each:")
print(t.pivot(index="stop", columns="target", values="net").loc[list(stops), list(targets)].to_string())
print("\nWIN %:")
print(t.pivot(index="stop", columns="target", values="win").loc[list(stops), list(targets)].to_string())
print("\nPROFIT FACTOR:")
print(t.pivot(index="stop", columns="target", values="pf").loc[list(stops), list(targets)].to_string())

# after each original stop-out: did price come back our way?
print("\n--- after the original stop was hit ---")
rec = []
for p in P:
    f, m, r = p["fav"], p["min"], p["risk"]
    hs = np.nonzero(f <= -r)[0]
    if not len(hs):
        continue
    i = hs[0]; after, am = f[i:], m[i:] - m[i]
    def back(level, within=None):
        ok = after >= level if within is None else (after >= level) & (am <= within)
        return bool(ok.any())
    worst = -f.min()
    first_tgt = np.nonzero(f >= r)[0]  # first time +1R at all
    rec.append(dict(date=p["date"], at=p["entry_et"], side=p["side"], risk=r, stopped_after_min=round(m[i]),
                    back_to_entry_60m=back(0, 60), plus1R_60m=back(r, 60), plus1R_day=back(r), plus2R_day=back(2 * r),
                    next_lvl_day=bool(p["levels"]) and back(p["levels"][0][0] - 2),
                    worst_against_ticks=worst, close_vs_entry=f[-1]))
a = pd.DataFrame(rec)
print(a.to_string(index=False))
n = len(a)
print(f"\nof {n} stop-outs: back to entry within 60m {a.back_to_entry_60m.sum()}, +1R within 60m {a.plus1R_60m.sum()}, "
      f"+1R by close {a.plus1R_day.sum()}, +2R by close {a.plus2R_day.sum()}, next key level by close {a.next_lvl_day.sum()}, "
      f"closed the day in our favour {(a.close_vs_entry > 0).sum()}")
print("stopped within 5 min:", (a.stopped_after_min <= 5).sum(), "; median worst move against (ticks):", a.worst_against_ticks.median())

# stop needed to survive: for trades that eventually went +20 ticks our way, adverse move before getting there
need = []
for p in P:
    f = p["fav"]; h = np.nonzero(f >= 20)[0]
    need.append(-f[: h[0] + 1].min() if len(h) else np.nan)
need = np.array(need)
print(f"\ntrades that ever reached +20 ticks (5 pts) our way: {np.isfinite(need).sum()}/44; "
      f"adverse move before that: median {np.nanmedian(need):.0f} ticks, p75 {np.nanpercentile(need, 75):.0f}, max {np.nanmax(need):.0f}")

# big picture: with or against the day
d = pd.DataFrame([{"side": p["side"], "open_fav": p["day_open_fav"], "close_fav": p["close_fav"], "entry_et": p["entry_et"]} for p in P])
d["with_day_so_far"] = d.open_fav < 0  # price had already moved our way from the open (entry is worse than the open for us)
d["close_our_way"] = d.close_fav > 0
print("\n--- bigger picture ---")
print(f"price closed the day beyond our entry in our direction: {d.close_our_way.sum()}/44")
print(f"entered WITH the move since the open: {d.with_day_so_far.sum()}/44; of those, closed our way: "
      f"{d[d.with_day_so_far].close_our_way.sum()}; entered AGAINST it: {(~d.with_day_so_far).sum()}, closed our way: "
      f"{d[~d.with_day_so_far].close_our_way.sum()}")
