#!/usr/bin/env bash
# Live-testing entry point used by .github/workflows/v2ray-live-test.yml.
set -u
cd "$(dirname "$0")"

mkdir -p out
echo "=== checking ALL 6 sites (google, youtube, telegram, gemini, tiktok, instagram) ==="
SOURCES="${SOURCES:-radikal-iran,caa-iran,mahsafree-mtn,mahsafree-mci,radikal-verified}" \
MAX_TEST="${MAX_TEST:-180}" \
WANT="${WANT:-15}" \
TIMEOUT="${TIMEOUT:-6}" \
python3 check_sites.py
