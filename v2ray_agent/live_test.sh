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
SOURCES="${SOURCES:-all}" \
IRAN_MAX="${IRAN_MAX:-1200}" \
TEST_MAX="${TEST_MAX:-350}" \
WANT="${WANT:-80}" \
MAX_PING_MS="${MAX_PING_MS:-1500}" \
MIN_MBPS="${MIN_MBPS:-4}" \
WORKERS="${WORKERS:-12}" \
TIMEOUT="${TIMEOUT:-8}" \
EXCLUDE_TRANSPORTS="${EXCLUDE_TRANSPORTS:-xhttp}" \
IRAN_CHECK="${IRAN_CHECK:-1}" \
python3 check_sites.py
