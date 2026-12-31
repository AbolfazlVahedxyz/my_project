#!/usr/bin/env bash
# BrawlDNS — REAL GAME test via container runtimes (Droidloom, fallback Redroid).
#
# Why this exists (2026-12 research, see docs/BRAWL_EMULATOR_RESEARCH.md):
# the official Android Emulator (ranchu/goldfish) is *provably* detected by
# Brawl Stars' anti-tamper at kernel level (ro.kernel.qemu=1 is set by init,
# uname -m stays x86_64) and the game dies ~3s after launch there no matter
# how props are spoofed (game-test v24-v42 + boot-probe rounds 1-9).
# Projects that reportedly run the game today avoid QEMU entirely:
#   * Droidloom (denialwm/droidloom): Android userspace on the HOST kernel in
#     namespaces + private binderfs, ARM64 code translated by Teto
#     (denialwm/teto, Berberis-based). The project lists Brawl Stars among
#     running apps, with screenshots.
#   * Redroid (remote-android/redroid): Android-in-Docker, stock AOSP userspace
#     on the host kernel, libndk_translation for ARM64 apps. Unproven for
#     Brawl Stars — that is what the fallback attempt measures.
# This script runs BOTH attempts on a bare ubuntu-24.04 CI runner, installs
# the real arm64 game (apkeep splits prepared by the workflow), launches it,
# observes process lifetime + logs + screenshots, and writes a verdict report.
# Every long step is bounded with timeout; the script always exits 0 and the
# verdict lives in the report (DROIDLOOM_RESULT / REDROID_RESULT / OVERALL).
set -u

GAME="com.supercell.brawlstars"
GAME_DIR_ARM64="${GAME_DIR_ARM64:-game-apks-arm64}"
ART="game-test-artifacts"
mkdir -p "$ART"
REPORT="$ART/report.txt"
: >> "$REPORT"
T="$(command -v timeout || echo timeout)"

note() { echo "==> $*"; echo "==> $*" >> "$REPORT"; }
raw() { echo "$@" >> "$REPORT"; }
# run bounded, append to report, return exit code
runb() { local secs="$1"; shift; note "run (<=${secs}s): $*"; "$T" "$secs" "$@" >> "$REPORT" 2>&1; return $?; }
raw "DROIDLOOM_REDROID_TEST v7 host_date=$(date -u +%FT%TZ 2>/dev/null) runner_kernel=$(uname -r) arch=$(uname -m)"

GAME_APKS=""
collect_apks() {
  raw "game dir listing: $(find "$GAME_DIR_ARM64" -type f 2>/dev/null | head -20 | tr '\n' ' ')"
  local d="$GAME_DIR_ARM64"
  if ! find "$d" -maxdepth 3 -name '*.apk' 2>/dev/null | grep -q .; then
    local bundle
    bundle=$(find "$d" -maxdepth 3 \( -name '*.apks' -o -name '*.xapk' -o -name '*.zip' \) 2>/dev/null | head -1 || true)
    if [ -n "$bundle" ]; then
      mkdir -p game-apks-unpacked
      unzip -oq "$(pwd)/$bundle" -d game-apks-unpacked >>"$REPORT" 2>&1 || true
      d="game-apks-unpacked"
      raw "unpacked bundle $bundle -> $(find $d -name '*.apk' 2>/dev/null | tr '\n' ' ')"
    fi
  fi
  GAME_APKS=$(find "$d" -maxdepth 2 -name '*.apk' 2>/dev/null | sort | tr '\n' ' ')
  raw "game apks: $GAME_APKS"
  [ -n "$(echo "$GAME_APKS" | tr -d ' ')" ]
}

game_alive_polls() { # $1=label $2=total polls (10s apart) -> echo count of SAME-pid polls (respawn-loop proof)
  local label="$1" polls="$2" alive=0 i pid="" first_pid="" same_pid=0
  for i in $(seq 1 "$polls"); do
    sleep 10
    if [ "$label" = "droidloom" ]; then
      pid=$(pgrep -f "$GAME" 2>/dev/null | head -1 || true)
    else
      pid=$(adb -s "$SERIAL" shell pidof "$GAME" 2>/dev/null | tr -d '\r\n ' || true)
    fi
    if [ -n "$pid" ]; then
      alive=$((alive+1))
      if [ -z "$first_pid" ]; then first_pid="$pid"; fi
      if [ "$pid" = "$first_pid" ]; then same_pid=$((same_pid+1)); fi
    fi
    raw "observe[$label] t=+$((i*10))s pid=${pid:-none} alive_polls=$alive first_pid=${first_pid:-none} same_pid_polls=$same_pid"
  done
  echo "$same_pid"
}

# =====================================================================
# Environment facts (also the evidence for any ENV_BLOCKED verdict)
# =====================================================================
note "--- environment ---"
raw "df: $(df -h /tmp 2>/dev/null | tail -1)"
raw "mem: $(free -h 2>/dev/null | sed -n 2p)"
raw "dri: $(ls /dev/dri 2>&1 | tr '\n' ' ')"
raw "binderfs_dir: $(ls /sys/fs/binderfs 2>&1 | tr '\n' ' ')"
raw "kernel_config_binder: $(grep -E 'CONFIG_ANDROID_BINDER(IPC|FS)?=' /boot/config-$(uname -r) 2>/dev/null | tr '\n' ' ')"
raw "user_session: $(systemctl --user is-system-running 2>&1 | head -1) runtime_dir=${XDG_RUNTIME_DIR:-unset}"
collect_apks || raw "FATAL: no game APKs in $GAME_DIR_ARM64"
# adb is required by both attempts (the free-disk step removes the SDK copy);
# install the distro package, falling back to Google's platform-tools zip.
if ! command -v adb >/dev/null 2>&1; then
  runb 600 sudo apt-get update -y || true
  runb 300 sudo DEBIAN_FRONTEND=noninteractive apt-get install -y adb || true
fi
if ! command -v adb >/dev/null 2>&1; then
  runb 300 curl -fsSL -o /tmp/platform-tools.zip https://dl.google.com/android/repository/platform-tools-latest-linux.zip || true
  runb 120 unzip -oq /tmp/platform-tools.zip -d /tmp || true
  export PATH="/tmp/platform-tools:$PATH"
fi
raw "adb: $(command -v adb || echo MISSING) $(adb --version 2>/dev/null | head -1)"
# binderfs: module load + mount (Droidloom mounts its own private instance,
# Redroid's entrypoint expects the host devices to exist).
sudo modprobe binder_linux devices="binder,hwbinder,vndbinder" >>"$REPORT" 2>&1 || true
if [ ! -d /sys/fs/binderfs ]; then
  sudo mkdir -p /dev/binderfs >>"$REPORT" 2>&1 || true
  sudo mount -t binderfs binderfs /dev/binderfs >>"$REPORT" 2>&1 || true
fi
raw "binderfs after mount: $(ls /sys/fs/binderfs 2>&1 | tr '\n' ' ') dev: $(ls /dev/binderfs 2>&1 | tr '\n' ' ')"

filtered_apks() {
  echo "$GAME_APKS" | tr ' ' '\n' | grep -vE 'armeabi|x86|asset_pack' | tr '\n' ' '
}

SERIAL=""
FAST_ALIVE=0
DROIDLOOM_RESULT="NOT_RUN"
REDROID_RESULT="NOT_RUN"

# =====================================================================
# Attempt 1: Droidloom (bare-metal host-kernel Android + Teto)
# =====================================================================
attempt_droidloom() {
  note "--- attempt 1: Droidloom ---"
  sudo modprobe binder_linux devices="binder,hwbinder,vndbinder" >>"$REPORT" 2>&1 || true
  sudo modprobe ashmem_linux >>"$REPORT" 2>&1 || true
  if [ ! -e /dev/dri/renderD128 ]; then
    sudo modprobe vkms >>"$REPORT" 2>&1 || true
    raw "after vkms modprobe dri: $(ls /dev/dri 2>&1 | tr '\n' ' ')"
  fi
  # signed apt repo, by hand (docs/INSTALL.md "Ubuntu and Debian" path)
  runb 120 curl -fsSL -o /tmp/denial-repo-key.asc https://denialwm.github.io/denial/denial-repo-key.asc || return 1
  runb 60 gpg --show-keys --with-fingerprint /tmp/denial-repo-key.asc || true
  if ! gpg --show-keys --with-fingerprint /tmp/denial-repo-key.asc 2>/dev/null | tr -d ' \n\r' | grep -q "AE4108FA5E91E26BE0EE331E0F5B3AD16E023091"; then
    raw "repo key fingerprint mismatch - aborting droidloom install"
    return 1
  fi
  sudo install -D -m 644 /tmp/denial-repo-key.asc /etc/apt/keyrings/droidloom.asc >>"$REPORT" 2>&1 || return 1
  printf 'Types: deb\nURIs: https://github.com/denialwm/droidloom/releases/download/packages\nSuites: ./\nArchitectures: amd64\nSigned-By: /etc/apt/keyrings/droidloom.asc\n' \
    | sudo tee /etc/apt/sources.list.d/droidloom.sources >/dev/null || return 1
  runb 300 sudo apt-get update -y || return 1
  runb 1200 sudo env DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
      droidloom-runtime droidloom-image droidloom-gapps sway grim adb || return 1
  command -v droidloomctl >/dev/null 2>&1 || { raw "droidloomctl missing after install"; return 1; }
  runb 120 droidloomctl --version || true

  # systemd user session (lingering user manager) + headless Wayland (sway)
  sudo loginctl enable-linger "$(id -un)" >>"$REPORT" 2>&1 || true
  export XDG_RUNTIME_DIR="/run/user/$(id -u)"
  mkdir -p "$XDG_RUNTIME_DIR" && chmod 700 "$XDG_RUNTIME_DIR" || true
  runb 60 systemctl --user status --no-pager -n 5 || true
  cat > /tmp/sway-headless.conf <<'EOF'
output HEADLESS-1 mode 1280x720
EOF
  WLR_BACKENDS=headless WLR_RENDERER=pixman XDG_SESSION_TYPE=wayland \
    sway -c /tmp/sway-headless.conf >"$ART/sway.log" 2>&1 &
  local i sock=""
  for i in $(seq 1 24); do
    sock=$(ls "$XDG_RUNTIME_DIR"/wayland-* 2>/dev/null | grep -v lock | head -1 || true)
    [ -n "$sock" ] && break
    sleep 5
  done
  raw "sway socket: ${sock:-none}"
  [ -n "$sock" ] || { raw "sway headless failed:"; tail -20 "$ART/sway.log" >>"$REPORT" || true; return 1; }
  export WAYLAND_DISPLAY="$(basename "$sock")"
  export XDG_SESSION_TYPE=wayland

  # first-time privileged setup without polkit prompt (docs/INSTALL.md section 3)
  runb 60 droidloomctl gpu || true
  runb 300 sudo /usr/lib/droidloom/droidloom-package-helper setup --uid "$(id -u)" \
    --data-home "${XDG_DATA_HOME:-$HOME/.local/share}" \
    --state-home "${XDG_STATE_HOME:-$HOME/.local/state}" || return 1
  runb 420 droidloomctl start || { raw "droidloomctl start failed; journal tail:"; runb 60 journalctl --user -u droidloom.service -n 60 --no-pager || true; runb 60 sudo journalctl -b -u droidloomd.service -n 60 --no-pager || true; return 1; }
  runb 180 droidloomctl applications || return 1

  # Android props evidence via auto-adb (device:droidloom)
  runb 120 adb devices -l || true
  SERIAL=$(adb devices 2>/dev/null | awk '$2=="device"{print $1}' | grep -E 'droidloom|10\.177\.' | head -1 || true)
  raw "droidloom adb serial: ${SERIAL:-none}"
  if [ -n "$SERIAL" ]; then
    runb 120 adb -s "$SERIAL" shell getprop ro.kernel.qemu || true
    runb 120 adb -s "$SERIAL" shell getprop ro.hardware || true
    runb 120 adb -s "$SERIAL" shell getprop ro.product.cpu.abilist || true
    runb 120 adb -s "$SERIAL" shell getprop ro.dalvik.vm.native.bridge || true
    runb 120 adb -s "$SERIAL" shell getprop ro.build.fingerprint || true
  fi

  # install the real game (splits via adb if available, else droidloomctl)
  local installed=0
  if [ -n "$SERIAL" ]; then
    note "installing game via adb install-multiple ($GAME_APKS)"
    if "$T" 900 adb -s "$SERIAL" install-multiple -r $(filtered_apks) >>"$REPORT" 2>&1; then installed=1; fi
  fi
  if [ "$installed" != 1 ]; then
    local single
    single=$(ls -S $GAME_APKS 2>/dev/null | head -1 || true)
    note "installing game via droidloomctl install $single"
    runb 900 droidloomctl install "$single" && installed=1 || true
  fi
  raw "droidloom game installed=$installed"
  [ "$installed" = 1 ] || return 1
  runb 180 droidloomctl applications || true

  note "launching game..."
  runb 180 droidloomctl launch "$GAME" --resolution 1280x720 || runb 180 droidloomctl launch "$GAME" || return 1
  adb -s "${SERIAL:-device:droidloom}" logcat -c >/dev/null 2>&1 || true
  local alive
  alive=$(game_alive_polls droidloom 6)
  runb 120 droidloomctl crashes || true
  runb 120 droidloomctl logs "$GAME" -n 300 || true
  grim "$ART/droidloom-game.png" >/dev/null 2>&1 || true
  [ -s "$ART/droidloom-game.png" ] && raw "screenshot: $ART/droidloom-game.png" || true
  if [ -n "$SERIAL" ]; then
    adb -s "$SERIAL" exec-out screencap -p > "$ART/droidloom-android.png" 2>/dev/null || true
    [ -s "$ART/droidloom-android.png" ] && raw "android screenshot: $ART/droidloom-android.png" || true
    runb 120 adb -s "$SERIAL" shell dumpsys activity activities || true
  fi
  local logtail
  logtail=$("$T" 60 droidloomctl logs "$GAME" -n 500 2>/dev/null || true)
  echo "$logtail" >> "$REPORT"
  if [ "$alive" -ge 4 ] && ! echo "$logtail" | grep -qiE 'qo\.G|FATAL EXCEPTION'; then
    echo "LAUNCH_STABLE"
  else
    echo "CRASHED_EARLY alive_polls=$alive"
  fi
}

note "starting attempt 1 (Droidloom)..."
out=$(attempt_droidloom 2>&1 | tail -1)
case "$out" in
  LAUNCH_STABLE*) DROIDLOOM_RESULT="$out" ;;
  CRASHED_EARLY*) DROIDLOOM_RESULT="$out" ;;
  *) DROIDLOOM_RESULT="ENV_BLOCKED (${out:-no output})" ;;
esac
raw "DROIDLOOM_RESULT: $DROIDLOOM_RESULT"
runb 120 droidloomctl stop || true
pkill -f "sway -c /tmp/sway-headless" >/dev/null 2>&1 || true

# =====================================================================
# Attempt 2: Redroid (only if Droidloom did not reach a stable launch)
# =====================================================================
launch_game() {
  local comp=""
  comp=$(adb -s "$SERIAL" shell cmd package resolve-activity --brief -a android.intent.action.MAIN -c android.intent.category.LAUNCHER "$GAME" 2>/dev/null | tail -1 | tr -d '\r\n ')
  raw "launcher component: ${comp:-none}"
  if [ -n "$comp" ]; then
    runb 120 adb -s "$SERIAL" shell am start -W -n "$comp" || true
  else
    runb 120 adb -s "$SERIAL" shell monkey -p "$GAME" -c android.intent.category.LAUNCHER 1 || true
  fi
  local i pid=""
  FAST_ALIVE=0
  for i in 2 4 6 8 10; do
    sleep 2
    pid=$(adb -s "$SERIAL" shell pidof "$GAME" 2>/dev/null | tr -d '\r\n ' || true)
    [ -n "$pid" ] && FAST_ALIVE=$((FAST_ALIVE+1))
    raw "fastpoll t=+$((i))s pid=${pid:-none} fast_alive=$FAST_ALIVE"
  done
}

attempt_redroid_image() {
  local IMG="$1" LBL="$2"
  note "--- redroid attempt image=$IMG label=$LBL ---"
  runb 900 docker pull "$IMG" || { echo "ENV_BLOCKED pull $IMG"; return 0; }
  docker rm -f redroid-bs >/dev/null 2>&1 || true
  mkdir -p "/tmp/redroid-data-$LBL"
  runb 120 docker run -d --privileged --name redroid-bs -p 5555:5555 \
    -v "/tmp/redroid-data-$LBL:/data" "$IMG" \
    androidboot.use_memfd=true androidboot.redroid_width=1080 \
    androidboot.redroid_height=1920 androidboot.redroid_dpi=440 \
    androidboot.redroid_fps=30 || { echo "ENV_BLOCKED docker run $IMG"; return 0; }
  SERIAL="127.0.0.1:5555"
  local i booted=0
  for i in $(seq 1 24); do
    adb connect "$SERIAL" >>"$REPORT" 2>&1 || true
    if [ "$(adb -s "$SERIAL" shell getprop sys.boot_completed 2>/dev/null | tr -d '
')" = "1" ]; then booted=1; break; fi
    sleep 25
  done
  raw "redroid[$LBL] boot_completed=$booted after $((i*25))s"
  if [ "$booted" != 1 ]; then
    runb 60 docker ps -a || true
    runb 120 docker logs --tail 100 redroid-bs || true
    echo "ENV_BLOCKED boot $IMG"
    return 0
  fi
  note "redroid[$LBL] props (detection evidence):"
  for p in ro.kernel.qemu ro.boot.qemu ro.hardware ro.product.cpu.abilist ro.dalvik.vm.native.bridge ro.dalvik.vm.isa.arm64 ro.build.fingerprint ro.product.model; do
    raw "prop $p=$(adb -s "$SERIAL" shell getprop "$p" 2>/dev/null | tr -d '
')"
  done
  raw "uname_m=$(adb -s "$SERIAL" shell uname -m 2>/dev/null | tr -d '
')"
  runb 120 python3 -c "import zipfile,sys
for a in sys.argv[1:]:
    try:
        hits=[n for n in zipfile.ZipFile(a).namelist() if n.endswith('libsupercell_brawlstars.so')]
        print('libscan', a, hits)
    except Exception as e:
        print('libscan', a, 'ERR', e)" $GAME_APKS || true
  local inst_apks="" ok=0
  inst_apks=$(echo "$GAME_APKS" | tr ' ' '
' | grep -vE 'armeabi|x86' | tr '
' ' ')
  if [ "${3:-filtered}" = "full" ]; then
    inst_apks="$GAME_APKS"
    raw "install FULL apks (incl. armeabi-v7a split): $inst_apks"
    if "$T" 600 adb -s "$SERIAL" install-multiple -r $inst_apks >>"$REPORT" 2>&1; then ok=1; fi
    if [ "$ok" != 1 ]; then
      inst_apks=$(filtered_apks)
      raw "retry install filtered: $inst_apks"
      if "$T" 600 adb -s "$SERIAL" install-multiple -r $inst_apks >>"$REPORT" 2>&1; then ok=1; fi
    fi
  else
  raw "install full-minus-abi apks: $inst_apks"
  if "$T" 600 adb -s "$SERIAL" install-multiple -r $inst_apks >>"$REPORT" 2>&1; then ok=1; fi
  if [ "$ok" != 1 ]; then
    inst_apks=$(filtered_apks)
    raw "retry install filtered (no asset pack): $inst_apks"
    if "$T" 600 adb -s "$SERIAL" install-multiple -r $inst_apks >>"$REPORT" 2>&1; then ok=1; fi
  fi
  fi
  raw "redroid[$LBL] install ok=$ok"
  if [ "$ok" != 1 ]; then echo "ENV_BLOCKED install $IMG"; return 0; fi
  adb -s "$SERIAL" shell dumpsys package "$GAME" 2>/dev/null | grep -E 'primaryCpuAbi|codePath|legacyNative' >>"$REPORT" || true
  adb -s "$SERIAL" shell pm path "$GAME" >>"$REPORT" 2>&1 || true
  adb -s "$SERIAL" logcat -c >/dev/null 2>&1 || true
  note "launching game on redroid[$LBL]..."
  launch_game
  sleep 3
  note "redroid[$LBL] first-death evidence (tombstone/debug window):"
  adb -s "$SERIAL" logcat -d -b all 2>/dev/null | grep -E 'DEBUG|tombstone|backtrace|Fatal signal|>>>|pid: [0-9]+, tid:|libnb|houdini|libc\s*:|AndroidRuntime|am_crash' | head -80 >> "$REPORT" || true
  local alive has_qogo=0
  alive=$(game_alive_polls redroid 6)
  adb -s "$SERIAL" logcat -d 2>/dev/null | grep -qiE 'qo\.G|FATAL EXCEPTION|UnsatisfiedLinkError' && has_qogo=1 || true
  adb -s "$SERIAL" logcat -d -b all > "$ART/redroid-logcat-$LBL.txt" 2>/dev/null || true
  adb -s "$SERIAL" logcat -d -b all 2>/dev/null | grep -E 'Start proc|ActivityManager|AndroidRuntime|DEBUG|titan|supercell|libnb|FATAL|qo\.G|UnsatisfiedLinkError|signal|WIN DEATH|has died' | head -250 >> "$REPORT" || true
  adb -s "$SERIAL" exec-out screencap -p > "$ART/redroid-$LBL.png" 2>/dev/null || true
  [ -s "$ART/redroid-$LBL.png" ] && raw "screenshot: $ART/redroid-$LBL.png" || true
  raw "redroid[$LBL] alive=$alive qoG=$has_qogo fast_alive=$FAST_ALIVE"
  if [ "$alive" -ge 4 ] && [ "$has_qogo" != 1 ]; then
    echo "LAUNCH_STABLE"
  else
    echo "CRASHED_EARLY alive=$alive qoG=$has_qogo fast=$FAST_ALIVE img=$IMG"
  fi
}

spoof_round() {
  note "redroid spoof round: remount rw, edit build.props in place, docker restart container"
  runb 300 docker exec redroid-bs sh -c '
    id
    for d in system vendor product system_ext odm; do
      [ -f /$d/build.prop ] || continue
      mount -o remount,rw /$d 2>/dev/null || mount -o remount,rw / 2>/dev/null || true
      sed -e "s/^ro.product.model=.*/ro.product.model=Pixel 6/" -e "s/^ro.product.device=.*/ro.product.device=oriole/" -e "s/^ro.product.name=.*/ro.product.name=oriole/" -e "s/^ro.product.brand=.*/ro.product.brand=google/" -e "s/^ro.product.manufacturer=.*/ro.product.manufacturer=Google/" -e "s/^ro.build.product=.*/ro.build.product=oriole/" -e "s|^ro.build.fingerprint=.*|ro.build.fingerprint=google/oriole/oriole:12/SP1A.210812.016.C2/9985184:user/release-keys|" -e "s/^ro.build.type=.*/ro.build.type=user/" -e "s/^ro.build.tags=.*/ro.build.tags=release-keys/" -e "s/^ro.hardware=.*/ro.hardware=qcom/" -e "s/^ro.dalvik.vm.native.bridge=.*/ro.dalvik.vm.native.bridge=/" /$d/build.prop > /tmp/x.prop && cat /tmp/x.prop > /$d/build.prop && echo "edited $d" || echo "edit-failed $d"
    done
    grep -E "ro.product.model|ro.build.fingerprint" /system/build.prop
  ' || true
  runb 180 docker restart redroid-bs || true
  local i booted=0
  for i in $(seq 1 24); do
    adb connect "$SERIAL" >>"$REPORT" 2>&1 || true
    if [ "$(adb -s "$SERIAL" shell getprop sys.boot_completed 2>/dev/null | tr -d '
')" = "1" ]; then booted=1; break; fi
    sleep 10
  done
  raw "spoof-round boot_completed=$booted after $((i*10))s"
  for p in ro.product.model ro.build.fingerprint ro.hardware; do
    raw "spoofed prop $p=$(adb -s "$SERIAL" shell getprop "$p" 2>/dev/null | tr -d '
')"
  done
  adb -s "$SERIAL" shell am force-stop "$GAME" >/dev/null 2>&1 || true
  adb -s "$SERIAL" logcat -c >/dev/null 2>&1 || true
  launch_game
  local alive has_qogo=0
  alive=$(game_alive_polls redroid 6)
  adb -s "$SERIAL" logcat -d 2>/dev/null | grep -qiE 'qo\.G|FATAL EXCEPTION|UnsatisfiedLinkError' && has_qogo=1 || true
  adb -s "$SERIAL" logcat -d -b all > "$ART/redroid-logcat-spoof.txt" 2>/dev/null || true
  adb -s "$SERIAL" logcat -d -b all 2>/dev/null | grep -E 'Start proc|AndroidRuntime|FATAL|qo\.G|UnsatisfiedLinkError|has died' | head -150 >> "$REPORT" || true
  adb -s "$SERIAL" exec-out screencap -p > "$ART/redroid-spoof.png" 2>/dev/null || true
  raw "spoof round alive=$alive qoG=$has_qogo fast=$FAST_ALIVE"
  if [ "$alive" -ge 4 ] && [ "$has_qogo" != 1 ]; then echo "LAUNCH_STABLE_SPOOFED"; else echo "CRASHED_EARLY spoof alive=$alive qoG=$has_qogo fast=$FAST_ALIVE"; fi
}

run_redroid_attempts() {
  local v12="" v13="" native_ok=0
  v12=$(attempt_redroid_image redroid/redroid:12.0.0_64only-latest r12 | tail -1)
  raw "redroid r12 verdict: $v12 fast_alive=$FAST_ALIVE"
  case "$v12" in LAUNCH_STABLE*) echo "LAUNCH_STABLE"; return 0;; esac
  [ "$FAST_ALIVE" -gt 0 ] && native_ok=1
  v13=$(attempt_redroid_image redroid/redroid:13.0.0_64only-latest r13 | tail -1)
  raw "redroid r13 verdict: $v13 fast_alive=$FAST_ALIVE"
  case "$v13" in LAUNCH_STABLE*) echo "LAUNCH_STABLE"; return 0;; esac
  local v13f="" v12s="" v11s=""
  [ "$FAST_ALIVE" -gt 0 ] && native_ok=1
  v13f=$(attempt_redroid_image redroid/redroid:13.0.0-latest r13std full | tail -1)
  raw "redroid r13std verdict: $v13f fast_alive=$FAST_ALIVE"
  case "$v13f" in LAUNCH_STABLE*) echo "LAUNCH_STABLE"; return 0;; esac
  [ "$FAST_ALIVE" -gt 0 ] && native_ok=1
  v12s=$(attempt_redroid_image redroid/redroid:12.0.0-latest r12std full | tail -1)
  raw "redroid r12std verdict: $v12s fast_alive=$FAST_ALIVE"
  case "$v12s" in LAUNCH_STABLE*) echo "LAUNCH_STABLE"; return 0;; esac
  [ "$FAST_ALIVE" -gt 0 ] && native_ok=1
  v11s=$(attempt_redroid_image redroid/redroid:11.0.0-latest r11std full | tail -1)
  raw "redroid r11std verdict: $v11s fast_alive=$FAST_ALIVE"
  case "$v11s" in LAUNCH_STABLE*) echo "LAUNCH_STABLE"; return 0;; esac
  [ "$FAST_ALIVE" -gt 0 ] && native_ok=1
  if [ "$FAST_ALIVE" -gt 0 ] || [ "$native_ok" = 1 ]; then
    spoof_round | tail -1
  else
    echo "CRASHED_EARLY native-load failed on all images (spoof round not applicable)"
  fi
  # final decisive round: r11std reached sandboxed native; hold the process
  # stable by clearing the activity after launch and sample 70s directly.
  note "--- redroid final: r11std hold round (am clear-task after launch) ---"
  docker rm -f redroid-bs >/dev/null 2>&1 || true
  mkdir -p /tmp/redroid-data-r11hold
  runb 120 docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data-r11hold:/data redroid/redroid:11.0.0-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30 || { echo "ENV_BLOCKED r11hold docker run"; return 0; }
  SERIAL="127.0.0.1:5555"
  local i booted=0
  for i in $(seq 1 24); do
    adb connect "$SERIAL" >>"$REPORT" 2>&1 || true
    if [ "$(adb -s "$SERIAL" shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ]; then booted=1; break; fi
    sleep 25
  done
  raw "r11hold boot_completed=$booted after $((i*25))s"
  if [ "$booted" != 1 ]; then echo "ENV_BLOCKED r11hold boot"; return 0; fi
  runb 600 adb -s "$SERIAL" install-multiple -r $GAME_APKS >>"$REPORT" 2>&1 || true
  adb -s "$SERIAL" logcat -c >/dev/null 2>&1 || true
  launch_game
  runb 60 adb -s "$SERIAL" shell am clear-task "$GAME" >>"$REPORT" 2>&1 || true
  local j hpid="" stable=0 first_hpid=""
  for j in $(seq 1 7); do
    sleep 10
    hpid=$(adb -s "$SERIAL" shell pidof "$GAME" 2>/dev/null | tr -d '\r\n ' || true)
    if [ -n "$hpid" ]; then
      [ -z "$first_hpid" ] && first_hpid="$hpid"
      [ "$hpid" = "$first_hpid" ] && stable=$((stable+1))
    fi
    raw "r11hold t=+$((j*10))s pid=${hpid:-none} first_pid=${first_hpid:-none} same_pid_polls=$stable"
  done
  adb -s "$SERIAL" logcat -d -b all > "$ART/redroid-logcat-r11hold.txt" 2>/dev/null || true
  adb -s "$SERIAL" logcat -d -b all 2>/dev/null | grep -E 'Start proc|AndroidRuntime|FATAL|has died|am_crash|am_proc_died' | head -120 >> "$REPORT" || true
  adb -s "$SERIAL" exec-out screencap -p > "$ART/redroid-r11hold.png" 2>/dev/null || true
  [ -s "$ART/redroid-r11hold.png" ] && raw "screenshot: $ART/redroid-r11hold.png" || true
  if [ "$stable" -ge 4 ]; then
    echo "LAUNCH_STABLE_R11HOLD same_pid_polls=$stable"
  else
    echo "CRASHED_EARLY r11hold same_pid_polls=$stable"
  fi
}

case "$DROIDLOOM_RESULT" in
  LAUNCH_STABLE*) REDROID_RESULT="SKIPPED (droidloom stable)" ;;
  *)
    note "starting attempt 2 (Redroid)..."
    out=$(run_redroid_attempts 2>&1 | tail -1)
    case "$out" in
      LAUNCH_STABLE*) REDROID_RESULT="$out" ;;
      CRASHED_EARLY*) REDROID_RESULT="$out" ;;
      *) REDROID_RESULT="ENV_BLOCKED (${out:-no output})" ;;
    esac
    ;;
esac
raw "REDROID_RESULT: $REDROID_RESULT"
docker rm -f redroid-bs >/dev/null 2>&1 || true

OVERALL="FAILED"
case "$DROIDLOOM_RESULT$REDROID_RESULT" in
  *LAUNCH_STABLE*) OVERALL="LAUNCH_STABLE" ;;
esac
raw "OVERALL: $OVERALL"
note "done. DROIDLOOM=[$DROIDLOOM_RESULT] REDROID=[$REDROID_RESULT] OVERALL=$OVERALL"
exit 0
