"""Per-trade deep analysis of key-level grid combos: entry quality, excursions, key-level exits.

usage: python trades_deep.py OUT_DIR kl_levels   (flow off, bias off, ampm; in-sample days)
"""
import csv, os, sys, warnings
from datetime import date
import numpy as np, pandas as pd

warnings.filterwarnings("ignore")
from levels_bot.grid import find_days, day_trades
from levels_bot.config import load_config
from levels_bot.broker import SimBroker
from levels_bot.engine import Engine, Account
from levels_bot.data import load
from levels_bot.keylevel import key_levels
from levels_bot.levels import prior_levels
from levels_bot.sessions import ET

out_dir, mode = sys.argv[1], sys.argv[2]
os.makedirs(out_dir, exist_ok=True)
TICK = 0.25
bars_all = load(os.path.expanduser("~/.cache/levels-bot/ohlcv-1h/64bf34745acff747.dbn.zst")).to_df()


class J:
    def __init__(s): s.ev = []
    def record(s, e): s.ev.append(e)


cfg = load_config(None, {"strategy": {"setup": "keylevel", "kl_levels": mode, "flow_min": 0.0, "bias_min": 0,
                                      "killzones": "ampm"}})
i = cfg.instrument
br = SimBroker(i.tick_size, i.point_value, cfg.slippage_ticks, i.commission_per_side)
days, _ = find_days("GLBX.MDP3", ["ES.v.0"], date(2026, 5, 27), date(2026, 9, 26))
j, acct, cur, prints = J(), Account(cfg.account.start_balance), None, {}
for d, npz, iid in days:
    if iid != cur:
        eng = Engine(cfg, br, j, bars_all[bars_all["instrument_id"] == iid], {}, acct)
        cur, eng.trading = iid, False
    else:
        eng.trading = True
    ts = day_trades(npz)
    n0 = len(br.closed)
    for t in ts:
        eng.on_trade(t)
    if ts:
        eng.finish(ts[-1])
    if len(br.closed) > n0:  # keep prints only for days with trades
        prints[d] = (np.array([t.ts_ns for t in ts]), np.array([t.price for t in ts]), iid)

entries = {e["ts_ns"]: e for e in j.ev if e["type"] == "entry"}
plans = [e for e in j.ev if e["type"] == "phase" and e.get("name") == "entry"]


def et(ns): return pd.Timestamp(ns // 1000, unit="us", tz="UTC").tz_convert(ET)


rows, paths = [], []
for c in br.closed:
    e = entries[c.entry_ts_ns]
    s = 1 if c.side == "long" else -1
    d = et(c.entry_ts_ns).date()
    tns, px, iid = next(v for k, v in prints.items() if k == d or abs((pd.Timestamp(k) - pd.Timestamp(d)).days) == 0)
    plan = max((p for p in plans if p["ts_ns"] <= c.entry_ts_ns), key=lambda p: p["ts_ns"])
    lim, stop, tgt = e["price"], e["stop"], e["target"]
    risk_t = abs(lim - stop) / TICK
    flat_ns = int(pd.Timestamp.combine(d, pd.Timestamp("15:55").time()).tz_localize(ET).tz_convert("UTC").value)
    i0, ix, ie = np.searchsorted(tns, c.entry_ts_ns), np.searchsorted(tns, c.exit_ts_ns, "right"), np.searchsorted(tns, flat_ns)
    fav = lambda a: s * (a - lim) / TICK  # ticks in our favour
    inside = px[i0:ix]
    rest = px[i0:ie]  # entry -> 15:55, ignoring the stop
    mae, mfe = -fav(inside).min(), fav(inside).max()
    mae_d, mfe_d = -fav(rest).min(), fav(rest).max()
    # best price between the trigger close and 30 min after the fill: how much better could the entry have been
    ip = np.searchsorted(tns, plan["ts_ns"])
    iw = np.searchsorted(tns, c.entry_ts_ns + 30 * 60 * 10**9)
    better = -fav(px[ip:iw]).min()
    # after a stop: did price then go our way (stop too tight / entry too early)?
    after = px[ix:ie]
    went_tgt_after = bool(len(after)) and c.reason == "stop" and (fav(after).max() >= s * (tgt - lim) / TICK)
    # key levels in our direction at entry time (4H/W/M from key_levels "all", plus prior day / RTH-agnostic D)
    now = et(c.entry_ts_ns)
    b = bars_all[bars_all["instrument_id"] == iid]
    lv = dict(key_levels(b, now, "all"))
    pl = prior_levels(b[b.index < now.floor("h")], now)
    lv |= {k: v for k, v in pl.items() if k.startswith(("D_", "1H_"))}
    ahead = sorted(((s * (v - lim) / TICK, k, v) for k, v in lv.items() if s * (v - lim) / TICK >= 4))
    nk = ahead[0] if ahead else (None, None, None)
    # first time price comes within 2 ticks of the next level vs first time stop is hit (ignoring our actual exit)
    stop_i = np.argmax(s * (rest - stop) <= 0) if (s * (rest - stop) <= 0).any() else None
    lvl_i = None
    if nk[0] is not None:
        hit = fav(rest) >= nk[0] - 2
        lvl_i = int(np.argmax(hit)) if hit.any() else None
    lvl_first = lvl_i is not None and (stop_i is None or lvl_i < stop_i)
    i_open = np.searchsorted(tns, int(pd.Timestamp.combine(d, pd.Timestamp("09:30").time()).tz_localize(ET).tz_convert("UTC").value))
    paths.append({"fav": fav(rest), "min": (tns[i0:ie] - tns[i0]) / 6e10, "risk": risk_t, "levels": [a for a in ahead],
                  "day_open_fav": fav(px[i_open]), "close_fav": fav(px[ie - 1]), "side": c.side, "date": str(d), "entry_et": now.strftime("%H:%M")})
    rows.append({
        "date": str(d), "entry_et": now.strftime("%H:%M"), "side": c.side, "level": e.get("level"), "kind": e.get("kind"),
        "entry": lim, "stop": stop, "target": tgt, "risk_ticks": risk_t, "rr_planned": round(e.get("rr", 0), 2),
        "exit": c.reason, "exit_et": et(c.exit_ts_ns).strftime("%H:%M"), "mins_in_trade": round((c.exit_ts_ns - c.entry_ts_ns) / 6e10),
        "pnl": round(c.pnl, 2), "qty": c.qty,
        "mae_ticks": mae, "mfe_ticks": mfe, "mae_R": round(mae / risk_t, 2), "mfe_R": round(mfe / risk_t, 2),
        "mae_day_ticks": mae_d, "mfe_day_ticks": mfe_d,
        "better_entry_ticks": better, "perfect_entry": mae <= 2,
        "stopped_then_hit_target": went_tgt_after,
        "next_level": nk[1], "next_level_ticks": nk[0], "next_level_before_stop": lvl_first,
        "fill_delay_min": round((c.entry_ts_ns - plan["ts_ns"]) / 6e10, 1),
    })

with open(f"{out_dir}/trades_{mode}.csv", "w", newline="") as f:
    w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
import pickle; pickle.dump(paths, open(f"{out_dir}/paths_{mode}.pkl", "wb"))
print(f"{len(rows)} trades -> {out_dir}/trades_{mode}.csv")
