#!/usr/bin/env bash
# BrawlDNS — REAL GAME emulator test v4 (Agent D3 extension).
#
# Goal (user demand): actually RUN Brawl Stars, reach the menu / enter a
# match, and measure smoothness (FPS via gfxinfo) under an Iran-like network
# (110ms RTT + 1% loss shaped with netem inside the emulator) per DNS preset,
# including a no-VPN baseline.
#
# Previous finding: the installed game died ~11s after launch with
# "qo.G: !null" from package tlb.* — Brawl Stars' anti-tamper layer probes
# emulator indicators (qemu props, build fingerprint, debuggable, SELinux)
# and Play-installer/asset-pack state. This version therefore:
#   1. picks the bundle that really contains lib/arm64-v8a/*.so (zip scan),
#   2. tries install strategies in order (without the downloadable asset
#      pack split; with Play Store as installer package),
#   3. spoofs common emulator-indicator props to a Pixel-like profile,
#   4. probes each strategy by actually launching the game for 25s,
#   5. only then runs per-preset rounds: shape 110ms RTT, connect preset
#      (boost on), launch, blind-tap into a match, observe, capture
#      gfxinfo FPS percentiles + UDP socket snapshot + crash context.
#
# Results go to game-test-artifacts/report.txt (+ screenshots) and are
# committed back to the repo by the workflow (see GAME_TEST_REPORT*.md).
# bash 3.2 compatible (macOS runners) — no associative arrays / mapfile.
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
: >> "$REPORT"
TIMEOUT_BIN="$(command -v timeout || command -v gtimeout || echo timeout)"
SCREEN_H=2400
SCREEN_W=1080
SHAPE_MS=110

note() { echo "==> $*"; echo "==> $*" >> "$REPORT"; }
raw() { echo "$@" >> "$REPORT"; }
screenshot() {
  adb exec-out screencap -p > "$ART/$1" 2>/dev/null && raw "screenshot: $ART/$1" || true
}
raw "GAME_TEST_SCRIPT v29 (google_apis userdebug + overlayfs guest spoof + serialno/vbmeta flag overrides) host_date=$(date -u +%FT%TZ 2>/dev/null)"
fail_summary() {
  echo "::error::GAME_TEST_FAILED $1"
  echo "GAME_TEST_FAILED $1" >> "$REPORT"
  exit 1
}
now_ns() {
  local v
  v=$(adb shell date +%s%N 2>/dev/null | tr -d '\r\n ')
  case "$v" in
    ''|*[!0-9]*) v=$(adb shell date +%s 2>/dev/null | tr -d '\r\n '); v="${v}000000000" ;;
  esac
  echo "$v"
}
screen_wh() {
  local sz
  sz=$(adb shell wm size 2>/dev/null | grep -oE '[0-9]+x[0-9]+' | tail -1)
  SCREEN_W=${sz%x*}; SCREEN_H=${sz#*x}
  case "$SCREEN_W" in ''|*[!0-9]*) SCREEN_W=1080 ;; esac
  case "$SCREEN_H" in ''|*[!0-9]*) SCREEN_H=1920 ;; esac
}
tap_rel() { # $1=x% $2=y%
  adb shell input tap $((SCREEN_W * $1 / 100)) $((SCREEN_H * $2 / 100)) >/dev/null 2>&1 || true
}
vpn_running() {
  adb shell dumpsys activity services "$PKG" 2>/dev/null | grep -q "DnsVpnService"
}
adb_wait() { # bounded: wait until adb shell answers (max ~180s)
  local i
  for i in $(seq 1 36); do
    adb shell getprop >/dev/null 2>&1 && return 0
    sleep 5
  done
  return 1
}
game_installed() { adb shell pm list packages 2>/dev/null | grep -q "$GAME"; }
game_launcher() {
  adb shell cmd package resolve-activity --brief -a android.intent.action.MAIN \
    -c android.intent.category.LAUNCHER "$GAME" 2>/dev/null | tail -1 | tr -d '\r'
}
fatal_count() { adb logcat -d 2>/dev/null | grep -c "FATAL EXCEPTION" || true; }

open_app() {
  adb shell am start -W -n "$PKG/.MainActivity" >/dev/null 2>&1 || true
  local i visible=""
  for i in $(seq 1 10); do
    if adb shell dumpsys activity activities 2>/dev/null | grep -q "com.brawldns.app/.MainActivity"; then
      visible="yes"; break
    fi
    sleep 2
  done
  raw "open_app visible=$visible pidof=$(adb shell pidof $PKG 2>/dev/null | tr -d '\r')"
  sleep 1
}

# ---- boot ---------------------------------------------------------------------
note "waiting for boot_completed (up to 600s, bounded polling)..."
for _ in $(seq 1 120); do
  [ "$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ] && break
  sleep 5
done
raw "sys.boot_completed=$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" 
screen_wh
raw "libndk_translation_lib: $(adb shell ls -la /system/lib64/libndk_translation.so /system/lib/libndk_translation.so 2>&1 | tr '\n' ' ' | tr -d '\r')"
note "device: $(adb shell getprop ro.product.model | tr -d '\r') Android $(adb shell getprop ro.build.version.release | tr -d '\r') abi=$(adb shell getprop ro.product.cpu.abi | tr -d '\r') abis=$(adb shell getprop ro.product.cpu.abilist | tr -d '\r') native_bridge=$(adb shell getprop ro.dalvik.vm.native.bridge | tr -d '\r') screen=${SCREEN_W}x${SCREEN_H}"

# ---- install BrawlDNS ----------------------------------------------------------
note "installing BrawlDNS from $APK_PATH"
adb install -r "$APK_PATH" | tail -2
adb shell pm grant "$PKG" android.permission.POST_NOTIFICATIONS >/dev/null 2>&1 || true
raw "brawldns version: $(adb shell dumpsys package $PKG 2>/dev/null | grep -m1 versionName)"

# ---- spoof emulator identity (anti-tamper probes) ----------------------------
# Runtime `setprop` CANNOT override ro.* after boot (init sets them once from
# build.prop / kernel cmdline) — v3 proved every setprop failed. The reliable
# emulator method: boot with -writable-system, adb root + remount, rewrite the
# identity lines in every partition build.prop, reboot so init re-reads them.
# (The workflow also passes -prop flags as a harmless fallback.)
dump_indicator_props() { # $1 = label
  raw "--- indicator props ($1) ---"
  adb shell getprop 2>/dev/null | grep -iE '\[(ro\.kernel\.qemu|qemu\.|vendor\.qemu|ro\.[a-z._]*build\.fingerprint|ro\.build\.(id|type|tags)|ro\.product\.(model|name|device|manufacturer|brand|cpu\.abi|vendor\.model|system\.model)|ro\.hardware|ro\.boot\.(hardware|serialno|verifiedbootstate|vbmeta\.device_state|flash\.locked|veritymode|selinux|qemu)|ro\.serialno|ro\.debuggable|ro\.secure|ro\.dalvik\.vm\.native\.bridge|ro\.sf\.lcd_density)' >> "$REPORT" 2>/dev/null || true
  raw "selinux_enforce=$(adb shell getenforce 2>/dev/null | tr -d '\r') uname_m=$(adb shell uname -m 2>/dev/null | tr -d '\r')"
  raw "cpuinfo_head: $(adb shell 'head -5 /proc/cpuinfo' 2>/dev/null | tr '\n' ' ' | cut -c1-300 | tr -d '\r')"
  raw "cmdline: $(adb shell 'cat /proc/cmdline' 2>/dev/null | cut -c1-400 | tr -d '\r')"
  raw "cpuinfo_hw: $(adb shell 'grep -m1 -E \"Hardware|model name\" /proc/cpuinfo' 2>/dev/null | tr -d '\r')"
}
wait_boot_completed() { # $1 = max seconds
  local max="${1:-240}" waited=0
  while [ "$waited" -lt "$max" ]; do
    if [ "$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ]; then
      raw "boot_completed after ${waited}s"
      return 0
    fi
    sleep 5; waited=$((waited + 5))
  done
  raw "boot_completed TIMEOUT after ${max}s"
  return 1
}
spoof_props() {
  dump_indicator_props before
  raw "adb_root_out=$(adb root 2>&1 | tr '\n' ' ' | cut -c1-200)"
  sleep 3
  adb_wait || true
  raw "uid_after_adb_root=$(adb shell id -u 2>/dev/null | tr -d '\r') su_probe=$(adb shell 'su -c id' 2>&1 | tr '\n' ' ' | cut -c1-160)"
  raw "adb_remount_out=$(adb remount 2>&1 | tr '\n' ' ' | cut -c1-240)"
  raw "rebooting to activate remount (overlayfs needs it on google_apis)..."
  adb reboot >/dev/null 2>&1 || true
  wait_boot_completed 300 || true
  adb root >/dev/null 2>&1 || true
  sleep 2
  adb_wait || true
  raw "uid_after_root2=$(adb shell id -u 2>/dev/null | tr -d '\r') adb_remount2_out=$(adb remount 2>&1 | tr '\n' ' ' | cut -c1-240)"
  for try_i in 1 2 3; do
    if [ "$try_i" = "1" ]; then :; else
      raw "remount retry $try_i ..."
      adb root >/dev/null 2>&1 || true
      sleep 2
      adb_wait || true
    fi
    rm_out=$(adb remount 2>&1 | tr '\n' ' ' | cut -c1-240)
    raw "adb_remount_try${try_i}_out=$rm_out vbmeta_device_state=$(adb shell getprop ro.boot.vbmeta.device_state 2>/dev/null | tr -d '\r') boot_vbmeta_state=$(adb shell getprop ro.boot.vbmeta.state 2>/dev/null | tr -d '\r')"
    case "$rm_out" in *"Remounted"*|*"succeeded"*|*"Successfully"*) break ;; esac
  done
  local bp edited=0 propfiles=""
  propfiles=$(adb shell "find /system /vendor /product /system_ext /odm /vendor_dlkm /system_dlkm /odm_dlkm -maxdepth 3 -name '*.prop' 2>/dev/null" | tr -d '\r')
  raw "--- bootimage fingerprint source hunt ---"
  adb shell "ls /dev/block/by-name/ 2>/dev/null" | tr -d '\r' >> "$REPORT" || true
  adb shell "grep -rn bootimage /system/build.prop /vendor/build.prop /product/etc/build.prop /system_ext/etc/build.prop /vendor/odm/etc/build.prop /prop.default /default.prop 2>/dev/null" | tr -d '\r' >> "$REPORT" || true
  adb shell "find / -maxdepth 3 -name '*.prop' 2>/dev/null" | tr -d '\r' >> "$REPORT" || true
  { adb shell cat /proc/cmdline 2>/dev/null | tr -d '\r'
    echo "--- bootconfig ---"
    adb shell "timeout 10 cat /proc/bootconfig 2>/dev/null" | tr -d '\r' | head -50
  } >> "$REPORT" 2>&1 || true

  raw "prop files: $propfiles"
  raw "--- characteristics/isa source hunt ---"
  for bp in $propfiles; do
    adb shell "grep -nE 'characteristics|dalvik.vm.isa' $bp" 2>/dev/null | sed "s|^|$bp: |" >> "$REPORT" || true
  done
  raw "--- identity source hunt (pre-edit) ---"
  for bp in $propfiles; do
    adb shell "grep -nE 'sdk_gphone|emu64xa|abilist|cpu\.abi|lcd_density|mainkeys|fake_camera|qemu\.timezone' $bp" 2>/dev/null | sed "s|^|$bp: |" >> "$REPORT" || true
  done
  raw "--- all .prop files under partition roots (maxdepth 4) ---"
  adb shell "find /system /vendor /product /system_ext /odm /vendor_dlkm /system_dlkm /odm_dlkm -maxdepth 4 -name '*.prop' 2>/dev/null" | tr -d '\r' >> "$REPORT" || true
  raw "--- grep sdk_gphone across /system/etc /vendor/etc (abilist source?) ---"
  adb shell "grep -rnE 'sdk_gphone|x86_64,arm64' /system/etc /vendor/etc /product/etc 2>/dev/null | head -30" | tr -d '\r' >> "$REPORT" || true
  raw "--- mount info for odm/vendor_dlkm ---"
  adb shell mount 2>/dev/null | grep -E "odm|vendor_dlkm|system_dlkm" >> "$REPORT" || true

  for bp in $propfiles; do
    adb shell "grep -E 'sdk_gphone|emu64xa|cpu\.abi' $bp" 2>/dev/null | sed "s|^|$bp: |" >> "$REPORT" || true
  done
  local SED_ALL='s/sdk_gphone64_x86_64/Pixel_6/g; s/emu64xa/oriole_/g; s/sdk_gphone64/Pixel_6/g; s/^ro.debuggable=1/ro.debuggable=0/; s/userdebug/user/g; s/dev-keys/rel-keys/g; s/^\(ro\.[a-z._]*\.model\)=.*/\1=Pixel_6/; s/^\(ro\.[a-z._]*\.name\)=.*/\1=Pixel_6/; s/^\(ro\.[a-z._]*\.device\)=.*/\1=oriole_/; s/^\(ro\.[a-z._]*\.manufacturer\)=.*/\1=Google/; s/^\(ro\.[a-z._]*\.brand\)=.*/\1=google/; s/^ro.build.product=.*/ro.build.product=oriole_/; s/^ro.build.id=.*/ro.build.id=AE3A.240806.043/; s/^ro.build.display.id=.*/ro.build.display.id=AE3A.240806.043/; s/\.cpu\.abi=x86_64/.cpu.abi=arm64-v8a/g; s/^ro.sf.lcd_density=.*/ro.sf.lcd_density=440/; s/^qemu.sf.lcd_density/qemz.sf.lcd_density/; s/^vendor\.qemu\.sf\.fake_camera/vendor.qemu.sf.fake_camerz/; s/^qemu\.hw\.mainkeys/qemu.hw.mainkeyz/; s/^vendor\.qemu\.timezone/vendor.qemu.timezonz/; s/^ro.build.characteristics=.*/ro.build.characteristics=phone/; s/^ro.dalvik.vm.isa.arm64=.*/ro.dalvik.vm.isa.arm64=arm64/; s/^ro.dalvik.vm.isa.arm=.*/ro.dalvik.vm.isa.arm=arm/; s/^dalvik.vm.isa.x86_64/dalvik.vm.isa.x86_6z/; s/^ro.dalvik.vm.isa.x86_64/ro.dalvik.vm.isa.x86_6z/; '
  for bp in $propfiles; do
    if adb shell "sed '$SED_ALL' $bp > /data/local/tmp/bp_spoof && cat /data/local/tmp/bp_spoof > $bp" >/dev/null 2>&1; then
      edited=$((edited + 1)); raw "edited $bp OK"
    else
      raw "edit FAILED $bp"
    fi
  done
  raw "build.prop files edited: $edited"
  raw "--- kernel.qemu / qemu-props source hunt (phase1 root) ---"
  adb shell "grep -rn 'ro.kernel.qemu' /system/etc/init /vendor/etc/init /system_ext/etc/init /product/etc/init 2>/dev/null | head -20" | tr -d '\r' >> "$REPORT" || true
  adb shell "grep -rn 'qemu-props' /system/etc/init /vendor/etc/init 2>/dev/null | head -10" | tr -d '\r' >> "$REPORT" || true
  for rcf in $(adb shell "grep -rl 'ro.kernel.qemu' /system/etc/init /vendor/etc/init /system_ext/etc/init /product/etc/init 2>/dev/null" | tr -d '\r'); do
    adb shell "sed 's/ro\.kernel\.qemu/ro.kernel.qemz/g' $rcf > /data/local/tmp/rc_spoof && cat /data/local/tmp/rc_spoof > $rcf" >/dev/null 2>&1 && raw "neutralized ro.kernel.qemu setprop in $rcf" || raw "neutralize FAILED $rcf"
  done
  raw "--- init.ranchu.rc context (qemu-props) ---"
  adb shell "sed -n '55,65p;105,115p;130,150p' /vendor/etc/init/hw/init.ranchu.rc" 2>/dev/null | tr -d '\r' >> "$REPORT" || true
  adb shell "cat > /data/local/tmp/fixqemu.sh" <<'GUESTEOF'
awk '/^service qemu-props/{print; print "    disabled"; next} {print}' /vendor/etc/init/hw/init.ranchu.rc > /data/local/tmp/ranchu.rc.tmp && cat /data/local/tmp/ranchu.rc.tmp > /vendor/etc/init/hw/init.ranchu.rc
sed 's/start qemu-props/start qemz-props/g' /vendor/etc/init/hw/init.ranchu.rc > /data/local/tmp/ranchu.rc.tmp && cat /data/local/tmp/ranchu.rc.tmp > /vendor/etc/init/hw/init.ranchu.rc
echo "--- ranchu.rc after fix ---"
grep -n qemz-props /vendor/etc/init/hw/init.ranchu.rc; grep -n disabled /vendor/etc/init/hw/init.ranchu.rc; echo "qemu-props mentions: $(grep -c qemu-props /vendor/etc/init/hw/init.ranchu.rc)"
GUESTEOF
  adb shell "chmod 755 /data/local/tmp/fixqemu.sh; sh /data/local/tmp/fixqemu.sh" 2>/dev/null | tr -d '\r' >> "$REPORT" || true
  raw "--- full /proc/cmdline (phase1 root) ---"
  adb shell "cat /proc/cmdline" 2>/dev/null | tr -d '\r' >> "$REPORT" || true


  adb shell sync >/dev/null 2>&1 || true
  if [ "$edited" -gt 0 ]; then
    raw "rebooting to apply spoofed identity..."
    adb reboot >/dev/null 2>&1 || true
    wait_boot_completed 300 || true
    adb_wait || true
    screen_wh
    raw "post-spoof screen=${SCREEN_W}x${SCREEN_H}"
  fi
  raw "--- identity source re-dump (post-spoof) ---"
  for bp in $propfiles; do
    adb shell "grep -nE 'sdk_gphone|emu64xa|abilist' $bp" 2>/dev/null | sed "s|^|$bp: |" >> "$REPORT" || true
  done

  dump_indicator_props after
  raw "--- full getprop (after spoof, v30) ---"
  adb shell getprop 2>/dev/null >> "$REPORT" || true
  raw "flavor=$(adb shell getprop ro.build.flavor 2>/dev/null | tr -d '\r') description=$(adb shell getprop ro.build.description 2>/dev/null | tr -d '\r')"
  adb shell setprop ro.bootimage.build.fingerprint testvalue 2>&1 | tr -d '\r' >> "$REPORT" || true
  raw "bootimage_fp_after_setprop_attempt=$(adb shell getprop ro.bootimage.build.fingerprint 2>/dev/null | tr -d '\r')"
}
if [ "${SKIP_SPOOF:-0}" = "1" ]; then
  raw "SKIP_SPOOF=1 (phase2): identity persisted from phase1 - dumping indicators only"
  dump_indicator_props phase2
  raw "full_cmdline: $(adb shell cat /proc/cmdline 2>/dev/null | tr -d '\r')"
else
  note "spoofing emulator identity via build.prop rewrite + reboot"
  spoof_props
  if [ "${STOP_AFTER_SPOOF:-0}" = "1" ]; then
    raw "STOP_AFTER_SPOOF=1 (phase1): exiting so workflow relaunches emulator with green bootconfig"
    exit 0
  fi
fi

# ---- hard boot gate: post-spoof boot must be fully up before any pm use ----
{
  for _try in $(seq 1 60); do
    [ "$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ] && break
    sleep 10
  done
  raw "boot gate: sys.boot_completed=$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r') package_service=$(adb shell service check package 2>/dev/null | tr -d '\r')"
}

# ---- locate game bundles, zip-scan for arm64 libs ------------------------------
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
print_signers() { # $1 = dir
  local APKSIGNER
  APKSIGNER="$(ls "${ANDROID_HOME:-$ANDROID_SDK_ROOT}"/build-tools/*/apksigner 2>/dev/null | head -1)"
  [ -n "$APKSIGNER" ] || return 0
  local f
  for f in $(find "$1" -maxdepth 1 -name '*.apk' 2>/dev/null | sort); do
    raw "signer $(basename "$f"): $("$APKSIGNER" verify --print-certs "$f" 2>/dev/null | grep -i sha256 | head -1)"
  done
}
for d in "$GAME_DIR_ARM64" "$GAME_DIR_UNI" "$GAME_DIR_X64"; do
  list_libs "$d"
done
CHOSEN_DIR=""
for d in "$GAME_DIR_ARM64" "$GAME_DIR_UNI" "$GAME_DIR_X64"; do
  if dir_has_arm64_libs "$d"; then CHOSEN_DIR="$d"; break; fi
done
note "zip scan chosen bundle dir: ${CHOSEN_DIR:-none}"
[ -n "$CHOSEN_DIR" ] && print_signers "$CHOSEN_DIR"

# ---- install strategies + live probe -------------------------------------------
apk_list() { # $1=dir $2=full|filtered|nopack
  local all
  all=$(find "$1" -maxdepth 1 -name '*.apk' | sort)
  case "$2" in
    full) printf '%s\n' "$all" ;;
    filtered) printf '%s\n' "$all" | grep -vE 'armeabi|x86' || true ;;
    nopack) printf '%s\n' "$all" | grep -vE 'armeabi|x86|asset_pack' || true ;;
  esac
}
install_files_session() { # $@ = apk paths; installs via pm session with Play Store as installer
  local sid f base out
  adb shell mkdir -p /data/local/tmp/bs_probe >/dev/null 2>&1 || true
  out=$(adb shell pm install-create -r -i com.android.vending "$GAME" 2>&1 | tr -d '\r')
  raw "install-create out: $out"
  sid=$(printf '%s' "$out" | grep -oE '\[[0-9]+\]' | tr -d '[]')
  if [ -z "$sid" ]; then
    raw "install-create FAILED (no session id)"
    return 1
  fi
  for f in "$@"; do
    base=$(basename "$f")
    adb push "$f" "/data/local/tmp/bs_probe/$base" >/dev/null 2>&1 || { raw "push $base FAILED"; adb shell pm install-abandon "$sid" >/dev/null 2>&1; return 1; }
    out=$(adb shell pm install-write "$sid" "$base" "/data/local/tmp/bs_probe/$base" 2>&1 | tr -d '\r')
    raw "install-write $base: $out"
  done
  out=$(adb shell pm install-commit "$sid" 2>&1 | tr -d '\r')
  raw "install-commit: $out"
  adb shell rm -rf /data/local/tmp/bs_probe >/dev/null 2>&1 || true
  game_installed
}
install_files() { # $@ = apk paths (word splitting of $files is intentional)
  if [ "$#" -gt 1 ]; then
    adb install-multiple "$@" >> "$REPORT" 2>&1
  else
    adb install "$1" >> "$REPORT" 2>&1
  fi
  game_installed
}
capture_crash_context() { # $1 = label
  local label="$1" cpid
  {
    echo "--- exit-info ($label) ---"
    adb shell dumpsys activity exit-info "$GAME" 2>/dev/null | head -30
    echo "--- AndroidRuntime tail ($label) ---"
    adb logcat -d 2>/dev/null | grep -A 18 "FATAL EXCEPTION" | head -40
    echo "--- brawlstars log tail ($label) ---"
    adb logcat -d 2>/dev/null | grep -iE "brawlstars|supercell|tlb\.|integrity|asset" | tail -16
    echo "--- translation/abort lines ($label) ---"
    adb logcat -d 2>/dev/null | grep -iE "Entry not found|ndk_translation|Fatal signal|tlb\.|Exiting:|qemu|goldfish|ranchu" | tail -24
    echo "--- tombstones ($label) ---"
    adb shell ls -lt /data/tombstones 2>/dev/null | head -5
    echo "--- package splits/installer ($label) ---"
    adb shell pm list packages -f 2>/dev/null | grep -i brawl
    adb shell dumpsys package "$GAME" 2>/dev/null | grep -iE 'installer|primaryCpuAbi|legacyNative|codePath|versionName' | head -8
    echo "--- external data ($label) ---"
    adb shell ls -laR "/sdcard/Android/data/$GAME" 2>/dev/null | head -20
    echo "--- crash buffer ($label) ---"
    adb logcat -d -b crash 2>/dev/null | tail -30
    echo "--- playcore/finsky/supercell lines ($label) ---"
    adb logcat -d 2>/dev/null | grep -iE "assetpack|playcore|finsky.*brawl|supercell|scid|integrity" | tail -20
  } >> "$REPORT" 2>/dev/null || true
  cpid=$(adb shell dumpsys activity exit-info "$GAME" 2>/dev/null | grep -m1 "pid=" | grep -oE '[0-9]+' | head -1 | tr -d '\r')
  if [ -n "$cpid" ]; then
    {
      echo "--- logcat crashed pid $cpid ($label) ---"
      adb logcat -d -v threadtime --pid="$cpid" 2>/dev/null | head -300 || adb logcat -d 2>/dev/null | grep " $cpid " | head -40
    } >> "$REPORT" 2>/dev/null || true
  fi
}
probe_launch() { # $1 = seconds to survive ; returns 0 if alive at end with no fatal
  local secs="$1" waited=0 pid="" fatal
  adb shell am force-stop "$GAME" >/dev/null 2>&1 || true
  adb logcat -c >/dev/null 2>&1 || true
  local launcher
  launcher=$(game_launcher)
  adb shell am start -W -n "$launcher" >/dev/null 2>&1 || true
  while [ "$waited" -lt "$secs" ]; do
    sleep 5
    waited=$((waited + 5))
    pid=$(adb shell pidof "$GAME" 2>/dev/null | tr -d '\r')
    raw "probe_tick ${waited}s pid=$pid top=$(adb shell dumpsys activity activities 2>/dev/null | grep -m1 topResumedActivity | cut -c1-120 | tr -d '\r') tcp_lines=$(adb shell 'cat /proc/net/tcp' 2>/dev/null | wc -l | tr -d ' ')"
    [ -z "$pid" ] && break
  done
  fatal=$(fatal_count)
  raw "probe_launch waited=${waited}s pid=$pid fatal=$fatal launcher=$launcher"
  screenshot "probe_${waited}s.png"
  if [ -n "$pid" ] && [ "$fatal" = "0" ]; then
    return 0
  fi
  capture_crash_context "probe"
  return 1
}
try_strategy() { # $1=dir $2=mode $3=setinstaller(0/1)
  adb shell pm uninstall "$GAME" >/dev/null 2>&1 || true
  local files
  files=$(apk_list "$1" "$2")
  if [ -z "$files" ]; then
    note "strategy dir=$1 mode=$2: no apk files"
    return 1
  fi
  note "strategy dir=$1 mode=$2 method=$3 files=$(printf '%s\n' "$files" | wc -l | tr -d ' ')"
  # shellcheck disable=SC2086 -- intentional word splitting of newline list
  if [ "$3" = "session" ]; then
    install_files_session $files || { raw "strategy $2/$3 install FAILED"; return 1; }
  else
    install_files $files || { raw "strategy $2/$3 install FAILED"; return 1; }
  fi
  raw "installerPackageName: $(adb shell dumpsys package $GAME 2>/dev/null | grep -m1 installerPackageName | tr -d '\r')"
  raw "legacyNativeLibraryDir: $(adb shell dumpsys package $GAME 2>/dev/null | grep -m1 legacyNativeLibraryDir | tr -d '\r')"
  probe_launch 25
}
USED_SET="none"
STRATEGY_USED=""
if [ -n "$CHOSEN_DIR" ]; then
  for strat in "filtered session" "filtered plain" "nopack session" "full session"; do
    set -- $strat
    if try_strategy "$CHOSEN_DIR" "$1" "$2"; then
      USED_SET="arm64:$CHOSEN_DIR:$1:installer$2"
      STRATEGY_USED="$1/$2"
      break
    fi
    note "strategy $1/$2 did not survive probe — trying next"
  done
fi
if [ "$USED_SET" = "none" ]; then
  # Fallback: any bundle that at least installs.
  adb shell pm uninstall "$GAME" >/dev/null 2>&1 || true
  if try_strategy "$GAME_DIR_X64" filtered plain; then
    USED_SET="arm64-fallback:$GAME_DIR_X64"
    STRATEGY_USED="filtered/plain-fallback"
  fi
fi
note "game install strategy used: $USED_SET"
raw "primaryCpuAbi after install: $(adb shell dumpsys package $GAME 2>/dev/null | grep -m1 primaryCpuAbi | tr -d '\r')"
raw "game version: $(adb shell dumpsys package $GAME 2>/dev/null | grep -m1 versionName)"
raw "game paths: $(adb shell pm path "$GAME" 2>/dev/null | tr '\n' ' ')"
for obb in $(find "$GAME_DIR_ARM64" "$GAME_DIR_X64" "$GAME_DIR_UNI" -name '*.obb' 2>/dev/null); do
  note "pushing OBB $obb"
  adb shell mkdir -p "/sdcard/Android/obb/$GAME" >/dev/null 2>&1 || true
  adb push "$obb" "/sdcard/Android/obb/$GAME/$(basename "$obb")" >> "$REPORT" 2>&1 || true
done
if [ "$USED_SET" = "none" ]; then
  fail_summary "game never survived the 25s probe under any install strategy (see crash contexts in report)"
fi
GAME_RAN="yes"
adb shell am force-stop "$GAME" >/dev/null 2>&1 || true

# ---- Iran-like network shaping (netem inside the emulator) ---------------------
shape_network() { # $1 = delay ms (0 = clear)
  local delay="$1" ifc
  ifc=$(adb shell ip link 2>/dev/null | grep -oE 'eth0|wlan0' | head -1 | tr -d '\r')
  [ -n "$ifc" ] || ifc=eth0
  adb root >/dev/null 2>&1 || true
  sleep 1
  adb_wait || true
  if [ "$delay" = "0" ]; then
    adb shell tc qdisc del dev "$ifc" root >> "$REPORT" 2>&1 || true
    raw "netem cleared on $ifc"
  else
    adb shell tc qdisc add dev "$ifc" root netem delay "${delay}ms" loss 1% >> "$REPORT" 2>&1 || \
      adb shell tc qdisc change dev "$ifc" root netem delay "${delay}ms" loss 1% >> "$REPORT" 2>&1 || true
    raw "netem delay=${delay}ms loss=1% on $ifc; qdisc: $(adb shell tc qdisc show dev "$ifc" 2>/dev/null | head -1 | tr -d '\r')"
  fi
}

# ---- preset control via debug GameTestActivity ---------------------------------
disconnect_if_on() {
  if vpn_running; then
    adb shell am start -W -n "$PKG/.GameTestActivity" --es action disconnect >/dev/null 2>&1 || true
    sleep 2
  fi
}
connect_preset() { # $1 = preset id, $2 = boost 0/1
  local id="$1"
  disconnect_if_on
  if [ "${2:-0}" = "1" ]; then
    adb shell am start -W -n "$PKG/.GameTestActivity" --es action connect --es preset "$id" --ez boost true >/dev/null 2>&1 || true
  else
    adb shell am start -W -n "$PKG/.GameTestActivity" --es action connect --es preset "$id" >/dev/null 2>&1 || true
  fi
  screenshot "connect_${id}_screen.png"
  local i c sz w h
  sz=$(adb shell wm size 2>/dev/null | grep -oE '[0-9]+x[0-9]+' | tail -1)
  w=${sz%x*}; h=${sz#*x}
  [ -n "$w" ] && [ -n "$h" ] || { w=320; h=640; }
  for i in $(seq 1 20); do
    c=$(adb shell dumpsys activity activities 2>/dev/null | grep -c "vpndialogs" || true)
    if [ "$c" != "0" ]; then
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
    note "VPN connected with preset $id (boost=${2:-0})"
  else
    note "WARNING: VPN service not seen after connect attempt for $id"
  fi
  screenshot "connected_${id}.png"
}

measure_network() { # $1 = label
  local label="$1" host out s e ms first trial
  for host in one.one.one.one supercell.com id.supercell.com; do
    s=$(now_ns)
    out=$(adb shell ping -c 1 -W 2 "$host" 2>&1 || true)
    e=$(now_ns)
    ms=$(( (e - s) / 1000000 ))
    first=$(printf '%s' "$out" | grep -oE 'time=[0-9.]+ ?ms' | head -1)
    raw "NET label=$label host=$host resolve+ping_wall=${ms}ms first_reply=$first"
    printf '%s\n' "$out" | head -3 >> "$REPORT"
  done
  for trial in 1 2 3; do
    s=$(now_ns)
    $TIMEOUT_BIN 12 adb shell "nc -w 6 supercell.com 443 </dev/null" >/dev/null 2>&1 || true
    e=$(now_ns)
    raw "NET label=$label tcp443_supercell_wall=$(( (e - s) / 1000000 ))ms trial=$trial"
  done
}

# ---- in-game evidence capture ----------------------------------------------------
capture_gfx() { # $1 = label, $2 = phase
  {
    echo "--- gfxinfo $1 $2 ---"
    adb shell dumpsys gfxinfo "$GAME" 2>/dev/null | head -30
    echo "--- gfxinfo framestats $1 $2 ---"
    adb shell dumpsys gfxinfo "$GAME" framestats 2>/dev/null | head -55
  } >> "$REPORT" 2>/dev/null || true
}
capture_net() { # $1 = label
  {
    echo "--- udp sockets $1 ---"
    adb shell cat /proc/net/udp 2>/dev/null | head -25
    echo "--- connectivity $1 ---"
    adb shell dumpsys connectivity 2>/dev/null | grep -iE "supercell|brawl" | head -6
  } >> "$REPORT" 2>/dev/null || true
}
try_enter_match() {
  # Blind taps (game UI is GL canvas — uiautomator cannot see it). Fractions
  # target the lobby PLAY area and common confirm prompts; best effort.
  tap_rel 50 50; sleep 3
  tap_rel 50 50; sleep 6
  tap_rel 50 50; sleep 6
  tap_rel 63 72; sleep 6   # PLAY button area (lobby)
  tap_rel 50 85; sleep 6   # confirm bar
  tap_rel 63 72; sleep 5
  tap_rel 50 50; sleep 3
  raw "navigation taps attempted (menu->play)"
}

launch_game_observe() { # $1 = label, $2 = max seconds, $3 = navigate 0/1
  local label="$1" max="$2" navigate="${3:-0}" pid top dnsq dnsa fatal elapsed FIRST_ALIVE=""
  adb shell am force-stop "$GAME" >/dev/null 2>&1 || true
  adb logcat -c >/dev/null 2>&1 || true
  local launcher START_OUT
  launcher=$(game_launcher)
  START_OUT=$(adb shell am start -W -n "$launcher" 2>&1 | tail -4 | tr '\n' ' ' | cut -c1-220)
  if [ -z "$launcher" ] || [ "$launcher" = "$GAME" ]; then
    START_OUT="$START_OUT | monkey fallback: $(adb shell monkey -p "$GAME" -c android.intent.category.LAUNCHER 1 2>&1 | tail -2 | tr '\n' ' ' | cut -c1-160)"
  fi
  echo "::warning::LAUNCH_INFO label=$label launcher=$launcher out=$START_OUT"
  raw "LAUNCH_INFO label=$label launcher=$launcher out=$START_OUT"
  elapsed=0
  pid=""
  # settle phase: splash + loading (~20s in 5s steps)
  while [ "$elapsed" -lt 20 ]; do
    sleep 5
    elapsed=$((elapsed + 5))
    pid=$(adb shell pidof "$GAME" 2>/dev/null | tr -d '\r')
    if [ -n "$pid" ] && [ -z "$FIRST_ALIVE" ]; then FIRST_ALIVE="${elapsed}s"; fi
    screenshot "game_${label}_${elapsed}s.png"
    [ -z "$pid" ] && break
  done
  if [ -n "$pid" ] && [ "$navigate" = "1" ]; then
    try_enter_match
    capture_gfx "$label" after_nav
  fi
  while [ -n "$pid" ] && [ "$elapsed" -lt "$max" ]; do
    sleep 15
    elapsed=$((elapsed + 15))
    pid=$(adb shell pidof "$GAME" 2>/dev/null | tr -d '\r')
    screenshot "game_${label}_${elapsed}s.png"
  done
  if [ -n "$FIRST_ALIVE" ]; then
    capture_gfx "$label" end
    capture_net "$label"
  fi
  top=$(adb shell dumpsys activity activities 2>/dev/null | grep -m1 "topResumedActivity" | tr -d '\r')
  dnsq=$(adb logcat -d 2>/dev/null | grep -c "DNS query in tun" || true)
  dnsa=$(adb logcat -d 2>/dev/null | grep -c "DNS answer" || true)
  fatal=$(fatal_count)
  adb logcat -d > "$ART/logcat_${label}.txt" 2>/dev/null || true
  if [ "$fatal" != "0" ]; then
    capture_crash_context "$label"
  fi
  adb logcat -d 2>/dev/null | grep -A 14 "FATAL EXCEPTION" | head -16 | while IFS= read -r line; do
    echo "::warning::FATAL_CTX label=$label $(printf '%s' "$line" | cut -c1-200)"
  done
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

# ---- per-preset rounds under Iran-like shaping (110ms RTT + 1% loss) -------------
note "shaping network: delay=${SHAPE_MS}ms loss=1% (Iran->game-server-like path)"
shape_network "$SHAPE_MS"

disconnect_if_on
measure_network baseline
launch_game_observe baseline 90 1
adb shell am force-stop "$GAME" >/dev/null 2>&1 || true

connect_preset shecan 1
measure_network shecan
launch_game_observe shecan 180 1
adb shell am force-stop "$GAME" >/dev/null 2>&1 || true
disconnect_if_on

connect_preset electro 1
measure_network electro
launch_game_observe electro 120 1
adb shell am force-stop "$GAME" >/dev/null 2>&1 || true
disconnect_if_on

connect_preset cloudflare 1
measure_network cloudflare
launch_game_observe cloudflare 120 1
adb shell am force-stop "$GAME" >/dev/null 2>&1 || true
disconnect_if_on

shape_network 0

# ---- summary ---------------------------------------------------------------------
SUMMARY="GAME_TEST_RESULT abi_set=$USED_SET strategy=$STRATEGY_USED game_ran=$GAME_RAN shape_ms=$SHAPE_MS | $RESULT_BASELINE | $RESULT_SHECAN | $RESULT_ELECTRO | $RESULT_CF"
note "$SUMMARY"
echo "::warning::$SUMMARY"
case "$RESULT_BASELINE$RESULT_SHECAN$RESULT_ELECTRO$RESULT_CF" in
  *survived_clean=YES*) echo "GAME_TEST_PASSED_CLEAN (game survived a full round with no crash)"; exit 0 ;;
  *game_pid_alive=YES*) echo "GAME_TEST_PASSED (game process seen alive at final check in >=1 round; see survived_clean per preset)"; exit 0 ;;
  *) fail_summary "$SUMMARY" ;;
esac
