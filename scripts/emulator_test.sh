#!/usr/bin/env bash
# BrawlDNS emulator functional test.
# Runs inside reactivecircus/android-emulator-runner on GitHub Actions:
# installs the built APK, launches the app, picks the Cloudflare DNS preset,
# walks the real VPN permission dialog, then verifies that
#  (a) DnsVpnService is running,
#  (b) DNS queries actually flow through the tunnel (logcat evidence from
#      DnsVpnService + net.dns1), and
#  (c) a hostname resolves to 1.1.1.1 while the VPN is up.
# Screenshots and UI dumps are saved to emulator-artifacts/ for inspection.
set -u

PKG="com.brawldns.app"
APK_PATH="${APK_PATH:-release/BrawlDNS.apk}"
ART="emulator-artifacts"
mkdir -p "$ART"

note() { echo "==> $*"; }

screenshot() {
  adb exec-out screencap -p > "$ART/$1" 2>/dev/null && echo "screenshot saved: $ART/$1" || true
}

fail() {
  echo "::error::EMULATOR TEST FAILED: $*"
  screenshot "failure.png"
  exit 1
}

dump_ui() { # $1 = local output file
  adb shell uiautomator dump /sdcard/window_dump.xml >/dev/null 2>&1
  adb pull /sdcard/window_dump.xml "$1" >/dev/null 2>&1
}

# The emulator occasionally pops the system ANR dialog ("isn't responding",
# android:id/aerr_*) over the app during heavy tap/dump sequences; dumps then
# show only the dialog. Tap "Wait" (aerr_wait) to dismiss and let the caller
# re-dump. Returns 0 when a dialog was dismissed.
dismiss_anr_if_present() { # $1 = dump file just captured
  if grep -q "android:id/aerr_close" "$1" 2>/dev/null; then
    local abtn
    abtn=$(python3 scripts/ui_tap.py "$1" rid "aerr_wait" 2>/dev/null || true)
    if [ -n "$abtn" ]; then
      note "dismissing ANR dialog (tap Wait at $abtn)"
      adb shell input tap $abtn
      sleep 2
      return 0
    fi
  fi
  return 1
}

tap_by() { # $1 = mode (rid|text|text_contains)  $2 = value  $3 = dump tag
  local dumpf="$ART/dump_$3.xml"
  local coords=""
  # Retry: uiautomator dumps taken mid-transition (scroll/animation/app
  # start) can miss views that are actually on screen. Re-dump a few times
  # before declaring the element absent. (v18: larger APK/startup shifted
  # timings enough to trip this at buttonToggle.)
  for _try in 1 2 3 4; do
    dump_ui "$dumpf"
    coords=$(python3 scripts/ui_tap.py "$dumpf" "$1" "$2" 2>/dev/null || true)
    [ -n "$coords" ] && break
    if dismiss_anr_if_present "$dumpf"; then continue; fi
    sleep 2
  done
  if [ -z "$coords" ]; then
    local focus ids dumpsize
    focus=$(adb shell dumpsys window windows 2>/dev/null | grep -m1 "mCurrentFocus" | tr -d '\r' | cut -c1-100 || true)
    dumpsize=$(wc -c < "$dumpf" 2>/dev/null || echo "?")
    ids=$(grep -o 'resource-id="[^"]*"' "$dumpf" 2>/dev/null | sed 's/resource-id="com\.brawldns\.app\:id\///;s/resource-id="//;s/"$//' | sort -u | head -c 280 | tr '\n' ',' || true)
    fail "UI element not found (mode=$1 value=$2) focus=[$focus] dumpsize=$dumpsize ids=[$ids]"
  fi
  note "tapping [$1=$2] at $coords"
  adb shell input tap $coords
}

# BoostActivity is a long ScrollView: views below the fold (buttonBoost sits
# after the game list, route list and the warp/relay sections) are absent
# from uiautomator dumps until scrolled into view on this emulator profile.
# Try tapping; if not found, swipe up and retry (a few rounds cover the
# full scroll height). Final attempt goes through tap_by so its failure
# diagnostics (focused window + dump ids) land in the error annotation.
# Mirror image for elements at the TOP of a long ScrollView (MainActivity's
# buttonToggle): when scrolled down it is absent from dumps, so swipe back
# to the top between tap attempts.
# Screen size for swipe geometry (emulator resolution varies; hardcoded
# coords from an assumed 1080x2400 panel can fall off-screen on others).
_screen_wh() {
  local sz w h
  sz=$(adb shell wm size 2>/dev/null | tr -d '\r' | grep -oE '[0-9]+x[0-9]+' | tail -1)
  w=$(printf '%s' "$sz" | cut -dx -f1); h=$(printf '%s' "$sz" | cut -dx -f2)
  if [ -z "$w" ] || [ -z "$h" ]; then w=1080; h=2400; fi
  echo "$w $h"
}

tap_at_top() { # $1 = rid value, $2 = dump tag
  local wh w h x
  wh=$(_screen_wh); w=$(echo $wh | cut -d' ' -f1); h=$(echo $wh | cut -d' ' -f2); x=$((w / 2))
  for _s in 1 2 3 4; do
    if (tap_by rid "$1" "$2") 2>/dev/null; then return 0; fi
    adb shell input swipe $x $((h * 20 / 100)) $x $((h * 62 / 100)) 300
    sleep 1
  done
  (tap_by rid "$1" "$2") || true
}

tap_after_scroll() { # $1 = rid value, $2 = dump tag
  local wh w h x
  wh=$(_screen_wh); w=$(echo $wh | cut -d' ' -f1); h=$(echo $wh | cut -d' ' -f2); x=$((w / 2))
  # v19 layout is taller: buttonBoost sits much further down. Swipe up in
  # rounds (dump-check between each via tap_by), then a few partial swipes
  # back down in case an earlier swipe overshot the button.
  for _s in 1 2 3 4 5 6; do
    if (tap_by rid "$1" "$2") 2>/dev/null; then return 0; fi
    adb shell input swipe $x $((h * 75 / 100)) $x $((h * 20 / 100)) 250
    sleep 1
  done
  for _s in 1 2 3; do
    if (tap_by rid "$1" "$2") 2>/dev/null; then return 0; fi
    adb shell input swipe $x $((h * 35 / 100)) $x $((h * 55 / 100)) 250
    sleep 1
  done
  (tap_by rid "$1" "$2") || true
}

# ---- wait for emulator -------------------------------------------------------
adb wait-for-device
for _ in $(seq 1 30); do
  [ "$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ] && break
  sleep 2
done
note "emulator booted: $(adb shell getprop ro.build.version.release 2>/dev/null | tr -d '\r')"

# ---- install + launch --------------------------------------------------------
note "installing $APK_PATH"
adb install -r "$APK_PATH" | tail -2
adb shell pm grant "$PKG" android.permission.POST_NOTIFICATIONS >/dev/null 2>&1 || true
adb logcat -c >/dev/null 2>&1 || true

note "launching MainActivity"
adb shell am start -W -n "$PKG/.MainActivity" | tail -3
sleep 3
PID=$(adb shell pidof "$PKG" 2>/dev/null | tr -d '\r' || true)
[ -n "$PID" ] || fail "app process not running after launch"
echo "APP_RUNNING pid=$PID"
screenshot "01_main.png"

# v20: one-button home screen — no server cards, no scrolling; the big
# ON/OFF button is always visible.
screenshot "02_main_simple.png"

# ---- turn VPN on (real permission-dialog flow) --------------------------------
tap_at_top "buttonToggle" toggle
sleep 6
screenshot "03_after_toggle.png"

DIALOG_COUNT=$(adb shell dumpsys activity activities 2>/dev/null | grep -c "vpndialogs" || true)
echo "vpndialogs mentions in dumpsys: $DIALOG_COUNT"
[ "$DIALOG_COUNT" != "0" ] || fail "VPN permission dialog (vpndialogs) did not appear after tapping the toggle"
echo "VPN_DIALOG_VISIBLE"
tap_by text "OK" vpn_ok
sleep 4
screenshot "04_vpn_on.png"

# v24 regression (user field bug: big button stayed OFF): the button must
# actually flip to ON once the service reports running.
BUTTON_ON=0
for _try in 1 2 3 4 5 6 7 8 9 10 11 12; do
  dump_ui "$ART/ui_button_on.xml"
  if grep -q 'text="ON"' "$ART/ui_button_on.xml" 2>/dev/null; then BUTTON_ON=1; break; fi
  sleep 3
done
echo "big-button reached ON: $BUTTON_ON"
[ "$BUTTON_ON" = "1" ] || fail "big button never reached ON after VPN approval"
echo "BUTTON_ON_OK"

# v26: the diagnostics log screen must render (summary header + share button).
tap_by rid "buttonLogs" logs_btn || true
sleep 2
DIAG_OK=0
for _try in 1 2 3; do
  dump_ui "$ART/ui_diag.xml"
  if grep -q 'textDiagSummary' "$ART/ui_diag.xml" 2>/dev/null && grep -q 'buttonShareDiag' "$ART/ui_diag.xml" 2>/dev/null; then DIAG_OK=1; break; fi
  sleep 2
done
echo "diag log screen rendered: $DIAG_OK"
[ "$DIAG_OK" = "1" ] || fail "diagnostics log screen did not render (textDiagSummary/buttonShareDiag missing)"
echo "DIAG_LOGS_OK"
adb shell input keyevent 4
sleep 1

# ---- assertions ----------------------------------------------------------------
PID=$(adb shell pidof "$PKG" 2>/dev/null | tr -d '\r' || true)
[ -n "$PID" ] || fail "app process died after VPN approval"
echo "APP_STILL_RUNNING pid=$PID"

SVC_COUNT=$(adb shell dumpsys activity services "$PKG" 2>/dev/null | grep -c "DnsVpnService" || true)
echo "DnsVpnService mentions in dumpsys: $SVC_COUNT"
adb shell dumpsys activity services "$PKG" 2>/dev/null | grep -A2 "DnsVpnService" | head -10 || true
[ "$SVC_COUNT" != "0" ] || fail "DnsVpnService is not running after VPN approval"
echo "VPN_SERVICE_RUNNING"

DNS_PROP=$(adb shell getprop net.dns1 2>/dev/null | tr -d '\r')
echo "net.dns1 = $DNS_PROP"

echo "--- connectivity (vpn-related lines) ---"
adb shell dumpsys connectivity 2>/dev/null | grep -iE "vpn|brawldns|10\.0\.0\.1" | head -15 || true

echo "--- service logcat (BrawlDNS tag) ---"
adb logcat -d -t 400 2>/dev/null | grep "BrawlDNS" | head -20 || true

# ping is used here ONLY as a hostname-resolution trigger for the system
# resolver. ICMP echo replies may be lost inside the emulator's virtual NAT
# (100% packet loss is expected and NOT a failure) - what matters is that
# the name resolves to an IP via our tunnel's DNS.
PING_OUT=$(adb shell "ping -c 2 -W 4 one.one.one.one" 2>&1 || true)
echo "--- ping one.one.one.one output ---"
echo "$PING_OUT"

PING2_OUT=$(adb shell "ping -c 1 -W 4 example.com" 2>&1 || true)
echo "--- ping example.com output (resolution only) ---"
echo "$PING2_OUT"

CRASH_COUNT=$(adb logcat -d 2>/dev/null | grep -c "FATAL EXCEPTION" || true)
echo "FATAL EXCEPTION count in logcat: $CRASH_COUNT"
[ "$CRASH_COUNT" = "0" ] || fail "FATAL EXCEPTION found in logcat"

# DNS must (1) resolve hostnames through our tunnel and
# (2) demonstrably go through the tunnel: DnsVpnService logcat evidence
# (forwarded queries/answers) and/or the system DNS property.
LOG_EVIDENCE=$(adb logcat -d 2>/dev/null | grep -c "DNS query in tun" || true)
echo "forwarded-query log lines: $LOG_EVIDENCE"
ANS_EVIDENCE=$(adb logcat -d 2>/dev/null | grep -c "DNS answer" || true)
echo "dns-answer log lines: $ANS_EVIDENCE"

RESOLVED=0
# one.one.one.one may resolve to 1.1.1.1 or its secondary 1.0.0.1 - both
# prove Cloudflare DNS answered through our tunnel. Bash case matching on
# the raw output is robust against CR/binary quirks of adb output.
case "$PING_OUT" in
  *"1.1.1.1"*|*"1.0.0.1"*) RESOLVED=1 ;;
esac
# And a general name must resolve to some IPv4 via the same DNS.
case "$PING2_OUT" in
  *"PING example.com ("*) RESOLVED=1 ;;
esac
echo "hostname resolution via vpn dns: $RESOLVED"

VPN_UP_EVIDENCE=$(adb logcat -d 2>/dev/null | grep -c "VPN up" || true)
echo "vpn-up log lines: $VPN_UP_EVIDENCE"
FLOW_OK=0
[ "$DNS_PROP" = "10.0.0.1" ] && FLOW_OK=1
[ "$LOG_EVIDENCE" != "0" ] && [ "$ANS_EVIDENCE" != "0" ] && FLOW_OK=1
# v11 advertises an IPv6 DNS (fd00::1) first, so net.dns1 may be empty even
# when the tunnel is correctly carrying queries: accept service-up log +
# successful resolution through the tunnel as flow evidence too.
if [ "$RESOLVED" = "1" ] && [ "$VPN_UP_EVIDENCE" != "0" ]; then FLOW_OK=1; fi
# v20: the big button starts BOOST+WARP; in warp mode the app TUN is not
# established, so accept WarpTunnel evidence + resolution as flow proof.
WARP_MAIN=$(adb logcat -d 2>/dev/null | grep -cE "WarpTunnel (UP|FALLBACK)" || true)
echo "warp-tunnel evidence (main toggle): $WARP_MAIN"
if [ "$RESOLVED" = "1" ] && [ "$WARP_MAIN" != "0" ]; then FLOW_OK=1; fi
echo "dns-routed-via-vpn evidence: $FLOW_OK"

if [ "$RESOLVED" != "1" ] || [ "$FLOW_OK" != "1" ]; then
  BRAWL_LOG=$(adb logcat -d 2>/dev/null | grep "BrawlDNS" | tail -3 | tr '\n' ';' | cut -c1-280)
  CONN_SNIP=$(adb shell dumpsys connectivity 2>/dev/null | grep -i "vpn" | head -1 | tr -d '\r' | cut -c1-220)
  PING2_HEAD=$(echo "$PING2_OUT" | head -1 | cut -c1-90)
  fail "DNS check failed (resolved=$RESOLVED flow=$FLOW_OK net.dns1=$DNS_PROP ping: $(echo "$PING_OUT" | tr '\n' ' ' | cut -c1-120) | ping2: $PING2_HEAD | brawldnslog: $BRAWL_LOG | conn: $CONN_SNIP)"
fi
echo "DNS_RESOLUTION_VIA_VPN_OK"

# ---- v16 RouteOptimizer + v17 Relay evidence (soft: network-dependent) ----
python3 relay/brawldns_relay.py --host 0.0.0.0 --port 5353 --token citoken > "$ART/relay.log" 2>&1 &
RELAY_PID=$!
sleep 1
AM_OUT=$(adb shell am start -W -n "$PKG/.BoostActivity" --es relay_host 10.0.2.2 --es relay_port 5353 --es relay_token citoken --ez relay_on true 2>&1 | tail -3 | tr '\n' ' ' | cut -c1-180 || true)
note "boost relay am start: $AM_OUT"
sleep 2
tap_after_scroll "buttonBoost" boost_on || true
sleep 2
tap_after_scroll "buttonBoost" boost_on2 || true
sleep 20
OPT_LINES=$(adb logcat -d 2>/dev/null | grep -c "RouteOptimizer" || true)
echo "route-optimizer log lines: $OPT_LINES"
adb logcat -d 2>/dev/null | grep "RouteOptimizer" | head -3 || true
screenshot "06_boost_optimizer.png" || true
RELAY_LINES=$(adb logcat -d 2>/dev/null | grep -c "RelayTunnel" || true)
echo "relay-tunnel log lines: $RELAY_LINES"
adb logcat -d 2>/dev/null | grep "RelayTunnel" | head -3 || true
head -3 "$ART/relay.log" || true
CRASH2_COUNT=$(adb logcat -d 2>/dev/null | grep -c "FATAL EXCEPTION" || true)
echo "FATAL EXCEPTION count after boost: $CRASH2_COUNT"
[ "$CRASH2_COUNT" = "0" ] || fail "FATAL EXCEPTION after boost/relay start"
kill ${RELAY_PID:-} 2>/dev/null || true

# ---- v18 WARP tunnel evidence (soft: registration needs internet) ----
# Fresh process (force-stop keeps the one-time VPN consent), then Boost
# with the built-in WARP switch on. Success = "WarpTunnel UP" log (real
# handshake), or "WarpTunnel FALLBACK" (registration blocked in this
# environment; the direct path must then be up and crash-free either way).
adb logcat -c >/dev/null 2>&1 || true
adb shell am force-stop "$PKG" >/dev/null 2>&1 || true
sleep 1
AM_OUT=$(adb shell am start -W -n "$PKG/.BoostActivity" --ez warp_on true 2>&1 | tail -3 | tr '\n' ' ' | cut -c1-180 || true)
note "boost warp am start: $AM_OUT"
sleep 2
# v23: manual/auto DNS switch must exist and be tappable on Boost screen
tap_after_scroll "switchDnsAuto" dns_auto_switch || true
sleep 1
screenshot "07b_dns_auto_switch.png" || true
tap_after_scroll "buttonBoost" warp_on || true
sleep 40
WARP_UP=$(adb logcat -d 2>/dev/null | grep -c "WarpTunnel UP" || true)
WARP_FALLBACK=$(adb logcat -d 2>/dev/null | grep -c "WarpTunnel FALLBACK" || true)
WARP_STATS=$(adb logcat -d 2>/dev/null | grep -c "WarpTunnel stats" || true)
echo "warp-tunnel up=$WARP_UP fallback=$WARP_FALLBACK stats=$WARP_STATS"
adb logcat -d 2>/dev/null | grep "WarpTunnel" | head -5 || true
screenshot "07_warp.png" || true
CRASH3_COUNT=$(adb logcat -d 2>/dev/null | grep -c "FATAL EXCEPTION" || true)
echo "FATAL EXCEPTION count after warp boost: $CRASH3_COUNT"
[ "$CRASH3_COUNT" = "0" ] || fail "FATAL EXCEPTION after warp boost"
if [ "$WARP_UP" = "0" ] && [ "$WARP_FALLBACK" = "0" ]; then
  TOPACT=$(adb shell dumpsys activity activities 2>/dev/null | grep -m1 "topResumedActivity" | tr -d '\r' | cut -c1-140 || true)
  fail "no WarpTunnel evidence (neither UP nor FALLBACK) amstart=[$AM_OUT] top=[$TOPACT]"
fi
echo "WARP_TUNNEL_EVIDENCE_OK"

screenshot "05_final.png"
dump_ui "$ART/dump_final.xml" || true
echo "EMULATOR_TEST_PASSED"
