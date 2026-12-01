#!/usr/bin/env bash
# Live progress for scripts/overnight_weights.sh. Run in a second terminal; Ctrl-C to quit.
# Counts finished rows in out/sweep/*.csv, so it stays right across a crash and re-run (resume).
cd "$(dirname "$0")/.."
while true; do
  python3 - <<'EOF'
import csv, os, re, time
from datetime import datetime
out = "out/sweep"
def rows(f):
    try:
        with open(f"{out}/{f}", newline="") as fh:
            return sum(1 for r in csv.DictReader(fh) if None not in r.values() and "" not in r.values())
    except FileNotFoundError:
        return 0
def bar(n, total, w=40):
    k = int(w * n / total) if total else 0
    return f"[{'#' * k}{'.' * (w - k)}] {n}/{total} ({100 * n / total:.1f}%)"
train, final = rows("train.csv"), rows("final.csv")
# rate from this attempt's log lines ("N/M done, Ss elapsed"), so a retry gets a fresh estimate
eta, last, stage = "", "", "not started"
try:
    lines = open(f"{out}/log.txt").read().splitlines()
    starts = [i for i, l in enumerate(lines) if "start stage" in l]
    if starts:
        stage = lines[starts[-1]].split("start stage ")[-1]
        cur = lines[starts[-1]:]
        if any("end stage" in l for l in cur) and stage == "final":
            stage = "done"
        prog = [re.search(r"(\d+)/(\d+) done, ([\d,]+)s elapsed", l) for l in cur]
        prog = [m for m in prog if m]
        if prog:
            n, m, s = int(prog[-1][1]), int(prog[-1][2]), float(prog[-1][3].replace(",", ""))
            left = (m - n) * s / n
            eta = f"this stage ~{left / 3600:.1f} h left (finishes ~{datetime.fromtimestamp(time.time() + left):%H:%M})"
        last = cur[-1][:110]
        age = time.time() - os.path.getmtime(f"{out}/log.txt")
        if stage != "done" and age > 900:
            last += f"   !! no log line for {age / 60:.0f} min: is it still running?"
except FileNotFoundError:
    pass
print("\033[2J\033[H", end="")  # clear screen
print(f"levels-bot weight sweep   {datetime.now():%H:%M:%S}   stage: {stage}\n")
print(f"train (750 runs, ~7 h)   {bar(train, 750)}")
print(f"final (75 runs, ~1.3 h)  {bar(final, 75)}\n")
print(eta)
print(f"last log: {last}")
if stage == "done":
    print("\nDone. Results: out/sweep/report.txt")
EOF
  sleep 10
done
