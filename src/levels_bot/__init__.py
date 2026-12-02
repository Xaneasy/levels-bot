import argparse
import sys
import time
from pathlib import Path


LADDER_MSG = ('exit_mode = "ladder" reports partial legs as separate trades here; use `levels-bot run --model` '
              'or `levels-bot exits` instead')


def backtest(data, bars, config, out, feed=None, speed=None, sleep=time.sleep) -> str:
    """Wire feed -> engine -> sim broker -> journal/report; returns the summary text.

    `speed` set = replay paper trading: same path, trades paced as if live.
    """
    from levels_bot.broker import SimBroker
    from levels_bot.config import load_config
    from levels_bot.data import load
    from levels_bot.engine import Engine, run
    from levels_bot.feed import HistoricalFeed, paced
    from levels_bot.journal import JsonlJournal
    from levels_bot.report import format_summary, summarize, write_trades_csv

    cfg = load_config(config)
    if cfg.strategy.exit_mode == "ladder":
        raise ValueError(LADDER_MSG)
    inst = cfg.instrument
    broker = SimBroker(inst.tick_size, inst.point_value, cfg.slippage_ticks, inst.commission_per_side)
    bars_1h = load(bars).to_df() if bars else None
    trades = feed if feed is not None else HistoricalFeed(data)
    if speed is not None:
        trades = paced(trades, speed, sleep)  # replay: same path, paced as if live
    out = Path(out)
    try:
        with JsonlJournal(out / "journal.jsonl") as journal:
            engine = Engine(cfg, broker, journal, bars_1h)
            run(trades, engine)
    finally:  # keep the trades closed before a mid-run feed error
        write_trades_csv(broker.closed, out / "trades.csv")
    acct = engine.account
    return (format_summary(summarize(broker.closed))
            + f"\nEnd balance: ${acct.balance:,.2f} (start ${cfg.account.start_balance:,.2f})"
            + f"\nBlown: {acct.blown_on or 'never'}")


def _rth_cmd(args) -> int:
    from datetime import date

    syms = [s.strip() for s in args.symbols.split(",")]
    start, end = date.fromisoformat(args.start), date.fromisoformat(args.end)
    if args.cmd == "fetch-rth":
        from levels_bot.data import fetch_rth

        got = fetch_rth(args.dataset, syms, start, end, yes=args.yes)
        print(f"{len(got)} RTH days available ({start} to {end})")
        return 0
    from levels_bot.data import load
    from levels_bot.grid import find_days, run_grid

    if args.cmd == "grid" and end > date(2026, 11, 27):  # Dec 2026 data is the final holdout
        raise RuntimeError("--end must be 2026-11-27 or earlier (later data is the final holdout)")
    days, missing = find_days(args.dataset, syms, start, end)
    if not days:
        raise RuntimeError("no cached days in range (run fetch-rth first)")
    print(f"{len(days)} days cached, {missing} weekdays without a file")
    bars = load(args.bars).to_df()
    out = args.out or f"out/grid-{args.strategy}"  # separate dirs: a results.csv can't mix strategies
    n = run_grid(days, bars, date.fromisoformat(args.split), out, args.workers, args.limit, strategy=args.strategy)
    print(f"{n} combos -> {Path(out) / 'results.csv'}")
    return 0


def _run_one(job):
    from levels_bot.analysis import run_model

    name, start, end, bars, syms, noblow, bars_1m = job
    try:
        return name, run_model(name, start, end, bars, syms, noblow, bars_1m=bars_1m)[0], None
    except Exception as e:  # one failing model must not hide the others' results under --model all
        return name, None, str(e)


def _run_cmd(args) -> int:
    from concurrent.futures import ProcessPoolExecutor
    from datetime import date

    from levels_bot.analysis import model_names

    start, end = date.fromisoformat(args.start), date.fromisoformat(args.end)
    if end > date(2026, 11, 27):  # Dec 2026 data is the final holdout
        raise RuntimeError("--end must be 2026-11-27 or earlier (later data is the final holdout)")
    known = model_names()
    names = known if args.model == "all" else [args.model]
    if args.model != "all" and args.model not in known:
        raise RuntimeError(f"unknown model {args.model!r}; known: {known}")
    syms = tuple(s.strip() for s in args.symbols.split(","))
    jobs = [(n, start, end, args.bars, syms, args.noblow, args.bars_1m) for n in names]
    if len(jobs) == 1:
        results = [_run_one(jobs[0])]
    else:
        with ProcessPoolExecutor(len(jobs)) as ex:
            results = list(ex.map(_run_one, jobs))
    for name, text, err in results:
        print(text if err is None else f"\n=== {name}: error: {err}\n")
    return 1 if any(r[2] for r in results) else 0


def _sweep_cmd(args) -> int:
    from datetime import date

    from levels_bot.sweep_weights import run_sweep

    start, end = date.fromisoformat(args.start), date.fromisoformat(args.end)
    if end > date(2026, 11, 27):  # Dec 2026 data is the final holdout
        raise RuntimeError("--end must be 2026-11-27 or earlier (later data is the final holdout)")
    run_sweep(args.stage, args.dataset, [s.strip() for s in args.symbols.split(",")], start, end, args.bars,
              args.bars_1m, args.out, args.workers, args.top, args.limit)
    return 0


def _exits_cmd(args) -> int:
    from datetime import date

    from levels_bot.exit_sweep import run_exits

    run_exits([m.strip() for m in args.models.split(",")], args.grid, args.window, args.dataset,
              [s.strip() for s in args.symbols.split(",")], date.fromisoformat(args.start), date.fromisoformat(args.end),
              args.bars, args.bars_1m, args.out, args.workers, args.keep, args.fractional_too)
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="levels-bot")
    sub = p.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("fetch", help="download (cost-checked, cached) market data")
    f.add_argument("--dataset", required=True)
    f.add_argument("--symbols", required=True, help="comma-separated, e.g. ES.v.0")
    f.add_argument("--schema", required=True)
    f.add_argument("--start", required=True)
    f.add_argument("--end", required=True)
    f.add_argument("--stype-in", default="continuous")
    f.add_argument("--yes", action="store_true", help="skip the cost prompt (cap still applies)")
    fr = sub.add_parser("fetch-rth", help="download per-day RTH trades for a date range (one cost prompt)")
    fr.add_argument("--dataset", required=True)
    fr.add_argument("--symbols", required=True)
    fr.add_argument("--start", required=True, help="YYYY-MM-DD")
    fr.add_argument("--end", required=True, help="YYYY-MM-DD, inclusive")
    fr.add_argument("--yes", action="store_true", help="skip the cost prompt (cap still applies)")
    g = sub.add_parser("grid", help="run the strategy grid over cached RTH days")
    g.add_argument("--dataset", default="GLBX.MDP3")
    g.add_argument("--symbols", required=True)
    g.add_argument("--start", required=True)
    g.add_argument("--end", required=True)
    g.add_argument("--bars", required=True, help="cached ES.FUT ohlcv-1h .dbn.zst")
    g.add_argument("--split", required=True, help="YYYY-MM-DD: before = in-sample, from = out-of-sample")
    g.add_argument("--strategy", choices=("mmm", "keylevel", "barebone"), default="mmm")
    g.add_argument("--out", help="default out/grid-<strategy>")
    g.add_argument("--workers", type=int)
    g.add_argument("--limit", type=int, help="only the first N combos (smoke run)")
    ru = sub.add_parser("run", help="replay one model (models/<name>.toml) or all over cached RTH days")
    ru.add_argument("--model", required=True, help="a models/<name>.toml name, or all")
    ru.add_argument("--start", required=True, help="YYYY-MM-DD")
    ru.add_argument("--end", required=True, help="YYYY-MM-DD, inclusive; at most 2026-11-27")
    ru.add_argument("--bars", required=True, help="cached ES.FUT ohlcv-1h .dbn.zst")
    ru.add_argument("--bars-1m", help="cached ES ohlcv-1m .dbn.zst; required by models with flip_seed (flip_v2)")
    ru.add_argument("--symbols", default="ES.v.0")
    ru.add_argument("--noblow", action="store_true", help="analysis only: same sizing, account never blows")
    sw = sub.add_parser("sweep", help="v3 weight sweep (STRATEGY.md section 13): train on 60%% of days, finalists on held-out")
    sw.add_argument("--stage", required=True, choices=("train", "final"))
    sw.add_argument("--bars", required=True, help="cached ES.FUT ohlcv-1h .dbn.zst")
    sw.add_argument("--bars-1m", required=True, help="cached ES ohlcv-1m .dbn.zst")
    sw.add_argument("--start", default="2025-11-24", help="YYYY-MM-DD")
    sw.add_argument("--end", default="2026-11-27", help="YYYY-MM-DD, inclusive; at most 2026-11-27")
    sw.add_argument("--symbols", default="ES.v.0")
    sw.add_argument("--dataset", default="GLBX.MDP3")
    sw.add_argument("--out", default="out/sweep")
    sw.add_argument("--workers", type=int, default=8)
    sw.add_argument("--top", type=int, default=75, help="final stage: how many of the best train sets to run")
    sw.add_argument("--limit", type=int, help=argparse.SUPPRESS)  # smoke/timing runs: only the first N sets
    ex = sub.add_parser("exits", help="exit-ladder sweep (STRATEGY.md section 15): models x exit-config combos")
    ex.add_argument("--models", required=True, help="comma list of models/<name>.toml, e.g. v4_blend,v4_robust,v4_focus")
    ex.add_argument("--grid", required=True, help="TOML with one [[combo]] table per exit config (name + section 15 keys)")
    ex.add_argument("--window", choices=("train", "held", "all"), default="train")
    ex.add_argument("--bars", required=True, help="cached ES.FUT ohlcv-1h .dbn.zst")
    ex.add_argument("--bars-1m", required=True, help="cached ES ohlcv-1m .dbn.zst")
    ex.add_argument("--start", default="2025-11-24", help="YYYY-MM-DD")
    ex.add_argument("--end", default="2026-11-27", help="YYYY-MM-DD, inclusive; at most 2026-11-27")
    ex.add_argument("--symbols", default="ES.v.0")
    ex.add_argument("--dataset", default="GLBX.MDP3")
    ex.add_argument("--out", required=True, help="e.g. out/exits/<run name>")
    ex.add_argument("--workers", type=int, default=8)
    ex.add_argument("--keep", action="store_true", help="save trades.csv, journal.jsonl, summary.txt per job")
    ex.add_argument("--fractional-too", action="store_true", help="also report FRACTIONAL (research) net/PF from the same run")
    b = sub.add_parser("backtest", help="run the engine over a cached trades file and report")
    r = sub.add_parser("replay", help="paper trade a cached session as if live (paced)")
    r.add_argument("--speed", type=float, default=1.0, help="replay speed multiple (60 = 1 min/sec)")
    for x in (b, r):  # same options: both modes run one code path
        x.add_argument("--data", required=True, help="cached trades .dbn.zst")
        x.add_argument("--bars", help="cached ohlcv-1h .dbn.zst for M/W/D/4H/1H levels")
        x.add_argument("--config", help="TOML overriding config.default.toml")
        x.add_argument("--out", default="out", help="dir for journal.jsonl and trades.csv")
    args = p.parse_args(argv)

    if args.cmd in ("backtest", "replay"):
        try:
            print(backtest(args.data, args.bars, args.config, args.out, speed=getattr(args, "speed", None)))
        except Exception as e:  # CLI boundary: show a message, not a traceback
            print(f"error: {e}", file=sys.stderr)
            return 1
        return 0

    if args.cmd in ("fetch-rth", "grid", "run", "sweep", "exits"):
        try:
            return (_run_cmd(args) if args.cmd == "run" else _sweep_cmd(args) if args.cmd == "sweep"
                    else _exits_cmd(args) if args.cmd == "exits" else _rth_cmd(args))
        except Exception as e:  # CLI boundary: show a message, not a traceback
            print(f"error: {e}", file=sys.stderr)
            return 1

    from levels_bot.data import fetch

    try:
        path = fetch(args.dataset, [s.strip() for s in args.symbols.split(",")], args.schema,
                     args.start, args.end, args.stype_in, yes=args.yes)
    except Exception as e:  # CLI boundary: show a message, not a traceback
        print(f"error: {e}", file=sys.stderr)
        return 1
    print(path)
    return 0
