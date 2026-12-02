"""Per-model replay and per-trade analysis (ported from out/analysis/model_trades.py, maths unchanged)."""
import csv
import json
import warnings
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

from levels_bot.broker import SimBroker
from levels_bot.config import load_config
from levels_bot.data import load
from levels_bot.engine import Account, Engine
from levels_bot.grid import MODELS_DIR, day_trades, find_days
from levels_bot.keylevel import key_levels
from levels_bot.levels import prior_levels
from levels_bot.sessions import ET

warnings.filterwarnings("ignore")  # pandas tz/FutureWarnings from the per-trade slicing
TICK = 0.25


class J:
    def __init__(self): self.ev, self.warm = [], False

    def record(self, e):
        # seed_missing on a contract's warm-up day is expected; only trading days mean "ran as v1"
        self.ev.append({**e, "warmup": self.warm} if e.get("name") == "seed_missing" else e)


def et(ns): return pd.Timestamp(ns // 1000, unit="us", tz="UTC").tz_convert(ET)


def levels_at(b, now):
    lv = dict(key_levels(b, now, "4h"))
    pl = prior_levels(b[b.index < now.floor("h")], now)
    lv |= {k: v for k, v in pl.items() if k in ("D_high", "D_low")}
    return lv


def model_names() -> list[str]:
    return sorted(p.stem for p in MODELS_DIR.glob("*.toml"))


def model_config(name: str):
    path = MODELS_DIR / f"{name}.toml"
    if not path.exists():
        raise ValueError(f"unknown model {name!r}; known: {model_names()}")
    return load_config(path)


def replay(cfg, days, bars_all, noblow=False, bars_1m=None):
    """days: [(date, npz, instrument_id)]. Returns (rows, journal events)."""
    i = cfg.instrument
    br = SimBroker(i.tick_size, i.point_value, cfg.slippage_ticks, i.commission_per_side)
    j, acct, cur, prints = J(), Account(cfg.account.start_balance, never_blow=noblow), None, {}
    for d, npz, iid in days:
        if iid != cur:
            # same-contract 1m bars only: a roll shifts prices, which would fake swings in the seeded series
            b1 = None if bars_1m is None else bars_1m[bars_1m["instrument_id"] == iid]
            eng = Engine(cfg, br, j, bars_all[bars_all["instrument_id"] == iid], {}, acct, b1)
            cur, eng.trading = iid, False  # first day of a contract is warm-up only
        else:
            eng.trading = True
        j.warm = not eng.trading
        ts = day_trades(npz)
        n0 = len(br.closed)
        for t in ts:
            eng.on_trade(t)
        if ts:
            eng.finish(ts[-1])
        if len(br.closed) > n0:
            prints[d] = (np.array([t.ts_ns for t in ts]), np.array([t.price for t in ts]), iid)
    rows = trade_rows(br.closed, j.ev, prints, bars_all)
    return (fractional_rows(rows, j.ev, i.point_value, i.commission_per_side) if cfg.strategy.fractional else rows), j.ev


def fractional_rows(rows, events, point_value, commission_per_side) -> list[dict]:
    """RESEARCH ONLY (section 15): rows with the partial step re-priced as if p x qty (unrounded) closed at its
    journalled fill and the rest ran the same path. Real P&L is kept in pnl_real. Never use for pass/fail."""
    parts = sorted((e for e in events if e["type"] == "partial"), key=lambda e: e["ts_ns"])
    out = []
    for r in rows:
        e = next((e for e in parts if r["entry_ns"] <= e["ts_ns"] <= r["exit_ns"]), None)
        if e is None or e["p"] <= 0:
            out.append({**r, "pnl_real": r["pnl"]})
            continue
        sign = 1 if r["side"] == "long" else -1
        q = e["p"] * r["qty"]
        part = q * ((e["fill"] - r["entry"]) * sign * point_value - 2 * commission_per_side)
        rest_qty = r["qty"] - r["partial_qty"]  # contracts that actually ran on after the real partial
        rest = (r["pnl"] - r["partial_pnl"]) / rest_qty * (r["qty"] - q)
        out.append({**r, "pnl": round(part + rest, 2), "pnl_real": r["pnl"]})
    return out


def trade_rows(closed, events, prints, bars_all) -> list[dict]:
    """One row per closed trade, with path statistics from the day's raw prints (prints: date -> (ts_ns, price, iid))."""
    entries = {e["ts_ns"]: e for e in events if e["type"] == "entry"}
    parts = {c.entry_ts_ns: c for c in closed if c.reason == "partial"}  # folded into the round trip's last leg
    rows = []
    for c in (c for c in closed if c.reason != "partial"):
        pc = parts.get(c.entry_ts_ns)
        e = entries.get(c.entry_ts_ns, {})
        s = 1 if c.side == "long" else -1
        now = et(c.entry_ts_ns); d = now.date()
        tns, px, iid = prints[d]
        ent, stop, tgt = c.entry_price, e.get("stop"), e.get("target")
        risk = abs(ent - stop) / TICK if stop is not None else np.nan
        flat_ns = int(pd.Timestamp.combine(d, pd.Timestamp("15:55").time()).tz_localize(ET).tz_convert("UTC").value)
        open_ns = int(pd.Timestamp.combine(d, pd.Timestamp("09:30").time()).tz_localize(ET).tz_convert("UTC").value)
        i0, ix, ie = (np.searchsorted(tns, c.entry_ts_ns), np.searchsorted(tns, c.exit_ts_ns, "right"),
                      np.searchsorted(tns, flat_ns))
        fav = lambda a: s * (a - ent) / TICK
        inside, rest, after = px[i0:ix], px[i0:ie], px[ix:ie]
        mins = (tns[i0:ie] - tns[i0]) / 6e10
        mae, mfe = -fav(inside).min(), fav(inside).max()
        f_rest = fav(rest)
        # entry quality: ticks against us before the trade first gets +1R (or the whole trade if never)
        hit1 = np.nonzero(f_rest >= risk)[0]
        heat = -f_rest[: hit1[0] + 1].min() if len(hit1) else -f_rest.min()
        # after a stop: did price come back our way?
        a = fav(after) if len(after) else np.array([0.0])
        am = (tns[ix:ie] - tns[ix]) / 6e10 if len(after) else np.array([0.0])
        b = bars_all[bars_all["instrument_id"] == iid]
        lv = levels_at(b, now)
        ahead = sorted((s * (v - ent) / TICK, k) for k, v in lv.items() if s * (v - ent) / TICK >= 4)
        day_open = px[np.searchsorted(tns, open_ns)]
        # efficiency: best entry within 30 min after the fill, best exit = max favourable before the stop or 15:55
        iw = np.searchsorted(tns, c.entry_ts_ns + 30 * 60 * 10**9)
        better_entry = max(0.0, -fav(px[i0:iw]).min())
        hs = np.nonzero(f_rest <= -risk)[0] if np.isfinite(risk) else np.array([], int)
        upto = f_rest[: hs[0] + 1] if len(hs) else f_rest
        best_exit = max(0.0, upto.max()); k = int(upto.argmax())
        # ladder trades exit in two legs: qty-weighted average, not just the last leg's price
        xpx = (c.exit_price * c.qty + pc.exit_price * pc.qty) / (c.qty + pc.qty) if pc else c.exit_price
        got = fav(np.array([xpx]))[0]
        rows.append({
            "date": str(d), "entry_et": now.strftime("%H:%M"), "side": c.side, "level": e.get("level"),
            "kind": e.get("kind"), "entry": ent, "stop": stop, "target": tgt, "risk_ticks": risk,
            "target_ticks": abs(tgt - ent) / TICK if tgt is not None else np.nan,
            "exit": c.reason, "exit_et": et(c.exit_ts_ns).strftime("%H:%M"),
            "mins_in_trade": round((c.exit_ts_ns - c.entry_ts_ns) / 6e10, 1), "qty": c.qty + (pc.qty if pc else 0),
            "pnl": round(c.pnl + (pc.pnl if pc else 0), 2), "partial_qty": pc.qty if pc else 0,
            "partial_pnl": round(pc.pnl, 2) if pc else 0.0, "entry_ns": c.entry_ts_ns, "exit_ns": c.exit_ts_ns,
            "mae_ticks": mae, "mfe_ticks": mfe, "heat_before_1R_ticks": heat,
            "clean_entry": heat <= 4,  # never more than 1 pt against us before working
            "max_fav_by_close_ticks": f_rest.max(), "close_vs_entry_ticks": f_rest[-1],
            "back_to_entry_60m_after_stop": c.reason == "stop" and bool(((a >= 0) & (am <= 60)).any()),
            "target_reached_after_stop": c.reason == "stop" and tgt is not None and bool((a >= abs(tgt - ent) / TICK).any()),
            "with_day_move": bool(s * (ent - day_open) > 0),
            "exit_ticks": got, "better_entry_30m_ticks": better_entry, "best_exit_before_stop_ticks": best_exit,
            "best_exit_et": et(int(tns[i0 + k])).strftime("%H:%M"), "exit_capture_pct": round(100 * got / best_exit) if best_exit > 0 else None,
            "next_level": ahead[0][1] if ahead else None, "next_level_ticks": ahead[0][0] if ahead else np.nan,
        })
    return rows


def summary(name, rows):
    if not rows:
        return f"\n=== {name}: no trades\n"
    d = pd.DataFrame(rows); w = d.pnl > 0; gl = -d.pnl[~w].sum()
    out = [f"\n=== {name}: {len(d)} trades | net ${d.pnl.sum():,.0f} | win {w.mean():.0%} | PF {d.pnl[w].sum() / gl if gl else float('inf'):.2f} | "
           f"avg win ${d.pnl[w].mean() if w.any() else 0:,.0f} | avg loss ${d.pnl[~w].mean() if (~w).any() else 0:,.0f}",
           f"exits: {d.exit.value_counts().to_dict()} | median minutes in trade {d.mins_in_trade.median():.0f} | stopped within 5 min {((d.exit == 'stop') & (d.mins_in_trade <= 5)).sum()}",
           f"risk median {d.risk_ticks.median():.0f}t, target median {d.target_ticks.median():.0f}t (reward:risk {np.nanmedian(d.target_ticks / d.risk_ticks):.2f})",
           f"entry: clean (<=4t heat) {d.clean_entry.sum()}/{len(d)} -> win {d[d.clean_entry].pnl.gt(0).mean():.0%} ; not clean win {d[~d.clean_entry].pnl.gt(0).mean():.0%}; median heat {d.heat_before_1R_ticks.median():.0f}t",
           f"MFE median {d.mfe_ticks.median():.0f}t, MAE median {d.mae_ticks.median():.0f}t; max favourable by close median {d.max_fav_by_close_ticks.median():.0f}t",
           f"after stops ({(d.exit == 'stop').sum()}): back to entry within 60m {d.back_to_entry_60m_after_stop.sum()}, reached target later {d.target_reached_after_stop.sum()}",
           f"with day move: {d.with_day_move.sum()} trades win {d[d.with_day_move].pnl.gt(0).mean() if d.with_day_move.any() else 0:.0%} ${d[d.with_day_move].pnl.sum():,.0f} | against: {(~d.with_day_move).sum()} win {d[~d.with_day_move].pnl.gt(0).mean() if (~d.with_day_move).any() else 0:.0%} ${d[~d.with_day_move].pnl.sum():,.0f}",
           f"by side: " + ", ".join(f"{k} {len(g)} ${g.pnl.sum():,.0f}" for k, g in d.groupby("side")),
           f"by hour: " + ", ".join(f"{k}h {len(g)} win {g.pnl.gt(0).mean():.0%} ${g.pnl.sum():,.0f}" for k, g in d.groupby(d.entry_et.str[:2])),
           f"by month: " + ", ".join(f"{k} {len(g)} ${g.pnl.sum():,.0f}" for k, g in d.groupby(d.date.str[:7])),
           f"entry: a better price came within 30 min on {(d.better_entry_30m_ticks > 0).sum()}/{len(d)} trades, median {d.better_entry_30m_ticks.median():.0f}t better",
           f"exit: best available before stop median {d.best_exit_before_stop_ticks.median():.0f}t; we kept median {d.exit_ticks.median():.0f}t; on winners we captured median {d[w].exit_capture_pct.median() if w.any() else 0:.0f}% of the best move",
           f"biggest win ${d.pnl.max():,.0f}; net without it ${d.pnl.sum() - d.pnl.max():,.0f}"]
    return "\n".join(out) + "\n"


def v3_verdict(rows, events, fractional=False) -> str:
    """STRATEGY.md section 12 reading rules: never blown, expectancy > 0, PF >= 1.3. No win-rate rule, no minimum
    trade count; under 15 trades is flagged."""
    if fractional:  # section 15: fractional P&L is not real money, so it is never judged
        return "v3 verdict: n/a\n"
    pnl = [r["pnl"] for r in rows]
    gl = -sum(p for p in pnl if p < 0)
    pf = sum(p for p in pnl if p > 0) / gl if gl else float("inf") if pnl else 0.0
    exp = sum(pnl) / len(pnl) if pnl else 0.0
    blown = next((e["date"] for e in events if e["type"] == "blown"), None)
    ok = blown is None and exp > 0 and pf >= 1.3
    text = (f"v3 verdict: {'PASS' if ok else 'FAIL'} (never blown: {blown is None}, expectancy ${exp:,.2f} > 0: {exp > 0}, "
            f"PF {pf:.2f} >= 1.3: {pf >= 1.3})\n")
    trig = [e for e in events if e.get("name") == "v3"]
    text += f"v3 triggers: {len(trig)}, passed the C gate {sum(e['fired'] for e in trig)} (trades taken: see above)\n"
    return text + ("too few to trust yet (under 15 trades)\n" if len(pnl) < 15 else "")


def run_model(name, start: date, end: date, bars, symbols=("ES.v.0",), noblow=False, root="out/models", dataset="GLBX.MDP3",
              bars_1m=None):
    """Replay one model over cached RTH days; writes trades.csv, journal.jsonl, summary.txt. Returns (summary, dir)."""
    cfg = model_config(name)
    if cfg.strategy.flip_seed != "off" and not bars_1m:
        raise RuntimeError(f"model {name!r} needs --bars-1m (cached ES ohlcv-1m .dbn.zst)")
    days, _ = find_days(dataset, list(symbols), start, end)
    if not days:
        raise RuntimeError("no cached days in range (run fetch-rth first)")
    rows, events = replay(cfg, days, load(bars).to_df(), noblow, load(bars_1m).to_df() if bars_1m else None)
    out = Path(root) / name / f"{start}_{end}{'_noblow' if noblow else ''}"
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "journal.jsonl", "w") as f:  # every event the bot logged, for later analysis
        for e in events:
            f.write(json.dumps(e, default=str) + "\n")
    if rows:
        with open(out / "trades.csv", "w", newline="") as f:
            w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
    text = report_text(name, rows, events, cfg)
    (out / "summary.txt").write_text(text)
    return text, out


def report_text(name, rows, events, cfg) -> str:
    text = summary(name, rows)
    if cfg.strategy.flip_seed != "off":  # a seeded model with no 1m bars silently trades as v1; make that visible
        missing = sum(1 for e in events if e.get("name") == "seed_missing" and not e["warmup"])
        text += f"seed_missing days: {missing}\n"
    if cfg.strategy.setup == "v3":
        text += v3_verdict(rows, events, cfg.strategy.fractional)
    if cfg.strategy.fractional:
        text = "".join(f"FRACTIONAL (research) | {l}\n" if l else "\n" for l in text.splitlines())
    return text
