#!/usr/bin/env bash
# Shared refresh loop for refresh-all.yml (windows 1-4).
#
# Every window runs the same loop; how many passes it performs is controlled
# by the PASSES environment variable so the workflow file stays small and the
# windows cannot drift apart.
#
#   PASSES                 how many refresh passes to run (required)
#   SLEEP_BETWEEN_PASSES   seconds to wait between passes (default: 570)
#
# Failures inside a pass are tolerated on purpose: the loop must keep the
# artifacts as fresh as possible even when one source misbehaves.
set -u

cd "$(dirname "$0")/.."

SUDO=""
if [ "$(id -u)" -ne 0 ]; then
  if command -v sudo >/dev/null 2>&1; then SUDO="sudo"; fi
fi

if command -v apt-get >/dev/null 2>&1; then
  $SUDO apt-get update -qq || true
  $SUDO apt-get install -y -qq wireguard-tools iproute2 || true
fi

git config user.email "agent@arena.local"
git config user.name "refresh bot"

PASSES="${PASSES:?PASSES must be set (e.g. PASSES=1 for a cron pass)}"
SLEEP_BETWEEN_PASSES="${SLEEP_BETWEEN_PASSES:-570}"

for pass in $(seq 1 "$PASSES"); do
  echo "===== pass ${pass} at $(date -u +%H:%M:%S) ====="

  if [ $((pass % 3)) -eq 1 ]; then
    $SUDO -E python3 v2ray_agent/warp_speed.py \
      --conf v2ray_agent/free_server/warp.conf \
      --endpoints v2ray_agent/free_server/warp_endpoints.txt \
      --limit 6 --bytes 3000000 \
      --out v2ray_agent/free_server/warp_fast.conf 2>&1 | tail -6
  fi

  python3 v2ray_agent/refresh_all.py --xray 2>&1 | tail -6

  git add -A v2ray_agent
  if git diff --cached --quiet; then
    echo "nothing changed this pass"
  else
    git commit -m "ci: refresh artifacts (pass ${pass} of this window)"
    git fetch origin "${GITHUB_REF_NAME:-main}"
    git rebase "origin/${GITHUB_REF_NAME:-main}" && \
      git push origin "HEAD:${GITHUB_REF_NAME:-main}"
  fi

  if [ "$pass" -lt "$PASSES" ]; then sleep "$SLEEP_BETWEEN_PASSES"; fi
done

echo "window finished (PASSES=$PASSES)"
