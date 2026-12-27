#!/usr/bin/env bash
# bash tools/finish-phase.sh 1   -> log the phase, push, update the desktop app
set -e
cd "$(dirname "$0")/.."
N="$1"; [ -n "$N" ] || { echo "STOP: give the phase number"; exit 1; }
git pull --ff-only
D=$(ls -d phase-$(printf '%02d' "$N")-*)
count=0
for m in "$D"/[MP]*; do
  id=$(basename "$m" | cut -d- -f1); count=$((count+1))
  [ -f "$m/lessons/advanced/$id-advanced.md" ] || { echo "STOP: module not finished: $id"; exit 1; }
done
python3 - "$N" "$count" <<'PY'
import re, sys, datetime
n, count = int(sys.argv[1]), sys.argv[2]
title = next(t for num, t in re.findall(r"^## فاز\s+(\d+)\s+—\s+(.*)$", open("SYLLABUS.md", encoding="utf-8").read(), re.M) if int(num) == n)
mark = f"- ✅ فاز {n}:"
day = datetime.date.today().isoformat()
r = open("README.md", encoding="utf-8").read()
if mark not in r:
    open("README.md", "w", encoding="utf-8").write(r.rstrip() + f"\n{mark} {title.strip()} — {count} ماژول — {day}\n")
    open("PROGRESS.md", "a", encoding="utf-8").write(f"\n## {day} | بازنویسی فاز {n} تمام شد\n\n{title.strip()} — {count} ماژول.\n")
PY
git add README.md PROGRESS.md
git diff --cached --quiet || git commit -q -m "Phase $N complete"
git push -q
echo "PHASE $N LOGGED AND PUSHED"
bash tools/update-app.sh
