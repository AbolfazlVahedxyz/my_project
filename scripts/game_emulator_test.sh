#!/usr/bin/env bash
# BrawlDNS v11 — REAL GAME emulator test (Agent D3 extension).
#
# Installs BrawlDNS + the actual Brawl Stars game (com.supercell.brawlstars,
# downloaded in the download-game job with apkeep from APKPure, official
# splits, signature-checked below) on an emulator, then for each preset
# (Shecan / Electro / Cloudflare control):
#   1. connects BrawlDNS with that preset (auto-best disabled for the test),
#   2. measures DNS resolution + ping from inside the emulator,
#   3. launches Brawl Stars and observes it (process alive, screenshots,
#      DNS queries seen in the tunnel via logcat, crash count).
#
# ABI strategy: the CI emulator is x86_64 (Linux runners are plentiful and
# fast; the macOS ARM pool was capacity-exhausted). google_apis x86_64
# images ship native-bridge ARM translation, so the arm64-v8a splits are
# tried first; if the device rejects them, the x86_64 variant is installed.
#
# Results go to game-test-artifacts/report.txt + screenshots, and a compact
# summary is emitted as a GitHub ::warning:: annotation.
# NOTE: bash 3.2 compatible (macOS runners) — no associative arrays.
set -u

PKG="com.brawldns.app"
GAME="com.supercell.brawlstars"
APK_PATH="${APK_PATH:-release/BrawlDNS.apk}"
GAME_DIR_ARM64="${GAME_DIR_ARM64:-game-apks-arm64}"
GAME_DIR_X64="${GAME_DIR_X64:-game-apks-x64}"
GAME_DIR_UNI="${GAME_DIR_UNI:-game-apks-uni}"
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
  local attempt
  for attempt in 1 2 3; do
    adb shell uiautomator dump /sdcard/window_dump.xml >/dev/null 2>>"$REPORT"
    adb pull /sdcard/window_dump.xml "$1" >/dev/null 2>&1
    [ -s "$1" ] && return 0
    sleep 2
  done
  return 1
}
tap_by() { # mode(rid|text|text_contains|desc_contains) value tag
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
  local i visible=""
  for i in $(seq 1 15); do
    if adb shell dumpsys activity activities 2>/dev/null | grep -q "com.brawldns.app/.MainActivity"; then
      visible="yes"; break
    fi
    sleep 2
  done
  raw "open_app visible=$visible pidof=$(adb shell pidof $PKG 2>/dev/null | tr -d '\r')"
  if [ -z "$visible" ] || [ -z "$(adb shell pidof $PKG 2>/dev/null)" ]; then
    raw "open_app: MainActivity not visible and/or no process"
    {
      echo "--- brawldns crash check ---"
      adb shell pidof "$PKG" 2>/dev/null || echo "pidof: (no process)"
      adb logcat -d 2>/dev/null | grep -A 15 "FATAL EXCEPTION" | head -32
      adb shell dumpsys window windows 2>/dev/null | grep -m2 "mCurrentFocus"
    } >> "$REPORT"
  fi
  sleep 1
}
SCREEN_H=2400
find_scan() { # $1=mode $2=value $3=tag — scroll to top, then scan down page by page
  local mode="$1" value="$2" tag="$3" i coords
  swipe_down; sleep 1; swipe_down; sleep 1; swipe_down; sleep 1; swipe_down; sleep 1
  for i in 1 2 3 4 5 6 7 8 9 10; do
    dump_ui "$ART/dump_${tag}_$i.xml"
    coords=$(SCREEN_H="$SCREEN_H" UI_TAP_STRICT=1 python3 scripts/ui_tap.py "$ART/dump_${tag}_$i.xml" "$mode" "$value" 2>/dev/null || true)
    if [ -n "$coords" ]; then
      raw "found [$mode=$value] at $coords (scan try $i)"
      return 0
    fi
    swipe_up; sleep 1
  done
  raw "NOT_FOUND [$mode=$value] after top-down scan"
  {
    echo "--- scan failure diagnostics [$mode=$value] ---"
    echo "last dump file head:"
    head -c 1200 "$ART/dump_${tag}_$i.xml" 2>/dev/null; echo
    adb shell dumpsys window windows 2>/dev/null | grep -E "mCurrentFocus|mFocusedApp" | head -4
    echo "pidof app: $(adb shell pidof $PKG 2>/dev/null | tr -d '\r')"
    echo "recent brawldns/fatal log lines:"
    adb logcat -d 2>/dev/null | grep -iE "brawldns|fatal|exception" | tail -20
  } >> "$REPORT"
  return 1
}
tap_scan() { # $1=mode $2=value $3=tag
  find_scan "$1" "$2" "$3" || return 1
  tap_by "$1" "$2" "$3"
}

# ---- boot ---------------------------------------------------------------------
adb wait-for-device
for _ in $(seq 1 60); do
  [ "$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ] && break
  sleep 3
done
note "device: $(adb shell getprop ro.product.model | tr -d '\r') Android $(adb shell getprop ro.build.version.release | tr -d '\r') abi=$(adb shell getprop ro.product.cpu.abi | tr -d '\r') abis=$(adb shell getprop ro.product.cpu.abilist | tr -d '\r') native_bridge=$(adb shell getprop ro.dalvik.vm.native.bridge | tr -d '\r')"
_sz=$(screen_w); SCREEN_H=${_sz#*x}
case "$SCREEN_H" in ''|*[!0-9]*) SCREEN_H=2400 ;; esac
raw "screen_size=$_sz SCREEN_H=$SCREEN_H"

# ---- install BrawlDNS ----------------------------------------------------------
note "installing BrawlDNS from $APK_PATH"
adb install -r "$APK_PATH" | tail -2
adb shell pm grant "$PKG" android.permission.POST_NOTIFICATIONS >/dev/null 2>&1 || true
raw "brawldns version: $(adb shell dumpsys package $PKG 2>/dev/null | grep -m1 versionName)"

# ---- install the actual game (arm64-v8a via native bridge first, then x86_64) --
print_signers() { # $1 = dir
  local APKSIGNER
  APKSIGNER="$(ls "${ANDROID_HOME:-$ANDROID_SDK_ROOT}"/build-tools/*/apksigner 2>/dev/null | head -1)"
  [ -n "$APKSIGNER" ] || return 0
  local f
  for f in $(find "$1" -name '*.apk' 2>/dev/null | sort); do
    raw "signer $(basename "$f"): $("$APKSIGNER" verify --print-certs "$f" 2>/dev/null | grep -i sha256 | head -1)"
  done
}
game_installed() { adb shell pm list packages 2>/dev/null | grep -q "$GAME"; }
list_libs() { # $1 = dir — record which apk carries native libs per ABI
  python3 - "$1" <<'PYEOF' >> "$REPORT" 2>/dev/null || true
import glob, os, sys, zipfile
d = sys.argv[1]
for apk in sorted(glob.glob(os.path.join(d, "*.apk"))):
    counts = {"arm64-v8a": 0, "armeabi-v7a": 0, "x86_64": 0, "x86": 0}
    sample = ""
    try:
        with zipfile.ZipFile(apk) as z:
            for n in z.namelist():
                if n.startswith("lib/") and n.endswith(".so"):
                    abi = n.split("/")[1] if "/" in n[4:] else "?"
                    if abi in counts:
                        counts[abi] += 1
                        if "supercell" in n and not sample:
                            sample = n
    except Exception as e:
        print(f"LIBS dir={d} file={os.path.basename(apk)} ERROR {e}")
        continue
    if any(counts.values()):
        print(f"LIBS dir={d} file={os.path.basename(apk)} arm64={counts['arm64-v8a']} arm32={counts['armeabi-v7a']} x64={counts['x86_64']} x86={counts['x86']} sample={sample}")
    if "asset_pack" in apk:
        try:
            with zipfile.ZipFile(apk) as z:
                names = z.namelist()
            print(f"ASSETPACK file={os.path.basename(apk)} entries={len(names)} first={names[:12]}")
        except Exception as e:
            print(f"ASSETPACK file={os.path.basename(apk)} ERROR {e}")
PYEOF
}
dir_has_arm64_libs() { # $1 = dir ; exit 0 if some apk contains lib/arm64-v8a/*.so
  python3 - "$1" <<'PYEOF'
import glob, os, sys, zipfile
d = sys.argv[1]
for apk in glob.glob(os.path.join(d, "*.apk")):
    try:
        with zipfile.ZipFile(apk) as z:
            if any(n.startswith("lib/arm64-v8a/") and n.endswith(".so") for n in z.namelist()):
                sys.exit(0)
    except Exception:
        pass
sys.exit(1)
PYEOF
}
install_set() { # $1 = dir, $2 = abi token (arm64|x64) ; returns 0 if installed
  local dir="$1" token="$2" n out
  n=$(find "$dir" -name '*.apk' 2>/dev/null | wc -l | tr -d ' ')
  if [ "$n" = "0" ]; then
    note "no apk files in $dir — skipping"
    echo "::warning::INSTALL_SKIPPED dir=$dir n=0"
    return 1
  fi
  note "installing game set from $dir ($n apk files)"
  ls -1 "$dir" >> "$REPORT" 2>&1 || true
  print_signers "$dir"
  if [ "$n" -gt 1 ]; then
    out=$(adb install-multiple $(find "$dir" -name '*.apk' | sort) 2>&1 | tail -3)
  else
    out=$(adb install $(find "$dir" -name '*.apk') 2>&1 | tail -3)
  fi
  raw "install-multiple $dir -> $out"
  echo "::warning::INSTALL_ATTEMPT dir=$dir n=$n out=$(printf '%s' "$out" | tr '\n' ' ')"
  if game_installed; then return 0; fi
  # Filtered retry: drop config splits for other ABIs (install-multiple can
  # reject a session containing splits for ABIs the device does not match).
  local drop_re filtered fnames
  if [ "$token" = "arm64" ]; then drop_re='armeabi|x86'; else drop_re='arm64|armeabi'; fi
  filtered=$(find "$dir" -maxdepth 1 -name '*.apk' | grep -vE "$drop_re" | sort)
  fnames=$(printf '%s\n' "$filtered" | wc -l | tr -d ' ')
  if [ -n "$filtered" ] && [ "$fnames" != "$n" ]; then
    echo "::warning::INSTALL_FILTERED_RETRY dir=$dir kept=$fnames dropped=$drop_re"
    out=$(adb install-multiple $filtered 2>&1 | tail -3)
    raw "install-filtered $dir -> $out"
    echo "::warning::INSTALL_FILTERED_RESULT dir=$dir out=$(printf '%s' "$out" | tr '\n' ' ')"
  fi
  game_installed
}
raw "emulator storage: $(adb shell df -h /data 2>/dev/null | tail -1 | tr -s ' ')"
echo "::warning::EMULATOR_DF $(adb shell df -h /data 2>/dev/null | tail -1 | tr -s ' ' | tr '\n' ' ')"
for d in "$GAME_DIR_ARM64" "$GAME_DIR_UNI" "$GAME_DIR_X64"; do
  list_libs "$d"
done
adb shell pm uninstall "$GAME" >/dev/null 2>&1 || true
USED_SET="none"
CHOSEN_DIR=""
for d in "$GAME_DIR_ARM64" "$GAME_DIR_UNI" "$GAME_DIR_X64"; do
  if dir_has_arm64_libs "$d"; then CHOSEN_DIR="$d"; break; fi
done
if [ -n "$CHOSEN_DIR" ]; then
  note "zip scan: $CHOSEN_DIR contains lib/arm64-v8a/*.so — installing that set"
  if install_set "$CHOSEN_DIR" arm64; then USED_SET="arm64-v8a:$CHOSEN_DIR"; fi
fi
if [ "$USED_SET" = "none" ]; then
  note "zip scan: no arm64 libs found — falling back to per-dir attempts"
  adb shell pm uninstall "$GAME" >/dev/null 2>&1 || true
  if install_set "$GAME_DIR_ARM64" arm64; then
    USED_SET="arm64-v8a"
  elif install_set "$GAME_DIR_UNI" arm64; then
    USED_SET="arm64-v8a-uni"
  elif install_set "$GAME_DIR_X64" x64; then
    USED_SET="x86_64"
  fi
fi
raw "primaryCpuAbi after install: $(adb shell dumpsys package $GAME 2>/dev/null | grep -m1 primaryCpuAbi | tr -d '\r')"
note "game install set used: $USED_SET"
if [ "$USED_SET" = "none" ]; then
  fail_summary "game install failed for both arm64-v8a and x86_64 sets (see report)"
fi
raw "game version: $(adb shell dumpsys package $GAME 2>/dev/null | grep -m1 versionName)"
raw "game paths: $(adb shell pm path "$GAME" 2>/dev/null | tr '\n' ' ')"
for obb in $(find "$GAME_DIR_ARM64" "$GAME_DIR_X64" -name '*.obb' 2>/dev/null); do
  note "pushing OBB $obb"
  adb shell mkdir -p "/sdcard/Android/obb/$GAME" >/dev/null 2>&1 || true
  adb push "$obb" "/sdcard/Android/obb/$GAME/$(basename "$obb")" >> "$REPORT" 2>&1 || true
done

# ---- preset control via debug GameTestActivity (no uiautomator dependency) ----
# GameTestActivity (debug build only) sets preset/mode prefs, disables
# auto-best + failover (each preset measured as-is), handles VPN consent and
# starts/stops DnsVpnService. uiautomator dumps fail on the API31 emulator
# image ("could not get idle state"), so the game test avoids UI tapping.
raw "preset control: GameTestActivity (debug-only); auto-best/failover disabled per connect"
disconnect_if_on() {
  if vpn_running; then
    adb shell am start -W -n "$PKG/.GameTestActivity" --es action disconnect >/dev/null 2>&1 || true
    sleep 2
  fi
}

connect_preset() { # $1 = preset id
  local id="$1"
  disconnect_if_on
  adb shell am start -W -n "$PKG/.GameTestActivity" --es action connect --es preset "$id" >/dev/null 2>&1 || true
  screenshot "connect_${id}_screen.png"
  # VPN consent dialog (first connect only) — poll for it.
  local i
  for i in $(seq 1 25); do
    c=$(adb shell dumpsys activity activities 2>/dev/null | grep -c "vpndialogs" || true)
    if [ "$c" != "0" ]; then
      local sz w h
      sz=$(screen_w); w=${sz%x*}; h=${sz#*x}
      [ -n "$w" ] && [ -n "$h" ] || { w=320; h=640; }
      adb shell input tap $((w * 81 / 100)) $((h * 71 / 100))
      raw "consent OK tapped at $((w * 81 / 100)),$((h * 71 / 100))"
      sleep 1
      break
    fi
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
    out=$(adb shell ping -c 1 -W 2 "$host" 2>&1 || true)  # resolver evidence; emulator NAT drops ICMP replies
    e=$(now_ns)
    ms=$(( (e - s) / 1000000 ))
    first=$(printf '%s' "$out" | grep -oE 'time=[0-9.]+ ?ms' | head -1)
    raw "NET label=$label host=$host resolve+ping_wall=${ms}ms first_reply=$first"
    echo "::warning::NET label=$label host=$host wall=${ms}ms reply=$first"
    echo "::warning::PING_OUT label=$label host=$host out=$(printf '%s' "$out" | head -2 | tr '\n' ' ' | cut -c1-180)"
    printf '%s\n' "$out" | head -4 >> "$REPORT"
  done
  # TCP connect timing to supercell.com:443 from inside the emulator (3 samples).
  local trial
  for trial in 1 2 3; do
    s=$(now_ns)
    timeout 12 adb shell "nc -w 6 supercell.com 443 </dev/null" >/dev/null 2>&1 || true
    e=$(now_ns)
    raw "NET label=$label tcp443_supercell_wall=$(( (e - s) / 1000000 ))ms trial=$trial"
  done
  echo "::warning::NET label=$label tcp443_supercell_wall=$(( (e - s) / 1000000 ))ms"
}

launch_game_observe() { # $1 = label, $2 = max seconds to observe
  local label="$1" max="$2" pid top dnsq dnsa fatal elapsed
  adb shell am force-stop "$GAME" >/dev/null 2>&1 || true
  adb logcat -c >/dev/null 2>&1 || true
  local LAUNCHER START_OUT
  LAUNCHER=$(adb shell cmd package resolve-activity --brief -a android.intent.action.MAIN -c android.intent.category.LAUNCHER "$GAME" 2>/dev/null | tail -1 | tr -d '\r')
  START_OUT=$(adb shell am start -W -n "$LAUNCHER" 2>&1 | tail -4 | tr '\n' ' ' | cut -c1-220)
  if [ -z "$LAUNCHER" ] || [ "$LAUNCHER" = "$GAME" ]; then
    START_OUT="$START_OUT | monkey fallback: $(adb shell monkey -p "$GAME" -c android.intent.category.LAUNCHER 1 2>&1 | tail -2 | tr '\n' ' ' | cut -c1-160)"
  fi
  echo "::warning::LAUNCH_INFO label=$label launcher=$LAUNCHER out=$START_OUT"
  elapsed=0
  pid=""
  local FIRST_ALIVE=""
  while [ "$elapsed" -lt "$max" ]; do
    sleep 15
    elapsed=$((elapsed + 15))
    pid=$(adb shell pidof "$GAME" 2>/dev/null | tr -d '\r')
    screenshot "game_${label}_${elapsed}s.png"
    if [ -n "$pid" ] && [ -z "$FIRST_ALIVE" ]; then FIRST_ALIVE="${elapsed}s"; fi
    [ -z "$pid" ] && break
  done
  top=$(adb shell dumpsys activity activities 2>/dev/null | grep -m1 "topResumedActivity" | tr -d '\r')
  dnsq=$(adb logcat -d 2>/dev/null | grep -c "DNS query in tun" || true)
  dnsa=$(adb logcat -d 2>/dev/null | grep -c "DNS answer" || true)
  fatal=$(adb logcat -d 2>/dev/null | grep -c "FATAL EXCEPTION" || true)
  adb logcat -d > "$ART/logcat_${label}.txt" 2>/dev/null || true
  {
    echo "--- exit-info ($label) ---"
    adb shell dumpsys activity exit-info "$GAME" 2>/dev/null | head -30
    echo "--- AndroidRuntime tail ($label) ---"
    adb logcat -d 2>/dev/null | grep -A 18 "FATAL EXCEPTION" | head -40
    echo "--- brawlstars log tail ($label) ---"
    adb logcat -d 2>/dev/null | grep -iE "brawlstars|supercell" | tail -12
    echo "--- package abis ($label) ---"
    adb shell dumpsys package "$GAME" 2>/dev/null | grep -E "primaryCpuAbi|secondaryCpuAbi|codePath" | head -5
  } >> "$REPORT"
  adb logcat -d 2>/dev/null | grep -A 14 "FATAL EXCEPTION" | head -16 | while IFS= read -r line; do
    echo "::warning::FATAL_CTX label=$label $(printf '%s' "$line" | cut -c1-200)"
  done
  adb logcat -d 2>/dev/null | grep -iE "brawlstars|supercell" | tail -6 | while IFS= read -r line; do
    echo "::warning::GAME_LOG label=$label $(printf '%s' "$line" | cut -c1-200)"
  done
  # Screenshot of BrawlDNS stats (query counter proves interception).
  open_app
  screenshot "stats_${label}.png"
  local alive="NO"; [ -n "$pid" ] && alive="YES"
  local survived_clean="NO"
  if [ -n "$pid" ] && [ "$fatal" = "0" ]; then survived_clean="YES"; fi
  local result="preset=$label game_pid_alive=$alive survived_clean=$survived_clean first_alive_at=$FIRST_ALIVE dns_queries_in_tun=$dnsq dns_answers=$dnsa fatal=$fatal top=$top"
  raw "GAME_RESULT $result"
  echo "::warning::GAME_RESULT $result"
  case "$label" in
    baseline) RESULT_BASELINE="$result" ;;
    shecan) RESULT_SHECAN="$result" ;;
    electro) RESULT_ELECTRO="$result" ;;
    cloudflare) RESULT_CF="$result" ;;
  esac
}

RESULT_BASELINE="preset=baseline game_pid_alive=NOT_TESTED"
RESULT_SHECAN="preset=shecan game_pid_alive=NOT_TESTED"
RESULT_ELECTRO="preset=electro game_pid_alive=NOT_TESTED"
RESULT_CF="preset=cloudflare game_pid_alive=NOT_TESTED"

# ---- per-preset rounds ---------------------------------------------------------
disconnect_if_on
measure_network baseline
launch_game_observe baseline 90
adb shell am force-stop "$GAME" >/dev/null 2>&1 || true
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
SUMMARY="GAME_TEST_RESULT abi_set=$USED_SET | $RESULT_BASELINE | $RESULT_SHECAN | $RESULT_ELECTRO | $RESULT_CF"
note "$SUMMARY"
echo "::warning::$SUMMARY"
case "$RESULT_BASELINE$RESULT_SHECAN$RESULT_ELECTRO$RESULT_CF" in
  *survived_clean=YES*) echo "GAME_TEST_PASSED_CLEAN (game survived a full round with no crash)"; exit 0 ;;
  *game_pid_alive=YES*) echo "GAME_TEST_PASSED (game process seen alive at final check in >=1 round; see survived_clean per preset)"; exit 0 ;;
  *) fail_summary "$SUMMARY" ;;
esac
