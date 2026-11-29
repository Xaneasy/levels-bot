import argparse
import sys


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
    args = p.parse_args(argv)

    from levels_bot.data import fetch

    try:
        path = fetch(args.dataset, [s.strip() for s in args.symbols.split(",")], args.schema,
                     args.start, args.end, args.stype_in, yes=args.yes)
    except Exception as e:  # CLI boundary: show a message, not a traceback
        print(f"error: {e}", file=sys.stderr)
        return 1
    print(path)
    return 0
