#!/usr/bin/env bash
# Live-testing entry point used by .github/workflows/v2ray-live-test.yml.
# Edit the parameters below and push to re-run the live test with new settings.
set -u
cd "$(dirname "$0")"

SOURCES="${SOURCES:-radikal-verified,penvpn-top}"
MAX_TEST="${MAX_TEST:-15}"
PING_MAX="${PING_MAX:-1200}"
ATTEMPTS="${ATTEMPTS:-1}"
TIMEOUT="${TIMEOUT:-5}"

mkdir -p out
echo "params: sources=$SOURCES max_test=$MAX_TEST ping_max=$PING_MAX attempts=$ATTEMPTS timeout=$TIMEOUT"
python3 agent.py --once --download-xray \
  --sources "$SOURCES" \
  --max-test "$MAX_TEST" \
  --ping-max "$PING_MAX" \
  --attempts "$ATTEMPTS" \
  --timeout "$TIMEOUT" \
  --tested-from "GitHub Actions runner (ubuntu-latest)" \
  --out out --email-file out/email.json
