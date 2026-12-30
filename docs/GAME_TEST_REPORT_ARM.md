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

---
## Run 52654487300 (macOS/ARM64) — 2026-12-30T01:42:04Z — sha e176ff7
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
AVD config disk size: disk.dataPartition.size=6G
launched swiftshader_indirect pid=7428 at 01:41:45
swiftshader boot FAILED rc=2
--- emulator-boot.log (swiftshader failed) ---
INFO         | queryConfigs: Host EGL config 0x600000e91e30 was not added
INFO         | Initializing VkEmulation features:
INFO         |     glInteropSupported: false
INFO         |     useDeferredCommands: true
INFO         |     createResourceWithRequirements: true
INFO         |     useVulkanComposition: false
INFO         |     useVulkanNativeSwapchain: false
INFO         |     enable guestRenderDoc: false
INFO         |     enable Ycbcr emulation: false
INFO         |     guestVulkanOnly: false
INFO         |     useDedicatedAllocations: false
INFO         |     guestVulkanMaxApiVersion: 1.3.0
INFO         |     enableProtectedMemoryEmulation: false
INFO         |     VulkanDisableShaderFloatControls2: disabled ((vk_util::extensionSupported(mDeviceInfo.extensions, VK_KHR_SHADER_FLOAT_CONTROLS_2_EXTENSION_NAME) || mDeviceInfo.physdevProps.apiVersion >= VK_API_VERSION_1_4) && mDeviceInfo.physdevProps.vendorID == 0x1010)
INFO         | Graphics Adapter Vendor Google (Google Inc. (Google))
INFO         | Graphics Adapter Android Emulator OpenGL ES Translator (ANGLE (Google, Vulkan 1.3.0 (SwiftShader Device (LLVM 10.0.0) (0x0000C0DE)), SwiftShader driver-5.0.0))
INFO         | Graphics API Version OpenGL ES 3.0 (OpenGL ES 3.1.0 (ANGLE 2.1.1 git hash: fbf66f49c7cc))
INFO         | Graphics API Extensions GL_OES_EGL_sync GL_OES_EGL_image GL_OES_EGL_image_external GL_OES_depth24 GL_OES_depth32 GL_OES_element_index_uint GL_OES_texture_float GL_OES_texture_float_linear GL_OES_compressed_paletted_texture GL_OES_compressed_ETC1_RGB8_texture GL_OES_depth_texture GL_OES_texture_half_float GL_OES_texture_half_float_linear GL_OES_packed_depth_stencil GL_OES_vertex_half_float GL_OES_standard_derivatives GL_OES_texture_npot GL_OES_rgb8_rgba8 GL_OVR_multiview2 GL_EXT_color_buffer_float GL_EXT_color_buffer_half_float GL_EXT_texture_format_BGRA8888 GL_APPLE_texture_format_BGRA8888 GL_EXT_draw_buffers_indexed GL_EXT_clip_cull_distance 
INFO         | Graphics Device Extensions N/A
INFO         | Disabling sparse binding feature support
INFO         | Sending adb public key [QAAAAKmW9B9nkjNrVf3sNTqHhujQTH8HCdDX3LbppBdTmLWEUnVK0pQYXsRZefA++6Ytp9h4UlCxRc0SyGFquRu6ewsxuhAhsZKA3fr4Wn8ZQQ3iFGXagByMbNdTa8jOgsw8nuhizc+J7beLrK1t/m4fYG8sc8I/Y0FJIacD6zWrHxfWRYIcKDDAJkwEKBPyBO7DgLH949y9iwzsSei7zvN6+Un+0zyPEnkk1TlLqSKPEDtDvL3kor2CTaQieXiTlubpsTmzGlyr95uNt3EY0lzNcGAVdvTKvDZE1hN7+GfbVurOfc/BKDDPmWqyqYRCTg0tKNf4sn4m38W9KdXMZn5b2lH2fHfDcgxg/snDiSRnKjtEVQnS+g98A5SFdMbNSlV9uG5ZHcVWk/tx+Fhn0ibCB5ezsTzvuMlaQdvGLTFjPxPsg2Bu3VmhHeErmkHAIGhUzEqW+a1nsDRBC53aqOKhwe0pl55amVWlrBPpr/+4l9IlfCqj7qeDVALyWSPIK6BnSKy1YYl5L9ap2/qI45fkrTeK5Ai5num86WM2Dco0RLvIQltjJ9aVkuKd9N4erUaT8JFHH7Lud5jhg7tI//0VgCxGSxDwFLqRCx6LRx65aqr3GpGmv5uicHu5w4roaA0QMhXtgdZHrvGJp9PJTQGeQEXKOpsnFQbPEGmlx5Fq7LaVNbbKRAEAAQA= runner@unknown]
INFO         | Userspace boot properties:
INFO         |   androidboot.boot_devices=a003600.virtio_mmio
INFO         |   androidboot.dalvik.vm.heapsize=576m
INFO         |   androidboot.debug.hwui.renderer=skiagl
INFO         |   androidboot.debug.sf.nobootanimation=1
INFO         |   androidboot.hardware=ranchu
INFO         |   androidboot.hardware.gltransport=pipe
INFO         |   androidboot.hardware.vulkan=ranchu
INFO         |   androidboot.logcat=*:V
INFO         |   androidboot.opengles.version=196609
INFO         |   androidboot.qemu=1
INFO         |   androidboot.qemu.adb.pubkey=QAAAAKmW9B9nkjNrVf3sNTqHhujQTH8HCdDX3LbppBdTmLWEUnVK0pQYXsRZefA++6Ytp9h4UlCxRc0SyGFquRu6ewsxuhAhsZKA3fr4Wn8ZQQ3iFGXagByMbNdTa8jOgsw8nuhizc+J7beLrK1t/m4fYG8sc8I/Y0FJIacD6zWrHxfWRYIcKDDAJkwEKBPyBO7DgLH949y9iwzsSei7zvN6+Un+0zyPEnkk1TlLqSKPEDtDvL3kor2CTaQieXiTlubpsTmzGlyr95uNt3EY0lzNcGAVdvTKvDZE1hN7+GfbVurOfc/BKDDPmWqyqYRCTg0tKNf4sn4m38W9KdXMZn5b2lH2fHfDcgxg/snDiSRnKjtEVQnS+g98A5SFdMbNSlV9uG5ZHcVWk/tx+Fhn0ibCB5ezsTzvuMlaQdvGLTFjPxPsg2Bu3VmhHeErmkHAIGhUzEqW+a1nsDRBC53aqOKhwe0pl55amVWlrBPpr/+4l9IlfCqj7qeDVALyWSPIK6BnSKy1YYl5L9ap2/qI45fkrTeK5Ai5num86WM2Dco0RLvIQltjJ9aVkuKd9N4erUaT8JFHH7Lud5jhg7tI//0VgCxGSxDwFLqRCx6LRx65aqr3GpGmv5uicHu5w4roaA0QMhXtgdZHrvGJp9PJTQGeQEXKOpsnFQbPEGmlx5Fq7LaVNbbKRAEAAQA= runner@unknown
INFO         |   androidboot.qemu.avd_name=gametest
INFO         |   androidboot.qemu.camera_hq_edge_processing=0
INFO         |   androidboot.qemu.camera_protocol_ver=1
INFO         |   androidboot.qemu.cpuvulkan.version=4202496
INFO         |   androidboot.qemu.gltransport.drawFlushInterval=800
INFO         |   androidboot.qemu.gltransport.name=pipe
INFO         |   androidboot.qemu.hwcodec.avcdec=2
INFO         |   androidboot.qemu.hwcodec.hevcdec=2
INFO         |   androidboot.qemu.hwcodec.vpxdec=2
INFO         |   androidboot.qemu.settings.system.screen_off_timeout=2147483647
INFO         |   androidboot.qemu.skin=1080x2400
INFO         |   androidboot.qemu.virtiowifi=1
INFO         |   androidboot.qemu.vsync=60
INFO         |   androidboot.serialno=EMULATOR37X3X10X0
INFO         |   androidboot.vbmeta.digest=adbe2577bab03757c92cedfb7302ea5dd3ef6292f80234c150d6de65dc793e9c
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6592
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
HVF error: HV_UNSUPPORTED
qemu-system-aarch64-headless: failed to initialize HVF: Invalid argument
WARNING      | QEMU main loop exits abnormally with code 1
INFO         | Wait for emulator (pid 7428) 10 seconds to shutdown gracefully before kill;you can set environment variable ANDROID_EMULATOR_WAIT_TIME_BEFORE_KILL(in seconds) to change the default value (20 seconds)

INFO         | Wait for emulator (pid 7428) 20 seconds to shutdown gracefully before kill;you can set environment variable ANDROID_EMULATOR_WAIT_TIME_BEFORE_KILL(in seconds) to change the default value (20 seconds)

INFO         | removeAll
launched host gpu pid=7708 at 01:41:53
host gpu boot FAILED rc=2
--- emulator-boot2.log (host failed) ---
INFO         | Initializing VkEmulation features:
INFO         |     glInteropSupported: false
INFO         |     useDeferredCommands: true
INFO         |     createResourceWithRequirements: true
INFO         |     useVulkanComposition: false
INFO         |     useVulkanNativeSwapchain: false
INFO         |     enable guestRenderDoc: false
INFO         |     enable Ycbcr emulation: false
INFO         |     guestVulkanOnly: false
INFO         |     useDedicatedAllocations: false
INFO         |     guestVulkanMaxApiVersion: 1.3.0
INFO         |     enableProtectedMemoryEmulation: false
INFO         |     VulkanDisableShaderFloatControls2: disabled ((vk_util::extensionSupported(mDeviceInfo.extensions, VK_KHR_SHADER_FLOAT_CONTROLS_2_EXTENSION_NAME) || mDeviceInfo.physdevProps.apiVersion >= VK_API_VERSION_1_4) && mDeviceInfo.physdevProps.vendorID == 0x1010)
INFO         | Graphics Adapter Vendor Google (Apple Inc.)
INFO         | Graphics Adapter Android Emulator OpenGL ES Translator (Apple Software Renderer)
INFO         | Graphics API Version OpenGL ES 2.0 (2.1 APPLE-21.1.1)
INFO         | Graphics API Extensions GL_OES_EGL_sync GL_OES_EGL_image GL_OES_EGL_image_external GL_OES_depth24 GL_OES_depth32 GL_OES_element_index_uint GL_OES_texture_float GL_OES_texture_float_linear GL_OES_compressed_paletted_texture GL_OES_compressed_ETC1_RGB8_texture GL_OES_depth_texture GL_OES_texture_half_float GL_OES_texture_half_float_linear GL_OES_packed_depth_stencil GL_OES_vertex_half_float GL_OES_texture_npot GL_EXT_color_buffer_float GL_EXT_texture_format_BGRA8888 GL_APPLE_texture_format_BGRA8888 
INFO         | Graphics Device Extensions N/A
INFO         | Disabling sparse binding feature support
INFO         | Sending adb public key [QAAAAKmW9B9nkjNrVf3sNTqHhujQTH8HCdDX3LbppBdTmLWEUnVK0pQYXsRZefA++6Ytp9h4UlCxRc0SyGFquRu6ewsxuhAhsZKA3fr4Wn8ZQQ3iFGXagByMbNdTa8jOgsw8nuhizc+J7beLrK1t/m4fYG8sc8I/Y0FJIacD6zWrHxfWRYIcKDDAJkwEKBPyBO7DgLH949y9iwzsSei7zvN6+Un+0zyPEnkk1TlLqSKPEDtDvL3kor2CTaQieXiTlubpsTmzGlyr95uNt3EY0lzNcGAVdvTKvDZE1hN7+GfbVurOfc/BKDDPmWqyqYRCTg0tKNf4sn4m38W9KdXMZn5b2lH2fHfDcgxg/snDiSRnKjtEVQnS+g98A5SFdMbNSlV9uG5ZHcVWk/tx+Fhn0ibCB5ezsTzvuMlaQdvGLTFjPxPsg2Bu3VmhHeErmkHAIGhUzEqW+a1nsDRBC53aqOKhwe0pl55amVWlrBPpr/+4l9IlfCqj7qeDVALyWSPIK6BnSKy1YYl5L9ap2/qI45fkrTeK5Ai5num86WM2Dco0RLvIQltjJ9aVkuKd9N4erUaT8JFHH7Lud5jhg7tI//0VgCxGSxDwFLqRCx6LRx65aqr3GpGmv5uicHu5w4roaA0QMhXtgdZHrvGJp9PJTQGeQEXKOpsnFQbPEGmlx5Fq7LaVNbbKRAEAAQA= runner@unknown]
INFO         | Userspace boot properties:
INFO         |   androidboot.boot_devices=a003600.virtio_mmio
INFO         |   androidboot.dalvik.vm.heapsize=576m
INFO         |   androidboot.debug.hwui.renderer=skiagl
INFO         |   androidboot.debug.sf.nobootanimation=1
INFO         |   androidboot.hardware=ranchu
INFO         |   androidboot.hardware.gltransport=pipe
INFO         |   androidboot.hardware.vulkan=ranchu
INFO         |   androidboot.logcat=*:V
INFO         |   androidboot.opengles.version=131072
INFO         |   androidboot.qemu=1
INFO         |   androidboot.qemu.adb.pubkey=QAAAAKmW9B9nkjNrVf3sNTqHhujQTH8HCdDX3LbppBdTmLWEUnVK0pQYXsRZefA++6Ytp9h4UlCxRc0SyGFquRu6ewsxuhAhsZKA3fr4Wn8ZQQ3iFGXagByMbNdTa8jOgsw8nuhizc+J7beLrK1t/m4fYG8sc8I/Y0FJIacD6zWrHxfWRYIcKDDAJkwEKBPyBO7DgLH949y9iwzsSei7zvN6+Un+0zyPEnkk1TlLqSKPEDtDvL3kor2CTaQieXiTlubpsTmzGlyr95uNt3EY0lzNcGAVdvTKvDZE1hN7+GfbVurOfc/BKDDPmWqyqYRCTg0tKNf4sn4m38W9KdXMZn5b2lH2fHfDcgxg/snDiSRnKjtEVQnS+g98A5SFdMbNSlV9uG5ZHcVWk/tx+Fhn0ibCB5ezsTzvuMlaQdvGLTFjPxPsg2Bu3VmhHeErmkHAIGhUzEqW+a1nsDRBC53aqOKhwe0pl55amVWlrBPpr/+4l9IlfCqj7qeDVALyWSPIK6BnSKy1YYl5L9ap2/qI45fkrTeK5Ai5num86WM2Dco0RLvIQltjJ9aVkuKd9N4erUaT8JFHH7Lud5jhg7tI//0VgCxGSxDwFLqRCx6LRx65aqr3GpGmv5uicHu5w4roaA0QMhXtgdZHrvGJp9PJTQGeQEXKOpsnFQbPEGmlx5Fq7LaVNbbKRAEAAQA= runner@unknown
INFO         |   androidboot.qemu.avd_name=gametest
INFO         |   androidboot.qemu.camera_hq_edge_processing=0
INFO         |   androidboot.qemu.camera_protocol_ver=1
INFO         |   androidboot.qemu.cpuvulkan.version=4202496
INFO         |   androidboot.qemu.gltransport.drawFlushInterval=800
INFO         |   androidboot.qemu.gltransport.name=pipe
INFO         |   androidboot.qemu.hwcodec.avcdec=2
INFO         |   androidboot.qemu.hwcodec.hevcdec=2
INFO         |   androidboot.qemu.hwcodec.vpxdec=2
INFO         |   androidboot.qemu.settings.system.screen_off_timeout=2147483647
INFO         |   androidboot.qemu.skin=1080x2400
INFO         |   androidboot.qemu.virtiowifi=1
INFO         |   androidboot.qemu.vsync=60
INFO         |   androidboot.serialno=EMULATOR37X3X10X0
INFO         |   androidboot.vbmeta.digest=adbe2577bab03757c92cedfb7302ea5dd3ef6292f80234c150d6de65dc793e9c
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6592
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
HVF error: HV_UNSUPPORTED
qemu-system-aarch64-headless: failed to initialize HVF: Invalid argument
WARNING      | QEMU main loop exits abnormally with code 1
INFO         | Wait for emulator (pid 7708) 10 seconds to shutdown gracefully before kill;you can set environment variable ANDROID_EMULATOR_WAIT_TIME_BEFORE_KILL(in seconds) to change the default value (20 seconds)

INFO         | Wait for emulator (pid 7708) 20 seconds to shutdown gracefully before kill;you can set environment variable ANDROID_EMULATOR_WAIT_TIME_BEFORE_KILL(in seconds) to change the default value (20 seconds)

INFO         | removeAll
INFO         | Activated packet streamer for bluetooth emulation
EMULATOR_BOOT_FAILED both GPU modes - skipping game script
--- final emu logs ---
INFO         | Sending adb public key [QAAAAKmW9B9nkjNrVf3sNTqHhujQTH8HCdDX3LbppBdTmLWEUnVK0pQYXsRZefA++6Ytp9h4UlCxRc0SyGFquRu6ewsxuhAhsZKA3fr4Wn8ZQQ3iFGXagByMbNdTa8jOgsw8nuhizc+J7beLrK1t/m4fYG8sc8I/Y0FJIacD6zWrHxfWRYIcKDDAJkwEKBPyBO7DgLH949y9iwzsSei7zvN6+Un+0zyPEnkk1TlLqSKPEDtDvL3kor2CTaQieXiTlubpsTmzGlyr95uNt3EY0lzNcGAVdvTKvDZE1hN7+GfbVurOfc/BKDDPmWqyqYRCTg0tKNf4sn4m38W9KdXMZn5b2lH2fHfDcgxg/snDiSRnKjtEVQnS+g98A5SFdMbNSlV9uG5ZHcVWk/tx+Fhn0ibCB5ezsTzvuMlaQdvGLTFjPxPsg2Bu3VmhHeErmkHAIGhUzEqW+a1nsDRBC53aqOKhwe0pl55amVWlrBPpr/+4l9IlfCqj7qeDVALyWSPIK6BnSKy1YYl5L9ap2/qI45fkrTeK5Ai5num86WM2Dco0RLvIQltjJ9aVkuKd9N4erUaT8JFHH7Lud5jhg7tI//0VgCxGSxDwFLqRCx6LRx65aqr3GpGmv5uicHu5w4roaA0QMhXtgdZHrvGJp9PJTQGeQEXKOpsnFQbPEGmlx5Fq7LaVNbbKRAEAAQA= runner@unknown]
INFO         | Userspace boot properties:
INFO         |   androidboot.boot_devices=a003600.virtio_mmio
INFO         |   androidboot.dalvik.vm.heapsize=576m
INFO         |   androidboot.debug.hwui.renderer=skiagl
INFO         |   androidboot.debug.sf.nobootanimation=1
INFO         |   androidboot.hardware=ranchu
INFO         |   androidboot.hardware.gltransport=pipe
INFO         |   androidboot.hardware.vulkan=ranchu
INFO         |   androidboot.logcat=*:V
INFO         |   androidboot.opengles.version=196609
INFO         |   androidboot.qemu=1
INFO         |   androidboot.qemu.adb.pubkey=QAAAAKmW9B9nkjNrVf3sNTqHhujQTH8HCdDX3LbppBdTmLWEUnVK0pQYXsRZefA++6Ytp9h4UlCxRc0SyGFquRu6ewsxuhAhsZKA3fr4Wn8ZQQ3iFGXagByMbNdTa8jOgsw8nuhizc+J7beLrK1t/m4fYG8sc8I/Y0FJIacD6zWrHxfWRYIcKDDAJkwEKBPyBO7DgLH949y9iwzsSei7zvN6+Un+0zyPEnkk1TlLqSKPEDtDvL3kor2CTaQieXiTlubpsTmzGlyr95uNt3EY0lzNcGAVdvTKvDZE1hN7+GfbVurOfc/BKDDPmWqyqYRCTg0tKNf4sn4m38W9KdXMZn5b2lH2fHfDcgxg/snDiSRnKjtEVQnS+g98A5SFdMbNSlV9uG5ZHcVWk/tx+Fhn0ibCB5ezsTzvuMlaQdvGLTFjPxPsg2Bu3VmhHeErmkHAIGhUzEqW+a1nsDRBC53aqOKhwe0pl55amVWlrBPpr/+4l9IlfCqj7qeDVALyWSPIK6BnSKy1YYl5L9ap2/qI45fkrTeK5Ai5num86WM2Dco0RLvIQltjJ9aVkuKd9N4erUaT8JFHH7Lud5jhg7tI//0VgCxGSxDwFLqRCx6LRx65aqr3GpGmv5uicHu5w4roaA0QMhXtgdZHrvGJp9PJTQGeQEXKOpsnFQbPEGmlx5Fq7LaVNbbKRAEAAQA= runner@unknown
INFO         |   androidboot.qemu.avd_name=gametest
INFO         |   androidboot.qemu.camera_hq_edge_processing=0
INFO         |   androidboot.qemu.camera_protocol_ver=1
INFO         |   androidboot.qemu.cpuvulkan.version=4202496
INFO         |   androidboot.qemu.gltransport.drawFlushInterval=800
INFO         |   androidboot.qemu.gltransport.name=pipe
INFO         |   androidboot.qemu.hwcodec.avcdec=2
INFO         |   androidboot.qemu.hwcodec.hevcdec=2
INFO         |   androidboot.qemu.hwcodec.vpxdec=2
INFO         |   androidboot.qemu.settings.system.screen_off_timeout=2147483647
INFO         |   androidboot.qemu.skin=1080x2400
INFO         |   androidboot.qemu.virtiowifi=1
INFO         |   androidboot.qemu.vsync=60
INFO         |   androidboot.serialno=EMULATOR37X3X10X0
INFO         |   androidboot.vbmeta.digest=adbe2577bab03757c92cedfb7302ea5dd3ef6292f80234c150d6de65dc793e9c
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6592
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
HVF error: HV_UNSUPPORTED
qemu-system-aarch64-headless: failed to initialize HVF: Invalid argument
WARNING      | QEMU main loop exits abnormally with code 1
INFO         | Wait for emulator (pid 7428) 10 seconds to shutdown gracefully before kill;you can set environment variable ANDROID_EMULATOR_WAIT_TIME_BEFORE_KILL(in seconds) to change the default value (20 seconds)

INFO         | Wait for emulator (pid 7428) 20 seconds to shutdown gracefully before kill;you can set environment variable ANDROID_EMULATOR_WAIT_TIME_BEFORE_KILL(in seconds) to change the default value (20 seconds)

INFO         | removeAll
/Users/runner/work/_temp/4acfa48d-0ca4-4a8e-9579-5305671fe5bc.sh: line 62:  7735 Terminated: 15          ( while true; do
    sleep 45; { echo "--- emu log snapshot $(date -u +%T) ---"; tail -12 emulator-boot.log emulator-boot2.log 2> /dev/null; } >> game-test-artifacts/report.txt 2>&1;
done )
INFO         | Userspace boot properties:
INFO         |   androidboot.boot_devices=a003600.virtio_mmio
INFO         |   androidboot.dalvik.vm.heapsize=576m
INFO         |   androidboot.debug.hwui.renderer=skiagl
INFO         |   androidboot.debug.sf.nobootanimation=1
INFO         |   androidboot.hardware=ranchu
INFO         |   androidboot.hardware.gltransport=pipe
INFO         |   androidboot.hardware.vulkan=ranchu
INFO         |   androidboot.logcat=*:V
INFO         |   androidboot.opengles.version=131072
INFO         |   androidboot.qemu=1
INFO         |   androidboot.qemu.adb.pubkey=QAAAAKmW9B9nkjNrVf3sNTqHhujQTH8HCdDX3LbppBdTmLWEUnVK0pQYXsRZefA++6Ytp9h4UlCxRc0SyGFquRu6ewsxuhAhsZKA3fr4Wn8ZQQ3iFGXagByMbNdTa8jOgsw8nuhizc+J7beLrK1t/m4fYG8sc8I/Y0FJIacD6zWrHxfWRYIcKDDAJkwEKBPyBO7DgLH949y9iwzsSei7zvN6+Un+0zyPEnkk1TlLqSKPEDtDvL3kor2CTaQieXiTlubpsTmzGlyr95uNt3EY0lzNcGAVdvTKvDZE1hN7+GfbVurOfc/BKDDPmWqyqYRCTg0tKNf4sn4m38W9KdXMZn5b2lH2fHfDcgxg/snDiSRnKjtEVQnS+g98A5SFdMbNSlV9uG5ZHcVWk/tx+Fhn0ibCB5ezsTzvuMlaQdvGLTFjPxPsg2Bu3VmhHeErmkHAIGhUzEqW+a1nsDRBC53aqOKhwe0pl55amVWlrBPpr/+4l9IlfCqj7qeDVALyWSPIK6BnSKy1YYl5L9ap2/qI45fkrTeK5Ai5num86WM2Dco0RLvIQltjJ9aVkuKd9N4erUaT8JFHH7Lud5jhg7tI//0VgCxGSxDwFLqRCx6LRx65aqr3GpGmv5uicHu5w4roaA0QMhXtgdZHrvGJp9PJTQGeQEXKOpsnFQbPEGmlx5Fq7LaVNbbKRAEAAQA= runner@unknown
INFO         |   androidboot.qemu.avd_name=gametest
INFO         |   androidboot.qemu.camera_hq_edge_processing=0
INFO         |   androidboot.qemu.camera_protocol_ver=1
INFO         |   androidboot.qemu.cpuvulkan.version=4202496
INFO         |   androidboot.qemu.gltransport.drawFlushInterval=800
INFO         |   androidboot.qemu.gltransport.name=pipe
INFO         |   androidboot.qemu.hwcodec.avcdec=2
INFO         |   androidboot.qemu.hwcodec.hevcdec=2
INFO         |   androidboot.qemu.hwcodec.vpxdec=2
INFO         |   androidboot.qemu.settings.system.screen_off_timeout=2147483647
INFO         |   androidboot.qemu.skin=1080x2400
INFO         |   androidboot.qemu.virtiowifi=1
INFO         |   androidboot.qemu.vsync=60
INFO         |   androidboot.serialno=EMULATOR37X3X10X0
INFO         |   androidboot.vbmeta.digest=adbe2577bab03757c92cedfb7302ea5dd3ef6292f80234c150d6de65dc793e9c
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6592
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
HVF error: HV_UNSUPPORTED
qemu-system-aarch64-headless: failed to initialize HVF: Invalid argument
WARNING      | QEMU main loop exits abnormally with code 1
INFO         | Wait for emulator (pid 7708) 10 seconds to shutdown gracefully before kill;you can set environment variable ANDROID_EMULATOR_WAIT_TIME_BEFORE_KILL(in seconds) to change the default value (20 seconds)

INFO         | Wait for emulator (pid 7708) 20 seconds to shutdown gracefully before kill;you can set environment variable ANDROID_EMULATOR_WAIT_TIME_BEFORE_KILL(in seconds) to change the default value (20 seconds)

INFO         | removeAll
INFO         | Activated packet streamer for bluetooth emulation
