#!/usr/bin/env bash
# Live-testing entry point used by .github/workflows/v2ray-live-test.yml.
#
# Quality gates applied to every published config:
#   1. server must be TCP-reachable from nodes located inside Iran
#      (check-host.net IR nodes — Tehran / Isfahan / Qom)
#   2. Google, YouTube, Telegram, Gemini, TikTok and Instagram must all
#      return their real page content (not just any HTTP status)
#   3. the exit IP must NOT be an Iranian IP (otherwise TikTok / Instagram
#      can never open)
#   4. sustained throughput through the tunnel must be >= MIN_MBPS,
#      measured separately for the Telegram CDN
set -u
cd "$(dirname "$0")"

mkdir -p out
echo "=== Iran-aware live test: reachability from IR nodes + real content + throughput ==="
SOURCES="${SOURCES:-penvpn-top,radikal-iran,caa-iran,mahsafree-mtn,mahsafree-mci,configfree-web,radikal-fast,radikal-verified,penvpn-all}" \
MAX_TEST="${MAX_TEST:-400}" \
WANT="${WANT:-40}" \
MAX_PING_MS="${MAX_PING_MS:-1200}" \
MIN_MBPS="${MIN_MBPS:-5}" \
WORKERS="${WORKERS:-4}" \
TIMEOUT="${TIMEOUT:-12}" \
EXCLUDE_TRANSPORTS="${EXCLUDE_TRANSPORTS:-xhttp}" \
IRAN_CHECK="${IRAN_CHECK:-1}" \
python3 check_sites.py
