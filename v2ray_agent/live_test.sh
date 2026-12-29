#!/usr/bin/env bash
# Live-testing entry point used by .github/workflows/v2ray-live-test.yml.
#
# Phase 1  TCP reachability from nodes inside Iran (check-host.net IR nodes)
# Phase 2  functional test of the Iran-reachable survivors: real content from
#          Instagram (first), Google, YouTube, Telegram, Gemini and TikTok, a
#          non-Iranian exit IP, and measured throughput (general + Telegram CDN)
#          A server is published only if >= MIN_IRAN_NODES (default 2)
#          Iranian nodes could reach it in phase 1 — unverified configs
#          are never published.
# Phase 3  publish the survivors, ranked by Iranian RTT and real speed
set -u
cd "$(dirname "$0")"

mkdir -p out
echo "=== Iran-first live test: IR reachability -> real content -> throughput ==="
SOURCES="${SOURCES:-penvpn-top,morpheus-iran,radikal-iran,caa-iran,mahsafree-mtn,mahsafree-mci,abol-iran,radikal-fast,radikal-verified,penvpn-all,configfree-web}" \
IRAN_MAX="${IRAN_MAX:-400}" \
TEST_MAX="${TEST_MAX:-150}" \
WANT="${WANT:-40}" \
MAX_PING_MS="${MAX_PING_MS:-1500}" \
MIN_MBPS="${MIN_MBPS:-2}" \
WORKERS="${WORKERS:-8}" \
TIMEOUT="${TIMEOUT:-8}" \
EXCLUDE_TRANSPORTS="${EXCLUDE_TRANSPORTS:-xhttp}" \
IRAN_CHECK="${IRAN_CHECK:-1}" \
MIN_IRAN_NODES="${MIN_IRAN_NODES:-2}" \
python3 check_sites.py
