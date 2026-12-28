#!/usr/bin/env bash
# Live-testing entry point used by .github/workflows/v2ray-live-test.yml.
set -u
cd "$(dirname "$0")"

mkdir -p out
echo "=== checking ALL 6 sites (google, youtube, telegram, gemini, tiktok, instagram) — FAST configs only ==="
SOURCES="${SOURCES:-radikal-fast,radikal-verified,radikal-iran,caa-iran,mahsafree-mtn,mahsafree-mci}" \
MAX_TEST="${MAX_TEST:-250}" \
WANT="${WANT:-40}" \
MAX_PING_MS="${MAX_PING_MS:-450}" \
TIMEOUT="${TIMEOUT:-5}" \
python3 check_sites.py
