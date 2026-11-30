"""Strategy grid: every param combo over cached RTH days, in parallel, split in/out of sample."""

import csv
import time
import itertools
import os
from datetime import date
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from levels_bot.broker import SimBroker
from levels_bot.config import load_config
from levels_bot.data import rth_cache_path, weekdays
from levels_bot.engine import Engine
from levels_bot.report import summarize
from levels_bot.sessions import trading_day
from levels_bot.types import Trade

# (stop_ticks, strategy.stop, strategy.target): every plan sets all three so results.csv columns match.
_PLANS = tuple((t, s, tg) for t, s, tgs in ((4, "fixed", ("nearest", "r2", "r3")),
                                            (8, "fixed", ("nearest", "r2", "r3")),
                                            (2, "structure", ("nearest", "r2", "r3")),
                                            (2, "ratio2", ("nearest",)), (2, "ratio3", ("nearest",)))
               for tg in tgs)

_AXES = {
    "delta.window_s": (5, 10, 30),
    "delta.influx_pct": (0.60, 0.65, 0.70),
    "exit": _PLANS,
    "strategy.reentry": ("allow", "dead_day"),
    "strategy.median": ("mid", "vwap", "poc"),
}


def _nest(flat: dict) -> dict:
    out: dict = {}
    for k, v in flat.items():
        *parents, leaf = k.split(".")
        d = out
        for p in parents:
            d = d.setdefault(p, {})
        d[leaf] = v
    return out


def _combo(vals) -> dict:
    flat = dict(zip(_AXES, vals))
    ticks, stop, target = flat.pop("exit")
    return _nest({**flat, "stop_ticks": ticks, "strategy.stop": stop, "strategy.target": target})


GRID = [_combo(vals) for vals in itertools.product(*_AXES.values())]


def _flat(overrides: dict, prefix="") -> dict:
    out = {}
    for k, v in overrides.items():
        out.update(_flat(v, f"{prefix}{k}.") if isinstance(v, dict) else {f"{prefix}{k}": v})
    return out


def prep_day(path: Path) -> Path:
    """Decode a DBN day once into a sibling .npz so each combo reloads it in milliseconds."""
    from levels_bot.data import load

    npz = path.with_name(path.name.removesuffix(".dbn.zst") + ".npz")
    if npz.exists():
        return npz
    df = load(path).to_df()
    tmp = npz.with_name(npz.name + ".part.npz")
    np.savez(tmp,
             # ts_event like HistoricalFeed; to_df() indexes by ts_recv (receive time), which differs
             ts_ns=df["ts_event"].to_numpy("datetime64[ns]").astype("int64"),
             price=df["price"].to_numpy("float64"),
             size=df["size"].to_numpy("int32"),
             side=np.array([ord(str(s)) for s in df["side"]], dtype="uint8"),
             instrument_id=df["instrument_id"].to_numpy("uint32"))
    tmp.replace(npz)
    return npz


def day_trades(npz: Path) -> list[Trade]:
    z = np.load(npz)
    sides = ["A" if s == 65 else "B" if s == 66 else "N" for s in z["side"].tolist()]
    return [Trade(*r) for r in zip(z["ts_ns"].tolist(), z["price"].tolist(), z["size"].tolist(), sides)]


def find_days(dataset, symbols, start, end, data_dir=None):
    """Cached RTH days as [(date, npz, instrument_id)], plus how many weekdays had no file."""
    days, missing = [], 0
    for d in weekdays(start, end):
        p = rth_cache_path(dataset, symbols, d, data_dir)
        if not p.exists():
            missing += 1
            continue
        npz = prep_day(p)
        ids = np.load(npz)["instrument_id"]
        if len(ids):
            days.append((d, npz, int(ids[0])))
    return days, missing


class _NullJournal:
    def record(self, event: dict) -> None:
        pass


def _half(trades, tick) -> dict:
    s = summarize(trades)
    ticks = [(1 if t.side == "long" else -1) * (t.exit_price - t.entry_price) / tick for t in trades]
    s["avg_ticks"] = sum(ticks) / len(ticks) if ticks else 0.0
    return s


def run_combo(overrides, days, bars, split: date, caches=None) -> dict:
    """days: [(date, npz, instrument_id)] in order. caches persists across combos in one worker."""
    caches = {} if caches is None else caches
    cfg = load_config(None, overrides)
    inst = cfg.instrument
    broker = SimBroker(inst.tick_size, inst.point_value, cfg.slippage_ticks, inst.commission_per_side)
    engine, cur = None, None
    for _, npz, iid in days:
        first = iid != cur  # new contract: fresh engine, first day is warm-up only
        if first:
            if iid not in caches:  # bars and prior-levels depend only on the contract, not the combo
                b = None if bars is None else bars[bars["instrument_id"] == iid]
                caches[iid] = (b, {})
            b, prior = caches[iid]
            engine = Engine(cfg, broker, _NullJournal(), b, prior)
            cur = iid
        engine.trading = not first
        trades = day_trades(npz)
        for t in trades:
            engine.on_trade(t)
        if trades:
            engine.finish(trades[-1])  # nothing carries overnight (early-close days)
    tick = inst.tick_size
    ins = [t for t in broker.closed if trading_day(_dt(t.entry_ts_ns)) < split]
    oos = [t for t in broker.closed if trading_day(_dt(t.entry_ts_ns)) >= split]
    row = {k: v for k, v in _flat(overrides).items()}
    for pre, half in (("is", ins), ("oos", oos)):
        row |= {f"{pre}_{k}": v for k, v in _half(half, tick).items()}
    return row


def _dt(ts_ns):
    return Trade(ts_ns, 0.0, 0, "N").ts


_CTX: dict = {}


def _init(days, bars, split):
    _CTX.update(days=days, bars=bars, split=split, caches={})


def _work(overrides):
    return run_combo(overrides, _CTX["days"], _CTX["bars"], _CTX["split"], _CTX["caches"])


def _key(params: dict) -> tuple:
    return tuple(sorted((k, str(v)) for k, v in params.items()))


def _resume(path: Path, combos: list) -> tuple[list, int]:
    """Drop combos already in results.csv; rewrite it without a row torn by a crash."""
    if not path.exists():
        return combos, 0
    with open(path, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        cols, rows = r.fieldnames, [row for row in r if None not in row.values() and "" not in row.values()]
    if not cols:
        return combos, 0
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols)
        w.writeheader()
        w.writerows(rows)
    params = [c for c in cols if not c.startswith(("is_", "oos_"))]
    if combos and set(params) != set(_flat(combos[0])):
        raise RuntimeError(f"{path} is from a different grid (columns differ); use a new --out")
    done = {_key({k: row[k] for k in params}) for row in rows}
    return [c for c in combos if _key(_flat(c)) not in done], len(rows)


def _bar(n: int, total: int, t0: float, done_before: int) -> str:
    frac = n / total
    fill = int(30 * frac)
    rate = (time.monotonic() - t0) / max(n - done_before, 1)  # this run's seconds per combo
    left = rate * (total - n)
    hms = lambda s: f"{int(s // 3600)}h{int(s % 3600 // 60):02d}m"
    return f"[{'#' * fill}{'.' * (30 - fill)}] {n}/{total} {frac:4.0%}  elapsed {hms(time.monotonic() - t0)}  ~{hms(left)} left"


def run_grid(days, bars, split, out, workers=None, limit=None, combos=None) -> int:
    """Run combos not already in out/results.csv (so a re-run resumes); returns rows written now."""
    combos = (GRID if combos is None else combos)[:limit]
    total = len(combos)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    combos, done_before = _resume(out / "results.csv", combos)
    if done_before:
        print(f"resuming: {done_before} combos already done, {len(combos)} to go", flush=True)
    if not combos:
        return 0
    workers = max(1, min(workers or os.cpu_count() or 1, len(combos)))
    args = (days, bars, split)
    if workers == 1:
        _init(*args)
        rows = map(_work, combos)
        pool = None
    else:
        pool = Pool(workers, _init, args)
        rows = pool.imap_unordered(_work, combos)
    n = 0
    t0 = time.monotonic()
    try:
        with open(out / "results.csv", "a", newline="", encoding="utf-8") as f:
            w = None
            for row in rows:
                if w is None:
                    w = csv.DictWriter(f, list(row))
                    if not done_before:
                        w.writeheader()
                w.writerow(row)
                f.flush()  # a crash keeps finished rows
                n += 1
                print(f"{_bar(done_before + n, total, t0, done_before)}  last: is ${row['is_net_pnl']:,.0f} / oos ${row['oos_net_pnl']:,.0f}", flush=True)
    finally:
        if pool:
            pool.terminate()
    return n
