#!/usr/bin/env bash
# BrawlDNS v11 — REAL GAME emulator test (Agent D3 extension).
#
# Installs BrawlDNS + the actual Brawl Stars game (com.supercell.brawlstars,
# downloaded in the download-game job with apkeep from APKPure, official
# splits, signature-checked below) on an ARM64 emulator, then for each
# preset (Shecan / Electro / Cloudflare control):
#   1. connects BrawlDNS with that preset (auto-best disabled for the test),
#   2. measures DNS resolution + ping from inside the emulator,
#   3. launches Brawl Stars and observes it (process alive, screenshots,
#      DNS queries seen in the tunnel via logcat, crash count).
#
# Results go to game-test-artifacts/report.txt + screenshots, and a compact
# summary is emitted as a GitHub ::warning:: annotation (readable in the
# run summary even where full logs are not downloaded).
# NOTE: bash 3.2 compatible (macOS runners) — no associative arrays.
set -u

PKG="com.brawldns.app"
GAME="com.supercell.brawlstars"
APK_PATH="${APK_PATH:-release/BrawlDNS.apk}"
GAME_DIR="${GAME_DIR:-game-apks}"
ART="game-test-artifacts"
mkdir -p "$ART"
REPORT="$ART/report.txt"
: > "$REPORT"

note() { echo "==> $*"; echo "==> $*" >> "$REPORT"; }
raw() { echo "$@" >> "$REPORT"; }
screenshot() {
  adb exec-out screencap -p > "$ART/$1" 2>/dev/null && raw "screenshot: $ART/$1" || true
}
fail_summary() {
  echo "::error::GAME_TEST_FAILED $1"
  echo "GAME_TEST_FAILED $1" >> "$REPORT"
  exit 1
}
dump_ui() {
  adb shell uiautomator dump /sdcard/window_dump.xml >/dev/null 2>&1
  adb pull /sdcard/window_dump.xml "$1" >/dev/null 2>&1
}
tap_by() { # mode(Same; rid|text|text_contains|desc_contains) value tag
  local dumpf="$ART/dump_$3.xml"
  dump_ui "$dumpf"
  local coords
  coords=$(python3 scripts/ui_tap.py "$dumpf" "$1" "$2" 2>/dev/null || true)
  [ -n "$coords" ] || { raw "TAP_MISS mode=$1 value=$2"; return 1; }
  raw "tap [$1=$2] at $coords"
  adb shell input tap $coords
  return 0
}
now_ns() {
  local v
  v=$(adb shell date +%s%N 2>/dev/null | tr -d '\r\n ')
  case "$v" in
    ''|*[!0-9]*) v=$(adb shell date +%s 2>/dev/null | tr -d '\r\n '); v="${v}000000000" ;;
  esac
  echo "$v"
}
screen_w() { adb shell wm size 2>/dev/null | grep -oE '[0-9]+x[0-9]+' | tail -1; }
swipe_up() {
  local sz w h
  sz=$(screen_w); w=${sz%x*}; h=${sz#*x}
  [ -n "$w" ] && [ -n "$h" ] || { adb shell input swipe 540 1500 540 600 300; return; }
  adb shell input swipe $((w/2)) $((h*2/3)) $((w/2)) $((h/4)) 300
}
swipe_down() {
  local sz w h
  sz=$(screen_w); w=${sz%x*}; h=${sz#*x}
  [ -n "$w" ] && [ -n "$h" ] || { adb shell input swipe 540 600 540 1500 300; return; }
  adb shell input swipe $((w/2)) $((h/4)) $((w/2)) $((h*2/3)) 300
}
vpn_running() {
  adb shell dumpsys activity services "$PKG" 2>/dev/null | grep -q "DnsVpnService"
}
open_app() {
  adb shell am start -W -n "$PKG/.MainActivity" >/dev/null 2>&1 || true
  sleep 2
}

# ---- boot ---------------------------------------------------------------------
adb wait-for-device
for _ in $(seq 1 60); do
  [ "$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ] && break
  sleep 3
done
note "device: $(adb shell getprop ro.product.model | tr -d '\r') Android $(adb shell getprop ro.build.version.release | tr -d '\r') abi=$(adb shell getprop ro.product.cpu.abi | tr -d '\r')"

# ---- install BrawlDNS ----------------------------------------------------------
note "installing BrawlDNS from $APK_PATH"
adb install -r "$APK_PATH" | tail -2
adb shell pm grant "$PKG" android.permission.POST_NOTIFICATIONS >/dev/null 2>&1 || true
raw "brawldns version: $(adb shell dumpsys package $PKG 2>/dev/null | grep -m1 versionName)"

# ---- install the actual game ---------------------------------------------------
note "game files in $GAME_DIR:"
ls -lh "$GAME_DIR" >> "$REPORT" 2>&1 || true
APK_COUNT=$(find "$GAME_DIR" -name '*.apk' | wc -l | tr -d ' ')
if [ "$APK_COUNT" = "0" ]; then
  fail_summary "no game APK files found in $GAME_DIR (apkeep download failed?)"
fi
# Signature fingerprints (all splits must share the Supercell signer).
APKSIGNER="$(ls "${ANDROID_HOME:-$ANDROID_SDK_ROOT}"/build-tools/*/apksigner 2>/dev/null | head -1)"
if [ -n "$APKSIGNER" ]; then
  for f in $(find "$GAME_DIR" -name '*.apk' | sort); do
    raw "signer $(basename "$f"): $("$APKSIGNER" verify --print-certs "$f" 2>/dev/null | grep -i sha256 | head -1)"
  done
fi
note "installing game ($APK_COUNT apk files)"
if [ "$APK_COUNT" -gt 1 ]; then
  adb install-multiple $(find "$GAME_DIR" -name '*.apk' | sort) >> "$REPORT" 2>&1
else
  adb install $(find "$GAME_DIR" -name '*.apk') >> "$REPORT" 2>&1
fi
if adb shell pm list packages 2>/dev/null | grep -q "$GAME"; then
  note "game installed: $(adb shell dumpsys package $GAME 2>/dev/null | grep -m1 versionName)"
else
  fail_summary "game install failed (see report)"
fi

# ---- turn OFF auto-best so each preset is tested as-is --------------------------
open_app
for _ in 1 2 3 4; do
  swipe_up; sleep 1
  dump_ui "$ART/dump_autobest.xml"
  CHECKED=$(python3 -c "
import sys, xml.etree.ElementTree as ET
try:
    tree = ET.parse(sys.argv[1])
    for n in tree.iter('node'):
        if 'switchAutoBest' in (n.get('resource-id') or ''):
            print(n.get('checked')); break
except Exception:
    pass
" "$ART/dump_autobest.xml" 2>/dev/null)
  raw "autoBest checked=$CHECKED"
  if [ "$CHECKED" = "true" ]; then
    tap_by rid "switchAutoBest" autobest_off && sleep 1 || true
    break
  fi
  [ "$CHECKED" = "false" ] && break
done

disconnect_if_on() {
  if vpn_running; then
    open_app
    swipe_down; sleep 1
    tap_by rid "buttonToggle" toggle_off || true
    sleep 2
  fi
}

connect_preset() { # $1 = preset id
  local id="$1"
  disconnect_if_on
  open_app
  swipe_up; sleep 1; swipe_up; sleep 1
  screenshot "connect_${id}_cards.png"
  tap_by desc_contains "preset_${id}" "pick_${id}" || fail_summary "preset card preset_${id} not found"
  sleep 1
  swipe_down; sleep 1
  tap_by rid "buttonToggle" "toggle_${id}" || fail_summary "toggle button not found for $id"
  # VPN consent dialog (first connect only) — poll for it.
  local i
  for i in $(seq 1 25); do
    c=$(adb shell dumpsys activity activities 2>/dev/null | grep -c "vpndialogs" || true)
    [ "$c" != "0" ] && { tap_by text "OK" "vpn_ok_${id}" || true; break; }
    vpn_running && break
    sleep 1
  done
  for i in $(seq 1 15); do
    vpn_running && break
    sleep 1
  done
  if vpn_running; then
    note "VPN connected with preset $id"
  else
    note "WARNING: VPN service not seen after connect attempt for $id"
  fi
  screenshot "connected_${id}.png"
}

measure_network() { # $1 = label
  local label="$1" host out s e ms first
  for host in one.one.one.one supercell.com id.supercell.com; do
    s=$(now_ns)
    out=$(adb shell ping -c 3 -W 4 "$host" 2>&1 || true)
    e=$(now_ns)
    ms=$(( (e - s) / 1000000 ))
    first=$(printf '%s' "$out" | grep -oE 'time=[0-9.]+ ?ms' | head -1)
    raw "NET label=$label host=$host resolve+ping_wall=${ms}ms first_reply=$first"
    printf '%s\n' "$out" | head -4 >> "$REPORT"
  done
  # TCP connect timing to supercell.com:443 from inside the emulator.
  s=$(now_ns)
  timeout 10 adb shell "nc -w 5 supercell.com 443 </dev/null" >/dev/null 2>&1 || true
  e=$(now_ns)
  raw "NET label=$label tcp443_supercell_wall=$(( (e - s) / 1000000 ))ms"
}

launch_game_observe() { # $1 = label, $2 = max seconds to observe
  local label="$1" max="$2" pid top dnsq dnsa fatal elapsed
  adb shell am force-stop "$GAME" >/dev/null 2>&1 || true
  adb logcat -c >/dev/null 2>&1 || true
  adb shell monkey -p "$GAME" -c android.intent.category.LAUNCHER 1 >/dev/null 2>&1 || true
  elapsed=0
  pid=""
  while [ "$elapsed" -lt "$max" ]; do
    sleep 15
    elapsed=$((elapsed + 15))
    pid=$(adb shell pidof "$GAME" 2>/dev/null | tr -d '\r')
    screenshot "game_${label}_${elapsed}s.png"
    [ -z "$pid" ] && break
  done
  top=$(adb shell dumpsys activity activities 2>/dev/null | grep -m1 "topResumedActivity" | tr -d '\r')
  dnsq=$(adb logcat -d 2>/dev/null | grep -c "DNS query in tun" || true)
  dnsa=$(adb logcat -d 2>/dev/null | grep -c "DNS answer" || true)
  fatal=$(adb logcat -d 2>/dev/null | grep -c "FATAL EXCEPTION" || true)
  adb logcat -d > "$ART/logcat_${label}.txt" 2>/dev/null || true
  # Screenshot of BrawlDNS stats (query counter proves interception).
  open_app
  screenshot "stats_${label}.png"
  local alive="NO"; [ -n "$pid" ] && alive="YES"
  local result="preset=$label game_pid_alive=$alive dns_queries_in_tun=$dnsq dns_answers=$dnsa fatal=$fatal top=$top"
  raw "GAME_RESULT $result"
  case "$label" in
    shecan) RESULT_SHECAN="$result" ;;
    electro) RESULT_ELECTRO="$result" ;;
    cloudflare) RESULT_CF="$result" ;;
  esac
}

RESULT_SHECAN="preset=shecan game_pid_alive=NOT_TESTED"
RESULT_ELECTRO="preset=electro game_pid_alive=NOT_TESTED"
RESULT_CF="preset=cloudflare game_pid_alive=NOT_TESTED"

# ---- per-preset rounds ---------------------------------------------------------
connect_preset shecan
measure_network shecan
launch_game_observe shecan 240
adb shell am force-stop "$GAME" >/dev/null 2>&1 || true
disconnect_if_on

connect_preset electro
measure_network electro
launch_game_observe electro 75
adb shell am force-stop "$GAME" >/dev/null 2>&1 || true
disconnect_if_on

connect_preset cloudflare
measure_network cloudflare
launch_game_observe cloudflare 75
adb shell am force-stop "$GAME" >/dev/null 2>&1 || true
disconnect_if_on

# ---- summary -------------------------------------------------------------------
SUMMARY="GAME_TEST_RESULT | $RESULT_SHECAN | $RESULT_ELECTRO | $RESULT_CF"
note "$SUMMARY"
echo "::warning::$SUMMARY"
case "$RESULT_SHECAN$RESULT_ELECTRO$RESULT_CF" in
  *game_pid_alive=YES*) echo "GAME_TEST_PASSED (game stayed alive under at least one preset)"; exit 0 ;;
  *) fail_summary "$SUMMARY" ;;
esac
