# گزارش تست بازی روی امولاتور ARM64 نیتیو (macOS)

این فایل توسط جاب `game-test-arm` در CI پر می‌شود (امولاتور arm64-v8a نیتیو
روی رانر macos-15، بدون ترجمه باینری). روش و نتایج در `docs/GAME_EMULATOR_TEST.md`.

---
## Run 52626796450 (macOS/ARM64) — 2026-12-29T23:37:41Z — sha e9cbb2c
=== manual ARM64 emulator launch (v5) ===
sdkroot=/Users/runner/Library/Android/sdk
emulator_bin=/Users/runner/Library/Android/sdk/emulator/emulator avdmanager_bin=/Users/runner/Library/Android/sdk/cmdline-tools/latest/bin/avdmanager adb_bin=/Users/runner/Library/Android/sdk/platform-tools/adb
Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
Copyright (C) 2006-2024 The Android Open Source Project and many others.
This program is a derivative of the QEMU CPU emulator (www.qemu.org).
advancedFeatures.ini
build.prop
data
encryptionkey.img
kernel-ranchu
NOTICE.txt
package.xml
ramdisk.img
Loading local repository...                                                     [=========                              ] 25% Loading local repository...       [=========                              ] 25% Fetch remote repository...        [=======================================] 100% Fetch remote repository...       
Auto-selecting single ABI arm64-v8a
yes: stdout: Broken pipe
--- launching emulator -gpu host ---
GAME_TEST_SCRIPT v5 (manual ARM launch support; root/su/remount diagnostics; sed success tracking) host_date=2026-12-29T22:42:07Z

---
## Run 52638563935 (macOS/ARM64) — 2026-12-30T00:28:22Z — sha 94c58b2
=== manual ARM64 emulator launch (v6 self-healing) ===
sdkroot=/Users/runner/Library/Android/sdk
emulator_bin=/Users/runner/Library/Android/sdk/emulator/emulator avdmanager_bin=/Users/runner/Library/Android/sdk/cmdline-tools/latest/bin/avdmanager adb_bin=/Users/runner/Library/Android/sdk/platform-tools/adb
Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
Copyright (C) 2006-2024 The Android Open Source Project and many others.
This program is a derivative of the QEMU CPU emulator (www.qemu.org).
advancedFeatures.ini
build.prop
data
encryptionkey.img
kernel-ranchu
NOTICE.txt
package.xml
ramdisk.img
Loading local repository...                                                     [=========                              ] 25% Loading local repository...       [=========                              ] 25% Fetch remote repository...        [=======================================] 100% Fetch remote repository...       
Auto-selecting single ABI arm64-v8a
yes: stdout: Broken pipe
launched swiftshader_indirect pid=4714 at 00:14:23
swiftshader boot FAILED rc=2
--- emulator-boot.log (swiftshader failed) ---
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
launched host gpu pid=4907 at 00:14:32
host gpu boot FAILED rc=2
--- emulator-boot2.log (host failed) ---
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
GAME_TEST_SCRIPT v6 (bounded adb/boot waits only - no unbounded wait-for-device) host_date=2026-12-30T00:14:37Z
==> waiting for boot_completed (up to 600s, bounded polling)...
--- emu log snapshot 00:15:22 ---
==> emulator-boot.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options

==> emulator-boot2.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
--- emu log snapshot 00:16:07 ---
==> emulator-boot.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options

==> emulator-boot2.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
--- emu log snapshot 00:16:52 ---
==> emulator-boot.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options

==> emulator-boot2.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
--- emu log snapshot 00:17:37 ---
==> emulator-boot.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options

==> emulator-boot2.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
--- emu log snapshot 00:18:22 ---
==> emulator-boot.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options

==> emulator-boot2.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
--- emu log snapshot 00:19:07 ---
==> emulator-boot.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options

==> emulator-boot2.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
--- emu log snapshot 00:19:52 ---
==> emulator-boot.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options

==> emulator-boot2.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
--- emu log snapshot 00:20:38 ---
==> emulator-boot.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options

==> emulator-boot2.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
--- emu log snapshot 00:21:23 ---
==> emulator-boot.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options

==> emulator-boot2.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
--- emu log snapshot 00:22:08 ---
==> emulator-boot.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options

==> emulator-boot2.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
--- emu log snapshot 00:22:53 ---
==> emulator-boot.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options

==> emulator-boot2.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
--- emu log snapshot 00:23:38 ---
==> emulator-boot.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options

==> emulator-boot2.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
--- emu log snapshot 00:24:23 ---
==> emulator-boot.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options

==> emulator-boot2.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
sys.boot_completed=
==> device:  Android  abi= abis= native_bridge= screen=1080x1920
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version: 
==> spoofing emulator identity via build.prop rewrite + reboot
--- indicator props (before) ---
selinux_enforce= uname_m=
cpuinfo_head: 
adb_root_out=get-state error: no devices/emulators found 
--- emu log snapshot 00:25:08 ---
==> emulator-boot.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options

==> emulator-boot2.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
--- emu log snapshot 00:25:54 ---
==> emulator-boot.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options

==> emulator-boot2.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
--- emu log snapshot 00:26:39 ---
==> emulator-boot.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options

==> emulator-boot2.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
--- emu log snapshot 00:27:24 ---
==> emulator-boot.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options

==> emulator-boot2.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
uid_after_adb_root= su_probe=adb: no devices/emulators found 
adb_remount_out=adb: no devices/emulators found 
build.prop files edited: 0
--- indicator props (after) ---
selinux_enforce= uname_m=
cpuinfo_head: 
LIBS dir=game-apks-arm64 file=config.armeabi_v7a.apk arm64=0 arm32=15 x64=0 x86=0 sample=lib/armeabi-v7a/libsupercell_brawlstars.so
LIBS dir=game-apks-uni file=config.armeabi_v7a.apk arm64=0 arm32=15 x64=0 x86=0 sample=lib/armeabi-v7a/libsupercell_brawlstars.so
LIBS dir=game-apks-x64 file=config.arm64_v8a.apk arm64=13 arm32=0 x64=0 x86=0 sample=lib/arm64-v8a/libsupercell_brawlstars.so
==> zip scan chosen bundle dir: game-apks-x64
signer com.supercell.brawlstars.apk: 
signer config.arm64_v8a.apk: 
signer config.en.apk: 
signer config.mdpi.apk: 
--- emu log snapshot 00:28:09 ---
==> emulator-boot.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options

==> emulator-boot2.log <==
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
signer googleplay_asset_pack.apk: 
==> strategy dir=game-apks-x64 mode=filtered installer=1 files=5
adb: no devices/emulators found
strategy filtered install FAILED
==> strategy filtered/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
adb: no devices/emulators found
strategy filtered install FAILED
==> strategy filtered/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack installer=1 files=4
adb: no devices/emulators found
strategy nopack install FAILED
==> strategy nopack/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack installer=0 files=4
adb: no devices/emulators found
strategy nopack install FAILED
==> strategy nopack/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full installer=1 files=5
adb: no devices/emulators found
strategy full install FAILED
==> strategy full/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
adb: no devices/emulators found
strategy filtered install FAILED
==> game install strategy used: none
primaryCpuAbi after install: 
game version: 
game paths: 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)
--- final emu logs ---
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
/Users/runner/work/_temp/18381e47-a320-4237-a16e-ccc0c3cac10b.sh: line 50:  5082 Terminated: 15          ( while true; do
    sleep 45; { echo "--- emu log snapshot $(date -u +%T) ---"; tail -12 emulator-boot.log emulator-boot2.log 2> /dev/null; } >> game-test-artifacts/report.txt 2>&1;
done )
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
INFO         | Found systemPath /Users/runner/Library/Android/sdk/system-images/android-33/google_apis_playstore/arm64-v8a/
unknown option: -disk-size
please use -help for a list of valid options
