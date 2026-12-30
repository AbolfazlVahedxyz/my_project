#!/usr/bin/env bash
# Boot-probe matrix: which same-length EROFS/ramdisk patches keep API35
# google_apis_playstore emulator bootable? Variants run sequentially:
#   V0 pristine control, V5 ramdisk-only, V1 super system-namespace only,
#   V3 super all namespaces, V2 vendor.img only, V4 everything (v22 repro).
# Each variant: restore pristine images -> patch -> boot (bounded) -> report.
set -u
REPORT="boot-probe-artifacts/report.txt"
mkdir -p boot-probe-artifacts
raw() { echo "$*" >> "$REPORT"; }

SDK_ROOT="${ANDROID_HOME:-${ANDROID_SDK_ROOT:-}}"
if [ -z "$SDK_ROOT" ] || [ ! -d "$SDK_ROOT/system-images" ]; then
  SDK_ROOT="$(find /usr/local/lib/android/sdk /opt/android-sdk "$HOME/Android/Sdk" -maxdepth 1 -type d 2>/dev/null | head -1)"
fi
export ANDROID_HOME="$SDK_ROOT"
export PATH="$SDK_ROOT/emulator:$SDK_ROOT/platform-tools:$SDK_ROOT/cmdline-tools/latest/bin:$PATH"
export ANDROID_AVD_HOME="${ANDROID_AVD_HOME:-$HOME/.android/avd}"
for b in emulator avdmanager adb; do
  if command -v "$b" >/dev/null 2>&1; then raw "binary ok: $b=$(command -v $b)"; else raw "MISSING BINARY: $b (PATH=$PATH)"; exit 1; fi
done
IMG_DIR="$SDK_ROOT/system-images/android-35/google_apis_playstore/x86_64"
raw "=== BOOT PROBE $(date -u +%FT%TZ) IMG=$IMG_DIR sdk=$SDK_ROOT"
ls -la "$IMG_DIR" >> "$REPORT" 2>&1

{ echo "--- emulator help (serial/verity/avb) ---"
  emulator -help-headless 2>&1 | grep -iE "serial|verity|avb|writable|skin|prop" | head -40
  echo "--- emulator -help plain (first lines) ---"
  emulator -help 2>&1 | head -8
} >> "$REPORT" 2>&1 || true

sudo apt-get update -qq >> "$REPORT" 2>&1 || true
sudo apt-get install -y -qq lz4 >> "$REPORT" 2>&1 || true

mkdir -p /tmp/pristine
for f in system.img vendor.img ramdisk.img; do cp "$IMG_DIR/$f" "/tmp/pristine/$f"; done
restore() { cp /tmp/pristine/system.img /tmp/pristine/vendor.img /tmp/pristine/ramdisk.img "$IMG_DIR/"; }

# GPT manifest: img \t start_sector \t size_bytes \t name (512-B sectors)
python3 - "$IMG_DIR/system.img" "$IMG_DIR/vendor.img" > /tmp/probe_manifest.tsv <<'PYEOF'
import struct, sys
def parts(path):
    out = {}
    with open(path, "rb") as f:
        f.seek(512)
        hdr = f.read(92)
        pe_lba, = struct.unpack_from("<Q", hdr, 72)
        n, sz = struct.unpack_from("<II", hdr, 80)
        for i in range(n):
            f.seek(pe_lba * 512 + i * sz)
            e = f.read(sz)
            if len(e) < sz:
                break
            first, last = struct.unpack_from("<QQ", e, 32)
            name = e[56:128].decode("utf-16-le", errors="ignore").strip("\x00")
            if name:
                out[name] = (first, (last - first + 1) * 512)
    return out
for img in sys.argv[1:]:
    for name, (st, size) in parts(img).items():
        print("%s\t%d\t%d\t%s" % (img, st, size, name))
PYEOF
raw "manifest:"; cat /tmp/probe_manifest.tsv >> "$REPORT" 2>&1

part_range() { awk -F'\t' -v n="$2" '$4==n{print $2" "$3; exit}' /tmp/probe_manifest.tsv; }

apply_super() { # $1 = nsfilter
  set -- $(part_range x super)
  dd if="$IMG_DIR/system.img" of=/tmp/p_super.img bs=512 skip="$1" count=$(( $2 / 512 )) status=none
  python3 scripts/byte_patch.py /tmp/p_super.img super "$1" >> "$REPORT" 2>&1 || \
    python3 scripts/byte_patch.py /tmp/p_super.img super "$2" >> "$REPORT" 2>&1
  dd if=/tmp/p_super.img of="$IMG_DIR/system.img" bs=512 seek="$1" conv=notrunc status=none
}
apply_super() { # $1 = nsfilter (proper implementation)
  local nsf="${1:-}" range start size
  range="$(part_range x super)"; start="${range%% *}"; size="${range##* }"
  dd if="$IMG_DIR/system.img" of=/tmp/p_super.img bs=512 skip="$start" count=$(( size / 512 )) status=none
  python3 scripts/byte_patch.py /tmp/p_super.img super "$nsf" >> "$REPORT" 2>&1
  dd if=/tmp/p_super.img of="$IMG_DIR/system.img" bs=512 seek="$start" conv=notrunc status=none
}
apply_vendor() {
  local range start size
  range="$(part_range x vendor)"; start="${range%% *}"; size="${range##* }"
  dd if="$IMG_DIR/vendor.img" of=/tmp/p_vendor.img bs=512 skip="$start" count=$(( size / 512 )) status=none
  python3 scripts/byte_patch.py /tmp/p_vendor.img vendor "" >> "$REPORT" 2>&1
  dd if=/tmp/p_vendor.img of="$IMG_DIR/vendor.img" bs=512 seek="$start" conv=notrunc status=none
}
apply_ramdisk() { # $1 = patch|nopatch, $2 = frame|legacy
  local do_patch="${1:-patch}" fmt="${2:-legacy}"
  lz4 -dc /tmp/pristine/ramdisk.img > /tmp/ram.raw 2>/dev/null
  if [ "$do_patch" = "patch" ]; then
    python3 scripts/byte_patch.py /tmp/ram.raw ramdisk "" >> "$REPORT" 2>&1
  else
    raw "ramdisk: recompress only (no patch), fmt=$fmt"
  fi
  if [ "$fmt" = "legacy" ]; then
    lz4 -9 --legacy -f /tmp/ram.raw "$IMG_DIR/ramdisk.img" >> "$REPORT" 2>&1
  else
    lz4 -9 -f /tmp/ram.raw "$IMG_DIR/ramdisk.img" >> "$REPORT" 2>&1
  fi
  raw "ramdisk repacked fmt=$fmt size=$(stat -c%s "$IMG_DIR/ramdisk.img" 2>/dev/null)"
}

boot_test() { # $1 = label, $2 = timeout seconds, $3 = avd, $4 = keep|kill
  local label="$1" tmo="${2:-240}" avd="${3:-probe}" start=$SECONDS ok=0 elapsed=0 bc=""
  raw "--- boot_test $label avd=$avd (timeout ${tmo}s) ---"
  adb kill-server >/dev/null 2>&1 || true
  emulator @$avd ${EXTRA_EMU_OPTS:-} -port 5554 -no-window -gpu swiftshader_indirect -no-snapshot \
    -noaudio -no-boot-anim -writable-system -wipe-data > "/tmp/emu_${label}.log" 2>&1 &
  local emu_pid=$!
  while [ $elapsed -lt "$tmo" ]; do
    sleep 5
    elapsed=$((SECONDS - start))
    bc="$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')"
    [ "$bc" = "1" ] && { ok=1; break; }
    kill -0 "$emu_pid" 2>/dev/null || break
  done
  if [ "$ok" = "1" ]; then
    raw "BOOTRESULT $label SUCCESS ${elapsed}s"
    for gp in ro.build.fingerprint ro.vendor.build.fingerprint ro.bootimage.build.fingerprint ro.product.model ro.product.device ro.product.name ro.boot.serialno qemu.hw.mainkeys vendor.qemu.sf.fake_camera ro.kernel.qemu ro.product.cpu.abi ro.product.cpu.abilist; do
      echo "$gp=$(adb shell getprop $gp 2>/dev/null | tr -d '\r')" >> "$REPORT" || true
    done
    { echo "--- androidboot cmdline ($label)"; grep -a "androidboot" "/tmp/emu_${label}.log" | head -45; } >> "$REPORT" 2>/dev/null || true
  else
    raw "BOOTRESULT $label FAIL after ${elapsed}s"
    { echo "--- emu log tail $label"; tail -25 "/tmp/emu_${label}.log"
      echo "--- logcat probe $label"
      adb shell logcat -d -b all 2>/dev/null | grep -iE "verity|avb|erofs|dm-|mount|init:" | head -30
      echo "--- dmesg probe $label"
      adb shell dmesg 2>/dev/null | grep -iE "verity|erofs|dm-" | head -20
    } >> "$REPORT" 2>&1 || true
  fi
  [ "${4:-}" = "keep" ] && return 0
  adb emu kill >/dev/null 2>&1 || true
  sleep 3
  pkill -9 -f qemu-system >/dev/null 2>&1 || true
  local w=0
  while [ $w -lt 30 ]; do
    adb shell getprop sys.boot_completed >/dev/null 2>&1 || break
    sleep 2; w=$((w + 2))
  done
  adb kill-server >/dev/null 2>&1 || true
  sleep 2
}

mkdir -p "$ANDROID_AVD_HOME"
yes | avdmanager create avd -n probe -k "system-images;android-35;google_apis_playstore;x86_64" -d pixel_6 --force >> "$REPORT" 2>&1 || true

raw "=== ROUND4: AVD image resolution + explicit-image launch ==="
{ echo "--- AVD dir listing"; ls -la "$ANDROID_AVD_HOME/probe.avd" 2>&1; echo "--- probe config.ini image paths"; grep -E "image|path|target" "$ANDROID_AVD_HOME/probe.avd/config.ini" 2>&1 | head -20; } >> "$REPORT" 2>&1 || true

restore; apply_vendor; apply_ramdisk patch legacy
{ range="$(part_range x vendor)"; _st="${range%% *}"; _sz="${range##* }"
  dd if="$IMG_DIR/vendor.img" of=/tmp/verify_vendor.img bs=512 skip="$_st" count=$(( _sz / 512 )) status=none
  echo "verify vendor after dd: $(python3 -c "d=open('/tmp/verify_vendor.img','rb').read(); print('Pixel_6 x%d sdk x%d' % (d.count(b'Pixel_6'), d.count(b'sdk_gphone64_x86_64')))")"
} >> "$REPORT" 2>&1 || true
EXTRA_EMU_OPTS="-system $IMG_DIR/system.img -vendor $IMG_DIR/vendor.img -ramdisk $IMG_DIR/ramdisk.img"
boot_test V2c_vendor_ramdisk_explicit 240
unset EXTRA_EMU_OPTS

raw "=== G1c google_apis: map every build.prop source, phaseA identity, phaseB abilist+abi ==="
yes | avdmanager create avd -n probe2 -k "system-images;android-35;google_apis;x86_64" -d pixel_6 --force >> "$REPORT" 2>&1 || true
restore
boot_test G1c_google_apis_boot 300 probe2 keep
if [ "$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ]; then
  adb root >> "$REPORT" 2>&1 || true
  sleep 2; adb wait-for-device
  adb remount >> "$REPORT" 2>&1 || true
  adb reboot >/dev/null 2>&1 || true
  sleep 8; adb wait-for-device
  _w=0; while [ $_w -lt 180 ]; do [ "$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ] && break; sleep 5; _w=$((_w + 5)); done
  adb root >> "$REPORT" 2>&1 || true
  sleep 2; adb wait-for-device
  adb remount >> "$REPORT" 2>&1 || true
  PROPFILES="$(adb shell "find /system /vendor /product /system_ext /odm /vendor_dlkm /system_dlkm /odm_dlkm -maxdepth 2 -name '*.prop' 2>/dev/null" | tr -d '\r')"
  raw "G1c prop files: $PROPFILES"
  for f in $PROPFILES; do
    adb shell "grep -E 'sdk_gphone|emu64xa|cpu\.abi' $f" 2>/dev/null | sed "s|^|$f: |" >> "$REPORT" || true
  done
  SED_A='s/sdk_gphone64_x86_64/Pixel_6/g; s/emu64xa/oriole_/g; s/sdk_gphone64/Pixel_6/g; s/^ro.debuggable=1/ro.debuggable=0/; s/userdebug/user/g; s/dev-keys/rel-keys/g'
  for f in $PROPFILES; do
    adb shell "sed '$SED_A' $f > /data/local/tmp/bp_a && cat /data/local/tmp/bp_a > $f && echo phaseA-edited $f" >> "$REPORT" 2>&1 || true
  done
  adb reboot >/dev/null 2>&1 || true
  sleep 8; adb wait-for-device
  _w=0; while [ $_w -lt 180 ]; do [ "$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ] && break; sleep 5; _w=$((_w + 5)); done
  { echo "G1c phaseA boot_completed=$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')"
    echo "G1c phaseA model=$(adb shell getprop ro.product.model 2>/dev/null | tr -d '\r')"
    echo "G1c phaseA device=$(adb shell getprop ro.product.device 2>/dev/null | tr -d '\r')"
    echo "G1c phaseA abilist=$(adb shell getprop ro.product.cpu.abilist 2>/dev/null | tr -d '\r')"
    echo "G1c phaseA system_fp=$(adb shell getprop ro.system.build.fingerprint 2>/dev/null | tr -d '\r')"
  } >> "$REPORT" 2>&1 || true
  adb root >> "$REPORT" 2>&1 || true
  sleep 2; adb wait-for-device
  adb remount >> "$REPORT" 2>&1 || true
  SED_B='s/x86_64,arm64-v8a/arm64-v8a,armeabi-v7a,armeabi/g; s/\.cpu\.abi=x86_64/.cpu.abi=arm64-v8a/g'
  for f in $PROPFILES; do
    adb shell "sed '$SED_B' $f > /data/local/tmp/bp_b && cat /data/local/tmp/bp_b > $f && echo phaseB-edited $f" >> "$REPORT" 2>&1 || true
  done
  adb reboot >/dev/null 2>&1 || true
  sleep 8; adb wait-for-device
  _w=0; while [ $_w -lt 180 ]; do [ "$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ] && break; sleep 5; _w=$((_w + 5)); done
  { echo "G1c phaseB boot_completed=$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')"
    echo "G1c phaseB abilist=$(adb shell getprop ro.product.cpu.abilist 2>/dev/null | tr -d '\r')"
    echo "G1c phaseB abi=$(adb shell getprop ro.product.cpu.abi 2>/dev/null | tr -d '\r')"
  } >> "$REPORT" 2>&1 || true
  adb emu kill >/dev/null 2>&1 || true
  sleep 3; pkill -9 -f qemu-system >/dev/null 2>&1 || true; adb kill-server >/dev/null 2>&1 || true
else
  raw "G1c google_apis did not boot - skipping"
  pkill -9 -f qemu-system >/dev/null 2>&1 || true
  adb kill-server >/dev/null 2>&1 || true
fi
restore

raw "=== BOOTRESULT SUMMARY ==="
grep -a "BOOTRESULT" "$REPORT" | grep -v "boot_test" > /tmp/probe_summary.txt 2>/dev/null || true
cat /tmp/probe_summary.txt >> "$REPORT" 2>/dev/null || true
raw "=== PROBE DONE ==="
tail -30 "$REPORT"
