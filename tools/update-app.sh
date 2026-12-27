#!/usr/bin/env bash
# Build a new app version on GitHub and install it here.
set -e
cd "$(dirname "$0")/.."
git pull --ff-only
git fetch -q --tags
V=$(git tag --points-at HEAD -l 'v*' | sort -V | tail -1); V=${V#v}
if [ -z "$V" ]; then
  L=$(git tag -l 'v*' | sort -V | tail -1); L=${L#v}
  V="$(echo "$L" | cut -d. -f1).$(($(echo "$L" | cut -d. -f2) + 1)).0"
  sed -i "0,/\"version\": \"[^\"]*\"/s//\"version\": \"$V\"/" desktop/package.json desktop/src-tauri/tauri.conf.json
  git add desktop/package.json desktop/src-tauri/tauri.conf.json
  git commit -q -m "App version $V"
  git push -q
  git tag "v$V"
fi
git push -q origin "v$V"
echo "Waiting for GitHub to build version $V ..."
T=$(mktemp -d)
for i in $(seq 60); do
  curl -fsL -o "$T/app.deb" "https://github.com/raminabiri/course-biostatistics/releases/download/v$V/Biostatistics.Course_${V}_amd64.deb" && break
  echo "waiting ($i)"; sleep 60
done
[ -s "$T/app.deb" ] || { echo "STOP: not ready, check the Actions tab, then run again"; exit 1; }
pkill -i -f 'biostatistics-course|course-biostatistics' || true
sudo apt install -y --reinstall "$T/app.deb"
echo "UPDATED to $V"
