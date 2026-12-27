#!/usr/bin/env bash
# bash tools/publish.sh M06   (zip in ~/Downloads)
set -e
M="$1"; Z="$HOME/Downloads/$M-complete.zip"
cd "$(dirname "$0")/.."
[ -n "$M" ] && [ -f "$Z" ] || { echo "STOP: file not found: $Z"; exit 1; }
git pull --ff-only
unzip -Z1 "$Z" | while read -r f; do
  case "$f" in
    phase-*/"$M"-*|LESSON_TEMPLATE.md) ;;
    *) echo "STOP: unexpected path in zip: $f"; exit 1 ;;
  esac
  case "$f" in phase-*) [ -d "$(echo "$f" | cut -d/ -f1,2)" ] || { echo "STOP: old or wrong folder name: $f"; exit 1; } ;; esac
done
unzip -oq "$Z"
D=$(ls -d phase-*/"$M"-*)
[ -f "$D/lessons/advanced/$M-advanced.md" ] || { echo "STOP: missing $D/lessons/advanced/$M-advanced.md"; exit 1; }
git add "$D"
git diff --cached --quiet || git commit -q -m "$M: rewrite lessons, answers and software guides"
git push -q
echo "PUBLISHED $M"
