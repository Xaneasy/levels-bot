"""Per-trade dossier + discrepancy audit for `levels-bot exits --keep` job folders (journal.jsonl + trades.csv).

uv run python scripts/analyze_trades.py --out out/analysis/v5_trades <job dir> [<job dir> ...]

Writes <out>/<model>_trades.csv, <out>/discrepancies.csv and <out>/summary.md. Model name = job folder name; the
config comes from the matching models/*.toml (suffix `__own` and a trailing `_f<digits>` are stripped to find it).
Bar-derived columns are signed so that positive = in the trade's favour (long: up, short: down).
"""
import argparse
import csv
import json
import math
import re
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd

from levels_bot.analysis import et, model_config, model_names
from levels_bot.data import load
from levels_bot.sessions import ET

EPS = 1e-6
NS_MIN = 60 * 10**9
DEFAULT_1M = "~/.cache/levels-bot/ohlcv-1m/2cfaf2dff8144056.dbn.zst"
LEADUP = ["day_open_to_entry_pts", "pre60_move_pts", "dist_from_day_high_pts", "dist_from_day_low_pts", "wait_mins",
          "C", "risk_usd", "target_r", "heat_before_1R_ticks"]


# ---- loading -----------------------------------------------------------------------------------------------------

def cfg_for(name: str):
    base = name.split("__")[0]
    for cand in (base, re.sub(r"_f\d+$", "", base)):
        if cand in model_names():
            return model_config(cand)
    raise ValueError(f"no models/*.toml matches job folder {name!r}; known: {model_names()}")


class Model:
    """One job folder: config, journal events and one dict per trade (csv row + its journal records)."""

    def __init__(self, path: Path):
        self.name, self.cfg = path.name, cfg_for(path.name)
        self.events = [json.loads(l) for l in (path / "journal.jsonl").read_text().splitlines() if l.strip()]
        rows = pd.read_csv(path / "trades.csv").astype(object).where(lambda d: d.notna(), None).to_dict("records")
        by = defaultdict(list)
        for e in self.events:
            by[e["type"] if e["type"] != "phase" else f"phase_{e['name']}"].append(e)
        self.by = by
        entries = {e["ts_ns"]: e for e in by["entry"]}
        exits = {e["entry_ts_ns"]: e for e in by["exit"]}
        self.bars = None  # set by main() so checks can tell a half-day from a late flatten
        self.trades = [self._trade(r, entries.get(int(r["entry_ns"])), exits.get(int(r["entry_ns"]))) for r in rows]

    def _trade(self, r, ent, ex):
        r = dict(r, model=self.name, entry_ns=int(r["entry_ns"]), exit_ns=int(r["exit_ns"]))
        r["id"] = f"{r['date']} {r['entry_et']} {r['side']}"
        pe = next((e for e in reversed(self.by["phase_entry"]) if e["ts_ns"] <= r["entry_ns"] and e["side"] == r["side"]), None)
        tn = pe["ts_ns"] if pe else None
        at = lambda kind, **kw: next((e for e in self.by[kind] if e["ts_ns"] == tn and e["side"] == r["side"]), None)
        r.update(ent=ent, ex=ex, pe=pe, v3=at("phase_v3"), sig=at("signal"), trig_ns=tn,
                 parts=[e for e in self.by["partial"] if ent and r["entry_ns"] <= e["ts_ns"] <= r["exit_ns"]],
                 moves=[e for e in self.by["stop_move"] if r["entry_ns"] <= e["ts_ns"] <= r["exit_ns"]])
        return r

    def legs(self, t):
        """Realised (ts, pnl) legs of a trade from the journal: partial leg(s) then the final exit."""
        i, sign = self.cfg.instrument, 1 if t["side"] == "long" else -1
        out = [(p["ts_ns"], (p["fill"] - t["entry"]) * sign * p["qty"] * i.point_value - 2 * i.commission_per_side * p["qty"])
               for p in t["parts"] if p["qty"]]
        return out + ([(t["ex"]["ts_ns"], t["ex"]["pnl"])] if t["ex"] else [])


# ---- discrepancy checks (each yields (date, trade id, detail)) ----------------------------------------------------

CHECKS = []


def check(fn):
    CHECKS.append(fn)
    return fn


def per_trade(fn):
    """Lift fn(model, trade) -> detail|None into a model-level check over all trades."""
    def run(m):
        for t in m.trades:
            if (msg := fn(m, t)):
                yield t["date"], t["id"], msg
    run.__name__ = fn.__name__
    return check(run)


def _hhmm(ns): return et(ns).strftime("%H:%M:%S")


def _eff_stop(t):
    return t["moves"][-1]["stop"] if t["moves"] else t["stop"]


@per_trade
def pnl_mismatch(m, t):
    if not (t["ex"] and t["ent"]):
        return None
    i, sign = m.cfg.instrument, 1 if t["side"] == "long" else -1
    q = t["ex"]["qty"]
    want = (t["ex"]["exit_price"] - t["ent"]["price"]) * sign * q * i.point_value - 2 * i.commission_per_side * q
    leg = sum(p for ts, p in m.legs(t)[:-1])
    want += leg
    if abs(want - t["pnl"]) > 0.01:
        return f"csv pnl {t['pnl']} vs recomputed {want:.2f} (final leg qty {q}, partial legs ${leg:.2f}, csv partial ${t['partial_pnl']})"
    if abs(t["ex"]["pnl"] + leg - t["pnl"]) > 0.01:
        return f"journal exit pnl {t['ex']['pnl']} + partial {leg:.2f} != csv pnl {t['pnl']}"


@per_trade
def limit_fill_not_at_limit(m, t):
    if t["pe"] and t["pe"]["limit"] is not None and t["ent"] and abs(t["ent"]["price"] - t["pe"]["limit"]) > EPS:
        return f"fill {t['ent']['price']} vs limit {t['pe']['limit']}"
    if t["ent"] and abs(t["ent"]["price"] - t["entry"]) > EPS:
        return f"csv entry {t['entry']} vs journal fill {t['ent']['price']}"


@per_trade
def stop_slippage_exceeded(m, t):
    if not t["ex"] or t["ex"]["reason"] != "stop":
        return None
    slip, sign = m.cfg.slippage_ticks * m.cfg.instrument.tick_size, 1 if t["side"] == "long" else -1
    st, px = _eff_stop(t), t["ex"]["exit_price"]
    if sign * (st - px) > slip + EPS:
        return f"stop {st} filled {px}: {sign * (st - px):.2f} pts worse (slippage allowed {slip}); likely a gap through the stop"


@per_trade
def loss_over_cap(m, t):
    cap = round(_risk_budget(m, t), 2)
    if t["pnl"] < -cap - 0.01:
        gap = t["ex"] and t["ex"]["reason"] == "stop" and (_eff_stop(t) - t["ex"]["exit_price"]) * (1 if t["side"] == "long" else -1) > m.cfg.slippage_ticks * 0.25 + EPS
        return f"pnl {t['pnl']} < -{cap} (exit {t['exit']}{', gapped through stop' if gap else ''})"


@per_trade
def target_closer_than_min_r(m, t):
    st, c = m.cfg.strategy, t["sig"] or {}
    if t["ent"] is None or t["target"] is None:
        return None
    S = abs(t["entry"] - t["stop"])
    dist = abs(t["target"] - t["entry"])
    min_r = st.tp_min_r + ((st.tp_r_hi - st.tp_min_r) * (c.get("C_rel") or 0) if st.tp_r_hi else 0)
    # S is measured before the stop snaps to the tick grid, so allow one tick
    if dist >= min_r * S - 0.25 - EPS:
        return None
    src = f"level target {c.get('tp_level')} (index {c.get('tp_index')}, tp_front {st.tp_front}t)" if c.get("tp_level") else "fallback/unknown"
    if c.get("tp_level") and dist >= min_r * S - st.tp_front * 0.25 - 0.25 - EPS:
        return None  # explained by the tp_front offset before a level
    return f"target {dist:.2f}pts = {dist / S:.2f}R < {min_r}R; source: {src}"


def _in_kz(cfg, ns):
    s, x = cfg.strategy, et(ns).time()
    zones = [(s.am_start, s.am_end)] + ([(s.pm_start, s.pm_end)] if s.killzones == "ampm" else [])
    return any(a <= x < b for a, b in zones)


@per_trade
def trigger_outside_killzone(m, t):
    if t["trig_ns"] and not _in_kz(m.cfg, t["trig_ns"]):
        return f"v3 trigger at {_hhmm(t['trig_ns'])} outside {m.cfg.strategy.killzones} kill zones"


@per_trade
def fill_outside_killzone(m, t):
    if not _in_kz(m.cfg, t["entry_ns"]):
        return f"fill at {_hhmm(t['entry_ns'])} outside {m.cfg.strategy.killzones} kill zones"


@per_trade
def entry_at_or_after_flatten(m, t):
    if et(t["entry_ns"]).time() >= m.cfg.flatten:
        return f"fill at {_hhmm(t['entry_ns'])}, flatten {m.cfg.flatten}"


@per_trade
def flatten_exit_off_time(m, t):
    x, f = et(t["exit_ns"]).time(), m.cfg.flatten
    if t["exit"] == "flatten" and m.bars is not None and m.bars.early_close(t["date"], m.cfg.flatten):
        return None  # half-day: the session ends before the flatten time, so the last print flattens
    if t["exit"] == "flatten" and (x < f or (x.hour, x.minute) != (f.hour, f.minute)):
        return f"flatten exit at {_hhmm(t['exit_ns'])}, expected {f}"
    if t["exit"] != "flatten" and x >= f:
        return f"{t['exit']} exit at {_hhmm(t['exit_ns'])}, after flatten {f}"


def _prior(m, t):
    """Same-day trades that filled / realised before this trade's trigger."""
    tn = t["trig_ns"] or t["entry_ns"]
    return [u for u in m.trades if u["date"] == t["date"] and u is not t and u["entry_ns"] < tn]


@per_trade
def over_max_trades_per_day(m, t):
    n, cap = len(_prior(m, t)), m.cfg.risk.max_trades_per_day
    if n >= cap:
        return f"{n} trades already filled that day before trigger, max {cap}"


def _day_pnl(m, t):
    tn = t["trig_ns"] or t["entry_ns"]
    return sum(p for u in m.trades if u["date"] == t["date"] and u is not t for ts, p in m.legs(u) if ts <= tn)


def _balance(m, t, day_start=False):
    """Account balance the engine saw: at the trigger, or at the start of the trade's day (compounding sizes off it)."""
    tn = t["trig_ns"] or t["entry_ns"]
    done = (lambda u, ts: u["date"] < t["date"]) if day_start else (lambda u, ts: ts <= tn)
    return m.cfg.account.start_balance + sum(p for u in m.trades if u is not t for ts, p in m.legs(u) if done(u, ts))


def _risk_budget(m, t):
    r = m.cfg.risk
    return r.risk_pct * _balance(m, t) if r.risk_pct else r.max_loss_per_trade


def _day_cap(m, t):
    r = m.cfg.risk
    return r.max_daily_loss * (_balance(m, t, day_start=True) / m.cfg.account.start_balance if r.risk_pct else 1)


@per_trade
def after_daily_loss_limit(m, t):
    p, cap = _day_pnl(m, t), _day_cap(m, t)
    if p <= -cap:
        return f"day pnl ${p:.2f} <= -{cap} at trigger"


@per_trade
def c_gate_violated(m, t):
    c_min, v, s = m.cfg.strategy.v3_c_min, t["v3"], t["sig"]
    if v is None:
        return "no v3 record at the trigger time"
    if not v["fired"] or v["C"] < c_min - EPS:
        return f"v3 fired={v['fired']} reason={v['reason']} C={v['C']:.3f} < v3_c_min {c_min}"
    if s and abs(s["C"] - v["C"]) > EPS:
        return f"signal C {s['C']} != v3 C {v['C']}"


@check
def entry_without_exit(m):
    exits = {e["entry_ts_ns"] for e in m.by["exit"]}
    for e in m.by["entry"]:
        if e["ts_ns"] not in exits:
            yield str(et(e["ts_ns"]).date()), f"{_hhmm(e['ts_ns'])} {e['side']}", "journal entry with no matching exit"


@check
def exit_without_entry(m):
    entries = {e["ts_ns"] for e in m.by["entry"]}
    for e in m.by["exit"]:
        if e["entry_ts_ns"] not in entries:
            yield str(et(e["ts_ns"]).date()), f"{_hhmm(e['ts_ns'])} {e['side']}", "journal exit with no matching entry"
    csv_ns = {t["entry_ns"] for t in m.trades}
    for e in m.by["entry"]:
        if e["ts_ns"] not in csv_ns:
            yield str(et(e["ts_ns"]).date()), f"{_hhmm(e['ts_ns'])} {e['side']}", "journal entry missing from trades.csv"
    for t in m.trades:
        if t["ent"] is None:
            yield t["date"], t["id"], "trades.csv row with no journal entry"


@check
def overlapping_positions(m):
    ts = sorted(m.trades, key=lambda t: t["entry_ns"])
    for a, b in zip(ts, ts[1:]):
        if b["entry_ns"] < a["exit_ns"]:
            yield b["date"], b["id"], f"filled {_hhmm(b['entry_ns'])} before {a['id']} exited {_hhmm(a['exit_ns'])}"


@per_trade
def qty_not_risk_sized(m, t):
    if t["ent"] is None or t["pe"] is None:
        return None
    c, i, risk = m.cfg, m.cfg.instrument, m.cfg.risk
    px = t["pe"]["limit"] if t["pe"]["limit"] is not None else t["ent"]["price"]
    per = (abs(px - t["ent"]["stop"]) + 2 * c.slippage_ticks * i.tick_size) * i.point_value + 2 * i.commission_per_side
    mult = t["ent"].get("size_mult", 1.0)
    want = _risk_budget(m, t) * (mult if c.strategy.v3_hi_mode == "risk" else 1.0)
    allowed = min(want, _day_cap(m, t) + _day_pnl(m, t), _balance(m, t))
    q = int(allowed // per + EPS) if allowed > 0 else 0
    if c.strategy.v3_hi_mode == "qty" and mult > 1:
        q = int(q * mult + 1e-9)  # ponytail: ignores the daily-loss cap on the scaled qty
    if q != t["ent"]["qty"]:
        return f"qty {t['ent']['qty']} vs floor({allowed:.0f}/{per:.2f}) = {q}"


@per_trade
def signal_side_mismatch(m, t):
    got = {k: t[k]["side"] for k in ("sig", "pe", "v3", "ent") if t[k]}
    if len({*got.values(), t["side"]}) > 1:
        return f"csv side {t['side']} vs journal {got}"


def cross_model(models):
    """Same trigger (ts, side) in several models must plan the same limit and stop; target only if the same tp_index."""
    seen = defaultdict(dict)
    for m in models:
        sigs = {(e["ts_ns"], e["side"]): e for e in m.by["signal"]}
        for e in m.by["phase_entry"]:
            s = sigs.get((e["ts_ns"], e["side"]), {})
            seen[(e["ts_ns"], e["side"])][m.name] = (e["limit"], e["stop"], e["target"], s.get("tp_index"))
    for (ts, side), d in sorted(seen.items()):
        if len(d) < 2:
            continue
        for k, label in ((0, "limit"), (1, "stop")):
            if len({v[k] for v in d.values()}) > 1:
                yield str(et(ts).date()), f"{_hhmm(ts)} {side}", f"{label} differs: " + ", ".join(f"{n}={v[k]}" for n, v in d.items())
        same = defaultdict(set)
        for n, v in d.items():
            same[v[3]].add(v[2])
        if any(len(tg) > 1 for tg in same.values()):
            yield str(et(ts).date()), f"{_hhmm(ts)} {side}", "target differs at same tp_index: " + ", ".join(f"{n}={v[2]}" for n, v in d.items())


def audit(models):
    rows, counts = [], {}
    for fn in CHECKS:
        for m in models:
            found = list(fn(m))
            counts[(fn.__name__, m.name)] = len(found)
            rows += [{"model": m.name, "date": d, "trade": tid, "check": fn.__name__, "detail": msg} for d, tid, msg in found]
    found = list(cross_model(models)) if len(models) > 1 else []
    counts[("cross_model_plan_differs", "all")] = len(found)
    rows += [{"model": "all", "date": d, "trade": tid, "check": "cross_model_plan_differs", "detail": msg} for d, tid, msg in found]
    return rows, counts


# ---- bar-derived lead-up / after columns -------------------------------------------------------------------------

class Bars:
    """1m bars of the day's dominant contract (the file spans rolls, and prices differ per contract)."""

    def __init__(self, path):
        df = load(Path(path).expanduser()).to_df()
        self.df = df.sort_index()
        self.ns = self.df.index.as_unit("ns").asi8
        self._cache = {}

    def day(self, d):
        if d not in self._cache:
            lo = int(pd.Timestamp(f"{d} 09:30", tz=ET).tz_convert("UTC").value) - 16 * 3600 * 10**9  # from 17:30 prior day
            hi = int(pd.Timestamp(f"{d} 16:00", tz=ET).tz_convert("UTC").value)
            i, j = np.searchsorted(self.ns, [lo, hi])
            w = self.df.iloc[i:j]
            top = w.groupby("instrument_id")["volume"].sum().idxmax() if len(w) else None
            w = w[w["instrument_id"] == top] if top is not None else w
            self._cache[d] = (w.index.as_unit("ns").asi8, w)
        return self._cache[d]

    def early_close(self, d, flatten) -> bool:
        ns, _ = self.day(d)
        return len(ns) > 0 and ns[-1] + NS_MIN <= int(pd.Timestamp(f"{d} {flatten}", tz=ET).tz_convert("UTC").value)


def bar_features(b: Bars, t) -> dict:
    ns, w = b.day(t["date"])
    s = 1 if t["side"] == "long" else -1
    nan = {k: math.nan for k in ("day_open_to_entry_pts", "pre60_move_pts", "dist_from_day_high_pts", "dist_from_day_low_pts", "after60_move_pts")}
    open_ns = int(pd.Timestamp(f"{t['date']} 09:30", tz=ET).tz_convert("UTC").value)
    flat_ns = int(pd.Timestamp(f"{t['date']} {t['flatten']}", tz=ET).tz_convert("UTC").value)
    if len(ns) == 0:
        return {**nan, "target_hit_after_exit": None}
    # completed bars only: a bar stamped t covers [t, t+1m)
    done = lambda x: np.searchsorted(ns, x - NS_MIN, "right")  # number of bars fully closed by x
    ro = np.searchsorted(ns, open_ns)
    ie = done(t["entry_ns"])
    rth = w.iloc[ro:max(ie, ro)]
    out = dict(nan)
    if ro < len(w):
        out["day_open_to_entry_pts"] = s * (t["entry"] - w["open"].iloc[ro])
    if len(rth):
        out["dist_from_day_high_pts"] = rth["high"].max() - t["entry"]
        out["dist_from_day_low_pts"] = t["entry"] - rth["low"].min()
    it = done(t["trig_ns"] or t["entry_ns"])
    i60 = np.searchsorted(ns, (t["trig_ns"] or t["entry_ns"]) - 60 * NS_MIN, "right") - 1  # bar active an hour before
    if it > 0 and i60 >= 0:
        out["pre60_move_pts"] = s * (w["close"].iloc[it - 1] - w["close"].iloc[i60])
    a = np.searchsorted(ns, t["exit_ns"] // NS_MIN * NS_MIN + NS_MIN)  # first bar starting after the exit minute
    z = np.searchsorted(ns, t["exit_ns"] + 60 * NS_MIN, "right")
    if z > a:
        seg = w.iloc[a:z]
        out["after60_move_pts"] = (seg["high"].max() - t["exit_px"]) if s == 1 else (t["exit_px"] - seg["low"].min())
    y = np.searchsorted(ns, flat_ns)
    later = w.iloc[a:max(y, a)]
    out["target_hit_after_exit"] = (None if t["exit"] == "target" or t["target"] is None or not len(later) else
                                    bool((later["high"].max() >= t["target"]) if s == 1 else (later["low"].min() <= t["target"])))
    return out


# ---- dossier -----------------------------------------------------------------------------------------------------

def dossier(m: Model, bars: Bars | None) -> pd.DataFrame:
    i, rows = m.cfg.instrument, []
    for t in m.trades:
        t["flatten"] = m.cfg.flatten.strftime("%H:%M")
        t["exit_px"] = t["ex"]["exit_price"] if t["ex"] else math.nan
        v3, ent, sig = t["v3"] or {}, t["ent"] or {}, t["sig"] or {}
        risk_usd = abs(t["entry"] - t["stop"]) * i.point_value * t["qty"]
        rt = (lambda ns: _hhmm(ns)[:5] if ns else None)
        r = {k: t[k] for k in t if k not in ("ent", "ex", "pe", "v3", "sig", "parts", "moves", "id", "flatten", "exit_px", "trig_ns")}
        r.update(
            trade=t["id"], trigger_et=rt(t["trig_ns"]), limit_placed_et=rt(t["trig_ns"]), fill_et=t["entry_et"],
            wait_mins=round((t["entry_ns"] - t["trig_ns"]) / NS_MIN, 1) if t["trig_ns"] else math.nan,
            C=v3.get("C", math.nan), swing=v3.get("swing", math.nan), S=sig.get("S", v3.get("S", math.nan)),
            **{f"str_{k}": v for k, v in (v3.get("strengths") or {}).items()},
            tp_level=sig.get("tp_level"), tp_index=sig.get("tp_index"), exit_price=t["exit_px"],
            risk_usd=round(risk_usd, 2), target_r=round(t["target_ticks"] / t["risk_ticks"], 2),
            r_result=round(t["pnl"] / risk_usd, 3) if risk_usd else math.nan,
            mfe_r=round(t["mfe_ticks"] / t["risk_ticks"], 2), mae_r=round(t["mae_ticks"] / t["risk_ticks"], 2),
            giveback_r=round((t["mfe_ticks"] - t["exit_ticks"]) / t["risk_ticks"], 2),
        )
        r.update(bar_features(bars, t) if bars else {})
        rows.append(r)
    return pd.DataFrame(rows)


# ---- summary -----------------------------------------------------------------------------------------------------

def _table(d: pd.DataFrame, by) -> str:
    g = d.groupby(by, observed=True)
    t = pd.DataFrame({"n": g.size(), "win%": g["pnl"].apply(lambda x: round(100 * (x > 0).mean())),
                      "net$": g["pnl"].sum().round(0), "avg$": g["pnl"].mean().round(1),
                      "avgR": g["r_result"].mean().round(2),
                      "PF": g["pnl"].apply(lambda x: round(x[x > 0].sum() / -x[x < 0].sum(), 2) if (x < 0).any() else math.inf)})
    return t.to_string()


def summarize(name: str, d: pd.DataFrame) -> str:
    if d.empty:
        return f"## {name}\n\nno trades\n"
    d = d.copy()
    d["hour"] = d["entry_et"].str[:2]
    d["weekday"] = pd.to_datetime(d["date"]).dt.day_name()
    d["C_tercile"] = pd.qcut(d["C"], 3, labels=["low", "mid", "high"], duplicates="drop") if d["C"].nunique() >= 3 else "all"
    d["wait_bin"] = pd.cut(d["wait_mins"], [-0.1, 2, 5, 10, 20, 31], labels=["<=2m", "2-5m", "5-10m", "10-20m", "20-30m"])
    w = d["pnl"] > 0
    gl = -d.loc[~w, "pnl"].sum()
    out = [f"## {name}", "", f"{len(d)} trades, net ${d.pnl.sum():,.0f}, win {w.mean():.0%}, PF {d.pnl[w].sum() / gl if gl else math.inf:.2f}, "
           f"avg R {d.r_result.mean():.2f}", ""]
    for col in (c for c in ("exit", "hour", "side", "C_tercile", "with_day_move", "wait_bin", "weekday") if c in d):
        out += [f"### by {col}", "```", _table(d, col), "```", ""]
    feats = [f for f in LEADUP if f in d]
    cmp = pd.DataFrame({"winners": d.loc[w, feats].median(), "losers": d.loc[~w, feats].median()}).round(2)
    out += [f"### lead-up medians, winners ({w.sum()}) vs losers ({(~w).sum()})", "```", cmp.to_string(), "```", ""]
    line = lambda r: "- " + " | ".join(f"{k}={'' if v is None or (isinstance(v, float) and math.isnan(v)) else round(v, 2) if isinstance(v, float) else v}"
                                       for k, v in r.items() if k not in ("entry_ns", "exit_ns", "model"))
    for label, part in (("best 5", d.nlargest(5, "pnl")), ("worst 5", d.nsmallest(5, "pnl"))):
        out += [f"### {label} trades", *[line(r) for r in part.drop(columns=["hour", "weekday", "C_tercile", "wait_bin"]).to_dict("records")], ""]
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("jobs", nargs="+", type=Path, help="job folders holding journal.jsonl + trades.csv")
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--bars-1m", default=DEFAULT_1M, help="cached ES ohlcv-1m .dbn.zst for the lead-up/after columns")
    a = ap.parse_args(argv)
    t0 = time.time()
    a.out.mkdir(parents=True, exist_ok=True)
    models = [Model(p) for p in a.jobs]
    bars = Bars(a.bars_1m) if a.bars_1m and Path(a.bars_1m).expanduser().exists() else None
    if bars is None:
        print(f"warning: {a.bars_1m} not found; bar-derived columns skipped", file=sys.stderr)
    sums = []
    for m in models:
        m.bars = bars
        d = dossier(m, bars)
        d.to_csv(a.out / f"{m.name}_trades.csv", index=False)
        sums.append(summarize(m.name, d))
    rows, counts = audit(models)
    with open(a.out / "discrepancies.csv", "w", newline="") as f:
        w = csv.DictWriter(f, ["model", "date", "trade", "check", "detail"])
        w.writeheader()
        w.writerows(rows)
    table = "\n".join(f"{c:34s} {n:16s} {k}" for (c, n), k in counts.items())
    (a.out / "summary.md").write_text("# Trade analysis\n\n" + "\n".join(sums) + f"\n## Discrepancy audit\n\n```\n{table}\n```\n")
    print(table)
    print(f"{len(rows)} discrepancies; wrote {a.out} in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
