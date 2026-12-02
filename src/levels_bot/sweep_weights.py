"""v3 weight sweep (STRATEGY.md section 13): 150 factor-weight sets run on a 60% train window, the best 15 on the
held-out 40% and on all days. Reuses grid.py's day list and analysis.replay; no new engine plumbing."""

import csv
import json
import time
from datetime import date
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from levels_bot.analysis import replay, summary, v3_verdict
from levels_bot.config import load_config
from levels_bot.data import load
from levels_bot.grid import MODELS_DIR, find_days
from levels_bot.v3 import FACTORS

LAYERS = {"H": FACTORS[:3], "L": FACTORS[3:6], "K": FACTORS[6:]}
BASE_LAYER = {"H": 0.40, "L": 0.35, "K": 0.25}
TRAIN_FRAC = 0.60
MIN_TRADES = 15  # section 12: under this is "too few to trust yet"
PF_MIN = 1.3
STAT_COLS = ("trades", "net", "win_pct", "pf", "expectancy", "avg_win", "avg_loss", "max_dd", "blown", "gate_passes",
             "risk_too_wide", "flatten", "c50_trades", "passes", "few")


def _norm(w: dict) -> dict:
    t = sum(w.values())
    return {k: v / t for k, v in w.items()}


def weight_sets() -> dict[str, dict[str, float]]:
    """The 150 section 13 sets, name -> {h1..k3}, each summing to 1. Deterministic (Dirichlet seed 13)."""
    base = {f: BASE_LAYER[L] / 3 for L, fs in LAYERS.items() for f in fs}
    sets = {"base": dict(base)}
    for f in FACTORS:
        sets[f"heavy_{f}"] = _norm({k: v * 3 if k == f else v for k, v in base.items()})
    for f in FACTORS:
        sets[f"drop_{f}"] = _norm({k: 0.0 if k == f else v for k, v in base.items()})
    for L in LAYERS:
        sets[f"layer_heavy_{L}"] = {f: (0.60 if M == L else 0.20) / 3 for M, fs in LAYERS.items() for f in fs}
    for L in LAYERS:
        sets[f"layer_drop_{L}"] = {f: (0.0 if M == L else 0.50) / 3 for M, fs in LAYERS.items() for f in fs}
    for i, row in enumerate(np.random.default_rng(13).dirichlet(np.ones(9), 125)):
        sets[f"rand_{i:03d}"] = dict(zip(FACTORS, (float(x) for x in row)))
    return sets


def split_days(days: list) -> tuple[list, list]:
    """Chronological 60/40. The held-out list is prefixed with the last train day, which the engine treats as the
    warm-up day (trading off) like the first day of any run, so no held-out day is lost to warm-up."""
    k = int(len(days) * TRAIN_FRAC)
    return days[:k], days[k - 1:]


def stats(rows: list[dict], events: list[dict]) -> dict:
    pnl = [r["pnl"] for r in rows]
    wins, losses = [p for p in pnl if p > 0], [p for p in pnl if p < 0]
    eq = peak = dd = 0.0
    for p in pnl:
        eq += p
        peak = max(peak, eq)
        dd = max(dd, peak - eq)
    pf = sum(wins) / -sum(losses) if losses else float("inf") if wins else 0.0
    exp = sum(pnl) / len(pnl) if pnl else 0.0
    blown = any(e["type"] == "blown" for e in events)
    entries = [e for e in events if e["type"] == "entry"]
    return {"trades": len(pnl), "net": round(sum(pnl), 2), "win_pct": round(100 * len(wins) / len(pnl), 1) if pnl else 0.0,
            "pf": round(pf, 3), "expectancy": round(exp, 2),
            "avg_win": round(sum(wins) / len(wins), 2) if wins else 0.0,
            "avg_loss": round(sum(losses) / len(losses), 2) if losses else 0.0, "max_dd": round(dd, 2), "blown": blown,
            "gate_passes": sum(1 for e in events if e.get("name") == "v3" and e["fired"]),
            "risk_too_wide": sum(1 for e in events if e["type"] == "signal" and e.get("reason") == "risk_too_wide"),
            "flatten": sum(1 for r in rows if r["exit"] == "flatten"),
            # C >= 0.50 is what switches pick_target to the second key level
            "c50_trades": sum(1 for e in entries if e.get("C", -1) >= 0.50 - 1e-9),
            "passes": not blown and exp > 0 and pf >= PF_MIN, "few": len(pnl) < MIN_TRADES}


_CTX: dict = {}


def _init(bars, bars_1m):
    _CTX.update(bars=load(bars).to_df(), bars_1m=load(bars_1m).to_df())


# section 13b: each weight set runs under 5 model types; job name = "<type>__<weight set>"
TYPES = {"mkt": {}, "rt": {"v3_entry": "retest"}, "mkt_htf": {"v3_htf": True},
         "rt_htf": {"v3_entry": "retest", "v3_htf": True}, "mkt_c40": {"v3_c_min": 0.40}}


def jobs() -> dict[str, dict[str, float]]:
    """The 750 section 13b jobs, name -> weights."""
    return {f"{t}__{n}": w for t in TYPES for n, w in weight_sets().items()}


def _cfg(name: str, w: dict):
    return load_config(MODELS_DIR / "v3_base.toml",
                       {"strategy": {"v3_fw": [w[f] for f in FACTORS], **TYPES[name.split("__")[0]]}})


def _work(job):
    """job: (name, weights, {window: days}, keep_dir or None). Returns (name, {window: stats})."""
    name, w, windows, keep = job
    out = {}
    for win, days in windows.items():
        rows, ev = replay(_cfg(name, w), days, _CTX["bars"], bars_1m=_CTX["bars_1m"])
        out[win] = stats(rows, ev)
        if keep and win == "all":  # finalists only: the 150 train runs would fill the disk
            d = Path(keep) / name
            d.mkdir(parents=True, exist_ok=True)
            (d / "journal.jsonl").write_text("".join(json.dumps(e, default=str) + "\n" for e in ev))
            if rows:
                with open(d / "trades.csv", "w", newline="") as f:
                    cw = csv.DictWriter(f, rows[0].keys())
                    cw.writeheader()
                    cw.writerows(rows)
            (d / "summary.txt").write_text(summary(name, rows) + v3_verdict(rows, ev))
    return name, out


def _read(path: Path) -> list[dict]:
    """Rows of a results csv, minus a row torn by a crash (short or empty fields)."""
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if None not in r.values() and "" not in r.values()]


def _write(path: Path, cols: list[str], rows: list[dict]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols)
        w.writeheader()
        w.writerows(rows)


def _check_meta(out: Path, meta: dict) -> None:
    p = out / "meta.json"
    if p.exists() and json.loads(p.read_text()) != meta:
        raise RuntimeError(f"{out} was run with different days or a different split; use a new --out")
    p.write_text(json.dumps(meta, indent=1))


def top_by_train_net(rows: list[dict], n: int) -> list[dict]:
    return sorted(rows, key=lambda r: (-float(r["net"]), r["name"]))[:n]


def _run_jobs(jobs: list, workers: int, bars, bars_1m, on_result, work=_work) -> None:
    workers = max(1, min(workers, len(jobs)))
    t0 = time.monotonic()
    if workers == 1:
        _init(bars, bars_1m)
        results, pool = map(work, jobs), None
    else:
        pool = Pool(workers, _init, (bars, bars_1m))
        results = pool.imap_unordered(work, jobs)
    try:
        for n, res in enumerate(results, 1):
            on_result(*res)
            print(f"{n}/{len(jobs)} done, {time.monotonic() - t0:,.0f}s elapsed, last {res[0]}", flush=True)
    finally:
        if pool:
            pool.terminate()


def run_sweep(stage, dataset, symbols, start: date, end: date, bars, bars_1m, out, workers=8, top=75, limit=None) -> None:
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    sets = jobs()
    days, missing = find_days(dataset, symbols, start, end)
    if not days:
        raise RuntimeError("no cached days in range (run fetch-rth first)")
    train, held = split_days(days)
    print(f"{len(days)} days ({missing} weekdays without a file): train {train[0][0]}..{train[-1][0]} ({len(train)}), "
          f"held-out {held[1][0]}..{held[-1][0]} ({len(held) - 1}, warm-up day {held[0][0]})", flush=True)
    _check_meta(out, {"days": [str(days[0][0]), str(days[-1][0]), len(days)], "train_frac": TRAIN_FRAC, "jobs": len(sets)})
    _write(out / "weights.csv", ["name", *FACTORS], [{"name": n, **w} for n, w in weight_sets().items()])
    tpath = out / "train.csv"
    tcols = ["name", *FACTORS, *STAT_COLS]
    if stage == "train":
        rows = _read(tpath)
        _write(tpath, tcols, rows)  # drops a row torn by a crash before appending
        done = {r["name"] for r in rows}
        todo = [n for n in list(sets)[:limit] if n not in done]
        print(f"train: {len(done)} done, {len(todo)} to run on {workers} workers", flush=True)
        if todo:
            with open(tpath, "a", newline="", encoding="utf-8") as f:
                cw = csv.DictWriter(f, tcols)

                def save(name, res):
                    cw.writerow({"name": name, **sets[name], **res["train"]})
                    f.flush()  # a crash keeps finished rows

                _run_jobs([(n, sets[n], {"train": train}, None) for n in todo], workers, bars, bars_1m, save)
        return
    train_rows = _read(tpath)
    if len(train_rows) < len(sets):
        raise RuntimeError(f"{tpath} has {len(train_rows)} of {len(sets)} sets; finish --stage train first")
    best = {r["name"]: r for r in top_by_train_net(train_rows, top)}
    fpath = out / "final.csv"
    fcols = ["name", *FACTORS] + [f"{p}_{c}" for p in ("train", "heldout", "all") for c in STAT_COLS]
    old = _read(fpath)
    _write(fpath, fcols, old)
    todo = [n for n in best if n not in {r["name"] for r in old}]
    print(f"final: top {len(best)} by train net, {len(todo)} to run", flush=True)
    if todo:
        with open(fpath, "a", newline="", encoding="utf-8") as f:
            cw = csv.DictWriter(f, fcols)

            def save(name, res):
                cw.writerow({"name": name, **sets[name], **{f"train_{c}": best[name][c] for c in STAT_COLS},
                             **{f"{p}_{c}": res[w][c] for p, w in (("heldout", "held"), ("all", "all")) for c in STAT_COLS}})
                f.flush()

            _run_jobs([(n, sets[n], {"held": held, "all": days}, out / "final") for n in todo], workers, bars, bars_1m, save)
    write_report(out, top)


def write_report(out: Path, top: int) -> None:
    rows = sorted(_read(out / "final.csv"), key=lambda r: -float(r["train_net"]))[:top]
    ok = lambda r: r["heldout_passes"] == "True"  # full §12 verdict, incl. never blown
    verdict = lambda r, p: ("PASS" if r[f"{p}_passes"] == "True" else "fail") + ("*" if r[f"{p}_few"] == "True" else "")
    lines = [f"{'name':<16}{'train net':>10}{'held n':>7}{'held net':>10}{'held exp':>9}{'held PF':>8}{'held':>6}{'all net':>9}  all",
             *(f"{r['name']:<16}{float(r['train_net']):>10,.0f}{r['heldout_trades']:>7}{float(r['heldout_net']):>10,.0f}"
               f"{float(r['heldout_expectancy']):>9,.2f}{float(r['heldout_pf']):>8.2f}{verdict(r, 'heldout'):>6}"
               f"{float(r['all_net']):>9,.0f}  {verdict(r, 'all')}" for r in rows),
             "(* = under 15 trades, too few to trust yet; PASS = section 12: never blown, expectancy > 0, PF >= 1.3)",
             f"{sum(map(ok, rows))} of the top {len(rows)} also PASS on held-out (never blown, expectancy > 0, PF >= {PF_MIN}).",
             "Held-out warm-up: the held-out run is the last train day (trading off, warm-up like the first day of any run) "
             "followed by the held-out days, on a fresh account; no held-out day is lost to warm-up."]
    (out / "report.txt").write_text("\n".join(lines) + "\n")
