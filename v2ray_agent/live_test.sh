#!/usr/bin/env bash
# Live-testing entry point used by .github/workflows/v2ray-live-test.yml.
#
# Phase 1  TCP reachability from nodes inside Iran (check-host.net IR nodes)
# Phase 2  functional test of the Iran-reachable survivors: real content from
#          Google, YouTube, Telegram, Gemini, TikTok and Instagram, a
#          non-Iranian exit IP, and measured throughput (general + Telegram CDN)
# Phase 3  publish the survivors, ranked by Iranian RTT and real speed
set -u
cd "$(dirname "$0")"

mkdir -p out
echo "=== Iran-first live test: IR reachability -> real content -> throughput ==="
SOURCES="${SOURCES:-penvpn-top,radikal-iran,caa-iran,mahsafree-mtn,mahsafree-mci,configfree-web,radikal-fast,radikal-verified,penvpn-all}" \
IRAN_MAX="${IRAN_MAX:-400}" \
TEST_MAX="${TEST_MAX:-90}" \
WANT="${WANT:-40}" \
MAX_PING_MS="${MAX_PING_MS:-1500}" \
MIN_MBPS="${MIN_MBPS:-0.2}" \
WORKERS="${WORKERS:-8}" \
TIMEOUT="${TIMEOUT:-8}" \
EXCLUDE_TRANSPORTS="${EXCLUDE_TRANSPORTS:-xhttp}" \
IRAN_CHECK="${IRAN_CHECK:-1}" \
python3 check_sites.py
