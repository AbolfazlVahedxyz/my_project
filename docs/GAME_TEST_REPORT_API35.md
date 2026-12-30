# گزارش تست بازی روی امولاتور x86_64 API35 google_apis_playstore

این فایل توسط جاب `game-test-35` در CI پر می‌شود (بررسی وجود native bridge و
نسخه جدیدتر libndk_translation در ایمیج API35). روش در `docs/GAME_EMULATOR_TEST.md`.

---
## Run 52667120448 (Linux/X64) — 2026-12-30T03:10:39Z — sha fda7b9d
GAME_TEST_SCRIPT v7 (session install with Play installer + deep qo.G death capture) host_date=2026-12-30T03:07:03Z
==> waiting for boot_completed (up to 600s, bounded polling)...
sys.boot_completed=1
libndk_translation_lib: ls: /system/lib/libndk_translation.so: No such file or directory -rw-r--r-- 1 root root 3612176 2009-01-01 00:00 /system/lib64/libndk_translation.so 
==> device: sdk_gphone64_x86_64 Android 15 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so screen=1080x1920
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=12.0
==> spoofing emulator identity via build.prop rewrite + reboot
--- indicator props (before) ---
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
[ro.boot.qemu.adb.pubkey]: [QAAAAAGi4wn/oV/fAxaa2zR7u0Vw3JXUAWhjzEYY9o5sDGwYHz2oyCaeMKkF1vsejWmg6+PaWxPDSZYZBuyKDXnGLT7kcM1dx8M3WR2Vqgizx3b5eu0epdAq5K1FPb7dEou6fqY2nNQu5Jjt2/Kj/V/IMVrb7gmqxh90k4jgjYwhIagwq9aQ7KPfs8akHQ+wabRO3JzAqECsr+21Xe/sAPvpeLGQyPS2RIe8vFE4Jd4Doo6UFiPRcvEulPdtxI54NEt1301tU9pR/9c1DQ6l9AwhUAC+RQRE4q8+vELUBXqOUMBdHa8hOJE8LZ5oC2Lv5XOvB+Nk9yDNBlWMH9YqOGWHaJyM8Qe+dtMmkm5ig8yHbTxTqDFoax5qLbsyDZEqCcRYWDi8uw2uvt5DRsaAG4s5RjO58soaYJ+6DLmn5OJKLlrgyJoBG1r3T6EL/H6cnWV8hJnOeBSQUnRSC95SB/0B1lpXntb+7w1u60c9rnRhkBMJJdfNNtgXLwsqRZhRZg89dxfIIS6uh+MTh5PPHredNU2SOCs68teVPwTxnZgqzXrFXrWttyFQzRoB5pcM8L+RfPxfxclnhK+MwTvMrLoqOqfZKErcfkN/thN+l/aiBq3gAQ55hXU/A0O3DGaHm3SmRlK3v7kbZLP5npjlNuPnFZ+yNI96e0JVXiWaoqsm4HCOWuk7JgEAAQA= runner@unknown]
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4206592]
[ro.boot.qemu.gltransport.drawFlushInterval]: [800]
[ro.boot.qemu.gltransport.name]: [pipe]
[ro.boot.qemu.hwcodec.avcdec]: [2]
[ro.boot.qemu.hwcodec.hevcdec]: [2]
[ro.boot.qemu.hwcodec.vpxdec]: [2]
[ro.boot.qemu.settings.system.screen_off_timeout]: [2147483647]
[ro.boot.qemu.skin]: [1080x1920]
[ro.boot.qemu.virtiowifi]: [1]
[ro.boot.qemu.vsync]: [60]
[ro.boot.serialno]: [EMULATOR37X3X10X0]
[ro.boot.verifiedbootstate]: [orange]
[ro.boot.veritymode]: [enforcing]
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys]
[ro.build.id]: [AE3A.240806.036]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.egl]: [emulation]
[ro.hardware.gralloc]: [ranchu]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emu64xa]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys]
[ro.system_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport8p2]
[vendor.qemu.vport.modem]: [/dev/vport9p1]
selinux_enforce=Enforcing uname_m=x86_64
cpuinfo_head: processor	: 0 vendor_id	: AuthenticAMD cpu family	: 6 model		: 6 model name	: Android virtual processor 
adb_root_out=adbd cannot run as root in production builds 
uid_after_adb_root=2000 su_probe=/system/bin/sh: su: inaccessible or not found 
adb_remount_out=/system/bin/sh: remount: inaccessible or not found 
sed /system/build.prop output: sed: /system/build.prop: Permission denied
build.prop files edited: 0
--- indicator props (after) ---
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
[ro.boot.qemu.adb.pubkey]: [QAAAAAGi4wn/oV/fAxaa2zR7u0Vw3JXUAWhjzEYY9o5sDGwYHz2oyCaeMKkF1vsejWmg6+PaWxPDSZYZBuyKDXnGLT7kcM1dx8M3WR2Vqgizx3b5eu0epdAq5K1FPb7dEou6fqY2nNQu5Jjt2/Kj/V/IMVrb7gmqxh90k4jgjYwhIagwq9aQ7KPfs8akHQ+wabRO3JzAqECsr+21Xe/sAPvpeLGQyPS2RIe8vFE4Jd4Doo6UFiPRcvEulPdtxI54NEt1301tU9pR/9c1DQ6l9AwhUAC+RQRE4q8+vELUBXqOUMBdHa8hOJE8LZ5oC2Lv5XOvB+Nk9yDNBlWMH9YqOGWHaJyM8Qe+dtMmkm5ig8yHbTxTqDFoax5qLbsyDZEqCcRYWDi8uw2uvt5DRsaAG4s5RjO58soaYJ+6DLmn5OJKLlrgyJoBG1r3T6EL/H6cnWV8hJnOeBSQUnRSC95SB/0B1lpXntb+7w1u60c9rnRhkBMJJdfNNtgXLwsqRZhRZg89dxfIIS6uh+MTh5PPHredNU2SOCs68teVPwTxnZgqzXrFXrWttyFQzRoB5pcM8L+RfPxfxclnhK+MwTvMrLoqOqfZKErcfkN/thN+l/aiBq3gAQ55hXU/A0O3DGaHm3SmRlK3v7kbZLP5npjlNuPnFZ+yNI96e0JVXiWaoqsm4HCOWuk7JgEAAQA= runner@unknown]
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4206592]
[ro.boot.qemu.gltransport.drawFlushInterval]: [800]
[ro.boot.qemu.gltransport.name]: [pipe]
[ro.boot.qemu.hwcodec.avcdec]: [2]
[ro.boot.qemu.hwcodec.hevcdec]: [2]
[ro.boot.qemu.hwcodec.vpxdec]: [2]
[ro.boot.qemu.settings.system.screen_off_timeout]: [2147483647]
[ro.boot.qemu.skin]: [1080x1920]
[ro.boot.qemu.virtiowifi]: [1]
[ro.boot.qemu.vsync]: [60]
[ro.boot.serialno]: [EMULATOR37X3X10X0]
[ro.boot.verifiedbootstate]: [orange]
[ro.boot.veritymode]: [enforcing]
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys]
[ro.build.id]: [AE3A.240806.036]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.egl]: [emulation]
[ro.hardware.gralloc]: [ranchu]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emu64xa]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys]
[ro.system_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport8p2]
[vendor.qemu.vport.modem]: [/dev/vport9p1]
selinux_enforce=Enforcing uname_m=x86_64
cpuinfo_head: processor	: 0 vendor_id	: AuthenticAMD cpu family	: 6 model		: 6 model name	: Android virtual processor 
LIBS dir=game-apks-arm64 file=config.armeabi_v7a.apk arm64=0 arm32=15 x64=0 x86=0 sample=lib/armeabi-v7a/libsupercell_brawlstars.so
LIBS dir=game-apks-uni file=config.armeabi_v7a.apk arm64=0 arm32=15 x64=0 x86=0 sample=lib/armeabi-v7a/libsupercell_brawlstars.so
LIBS dir=game-apks-x64 file=config.arm64_v8a.apk arm64=13 arm32=0 x64=0 x86=0 sample=lib/arm64-v8a/libsupercell_brawlstars.so
==> zip scan chosen bundle dir: game-apks-x64
signer com.supercell.brawlstars.apk: 
signer config.arm64_v8a.apk: 
signer config.en.apk: 
signer config.mdpi.apk: 
signer googleplay_asset_pack.apk: 
==> strategy dir=game-apks-x64 mode=filtered method=session files=5
install-create out: Success: created install session [399827758]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{6aae897 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=16
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10210
        ApplicationExitInfo #0:
          timestamp=2026-12-30 03:08:18.288 pid=4619 realUid=10210 packageUid=10210 definingUid=10210 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 03:08:18.271  4619  4637 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:08:18.271  4619  4637 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4619
12-30 03:08:18.271  4619  4637 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007bdd20f7fcb005620cca1ceed30eb47b82ee5008275becdbc5581c01000113000100
12-30 03:08:18.271  4619  4637 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:08:18.271  4619  4637 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:08:18.271  4619  4637 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 03:08:18.289   567  4672 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 03:08:18.290   567  1087 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-30 03:08:18.292   966  1024 V WindowManagerShell: Transition requested (#18): android.os.BinderProxy@c48b3cf TransitionRequestInfo { type = CLOSE, triggerTask = null, pipTask = null, remoteTransition = null, displayChange = null, flags = 16, debugId = 18 }
12-30 03:08:18.295   567  1087 W OptProp : Cannot read opt property android.window.PROPERTY_CAMERA_COMPAT_ALLOW_REFRESH
12-30 03:08:18.298   567   588 D CompatChangeReporter: Compat change id reported: 296060945; UID 10144; state: ENABLED
12-30 03:08:18.301  4619  4637 I Process : Sending signal. PID: 4619 SIG: 9
12-30 03:08:18.307   436   436 I BpBinder: onLastStrongRef automatically unlinking death recipients: 
12-30 03:08:18.321  1246  1246 D b/254119092: mActivity onDeviceProfileChanged
12-30 03:08:18.321  1246  1246 D b/254119092: mActivity and mContext agree taskbarIsPresent=false
12-30 03:08:18.346  1246  1246 D b/254119092: QuickstepLauncher#onDeviceProfileChanged
12-30 03:08:18.346  1246  1246 D b/254119092: mActivity and mContext agree taskbarIsPresent=false
12-30 03:08:18.346  1456  4453 I Icing   : Indexing com.google.android.settings.intelligence-internal.3p:Thing from com.google.android.settings.intelligence
12-30 03:08:18.347  1456  4453 I Icing   : Indexing done com.google.android.settings.intelligence-internal.3p:Thing
--- brawlstars log tail (probe) ---
12-30 03:08:21.887   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /system_ext/priv-app/NexusLauncherRelease/NexusLauncherRelease.apk' with 1 weak references
12-30 03:08:21.888   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/PrebuiltGmsCore/PrebuiltGmsCore.apk' with 1 weak references
12-30 03:08:21.889   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/CalendarGooglePrebuilt/CalendarGooglePrebuilt.apk' with 1 weak references
12-30 03:08:21.889   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/LatinIMEGooglePrebuilt/LatinIMEGooglePrebuilt.apk' with 1 weak references
12-30 03:08:21.890   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/GoogleTTS/GoogleTTS.apk' with 1 weak references
12-30 03:08:21.890   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /system_ext/app/AccessibilityMenu/AccessibilityMenu.apk' with 1 weak references
12-30 03:08:21.891   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '/product/overlay/AccessibilityMenu__sdk_gphone64_x86_64__auto_generated_rro_product.apk' with 1 weak references
12-30 03:08:21.891   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/talkback/talkback.apk' with 1 weak references
12-30 03:08:21.891   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/EmulatorTalkBackOverlay/EmulatorTalkBackOverlay.apk' with 1 weak references
12-30 03:08:21.891   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/base.apk' with 1 weak references
12-30 03:08:21.891   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/PrebuiltGmail/PrebuiltGmail.apk' with 1 weak references
12-30 03:08:21.891   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:08:21.891   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/split_config.en.apk' with 1 weak references
12-30 03:08:21.891   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/split_config.mdpi.apk' with 1 weak references
12-30 03:08:21.891   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:08:21.891   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Drive/Drive.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 03:08:15.096  4619  4619 W cell.brawlstars: Entry not found
12-30 03:08:15.098  4619  4619 W cell.brawlstars: Entry not found
12-30 03:08:15.100  4619  4619 W cell.brawlstars: Entry not found
12-30 03:08:15.101  4619  4619 W cell.brawlstars: Entry not found
12-30 03:08:18.271  4619  4637 E Report  : Exiting: 
12-30 03:08:20.478  1610  1748 W earchbox:search: Entry not found
12-30 03:08:21.342  4709  4709 W webview_service: Entry not found
12-30 03:08:21.909  4760  4760 W iew:webview_apk: Entry not found
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/base.apk=com.supercell.brawlstars
package:/data/app/~~z2S5-CZjNbAncoQ4o89m_w==/com.brawldns.app-7oXCI9ssoBri4PUDKHt88Q==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        ddbaecc com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 1508e1b
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        ddbaecc com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 393c515
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        ddbaecc com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter f35802a
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 03:08:18.271  4619  4637 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:08:18.271  4619  4637 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4619
12-30 03:08:18.271  4619  4637 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007bdd20f7fcb005620cca1ceed30eb47b82ee5008275becdbc5581c01000113000100
12-30 03:08:18.271  4619  4637 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:08:18.271  4619  4637 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:08:18.271  4619  4637 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 03:08:21.891   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/base.apk' with 1 weak references
12-30 03:08:21.891   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:08:21.891   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/split_config.en.apk' with 1 weak references
12-30 03:08:21.891   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/split_config.mdpi.apk' with 1 weak references
12-30 03:08:21.891   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:08:25.094  1456  1466 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/base.apk' with 1 weak references
12-30 03:08:25.172  1456  1466 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:08:25.174  1456  1466 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/split_config.en.apk' with 1 weak references
12-30 03:08:25.174  1456  1466 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/split_config.mdpi.apk' with 1 weak references
12-30 03:08:25.174  1456  1466 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:08:25.321  4374  4377 I artd    : Dex parent of /data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/base.apk is not writable: Permission denied
12-30 03:08:25.321  4374  4377 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~4pWd0PuoQycoFAsBarmTtw==@com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==@base.apk@classes.dex)
12-30 03:08:25.321  4374  4377 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~4pWd0PuoQycoFAsBarmTtw==@com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==@base.apk@classes.dex with executable: 0
12-30 03:08:25.321  4374  4377 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~4pWd0PuoQycoFAsBarmTtw==@com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~4pWd0PuoQycoFAsBarmTtw==@com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==@base.apk@classes.vdex does not exist.
12-30 03:08:25.321  4374  4377 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/oat/x86_64/base.odex)
12-30 03:08:25.321  4374  4377 I artd    : Loading /data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/oat/x86_64/base.odex with executable: 0
12-30 03:08:25.324  4374  4377 I artd    : Successfully loaded /data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/oat/x86_64/base.odex with executable: 0
12-30 03:08:25.325  4374  4377 I artd    : /data/app/~~4pWd0PuoQycoFAsBarmTtw==/com.supercell.brawlstars-SzNHPKc4JgNsgSHtwY2-fg==/oat/x86_64/base.odex is kOatUpToDate with filter verify
12-30 03:08:25.463  1284  4603 W PlatformConfigurator: Update for unknown DeviceConfig package com.google.android.gms.playintegrityautoprotect#com.google.android.gms [CONTEXT service_id=204 ]
12-30 03:08:25.463  1284  4603 W PlatformConfigurator: daaf: No package exists for config package: com.google.android.gms.playintegrityautoprotect#com.google.android.gms
--- logcat crashed pid 2026 (probe) ---
==> strategy filtered/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
Success
installerPackageName:     installerPackageName=null
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{6aae897 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=20
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 03:08:27.782
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10211
        ApplicationExitInfo #0:
          timestamp=2026-12-30 03:08:58.694 pid=5538 realUid=10211 packageUid=10211 definingUid=10211 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 03:08:58.690  5538  5554 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:08:58.690  5538  5554 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5538
12-30 03:08:58.690  5538  5554 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007bdd2077ccb005620cca1ceed30eb47b82ee5008275becdc45881c01000113000100
12-30 03:08:58.690  5538  5554 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:08:58.690  5538  5554 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:08:58.690  5538  5554 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 03:08:58.694   567  5576 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 03:08:58.698  5538  5554 I Process : Sending signal. PID: 5538 SIG: 9
12-30 03:08:58.715  1097  5564 D NetworkMonitor/100: PROBE_HTTPS https://www.google.com/generate_204 time=234ms ret=204 request={Connection=[close], User-Agent=[Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/60.0.3112.32 Safari/537.36]} headers={null=[HTTP/1.1 204 No Content], Alt-Svc=[h3=":443"; ma=2592000,h3-29=":443"; ma=2592000], Connection=[close], Content-Length=[0], Cross-Origin-Resource-Policy=[cross-origin], Date=[Wed, 30 Dec 2026 03:08:58 GMT], X-Android-Received-Millis=[1798600138714], X-Android-Response-Source=[NETWORK 204], X-Android-Selected-Protocol=[http/1.1], X-Android-Sent-Millis=[1798600138608]}
12-30 03:08:58.725  1097  5563 D NetworkMonitor/100: isCaptivePortal: isSuccessful()=true isPortal()=false RedirectUrl=null isPartialConnectivity()=false Time=306ms
12-30 03:08:58.734   567   887 D ConnectivityService: [100 WIFI] validation passed
12-30 03:08:58.745   567  2220 I ActivityManager: Process com.supercell.brawlstars (pid 5538) has died: fg  TOP 
12-30 03:08:58.747   567  2220 W ActivityTaskManager: ProcessRecord{b2417ae 5538:com.supercell.brawlstars/u0a211} is removed with pending start ActivityRecord{ad4cd5a u0 com.supercell.brawlstars/.GameApp t9}
12-30 03:08:58.752   966  1024 V WindowManagerShell: Transition requested (#22): android.os.BinderProxy@c40b781 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=9 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=163409 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@e3da026} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 22 }
12-30 03:08:58.765  1246  1246 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 03:08:58.767   567   602 I libprocessgroup: Removed cgroup /sys/fs/cgroup/uid_10211/pid_5538
12-30 03:08:58.774   370   370 I Zygote  : Process 5538 exited due to signal 9 (Killed)
12-30 03:08:58.775  1246  1246 D NexusLauncherModelDelegate: notifySmartspaceEvent: SmartspaceTargetEvent{mSmartspaceTarget=null, mSmartspaceActionId='null', mEventType=6}
12-30 03:08:58.798   966  1024 D WindowManagerShell: onFixedRotationStarted: null, state=PipTransitionState(mState=undefined, mInSwipePipToHomeTransition=false)
--- brawlstars log tail (probe) ---
12-30 03:09:01.391  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~LFLSyOHarCziTckAj3olyQ==/com.android.vending-liWpyQRSN5cEQEOFsC_0gQ==/split_config.x86_64.apk' with 1 weak references
12-30 03:09:01.391  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~LFLSyOHarCziTckAj3olyQ==/com.android.vending-liWpyQRSN5cEQEOFsC_0gQ==/split_phonesky_data_loader.apk' with 1 weak references
12-30 03:09:01.391  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~LFLSyOHarCziTckAj3olyQ==/com.android.vending-liWpyQRSN5cEQEOFsC_0gQ==/split_phonesky_data_loader.config.x86_64.apk' with 1 weak references
12-30 03:09:01.391  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~LFLSyOHarCziTckAj3olyQ==/com.android.vending-liWpyQRSN5cEQEOFsC_0gQ==/split_phonesky_webrtc_native_lib.apk' with 1 weak references
12-30 03:09:01.391  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~LFLSyOHarCziTckAj3olyQ==/com.android.vending-liWpyQRSN5cEQEOFsC_0gQ==/split_phonesky_webrtc_native_lib.config.x86_64.apk' with 1 weak references
12-30 03:09:01.391  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/base.apk' with 1 weak references
12-30 03:09:01.392  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:09:01.392  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/split_config.en.apk' with 1 weak references
12-30 03:09:01.392  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/split_config.mdpi.apk' with 1 weak references
12-30 03:09:01.392  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:09:02.939   983   997 W ssioncontroller: ApkAssets: Deleting an ApkAssets object '<empty> and /system/framework/framework-res.apk' with 1 weak references
12-30 03:09:03.857  1456  1466 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/base.apk' with 1 weak references
12-30 03:09:03.857  1456  1466 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:09:03.857  1456  1466 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/split_config.en.apk' with 1 weak references
12-30 03:09:03.857  1456  1466 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/split_config.mdpi.apk' with 1 weak references
12-30 03:09:03.857  1456  1466 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/split_googleplay_asset_pack.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 03:08:54.502  5538  5538 W cell.brawlstars: Entry not found
12-30 03:08:54.502  5538  5538 W cell.brawlstars: Entry not found
12-30 03:08:54.503  5538  5538 W cell.brawlstars: Entry not found
12-30 03:08:54.504  5538  5538 W cell.brawlstars: Entry not found
12-30 03:08:58.690  5538  5554 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/base.apk=com.supercell.brawlstars
package:/data/app/~~z2S5-CZjNbAncoQ4o89m_w==/com.brawldns.app-7oXCI9ssoBri4PUDKHt88Q==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        651f00b com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 99f3a6
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        651f00b com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter b88bee8
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        651f00b com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 2d42901
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 03:08:58.690  5538  5554 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:08:58.690  5538  5554 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5538
12-30 03:08:58.690  5538  5554 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007bdd2077ccb005620cca1ceed30eb47b82ee5008275becdc45881c01000113000100
12-30 03:08:58.690  5538  5554 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:08:58.690  5538  5554 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:08:58.690  5538  5554 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 03:08:59.622   567  1599 D CoreBackPreview: Window{9940641 u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 03:08:59.626   567  1606 W InputManager-JNI: Input channel object '9940641 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 03:09:01.391  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/base.apk' with 1 weak references
12-30 03:09:01.392  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:09:01.392  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/split_config.en.apk' with 1 weak references
12-30 03:09:01.392  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/split_config.mdpi.apk' with 1 weak references
12-30 03:09:01.392  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:09:03.857  1456  1466 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/base.apk' with 1 weak references
12-30 03:09:03.857  1456  1466 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:09:03.857  1456  1466 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/split_config.en.apk' with 1 weak references
12-30 03:09:03.857  1456  1466 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/split_config.mdpi.apk' with 1 weak references
12-30 03:09:03.857  1456  1466 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:09:05.992  5437  5437 I artd    : Dex parent of /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/base.apk is not writable: Permission denied
12-30 03:09:05.992  5437  5437 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~GbThq8sp55PcIxfFWCwyIg==@com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==@base.apk@classes.dex)
12-30 03:09:05.992  5437  5437 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~GbThq8sp55PcIxfFWCwyIg==@com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==@base.apk@classes.dex with executable: 0
12-30 03:09:05.992  5437  5437 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~GbThq8sp55PcIxfFWCwyIg==@com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~GbThq8sp55PcIxfFWCwyIg==@com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==@base.apk@classes.vdex does not exist.
12-30 03:09:05.992  5437  5437 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/oat/x86_64/base.odex)
12-30 03:09:05.992  5437  5437 I artd    : Loading /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/oat/x86_64/base.odex with executable: 0
12-30 03:09:05.998  5437  5437 I artd    : Successfully loaded /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/oat/x86_64/base.odex with executable: 0
12-30 03:09:05.999  5437  5437 I artd    : /data/app/~~GbThq8sp55PcIxfFWCwyIg==/com.supercell.brawlstars-AB1b3pQ0mM5sQbnx_MfvgA==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy filtered/plain did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack method=session files=4
install-create out: Success: created install session [290668800]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~x3LgaBCwlO4Gir86HFp6jA==/com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{6aae897 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=18
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 03:09:06.831
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10212
        ApplicationExitInfo #0:
          timestamp=2026-12-30 03:09:25.183 pid=5954 realUid=10212 packageUid=10212 definingUid=10212 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 03:09:25.182  5954  5971 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:09:25.182  5954  5971 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5954
12-30 03:09:25.182  5954  5971 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007bdd1e79ccb005620cca1ceed30eb47b82ee5008275becde43881c01000113000100
12-30 03:09:25.182  5954  5971 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:09:25.182  5954  5971 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:09:25.182  5954  5971 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 03:09:25.183   966  1024 V WindowManagerShell: onTransitionReady (#28) android.os.BinderProxy@85d40c5: {id=28 t=CLOSE f=0x0 trk=2 r=[] c=[]}
12-30 03:09:25.183   966  1024 V WindowManagerShell: No transition roots in (#28) android.os.BinderProxy@85d40c5@2 so abort
12-30 03:09:25.184   567  6008 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 03:09:25.184   567   588 V WindowManager: Sent Transition (#28) createdAt=12-30 03:09:25.168 via request=TransitionRequestInfo { type = CLOSE, triggerTask = null, pipTask = null, remoteTransition = RemoteTransition { remoteTransition = android.window.IRemoteTransition$Stub$Proxy@80ea1d, appThread = null, debugName = null }, displayChange = null, flags = 0, debugId = 28 }
12-30 03:09:25.184   567   588 V WindowManager:     startWCT=WindowContainerTransaction { changes = {} hops = [] errorCallbackToken=null taskFragmentOrganizer=null }
12-30 03:09:25.184   567   588 V WindowManager:     info={id=28 t=CLOSE f=0x0 trk=2 r=[] c=[]}
12-30 03:09:25.185   966  1024 V WindowManagerShell: Transition animation finished (aborted=true), notifying core (#28) android.os.BinderProxy@85d40c5@2
12-30 03:09:25.186   567  1035 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-30 03:09:25.191   436   436 I BpBinder: onLastStrongRef automatically unlinking death recipients: 
12-30 03:09:25.194   966  1024 V WindowManagerShell: Track 2 became idle
12-30 03:09:25.194   966  1024 V WindowManagerShell: All active transition animations finished
12-30 03:09:25.195   966  1024 V WindowManagerShell: Transition requested (#29): android.os.BinderProxy@1bc294b TransitionRequestInfo { type = CLOSE, triggerTask = null, pipTask = null, remoteTransition = null, displayChange = null, flags = 16, debugId = 29 }
12-30 03:09:25.199  1246  1246 I TopTaskTracker: onTaskMovedToFront: (moved taskInfo to front) taskId=7, baseIntent=Intent { act=android.intent.action.MAIN cat=[android.intent.category.HOME] flg=0x10000100 cmp=com.google.android.apps.nexuslauncher/.NexusLauncherActivity }
--- brawlstars log tail (probe) ---
12-30 03:09:22.702  5724  5737 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~x3LgaBCwlO4Gir86HFp6jA==/com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==/split_config.mdpi.apk' with 1 weak references
12-30 03:09:24.694   567   624 I PackageManager: Integrity check passed for file:///data/app/vmdl1694738689.tmp
12-30 03:09:25.130  1610  1619 W earchbox:search: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~JZEOdNzict_AhcWK7Av_2g==/com.google.android.webview-_cRyfw2xrLnDbKZUEfWY0Q==/WebViewGoogle.apk' with 2 weak references
12-30 03:09:25.182  5954  5971 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5954
12-30 03:09:25.186   567  1035 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-30 03:09:25.243   567  1608 I ActivityManager: Process com.supercell.brawlstars (pid 5954) has died: fg  TOP 
12-30 03:09:25.250   567  1608 W ActivityTaskManager: ProcessRecord{9818fc1 5954:com.supercell.brawlstars/u0a212} is removed with pending start ActivityRecord{174f051 u0 com.supercell.brawlstars/.GameApp t10 f}}
12-30 03:09:25.702   567   588 V WindowManager:         {WCT{RemoteToken{1e6bef Task{fa930b6 #10 type=standard A=10212:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=10)/@0xae16796 sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 03:09:25.765   567   591 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{174f051 u0 com.supercell.brawlstars/.GameApp t10 f} isExiting}
12-30 03:09:25.854   567  1602 D CoreBackPreview: Window{258bb4a u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 03:09:25.967   567  1596 W InputManager-JNI: Input channel object '258bb4a Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 03:09:26.291  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~x3LgaBCwlO4Gir86HFp6jA==/com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==/base.apk' with 1 weak references
12-30 03:09:26.296  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~x3LgaBCwlO4Gir86HFp6jA==/com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:09:26.297  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~x3LgaBCwlO4Gir86HFp6jA==/com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==/split_config.en.apk' with 1 weak references
12-30 03:09:26.306  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~x3LgaBCwlO4Gir86HFp6jA==/com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==/split_config.mdpi.apk' with 1 weak references
12-30 03:09:26.309  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/Velvet/Velvet.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 03:09:21.126  5954  5954 W cell.brawlstars: Entry not found
12-30 03:09:21.127  5954  5954 W cell.brawlstars: Entry not found
12-30 03:09:21.127  5954  5954 W cell.brawlstars: Entry not found
12-30 03:09:21.900  1409  1417 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 03:09:25.179  5954  5971 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~x3LgaBCwlO4Gir86HFp6jA==/com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==/base.apk=com.supercell.brawlstars
package:/data/app/~~z2S5-CZjNbAncoQ4o89m_w==/com.brawldns.app-7oXCI9ssoBri4PUDKHt88Q==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        776279e com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter acc3295
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        776279e com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter f95327f
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        776279e com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 523624c
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 03:09:25.182  5954  5971 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:09:25.182  5954  5971 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5954
12-30 03:09:25.182  5954  5971 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007bdd1e79ccb005620cca1ceed30eb47b82ee5008275becde43881c01000113000100
12-30 03:09:25.182  5954  5971 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:09:25.182  5954  5971 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:09:25.182  5954  5971 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 03:09:25.182  5954  5971 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5954
12-30 03:09:25.186   567  1035 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-30 03:09:25.243   567  1608 I ActivityManager: Process com.supercell.brawlstars (pid 5954) has died: fg  TOP 
12-30 03:09:25.250   567  1608 W ActivityTaskManager: ProcessRecord{9818fc1 5954:com.supercell.brawlstars/u0a212} is removed with pending start ActivityRecord{174f051 u0 com.supercell.brawlstars/.GameApp t10 f}}
12-30 03:09:25.702   567   588 V WindowManager:         {WCT{RemoteToken{1e6bef Task{fa930b6 #10 type=standard A=10212:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=10)/@0xae16796 sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 03:09:25.765   567   591 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{174f051 u0 com.supercell.brawlstars/.GameApp t10 f} isExiting}
12-30 03:09:25.854   567  1602 D CoreBackPreview: Window{258bb4a u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 03:09:25.967   567  1596 W InputManager-JNI: Input channel object '258bb4a Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 03:09:26.291  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~x3LgaBCwlO4Gir86HFp6jA==/com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==/base.apk' with 1 weak references
12-30 03:09:26.296  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~x3LgaBCwlO4Gir86HFp6jA==/com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:09:26.297  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~x3LgaBCwlO4Gir86HFp6jA==/com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==/split_config.en.apk' with 1 weak references
12-30 03:09:26.306  1246  1253 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~x3LgaBCwlO4Gir86HFp6jA==/com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==/split_config.mdpi.apk' with 1 weak references
12-30 03:09:31.363  5437  5438 I artd    : Dex parent of /data/app/~~x3LgaBCwlO4Gir86HFp6jA==/com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==/base.apk is not writable: Permission denied
12-30 03:09:31.363  5437  5438 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~x3LgaBCwlO4Gir86HFp6jA==@com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==@base.apk@classes.dex)
12-30 03:09:31.363  5437  5438 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~x3LgaBCwlO4Gir86HFp6jA==@com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==@base.apk@classes.dex with executable: 0
12-30 03:09:31.363  5437  5438 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~x3LgaBCwlO4Gir86HFp6jA==@com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~x3LgaBCwlO4Gir86HFp6jA==@com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==@base.apk@classes.vdex does not exist.
12-30 03:09:31.363  5437  5438 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~x3LgaBCwlO4Gir86HFp6jA==/com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==/oat/x86_64/base.odex)
12-30 03:09:31.364  5437  5438 I artd    : Loading /data/app/~~x3LgaBCwlO4Gir86HFp6jA==/com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==/oat/x86_64/base.odex with executable: 0
12-30 03:09:31.367  5437  5438 I artd    : Successfully loaded /data/app/~~x3LgaBCwlO4Gir86HFp6jA==/com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==/oat/x86_64/base.odex with executable: 0
12-30 03:09:31.367  5437  5438 I artd    : /data/app/~~x3LgaBCwlO4Gir86HFp6jA==/com.supercell.brawlstars-XlJdH3K3aEYrIi5xS-7_Zw==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy nopack/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full method=session files=5
install-create out: Success: created install session [478723305]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~mC_ARC_FFAyEcQl5X6CbSQ==/com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{6aae897 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=16
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 03:09:40.032
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10213
        ApplicationExitInfo #0:
          timestamp=2026-12-30 03:10:07.301 pid=7002 realUid=10213 packageUid=10213 definingUid=10213 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 03:10:07.300  7002  7020 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:10:07.300  7002  7020 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7002
12-30 03:10:07.300  7002  7020 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007bdd1df84cb005620cca1ceed30eb47b82ee5008275becdec5081c01000113000100
12-30 03:10:07.300  7002  7020 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:10:07.300  7002  7020 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:10:07.300  7002  7020 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 03:10:07.301   567  7056 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 03:10:07.309  7002  7020 I Process : Sending signal. PID: 7002 SIG: 9
12-30 03:10:07.312  6388  6515 I SP      : Sync for handwriting_recognition succeeded in 1163 ms: no changes
12-30 03:10:07.329  6388  6515 I SP      : GC for 'handwriting_recognition' (10) with ttl of 0 ms took 0 ms (0/0/0)
12-30 03:10:07.330  6388  6533 I HandwritingOnlineSuperpacks: HandwritingOnlineSuperpacks.lambda$syncInternal$1():204 syncInternal(): syncing packs
12-30 03:10:07.330  6388  6533 I HandwritingOnlineSuperpacks: HandwritingOnlineSuperpacks$3.onSyncSuccess():252 syncInternal(): complete {old=[en_us_20230613_compact_fst_zip, pack_mapping_v1_lstm_20231127, qrnn_en_us_reco_20231010_fst_20230613_recospec_zip, scribe_latin_20231123_recospec_zip, scribe_latin_20231123_tflite_zip, transformer_latin_conf_tflite_20231010_zip, transformer_latin_seg_tflite_20231010_zip, transformer_latin_tflite_20231010_zip], new=[en_us_20230613_compact_fst_zip, pack_mapping_v1_lstm_20231127, qrnn_en_us_reco_20231010_fst_20230613_recospec_zip, scribe_latin_20231123_recospec_zip, scribe_latin_20231123_tflite_zip, transformer_latin_conf_tflite_20231010_zip, transformer_latin_seg_tflite_20231010_zip, transformer_latin_tflite_20231010_zip], metadata=false, last batch=true}
12-30 03:10:07.333  6388  6552 E HandwritingSuperpacksUtil: HandwritingSuperpacksUtil.getPackMappingPackName():40 No pack mapping pack found in []
12-30 03:10:07.337  6388  6552 I HandwritingSuperpacks: HandwritingSuperpacks.lambda$reloadCache$0():237 updatePackMappingsCache(): pack mapping pack unavailable [OFFLINE]
12-30 03:10:07.342   567  2046 I ActivityManager: Process com.supercell.brawlstars (pid 7002) has died: fg  TOP 
12-30 03:10:07.342   567  2046 W ActivityTaskManager: ProcessRecord{f80162d 7002:com.supercell.brawlstars/u0a213} is removed with pending start ActivityRecord{64dabf1 u0 com.supercell.brawlstars/.GameApp t11}
12-30 03:10:07.344   966  1024 V WindowManagerShell: Transition requested (#36): android.os.BinderProxy@35f67c6 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=11 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=233295 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@a61b387} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 36 }
12-30 03:10:07.349  1246  1246 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 03:10:07.357  1246  1246 D NexusLauncherModelDelegate: notifySmartspaceEvent: SmartspaceTargetEvent{mSmartspaceTarget=null, mSmartspaceActionId='null', mEventType=6}
--- brawlstars log tail (probe) ---
12-30 03:10:09.468   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~zGG2DXSzzMEvazOlywv6jw==/com.google.android.gms-5bGpQCzxhJ0wxOSgxtpp7w==/split_config.xxhdpi.apk' with 1 weak references
12-30 03:10:09.469   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/PrebuiltGmail/PrebuiltGmail.apk' with 1 weak references
12-30 03:10:09.469   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Drive/Drive.apk' with 1 weak references
12-30 03:10:09.470   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/CalendarGooglePrebuilt/CalendarGooglePrebuilt.apk' with 1 weak references
12-30 03:10:09.470   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/LatinIMEGooglePrebuilt/LatinIMEGooglePrebuilt.apk' with 1 weak references
12-30 03:10:09.470   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/GoogleTTS/GoogleTTS.apk' with 1 weak references
12-30 03:10:09.471   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /system_ext/app/AccessibilityMenu/AccessibilityMenu.apk' with 1 weak references
12-30 03:10:09.471   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '/product/overlay/AccessibilityMenu__sdk_gphone64_x86_64__auto_generated_rro_product.apk' with 1 weak references
12-30 03:10:09.471   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/talkback/talkback.apk' with 1 weak references
12-30 03:10:09.471   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/EmulatorTalkBackOverlay/EmulatorTalkBackOverlay.apk' with 1 weak references
12-30 03:10:09.472   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mC_ARC_FFAyEcQl5X6CbSQ==/com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==/base.apk' with 1 weak references
12-30 03:10:09.472   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mC_ARC_FFAyEcQl5X6CbSQ==/com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:10:09.472   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mC_ARC_FFAyEcQl5X6CbSQ==/com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==/split_config.en.apk' with 1 weak references
12-30 03:10:09.472   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mC_ARC_FFAyEcQl5X6CbSQ==/com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==/split_config.mdpi.apk' with 1 weak references
12-30 03:10:09.472   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mC_ARC_FFAyEcQl5X6CbSQ==/com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:10:12.813   983   997 W ssioncontroller: ApkAssets: Deleting an ApkAssets object '<empty> and /system/framework/framework-res.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 03:10:03.211  6771  6780 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 03:10:04.175  7002  7002 W cell.brawlstars: Entry not found
12-30 03:10:04.176  7002  7002 W cell.brawlstars: Entry not found
12-30 03:10:04.176  7002  7002 W cell.brawlstars: Entry not found
12-30 03:10:04.186  7002  7002 W cell.brawlstars: Entry not found
12-30 03:10:07.300  7002  7020 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~mC_ARC_FFAyEcQl5X6CbSQ==/com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==/base.apk=com.supercell.brawlstars
package:/data/app/~~z2S5-CZjNbAncoQ4o89m_w==/com.brawldns.app-7oXCI9ssoBri4PUDKHt88Q==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        9d0ed4c com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 41bbe9b
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        9d0ed4c com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter b0a6195
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        9d0ed4c com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter b6522aa
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 03:10:07.300  7002  7020 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:10:07.300  7002  7020 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7002
12-30 03:10:07.300  7002  7020 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007bdd1df84cb005620cca1ceed30eb47b82ee5008275becdec5081c01000113000100
12-30 03:10:07.300  7002  7020 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:10:07.300  7002  7020 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:10:07.300  7002  7020 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 03:10:07.342   567  2046 W ActivityTaskManager: ProcessRecord{f80162d 7002:com.supercell.brawlstars/u0a213} is removed with pending start ActivityRecord{64dabf1 u0 com.supercell.brawlstars/.GameApp t11}
12-30 03:10:07.344   966  1024 V WindowManagerShell: Transition requested (#36): android.os.BinderProxy@35f67c6 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=11 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=233295 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@a61b387} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 36 }
12-30 03:10:07.412   567   663 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 61380183)
12-30 03:10:07.546   567   588 V WindowManager: Sent Transition (#36) createdAt=12-30 03:10:07.343 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=11 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=233295 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{cc5df3e Task{6dbd3d6 #11 type=standard A=10213:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 36 }
12-30 03:10:07.546   567   588 V WindowManager:         {WCT{RemoteToken{cc5df3e Task{6dbd3d6 #11 type=standard A=10213:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=11)/@0x102eac0 sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 03:10:07.966   567  1605 D CoreBackPreview: Window{d3836c8 u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 03:10:07.968   567  1601 W InputManager-JNI: Input channel object 'd3836c8 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 03:10:09.472   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mC_ARC_FFAyEcQl5X6CbSQ==/com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==/base.apk' with 1 weak references
12-30 03:10:09.472   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mC_ARC_FFAyEcQl5X6CbSQ==/com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:10:09.472   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mC_ARC_FFAyEcQl5X6CbSQ==/com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==/split_config.en.apk' with 1 weak references
12-30 03:10:09.472   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mC_ARC_FFAyEcQl5X6CbSQ==/com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==/split_config.mdpi.apk' with 1 weak references
12-30 03:10:09.472   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mC_ARC_FFAyEcQl5X6CbSQ==/com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:10:13.207  5437  6223 I artd    : Dex parent of /data/app/~~mC_ARC_FFAyEcQl5X6CbSQ==/com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==/base.apk is not writable: Permission denied
12-30 03:10:13.207  5437  6223 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~mC_ARC_FFAyEcQl5X6CbSQ==@com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==@base.apk@classes.dex)
12-30 03:10:13.207  5437  6223 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~mC_ARC_FFAyEcQl5X6CbSQ==@com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==@base.apk@classes.dex with executable: 0
12-30 03:10:13.207  5437  6223 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~mC_ARC_FFAyEcQl5X6CbSQ==@com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~mC_ARC_FFAyEcQl5X6CbSQ==@com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==@base.apk@classes.vdex does not exist.
12-30 03:10:13.207  5437  6223 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~mC_ARC_FFAyEcQl5X6CbSQ==/com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==/oat/x86_64/base.odex)
12-30 03:10:13.207  5437  6223 I artd    : Loading /data/app/~~mC_ARC_FFAyEcQl5X6CbSQ==/com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==/oat/x86_64/base.odex with executable: 0
12-30 03:10:13.209  5437  6223 I artd    : Successfully loaded /data/app/~~mC_ARC_FFAyEcQl5X6CbSQ==/com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==/oat/x86_64/base.odex with executable: 0
12-30 03:10:13.209  5437  6223 I artd    : /data/app/~~mC_ARC_FFAyEcQl5X6CbSQ==/com.supercell.brawlstars-Re6iEGkcoVszkoPNnzGUTQ==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy full/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
Success
installerPackageName:     installerPackageName=null
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{6aae897 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=10
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 03:10:13.460
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10214
        ApplicationExitInfo #0:
          timestamp=2026-12-30 03:10:30.943 pid=7266 realUid=10214 packageUid=10214 definingUid=10214 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 03:10:30.941  7266  7315 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:10:30.941  7266  7315 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7266
12-30 03:10:30.941  7266  7315 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007bdd20176cb005620cca1ceed30eb47b82ee5008275becdca5e81c01000113000100
12-30 03:10:30.941  7266  7315 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:10:30.941  7266  7315 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:10:30.941  7266  7315 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 03:10:30.945   567  7321 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 03:10:30.946  7266  7315 I Process : Sending signal. PID: 7266 SIG: 9
12-30 03:10:30.975   567  1037 I ActivityManager: Process com.supercell.brawlstars (pid 7266) has died: fg  TOP 
12-30 03:10:30.975   567  1037 W ActivityTaskManager: ProcessRecord{e8b7eb2 7266:com.supercell.brawlstars/u0a214} is removed with pending start ActivityRecord{631cd77 u0 com.supercell.brawlstars/.GameApp t12}
12-30 03:10:30.983  1246  1246 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 03:10:30.985   966  1024 V WindowManagerShell: Transition requested (#40): android.os.BinderProxy@d56b1b9 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=12 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=256483 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@62639fe} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 40 }
12-30 03:10:30.991   567   602 I libprocessgroup: Removed cgroup /sys/fs/cgroup/uid_10214/pid_7266
12-30 03:10:30.991  1246  1246 D NexusLauncherModelDelegate: notifySmartspaceEvent: SmartspaceTargetEvent{mSmartspaceTarget=null, mSmartspaceActionId='null', mEventType=6}
12-30 03:10:30.994   370   370 I Zygote  : Process 7266 exited due to signal 9 (Killed)
12-30 03:10:31.015   567   589 D DisplayManagerService: Drop pending events for gone uid 10214
12-30 03:10:31.016   567   887 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET, states=14
12-30 03:10:31.019   567   663 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 238604546)
12-30 03:10:31.020   966  1024 D WindowManagerShell: onFixedRotationStarted: null, state=PipTransitionState(mState=undefined, mInSwipePipToHomeTransition=false)
--- brawlstars log tail (probe) ---
12-30 03:10:30.975   567  1037 I ActivityManager: Process com.supercell.brawlstars (pid 7266) has died: fg  TOP 
12-30 03:10:30.975   567  1037 W ActivityTaskManager: ProcessRecord{e8b7eb2 7266:com.supercell.brawlstars/u0a214} is removed with pending start ActivityRecord{631cd77 u0 com.supercell.brawlstars/.GameApp t12}
12-30 03:10:30.985   966  1024 V WindowManagerShell: Transition requested (#40): android.os.BinderProxy@d56b1b9 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=12 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=256483 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@62639fe} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 40 }
12-30 03:10:31.019   567   663 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 238604546)
12-30 03:10:31.292   567   588 V WindowManager: Sent Transition (#40) createdAt=12-30 03:10:30.976 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=12 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=256483 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{f44a99d Task{730f24d #12 type=standard A=10214:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 40 }
12-30 03:10:31.292   567   588 V WindowManager:         {WCT{RemoteToken{f44a99d Task{730f24d #12 type=standard A=10214:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=12)/@0xe59c047 sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 03:10:31.333   567  2044 D CoreBackPreview: Window{5ee2180 u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 03:10:31.337   567  2046 W InputManager-JNI: Input channel object '5ee2180 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 03:10:33.084  5437  6223 I artd    : Dex parent of /data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/base.apk is not writable: Permission denied
12-30 03:10:33.084  5437  6223 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~9FcuXCKRcWver85bIxs6cQ==@com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==@base.apk@classes.dex)
12-30 03:10:33.084  5437  6223 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~9FcuXCKRcWver85bIxs6cQ==@com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==@base.apk@classes.dex with executable: 0
12-30 03:10:33.084  5437  6223 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~9FcuXCKRcWver85bIxs6cQ==@com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~9FcuXCKRcWver85bIxs6cQ==@com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==@base.apk@classes.vdex does not exist.
12-30 03:10:33.084  5437  6223 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/oat/x86_64/base.odex)
12-30 03:10:33.084  5437  6223 I artd    : Loading /data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/oat/x86_64/base.odex with executable: 0
12-30 03:10:33.085  5437  6223 I artd    : Successfully loaded /data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/oat/x86_64/base.odex with executable: 0
12-30 03:10:33.086  5437  6223 I artd    : /data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- translation/abort lines (probe) ---
12-30 03:10:27.756  6771  6780 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 03:10:27.844  7266  7266 W cell.brawlstars: Entry not found
12-30 03:10:27.844  7266  7266 W cell.brawlstars: Entry not found
12-30 03:10:27.857  7266  7266 W cell.brawlstars: Entry not found
12-30 03:10:27.859  7266  7266 W cell.brawlstars: Entry not found
12-30 03:10:30.940  7266  7315 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~z2S5-CZjNbAncoQ4o89m_w==/com.brawldns.app-7oXCI9ssoBri4PUDKHt88Q==/base.apk=com.brawldns.app
package:/data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        28ade2c com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 9d78cfb
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        28ade2c com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 6da30f5
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        28ade2c com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 84fae8a
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 03:10:30.941  7266  7315 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:10:30.941  7266  7315 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7266
12-30 03:10:30.941  7266  7315 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007bdd20176cb005620cca1ceed30eb47b82ee5008275becdca5e81c01000113000100
12-30 03:10:30.941  7266  7315 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:10:30.941  7266  7315 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:10:30.941  7266  7315 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 03:10:37.034  6010  6664 F libc    : Fatal signal 11 (SIGSEGV), code 1 (SEGV_MAPERR), fault addr 0x4bb6e000 in tid 6664 (nts.gstatic.com), pid 6010 (.apps.messaging)
--- playcore/finsky/supercell lines (probe) ---
12-30 03:10:31.292   567   588 V WindowManager: Sent Transition (#40) createdAt=12-30 03:10:30.976 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=12 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=256483 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{f44a99d Task{730f24d #12 type=standard A=10214:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 40 }
12-30 03:10:31.292   567   588 V WindowManager:         {WCT{RemoteToken{f44a99d Task{730f24d #12 type=standard A=10214:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=12)/@0xe59c047 sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 03:10:31.333   567  2044 D CoreBackPreview: Window{5ee2180 u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 03:10:31.337   567  2046 W InputManager-JNI: Input channel object '5ee2180 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 03:10:33.084  5437  6223 I artd    : Dex parent of /data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/base.apk is not writable: Permission denied
12-30 03:10:33.084  5437  6223 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~9FcuXCKRcWver85bIxs6cQ==@com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==@base.apk@classes.dex)
12-30 03:10:33.084  5437  6223 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~9FcuXCKRcWver85bIxs6cQ==@com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==@base.apk@classes.dex with executable: 0
12-30 03:10:33.084  5437  6223 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~9FcuXCKRcWver85bIxs6cQ==@com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~9FcuXCKRcWver85bIxs6cQ==@com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==@base.apk@classes.vdex does not exist.
12-30 03:10:33.084  5437  6223 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/oat/x86_64/base.odex)
12-30 03:10:33.084  5437  6223 I artd    : Loading /data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/oat/x86_64/base.odex with executable: 0
12-30 03:10:33.085  5437  6223 I artd    : Successfully loaded /data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/oat/x86_64/base.odex with executable: 0
12-30 03:10:33.086  5437  6223 I artd    : /data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/oat/x86_64/base.odex is kOatUpToDate with filter verify
12-30 03:10:37.049  5437  6223 I artd    : Dex parent of /data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/base.apk is not writable: Permission denied
12-30 03:10:37.049  5437  6223 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~9FcuXCKRcWver85bIxs6cQ==@com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==@base.apk@classes.dex)
12-30 03:10:37.049  5437  6223 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~9FcuXCKRcWver85bIxs6cQ==@com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==@base.apk@classes.dex with executable: 0
12-30 03:10:37.049  5437  6223 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~9FcuXCKRcWver85bIxs6cQ==@com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~9FcuXCKRcWver85bIxs6cQ==@com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==@base.apk@classes.vdex does not exist.
12-30 03:10:37.049  5437  6223 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/oat/x86_64/base.odex)
12-30 03:10:37.049  5437  6223 I artd    : Loading /data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/oat/x86_64/base.odex with executable: 0
12-30 03:10:37.052  5437  6223 I artd    : Successfully loaded /data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/oat/x86_64/base.odex with executable: 0
12-30 03:10:37.052  5437  6223 I artd    : /data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> game install strategy used: none
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
game version:     versionName=56.250
game paths: package:/data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/base.apk package:/data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/split_config.arm64_v8a.apk package:/data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/split_config.en.apk package:/data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/split_config.mdpi.apk package:/data/app/~~9FcuXCKRcWver85bIxs6cQ==/com.supercell.brawlstars-RI7iQS-9_0L0zmVev2hUjA==/split_googleplay_asset_pack.apk 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)
