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
