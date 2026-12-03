"""Exit-ladder sweep (STRATEGY.md section 15): v4 models x exit-config combos, one replay per job. Reuses the weight
sweep's day split, worker pool, stats and resumable csv helpers."""

import csv
import json
import tomllib
from datetime import date
from pathlib import Path

from levels_bot import sweep_weights as sw
from levels_bot.analysis import fractional_rows, model_config, replay, report_text
from levels_bot.config import load_config
from levels_bot.grid import MODELS_DIR, find_days

COMBO_KEYS = ("exit_mode", "tp_mode", "tp_min_r", "tp_fallback_r", "f_lo", "f_hi", "p_lo", "p_hi", "lock", "trail",
              "trail_buf", "tp_front", "tp_r_hi", "late_trail", "fractional", "v3_c_min",
              "v3_c_hi", "v3_hi_mult", "v3_hi_mode",
              "v3_stop_tf", "v3_limit_frac", "trail_r_after", "trail_r_dist")
EXTRA_COLS = ("partials", "locks", "avg_r")
FRAC_COLS = ("frac_research_net", "frac_research_pf", "frac_research_expectancy")  # FRACTIONAL (research)


def load_grid(path) -> list[dict]:
    """[[combo]] tables: a unique `name` plus any of the section 15 keys (the rest come from the model file)."""
    combos = tomllib.loads(Path(path).read_text()).get("combo")
    if not combos:
        raise ValueError(f"{path}: needs at least one [[combo]] table")
    for c in combos:
        if not isinstance(c.get("name"), str) or bad_keys(c):
            raise ValueError(f"{path}: every combo needs a name and only these keys: {COMBO_KEYS}; got {sorted(c)}")
    if any(c.get("fractional") for c in combos):  # the sweep applies fractional itself (--fractional-too); twice would double-count
        raise ValueError(f"{path}: combos must not set fractional = true; use `levels-bot exits --fractional-too`")
    if len({c["name"] for c in combos}) != len(combos):
        raise ValueError(f"{path}: combo names must be unique")
    return combos


def bad_keys(c: dict) -> set:
    return set(c) - {"name", *COMBO_KEYS}


def job_name(model: str, combo: str) -> str:
    return f"{model}__{combo}"


def _stats(rows, ev, cfg, frac_too: bool) -> dict:
    st = cfg.strategy
    s = sw.stats(rows, ev)
    if st.fractional:
        s["passes"] = "n/a"  # fractional P&L is research only, never judged
    parts = [e for e in ev if e["type"] == "partial"]
    pv, tick = cfg.instrument.point_value, cfg.instrument.tick_size
    r = [x["pnl"] / (x["risk_ticks"] * tick * pv * x["qty"]) for x in rows if x["risk_ticks"] and x["qty"]]
    s |= {"partials": sum(1 for e in parts if e["qty"] > 0), "locks": len(parts),
          "avg_r": round(sum(r) / len(r), 3) if r else 0.0}
    if frac_too:
        f = sw.stats(fractional_rows(rows, ev, pv, cfg.instrument.commission_per_side), ev)
        s |= dict(zip(FRAC_COLS, (f["net"], f["pf"], f["expectancy"])))
    return s


def _work(job):
    """job: (name, model, combo keys, days, keep dir or None, fractional_too) -> (name, stats)."""
    name, model, keys, days, keep, frac_too = job
    cfg = _cfg(model, keys)
    rows, ev = replay(cfg, days, sw._CTX["bars"], bars_1m=sw._CTX["bars_1m"])
    if keep:
        d = Path(keep) / name
        d.mkdir(parents=True, exist_ok=True)
        (d / "journal.jsonl").write_text("".join(json.dumps(e, default=str) + "\n" for e in ev))
        if rows:
            with open(d / "trades.csv", "w", newline="") as f:
                cw = csv.DictWriter(f, rows[0].keys())
                cw.writeheader()
                cw.writerows(rows)
        (d / "summary.txt").write_text(report_text(name, rows, ev, cfg))
    return name, _stats(rows, ev, cfg, frac_too)


def _cfg(model: str, keys: dict):
    return load_config(MODELS_DIR / f"{model}.toml", {"strategy": keys})


def run_exits(models, grid_path, window, dataset, symbols, start: date, end: date, bars, bars_1m, out, workers=8,
              keep=False, fractional_too=False) -> None:
    if end > date(2026, 11, 27):  # Dec 2026 data is the final holdout
        raise RuntimeError("--end must be 2026-11-27 or earlier (later data is the final holdout)")
    combos = load_grid(grid_path)
    for m in models:
        model_config(m)  # unknown model: fail before any replay
    days, missing = find_days(dataset, symbols, start, end)
    if not days:
        raise RuntimeError("no cached days in range (run fetch-rth first)")
    train, held = sw.split_days(days)
    use = {"train": train, "held": held, "all": days}[window]
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    print(f"{len(days)} days ({missing} weekdays without a file); window {window}: {len(use)} days", flush=True)
    sw._check_meta(out, {"days": [str(days[0][0]), str(days[-1][0]), len(days)], "window": window,
                         "train_frac": sw.TRAIN_FRAC, "fractional_too": fractional_too})
    cols = ["model", "combo", *COMBO_KEYS, *sw.STAT_COLS, *EXTRA_COLS, *(FRAC_COLS if fractional_too else ())]
    path = out / "results.csv"
    jobs = {job_name(m, c["name"]): (m, c) for m in models for c in combos}
    keys = {n: {k: v for k, v in c.items() if k != "name"} for n, (_, c) in jobs.items()}
    if path.exists():  # rewriting under a wider header would blank the new columns, and _read then drops every row
        with open(path, newline="", encoding="utf-8") as f:
            head = next(csv.reader(f), [])
        if head and head != cols:
            raise RuntimeError(f"{path}: columns differ from this version ({sorted(set(cols) ^ set(head))}); use a new --out")
    rows = sw._read(path)
    sw._write(path, cols, rows)  # drops a row torn by a crash before appending
    for r in rows:  # a combo edited under the same name would silently mix two experiments
        n = job_name(r["model"], r["combo"])
        if n in jobs and any(str(getattr(_cfg(jobs[n][0], keys[n]).strategy, k)) != r[k] for k in COMBO_KEYS):
            raise RuntimeError(f"{path}: combo {n} differs from the saved row; rename it or use a new --out")
    done = {job_name(r["model"], r["combo"]) for r in rows}
    todo = [n for n in jobs if n not in done]
    print(f"{len(done)} done, {len(todo)} to run on {workers} workers", flush=True)
    if not todo:
        return
    with open(path, "a", newline="", encoding="utf-8") as f:
        cw = csv.DictWriter(f, cols)

        def save(name, res):
            m, c = jobs[name]
            cfg = _cfg(m, keys[name])
            cw.writerow({"model": m, "combo": c["name"], **{k: getattr(cfg.strategy, k) for k in COMBO_KEYS}, **res})
            f.flush()  # a crash keeps finished rows

        sw._run_jobs([(n, jobs[n][0], keys[n], use, out / "jobs" if keep else None, fractional_too) for n in todo],
                     workers, bars, bars_1m, save, work=_work)
