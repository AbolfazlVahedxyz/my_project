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

---
## Run 52669738978 (Linux/X64) — 2026-12-30T03:29:08Z — sha 17591dd
=== host-side system image build.prop patch (v13) ===
debugfs=/usr/sbin/debugfs
sdkmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/sdkmanager
yes: standard output: Broken pipe
Loading package information...                                                  Loading local repository...                                                     [                                       ] 3% Loading local repository...        [                                       ] 3% Fetch remote repository...         [=                                      ] 3% Fetch remote repository...         [=                                      ] 4% Fetch remote repository...         [=                                      ] 5% Fetch remote repository...         [==                                     ] 5% Fetch remote repository...         [==                                     ] 6% Fetch remote repository...         [==                                     ] 7% Fetch remote repository...         [==                                     ] 7% Computing updates...               [===                                    ] 8% Computing updates...               [===                                    ] 10% Computing updates...              [===                                    ] 10% Installing Android Emulator       [===                                    ] 10% Downloading emulator-linux_x64-169[====                                   ] 10% Downloading emulator-linux_x64-169[====                                   ] 11% Downloading emulator-linux_x64-169[====                                   ] 12% Downloading emulator-linux_x64-169[=====                                  ] 13% Downloading emulator-linux_x64-169[=====                                  ] 14% Downloading emulator-linux_x64-169[=====                                  ] 15% Downloading emulator-linux_x64-169[======                                 ] 15% Downloading emulator-linux_x64-169[======                                 ] 16% Downloading emulator-linux_x64-169[======                                 ] 17% Downloading emulator-linux_x64-169[=======                                ] 18% Downloading emulator-linux_x64-169[=======                                ] 19% Downloading emulator-linux_x64-169[=======                                ] 20% Downloading emulator-linux_x64-169[========                               ] 20% Downloading emulator-linux_x64-169[========                               ] 21% Downloading emulator-linux_x64-169[========                               ] 21% Unzipping...                      [========                               ] 21% Unzipping... emulator/            [========                               ] 21% Unzipping... emulator/resources/  [========                               ] 21% Unzipping... emulator/qsn         [========                               ] 21% Unzipping... emulator/emulator    [========                               ] 21% Unzipping... emulator/netsimd     [========                               ] 22% Unzipping... emulator/netsimd     [========                               ] 22% Unzipping... emulator/bin64/      [========                               ] 22% Unzipping... emulator/qemu/       [========                               ] 22% Unzipping... emulator/NOTICE.txt  [========                               ] 22% Unzipping... emulator/crashpad_han[========                               ] 22% Unzipping... emulator/source.prope[========                               ] 22% Unzipping... emulator/nimble_bridg[========                               ] 22% Unzipping... emulator/LICENSE     [========                               ] 22% Unzipping... emulator/lib/        [========                               ] 22% Unzipping... emulator/qemu-img    [========                               ] 22% Unzipping... emulator/include/    [========                               ] 22% Unzipping... emulator/NOTICE.csv  [========                               ] 22% Unzipping... emulator/lib64/      [========                               ] 22% Unzipping... emulator/emulator-che[========                               ] 22% Unzipping... emulator/crashreport [========                               ] 22% Unzipping... emulator/mksdcard    [========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/ma[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/sk[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/ma[========                               ] 22% Unzipping... emulator/resources/po[========                               ] 22% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/resources/sk[=========                              ] 23% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/bin64/e2fsck[=========                              ] 23% Unzipping... emulator/bin64/fsck.e[=========                              ] 23% Unzipping... emulator/bin64/tune2f[=========                              ] 23% Unzipping... emulator/bin64/resize[=========                              ] 23% Unzipping... emulator/bin64/mkfs.e[=========                              ] 23% Unzipping... emulator/qemu/linux-x[=========                              ] 24% Unzipping... emulator/qemu/linux-x[=========                              ] 25% Unzipping... emulator/qemu/linux-x[==========                             ] 25% Unzipping... emulator/qemu/linux-x[==========                             ] 26% Unzipping... emulator/qemu/linux-x[==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/rtc_serv[==========                             ] 26% Unzipping... emulator/lib/advanced[==========                             ] 26% Unzipping... emulator/lib/cmake/  [==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/control_[==========                             ] 26% Unzipping... emulator/lib/emulated[==========                             ] 26% Unzipping... emulator/lib/rtc_serv[==========                             ] 26% Unzipping... emulator/lib/emu-orig[==========                             ] 26% Unzipping... emulator/lib/hardware[==========                             ] 26% Unzipping... emulator/lib/pkgconfi[==========                             ] 26% Unzipping... emulator/lib/pc-bios/[==========                             ] 26% Unzipping... emulator/lib/snapshot[==========                             ] 26% Unzipping... emulator/lib/adb_serv[==========                             ] 26% Unzipping... emulator/lib/hostapd.[==========                             ] 26% Unzipping... emulator/lib/grpc_end[==========                             ] 26% Unzipping... emulator/lib/ca-bundl[==========                             ] 26% Unzipping... emulator/lib/ui_contr[==========                             ] 26% Unzipping... emulator/lib/snapshot[==========                             ] 26% Unzipping... emulator/lib/ice_conf[==========                             ] 26% Unzipping... emulator/lib/libflatb[==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/waterfal[==========                             ] 26% Unzipping... emulator/lib/emulated[==========                             ] 26% Unzipping... emulator/lib/cmake/fl[==========                             ] 26% Unzipping... emulator/lib/pkgconfi[==========                             ] 26% Unzipping... emulator/lib/pc-bios/[==========                             ] 26% Unzipping... emulator/include/flat[==========                             ] 26% Unzipping... emulator/lib64/libgli[==========                             ] 26% Unzipping... emulator/lib64/libpro[==========                             ] 26% Unzipping... emulator/lib64/qt/   [==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libgfx[==========                             ] 26% Unzipping... emulator/lib64/gles_l[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/vulkan[==========                             ] 26% Unzipping... emulator/lib64/gles_s[==========                             ] 26% Unzipping... emulator/lib64/libemu[==========                             ] 26% Unzipping... emulator/lib64/libpro[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libtcm[==========                             ] 26% Unzipping... emulator/lib64/libima[==========                             ] 26% Unzipping... emulator/lib64/libc++[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libabs[==========                             ] 26% Unzipping... emulator/lib64/gles_a[==========                             ] 26% Unzipping... emulator/lib64/libsha[==========                             ] 26% Unzipping... emulator/lib64/libc++[==========                             ] 26% Unzipping... emulator/lib64/qt/res[==========                             ] 26% Unzipping... emulator/lib64/qt/lib[==========                             ] 26% Unzipping... emulator/lib64/qt/tra[==========                             ] 26% Unzipping... emulator/lib64/qt/plu[==========                             ] 26% Unzipping... emulator/lib64/qt/res[==========                             ] 27% Unzipping... emulator/lib64/qt/res[==========                             ] 27% Unzipping... emulator/lib64/qt/lib[===========                            ] 28% Unzipping... emulator/lib64/qt/lib[===========                            ] 29% Unzipping... emulator/lib64/qt/lib[===========                            ] 30% Unzipping... emulator/lib64/qt/lib[============                           ] 30% Unzipping... emulator/lib64/qt/lib[============                           ] 30% Unzipping... emulator/lib64/qt/tra[============                           ] 30% Unzipping... emulator/lib64/qt/plu[============                           ] 30% Unzipping... emulator/lib64/gles_l[============                           ] 31% Unzipping... emulator/lib64/gles_l[============                           ] 31% Unzipping... emulator/lib64/vulkan[============                           ] 32% Unzipping... emulator/lib64/vulkan[============                           ] 32% Unzipping... emulator/lib64/gles_s[============                           ] 32% Unzipping... emulator/lib64/gles_a[=============                          ] 33% Unzipping... emulator/lib64/gles_a[=====================                  ] 55% Unzipping... emulator/lib64/gles_a[=====================                  ] 55% Installing Google Play Intel x86_6[=====================                  ] 55% Downloading x86_64-35_r09.zip... e[======================                 ] 55% Downloading x86_64-35_r09.zip... e[======================                 ] 56% Downloading x86_64-35_r09.zip... e[======================                 ] 57% Downloading x86_64-35_r09.zip... e[=======================                ] 58% Downloading x86_64-35_r09.zip... e[=======================                ] 59% Downloading x86_64-35_r09.zip... e[=======================                ] 60% Downloading x86_64-35_r09.zip... e[========================               ] 60% Downloading x86_64-35_r09.zip... e[========================               ] 61% Downloading x86_64-35_r09.zip... e[========================               ] 62% Downloading x86_64-35_r09.zip... e[=========================              ] 63% Downloading x86_64-35_r09.zip... e[=========================              ] 64% Downloading x86_64-35_r09.zip... e[=========================              ] 65% Downloading x86_64-35_r09.zip... e[==========================             ] 65% Downloading x86_64-35_r09.zip... e[==========================             ] 66% Downloading x86_64-35_r09.zip... e[==========================             ] 66% Unzipping... emulator/lib64/gles_a[==========================             ] 66% Unzipping... x86_64/NOTICE.txt    [==========================             ] 66% Unzipping... x86_64/VerifiedBootPa[==========================             ] 66% Unzipping... x86_64/advancedFeatur[==========================             ] 66% Unzipping... x86_64/build.prop    [==========================             ] 66% Unzipping... x86_64/data/         [==========================             ] 66% Unzipping... x86_64/data/empty_dat[==========================             ] 66% Unzipping... x86_64/data/misc/    [==========================             ] 66% Unzipping... x86_64/data/misc/emul[==========================             ] 66% Unzipping... x86_64/data/misc/apns[==========================             ] 66% Unzipping... x86_64/data/misc/Gold[==========================             ] 66% Unzipping... x86_64/data/misc/pixe[==========================             ] 66% Unzipping... x86_64/data/misc/mode[==========================             ] 66% Unzipping... x86_64/data/misc/pixe[==========================             ] 66% Unzipping... x86_64/data/local.pro[==========================             ] 66% Unzipping... x86_64/encryptionkey.[==========================             ] 66% Unzipping... x86_64/kernel-ranchu [==========================             ] 66% Unzipping... x86_64/kernel_cmdline[==========================             ] 66% Unzipping... x86_64/ramdisk.img   [==========================             ] 66% Unzipping... x86_64/source.propert[==========================             ] 66% Unzipping... x86_64/system.img    [==========================             ] 67% Unzipping... x86_64/system.img    [===========================            ] 68% Unzipping... x86_64/system.img    [===========================            ] 69% Unzipping... x86_64/system.img    [===========================            ] 70% Unzipping... x86_64/system.img    [============================           ] 70% Unzipping... x86_64/system.img    [============================           ] 71% Unzipping... x86_64/system.img    [============================           ] 72% Unzipping... x86_64/system.img    [=============================          ] 73% Unzipping... x86_64/system.img    [=============================          ] 74% Unzipping... x86_64/system.img    [=============================          ] 75% Unzipping... x86_64/system.img    [==============================         ] 75% Unzipping... x86_64/system.img    [==============================         ] 76% Unzipping... x86_64/system.img    [==============================         ] 77% Unzipping... x86_64/system.img    [==============================         ] 77% Unzipping... x86_64/vendor.img    [==============================         ] 78% Unzipping... x86_64/vendor.img    [=======================================] 100% Unzipping... x86_64/vendor.img   

IMG_DIR=/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64
total 2213052
drwxr-xr-x 3 runner runner       4096 Dec 30 03:25 .
drwxr-xr-x 3 runner runner       4096 Dec 30 03:25 ..
-rw-r--r-- 1 runner runner   20019141 Dec 30 03:25 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 03:25 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 30 03:25 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 30 03:25 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 03:25 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 03:25 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 30 03:25 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 03:25 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 30 03:25 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 30 03:25 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 30 03:25 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 30 03:25 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 30 03:25 vendor.img
build.prop host patch done
GAME_TEST_SCRIPT v7 (session install with Play installer + deep qo.G death capture) host_date=2026-12-30T03:26:27Z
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
[ro.boot.qemu.adb.pubkey]: [QAAAACFGatUfQm0mm4v01wpkSrh7aVVGEw88PXg5QGNjWnrdnpZ9TUHxJSAROYLgDajc6DBlQB0dGurfiBcxlRwsuW+nFqZ5MIYOeTFR9VvDMZFXV8GGq6QZjvqws4mp/Fcn4jjCtvMQjy22l8IYxVu2P5kSi3A4GsLl8TQuMJVZ96P/DkGy9toIkP5nTeuzR7PQ0WOzSGfW3HUSe9ydWR5+W3ckZ7OouWqHA0QmFOgTsfgoonWYNzr87P2xgYjMdF9AOcUKMFe2boEFToI2fvXNIwIx7tujwuoj0jopDiAIhZK7gU6Y9JvHxnegY+UKtJsMfM2+jLM9n6T2/WVJ0BSrq7erEFCn+Agt02XW+Dmip32M7sjJA8VT01Uqu3g5edD7b3D4v6L9an82c3FFXVdxodg81Kybedmqco4SUXmbM0KoikyrfUedat5Jy7+/Cmn+ny0SROEsOcLukL4P2ko+McebwpYYy0lQftYbnKf6Drm+0JCT4GwJjTZNB5b21JC1poAb5NbybopvWC8R5lb3RQ3zMPaia82aGFuPBtKH/Uu495uFx4JlsnWYP2P7+1j5Jtjn+GDaLCMiMPjEMJDQRpzOmBEXSysHxNWKw9eSxKMeXapXYcvlUY7FhQhOTmq0eyMKDSsIBhBgM+S4BRkda5cLb/ek9CnFwCcpuuH+Ty3XWHejegEAAQA= runner@unknown]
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
[ro.boot.qemu.adb.pubkey]: [QAAAACFGatUfQm0mm4v01wpkSrh7aVVGEw88PXg5QGNjWnrdnpZ9TUHxJSAROYLgDajc6DBlQB0dGurfiBcxlRwsuW+nFqZ5MIYOeTFR9VvDMZFXV8GGq6QZjvqws4mp/Fcn4jjCtvMQjy22l8IYxVu2P5kSi3A4GsLl8TQuMJVZ96P/DkGy9toIkP5nTeuzR7PQ0WOzSGfW3HUSe9ydWR5+W3ckZ7OouWqHA0QmFOgTsfgoonWYNzr87P2xgYjMdF9AOcUKMFe2boEFToI2fvXNIwIx7tujwuoj0jopDiAIhZK7gU6Y9JvHxnegY+UKtJsMfM2+jLM9n6T2/WVJ0BSrq7erEFCn+Agt02XW+Dmip32M7sjJA8VT01Uqu3g5edD7b3D4v6L9an82c3FFXVdxodg81Kybedmqco4SUXmbM0KoikyrfUedat5Jy7+/Cmn+ny0SROEsOcLukL4P2ko+McebwpYYy0lQftYbnKf6Drm+0JCT4GwJjTZNB5b21JC1poAb5NbybopvWC8R5lb3RQ3zMPaia82aGFuPBtKH/Uu495uFx4JlsnWYP2P7+1j5Jtjn+GDaLCMiMPjEMJDQRpzOmBEXSysHxNWKw9eSxKMeXapXYcvlUY7FhQhOTmq0eyMKDSsIBhBgM+S4BRkda5cLb/ek9CnFwCcpuuH+Ty3XWHejegEAAQA= runner@unknown]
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
install-create out: Success: created install session [2099016466]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~BxD4QBoKWAROq_JDXpBFRw==/com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{e31cc60 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=16
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10210
        ApplicationExitInfo #0:
          timestamp=2026-12-30 03:27:26.743 pid=4635 realUid=10210 packageUid=10210 definingUid=10210 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 03:27:26.740  4635  4652 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:27:26.740  4635  4652 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4635
12-30 03:27:26.740  4635  4652 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007cd37ed77cb005620cca1ceed30eb47b82ee5008275bece529d81c01000113000100
12-30 03:27:26.740  4635  4652 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:27:26.740  4635  4652 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:27:26.740  4635  4652 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 03:27:26.745   571  4675 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 03:27:26.752  4635  4652 I Process : Sending signal. PID: 4635 SIG: 9
12-30 03:27:26.766   571   590 D CompatChangeReporter: Compat change id reported: 296060945; UID 10144; state: ENABLED
12-30 03:27:26.778   571  1232 I ActivityManager: Process com.supercell.brawlstars (pid 4635) has died: fg  TOP 
12-30 03:27:26.782   571  1232 W ActivityTaskManager: ProcessRecord{daf54f0 4635:com.supercell.brawlstars/u0a210} is removed with pending start ActivityRecord{29e1ac1 u0 com.supercell.brawlstars/.GameApp t8}
12-30 03:27:26.784   975  1028 V WindowManagerShell: Transition requested (#15): android.os.BinderProxy@15b3a3b TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=8 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=95559 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@437f558} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 15 }
12-30 03:27:26.790   571   604 I libprocessgroup: Removed cgroup /sys/fs/cgroup/uid_10210/pid_4635
12-30 03:27:26.791  1231  1231 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 03:27:26.798   373   373 I Zygote  : Process 4635 exited due to signal 9 (Killed)
12-30 03:27:26.798  1231  1231 D NexusLauncherModelDelegate: notifySmartspaceEvent: SmartspaceTargetEvent{mSmartspaceTarget=null, mSmartspaceActionId='null', mEventType=6}
12-30 03:27:26.816   975  1028 D WindowManagerShell: onFixedRotationStarted: null, state=PipTransitionState(mState=undefined, mInSwipePipToHomeTransition=false)
12-30 03:27:26.822   571   591 D DisplayManagerService: Drop pending events for gone uid 10210
12-30 03:27:26.833   446   446 I BpBinder: onLastStrongRef automatically unlinking death recipients: 
--- brawlstars log tail (probe) ---
12-30 03:27:32.433  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/product/overlay/SystemUIGoogle__sdk_gphone64_x86_64__auto_generated_rro_product.apk' with 1 weak references
12-30 03:27:32.433  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/YouTubeMusicPrebuilt/YouTubeMusicPrebuilt.apk' with 1 weak references
12-30 03:27:32.434  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /system/app/BluetoothMidiService/BluetoothMidiService.apk' with 1 weak references
12-30 03:27:32.434  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /system/app/Traceur/Traceur.apk' with 1 weak references
12-30 03:27:32.434  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /apex/com.android.cellbroadcast/priv-app/GoogleCellBroadcastApp@350820300/GoogleCellBroadcastApp.apk' with 1 weak references
12-30 03:27:32.434  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /system/priv-app/ContactsProvider/ContactsProvider.apk' with 1 weak references
12-30 03:27:32.434  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/product/overlay/ContactsProvider__sdk_gphone64_x86_64__auto_generated_rro_product.apk' with 1 weak references
12-30 03:27:32.434  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/LatinIMEGooglePrebuilt/LatinIMEGooglePrebuilt.apk' with 1 weak references
12-30 03:27:32.437  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/GoogleRestorePrebuilt-v526684/GoogleRestorePrebuilt-v526684.apk' with 1 weak references
12-30 03:27:32.438  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~z9tnkERCY4Om4gOPsznRTg==/com.android.vending-Kt9hM5RhM9LQ2GaTXy9X2g==/base.apk' with 1 weak references
12-30 03:27:32.438  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~z9tnkERCY4Om4gOPsznRTg==/com.android.vending-Kt9hM5RhM9LQ2GaTXy9X2g==/split_config.en.apk' with 1 weak references
12-30 03:27:32.440  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~z9tnkERCY4Om4gOPsznRTg==/com.android.vending-Kt9hM5RhM9LQ2GaTXy9X2g==/split_config.x86_64.apk' with 1 weak references
12-30 03:27:32.440  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~z9tnkERCY4Om4gOPsznRTg==/com.android.vending-Kt9hM5RhM9LQ2GaTXy9X2g==/split_phonesky_data_loader.apk' with 1 weak references
12-30 03:27:32.440  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~z9tnkERCY4Om4gOPsznRTg==/com.android.vending-Kt9hM5RhM9LQ2GaTXy9X2g==/split_phonesky_data_loader.config.x86_64.apk' with 1 weak references
12-30 03:27:32.440  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~z9tnkERCY4Om4gOPsznRTg==/com.android.vending-Kt9hM5RhM9LQ2GaTXy9X2g==/split_phonesky_webrtc_native_lib.apk' with 1 weak references
12-30 03:27:32.440  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~z9tnkERCY4Om4gOPsznRTg==/com.android.vending-Kt9hM5RhM9LQ2GaTXy9X2g==/split_phonesky_webrtc_native_lib.config.x86_64.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 03:27:24.698  4635  4635 W cell.brawlstars: Entry not found
12-30 03:27:24.698  4635  4635 W cell.brawlstars: Entry not found
12-30 03:27:24.698  4635  4635 W cell.brawlstars: Entry not found
12-30 03:27:24.699  4635  4635 W cell.brawlstars: Entry not found
12-30 03:27:26.740  4635  4652 E Report  : Exiting: 
12-30 03:27:29.101  1948  1954 W android.vending: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 03:27:32.415  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~VsanTG-oO29yASQr-7tddg==/com.brawldns.app-UmNdBlEmHJLRBiOeT5QMCw==/base.apk=com.brawldns.app
package:/data/app/~~BxD4QBoKWAROq_JDXpBFRw==/com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        278b1d4 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter d7592c3
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        278b1d4 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 18a7f7d
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        278b1d4 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 27e8e72
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 03:27:26.740  4635  4652 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:27:26.740  4635  4652 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4635
12-30 03:27:26.740  4635  4652 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007cd37ed77cb005620cca1ceed30eb47b82ee5008275bece529d81c01000113000100
12-30 03:27:26.740  4635  4652 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:27:26.740  4635  4652 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:27:26.740  4635  4652 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 03:27:27.600   571  1730 W InputManager-JNI: Input channel object '1dca735 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 03:27:29.583   571   584 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BxD4QBoKWAROq_JDXpBFRw==/com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==/base.apk' with 1 weak references
12-30 03:27:29.583   571   584 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BxD4QBoKWAROq_JDXpBFRw==/com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:27:29.583   571   584 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BxD4QBoKWAROq_JDXpBFRw==/com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==/split_config.en.apk' with 1 weak references
12-30 03:27:29.583   571   584 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BxD4QBoKWAROq_JDXpBFRw==/com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==/split_config.mdpi.apk' with 1 weak references
12-30 03:27:29.583   571   584 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BxD4QBoKWAROq_JDXpBFRw==/com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:27:31.148   571   627 I PackageManager: Integrity check passed for file:///data/app/vmdl872918060.tmp
12-30 03:27:32.417  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BxD4QBoKWAROq_JDXpBFRw==/com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==/base.apk' with 2 weak references
12-30 03:27:32.417  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BxD4QBoKWAROq_JDXpBFRw==/com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==/split_config.arm64_v8a.apk' with 2 weak references
12-30 03:27:32.417  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BxD4QBoKWAROq_JDXpBFRw==/com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==/split_config.en.apk' with 2 weak references
12-30 03:27:32.417  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BxD4QBoKWAROq_JDXpBFRw==/com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==/split_config.mdpi.apk' with 2 weak references
12-30 03:27:32.417  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BxD4QBoKWAROq_JDXpBFRw==/com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==/split_googleplay_asset_pack.apk' with 2 weak references
12-30 03:27:33.773  4391  4396 I artd    : Dex parent of /data/app/~~BxD4QBoKWAROq_JDXpBFRw==/com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==/base.apk is not writable: Permission denied
12-30 03:27:33.774  4391  4396 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~BxD4QBoKWAROq_JDXpBFRw==@com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==@base.apk@classes.dex)
12-30 03:27:33.774  4391  4396 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~BxD4QBoKWAROq_JDXpBFRw==@com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==@base.apk@classes.dex with executable: 0
12-30 03:27:33.774  4391  4396 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~BxD4QBoKWAROq_JDXpBFRw==@com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~BxD4QBoKWAROq_JDXpBFRw==@com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==@base.apk@classes.vdex does not exist.
12-30 03:27:33.774  4391  4396 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~BxD4QBoKWAROq_JDXpBFRw==/com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==/oat/x86_64/base.odex)
12-30 03:27:33.774  4391  4396 I artd    : Loading /data/app/~~BxD4QBoKWAROq_JDXpBFRw==/com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==/oat/x86_64/base.odex with executable: 0
12-30 03:27:33.786  4391  4396 I artd    : Successfully loaded /data/app/~~BxD4QBoKWAROq_JDXpBFRw==/com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==/oat/x86_64/base.odex with executable: 0
12-30 03:27:33.786  4391  4396 I artd    : /data/app/~~BxD4QBoKWAROq_JDXpBFRw==/com.supercell.brawlstars-EX_YresqvMYKzK1urVkHRw==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy filtered/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
Success
installerPackageName:     installerPackageName=null
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{e31cc60 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=25
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 03:27:36.848
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10211
        ApplicationExitInfo #0:
          timestamp=2026-12-30 03:27:57.546 pid=5574 realUid=10211 packageUid=10211 definingUid=10211 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 03:27:57.543  5574  5599 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:27:57.543  5574  5599 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5574
12-30 03:27:57.543  5574  5599 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007cd380f92cb005620cca1ceed30eb47b82ee5008275bece308281c01000113000100
12-30 03:27:57.543  5574  5599 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:27:57.543  5574  5599 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:27:57.543  5574  5599 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 03:27:57.546   571  5636 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 03:27:57.548  5574  5599 I Process : Sending signal. PID: 5574 SIG: 9
12-30 03:27:57.548   571   590 D CompatChangeReporter: Compat change id reported: 296060945; UID 10144; state: ENABLED
12-30 03:27:57.563  5016  5517 I Finsky:background: [115] CronetDownloader: onRedirectReceived
12-30 03:27:57.565  5016  5016 I Finsky:background: [2] PIM: Ignore install package event for: com.google.android.gms, isid: WM2oU3ENQdySIuNkWpSWbg
12-30 03:27:57.566   571  1725 I ActivityManager: Process com.supercell.brawlstars (pid 5574) has died: fg  TOP 
12-30 03:27:57.566   571  1725 W ActivityTaskManager: ProcessRecord{f129c65 5574:com.supercell.brawlstars/u0a211} is removed with pending start ActivityRecord{e3dcd64 u0 com.supercell.brawlstars/.GameApp t9}
12-30 03:27:57.568   975  1028 V WindowManagerShell: Transition requested (#19): android.os.BinderProxy@63e6316 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=9 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=125185 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@3c51497} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 19 }
12-30 03:27:57.573  1231  1231 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 03:27:57.577   571   591 D DisplayManagerService: Drop pending events for gone uid 10211
12-30 03:27:57.580   975  1028 D WindowManagerShell: onFixedRotationStarted: null, state=PipTransitionState(mState=undefined, mInSwipePipToHomeTransition=false)
12-30 03:27:57.581  1231  1231 D TFOManager: No activity in overlay, closing
12-30 03:27:57.581  1231  1231 D StatsLog: LAUNCHER_ONRESUME
--- brawlstars log tail (probe) ---
12-30 03:27:58.151  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:27:58.151  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/Velvet/Velvet.apk' with 1 weak references
12-30 03:27:58.151  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /system_ext/priv-app/SystemUIGoogle/SystemUIGoogle.apk' with 1 weak references
12-30 03:27:58.162  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/SystemUIGoogle__sdk_gphone64_x86_64__auto_generated_rro_vendor.apk' with 1 weak references
12-30 03:27:58.162  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '/product/overlay/SystemUIGoogle__sdk_gphone64_x86_64__auto_generated_rro_product.apk' with 1 weak references
12-30 03:27:58.163  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Drive/Drive.apk' with 1 weak references
12-30 03:27:58.163  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Maps/Maps.apk' with 1 weak references
12-30 03:27:58.163  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Photos/Photos.apk' with 1 weak references
12-30 03:27:58.181  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/WellbeingPrebuilt/WellbeingPrebuilt.apk' with 1 weak references
12-30 03:27:58.181  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/YouTubeMusicPrebuilt/YouTubeMusicPrebuilt.apk' with 1 weak references
12-30 03:27:58.200  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/CalendarGooglePrebuilt/CalendarGooglePrebuilt.apk' with 1 weak references
12-30 03:27:58.201  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/GoogleContacts/GoogleContacts.apk' with 1 weak references
12-30 03:27:58.201  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/PrebuiltDeskClockGoogle/PrebuiltDeskClockGoogle.apk' with 1 weak references
12-30 03:27:58.202  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/SettingsIntelligenceGooglePrebuilt/SettingsIntelligenceGooglePrebuilt.apk' with 1 weak references
12-30 03:27:58.202  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/YouTube/YouTube.apk' with 1 weak references
12-30 03:28:03.209   976   995 W ssioncontroller: ApkAssets: Deleting an ApkAssets object '<empty> and /system/framework/framework-res.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 03:27:54.485  5574  5574 W cell.brawlstars: Entry not found
12-30 03:27:54.486  5574  5574 W cell.brawlstars: Entry not found
12-30 03:27:54.487  5574  5574 W cell.brawlstars: Entry not found
12-30 03:27:54.488  5574  5574 W cell.brawlstars: Entry not found
12-30 03:27:56.027  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 03:27:57.541  5574  5599 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~VsanTG-oO29yASQr-7tddg==/com.brawldns.app-UmNdBlEmHJLRBiOeT5QMCw==/base.apk=com.brawldns.app
package:/data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        8d06d71 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 2ed84c4
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        8d06d71 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 87d3756
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        8d06d71 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 6b0f3d7
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 03:27:57.543  5574  5599 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:27:57.543  5574  5599 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5574
12-30 03:27:57.543  5574  5599 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007cd380f92cb005620cca1ceed30eb47b82ee5008275bece308281c01000113000100
12-30 03:27:57.543  5574  5599 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:27:57.543  5574  5599 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:27:57.543  5574  5599 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 03:27:57.566   571  1725 W ActivityTaskManager: ProcessRecord{f129c65 5574:com.supercell.brawlstars/u0a211} is removed with pending start ActivityRecord{e3dcd64 u0 com.supercell.brawlstars/.GameApp t9}
12-30 03:27:57.568   975  1028 V WindowManagerShell: Transition requested (#19): android.os.BinderProxy@63e6316 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=9 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=125185 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@3c51497} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 19 }
12-30 03:27:57.606   571   671 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 168524930)
12-30 03:27:57.717   571   590 V WindowManager: Sent Transition (#19) createdAt=12-30 03:27:57.567 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=9 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=125185 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{7ee95c9 Task{43d1bcd #9 type=standard A=10211:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 19 }
12-30 03:27:57.717   571   590 V WindowManager:         {WCT{RemoteToken{7ee95c9 Task{43d1bcd #9 type=standard A=10211:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=9)/@0x754a958 sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 03:27:57.805   571   587 D CoreBackPreview: Window{cc5bea9 u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 03:27:57.806   571   587 W InputManager-JNI: Input channel object 'cc5bea9 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 03:27:58.149  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/base.apk' with 1 weak references
12-30 03:27:58.150  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:27:58.150  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/split_config.en.apk' with 1 weak references
12-30 03:27:58.151  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/split_config.mdpi.apk' with 1 weak references
12-30 03:27:58.151  1535  1554 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:28:04.452  4391  4396 I artd    : Dex parent of /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/base.apk is not writable: Permission denied
12-30 03:28:04.452  4391  4396 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~pBI5dfzCfHZvQDugYam3PQ==@com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==@base.apk@classes.dex)
12-30 03:28:04.452  4391  4396 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~pBI5dfzCfHZvQDugYam3PQ==@com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==@base.apk@classes.dex with executable: 0
12-30 03:28:04.453  4391  4396 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~pBI5dfzCfHZvQDugYam3PQ==@com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~pBI5dfzCfHZvQDugYam3PQ==@com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==@base.apk@classes.vdex does not exist.
12-30 03:28:04.453  4391  4396 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/oat/x86_64/base.odex)
12-30 03:28:04.453  4391  4396 I artd    : Loading /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/oat/x86_64/base.odex with executable: 0
12-30 03:28:04.455  4391  4396 I artd    : Successfully loaded /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/oat/x86_64/base.odex with executable: 0
12-30 03:28:04.456  4391  4396 I artd    : /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy filtered/plain did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack method=session files=4
install-create out: Success: created install session [1541602409]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~oYxhOPyIuiq5Lkj3P1QVBg==/com.supercell.brawlstars-E4aZVBnAimipfTM0N9dG-g==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{e31cc60 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=25
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 03:28:04.798
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10212
        ApplicationExitInfo #0:
          timestamp=2026-12-30 03:28:14.778 pid=5861 realUid=10212 packageUid=10212 definingUid=10212 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 03:28:14.777  5861  5881 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:28:14.777  5861  5881 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5861
12-30 03:28:14.777  5861  5881 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007cd37af72cb005620cca1ceed30eb47b82ee5008275bece90a281c01000113000100
12-30 03:28:14.777  5861  5881 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:28:14.777  5861  5881 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:28:14.777  5861  5881 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 03:28:14.778   571  5887 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 03:28:14.778  5861  5881 I Process : Sending signal. PID: 5861 SIG: 9
12-30 03:28:14.792   571  1080 I ActivityManager: Process com.supercell.brawlstars (pid 5861) has died: fg  TOP 
12-30 03:28:14.792   571  1080 W ActivityTaskManager: ProcessRecord{70ab75a 5861:com.supercell.brawlstars/u0a212} is removed with pending start ActivityRecord{f370faa u0 com.supercell.brawlstars/.GameApp t10}
12-30 03:28:14.793   975  1028 V WindowManagerShell: Transition requested (#23): android.os.BinderProxy@b455fb9 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=10 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=143634 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@1ca4ffe} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 23 }
12-30 03:28:14.794  1231  1231 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 03:28:14.797  1231  1231 D NexusLauncherModelDelegate: notifySmartspaceEvent: SmartspaceTargetEvent{mSmartspaceTarget=null, mSmartspaceActionId='null', mEventType=6}
12-30 03:28:14.800   571   591 D DisplayManagerService: Drop pending events for gone uid 10212
12-30 03:28:14.801   571   895 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET, states=14
12-30 03:28:14.801   571   895 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET6, states=14
12-30 03:28:14.801   571   895 D InetDiagMessage: Destroyed live tcp sockets for uids={10212} in 1ms
12-30 03:28:14.801   571   895 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET, states=14
12-30 03:28:14.802   571   895 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET6, states=14
--- brawlstars log tail (probe) ---
12-30 03:28:15.304  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~z9tnkERCY4Om4gOPsznRTg==/com.android.vending-Kt9hM5RhM9LQ2GaTXy9X2g==/base.apk' with 1 weak references
12-30 03:28:15.304  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~z9tnkERCY4Om4gOPsznRTg==/com.android.vending-Kt9hM5RhM9LQ2GaTXy9X2g==/split_config.en.apk' with 1 weak references
12-30 03:28:15.304  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~z9tnkERCY4Om4gOPsznRTg==/com.android.vending-Kt9hM5RhM9LQ2GaTXy9X2g==/split_config.x86_64.apk' with 1 weak references
12-30 03:28:15.304  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~z9tnkERCY4Om4gOPsznRTg==/com.android.vending-Kt9hM5RhM9LQ2GaTXy9X2g==/split_phonesky_data_loader.apk' with 1 weak references
12-30 03:28:15.304  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~z9tnkERCY4Om4gOPsznRTg==/com.android.vending-Kt9hM5RhM9LQ2GaTXy9X2g==/split_phonesky_data_loader.config.x86_64.apk' with 1 weak references
12-30 03:28:15.304  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~z9tnkERCY4Om4gOPsznRTg==/com.android.vending-Kt9hM5RhM9LQ2GaTXy9X2g==/split_phonesky_webrtc_native_lib.apk' with 1 weak references
12-30 03:28:15.304  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~z9tnkERCY4Om4gOPsznRTg==/com.android.vending-Kt9hM5RhM9LQ2GaTXy9X2g==/split_phonesky_webrtc_native_lib.config.x86_64.apk' with 1 weak references
12-30 03:28:15.305  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/base.apk' with 1 weak references
12-30 03:28:15.493  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:28:15.503  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/split_config.en.apk' with 1 weak references
12-30 03:28:15.503  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/split_config.mdpi.apk' with 1 weak references
12-30 03:28:15.503  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:28:15.686  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~oYxhOPyIuiq5Lkj3P1QVBg==/com.supercell.brawlstars-E4aZVBnAimipfTM0N9dG-g==/base.apk' with 1 weak references
12-30 03:28:15.686  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~oYxhOPyIuiq5Lkj3P1QVBg==/com.supercell.brawlstars-E4aZVBnAimipfTM0N9dG-g==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:28:15.687  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~oYxhOPyIuiq5Lkj3P1QVBg==/com.supercell.brawlstars-E4aZVBnAimipfTM0N9dG-g==/split_config.en.apk' with 1 weak references
12-30 03:28:15.687  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~oYxhOPyIuiq5Lkj3P1QVBg==/com.supercell.brawlstars-E4aZVBnAimipfTM0N9dG-g==/split_config.mdpi.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 03:28:12.741  5861  5861 W cell.brawlstars: Entry not found
12-30 03:28:12.742  5861  5861 W cell.brawlstars: Entry not found
12-30 03:28:12.743  5861  5861 W cell.brawlstars: Entry not found
12-30 03:28:12.757  1425  1433 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 03:28:14.776  5861  5881 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~VsanTG-oO29yASQr-7tddg==/com.brawldns.app-UmNdBlEmHJLRBiOeT5QMCw==/base.apk=com.brawldns.app
package:/data/app/~~oYxhOPyIuiq5Lkj3P1QVBg==/com.supercell.brawlstars-E4aZVBnAimipfTM0N9dG-g==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        5c983f7 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter b02d982
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        5c983f7 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 50ca264
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        5c983f7 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter d33cccd
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 03:28:14.777  5861  5881 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:28:14.777  5861  5881 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5861
12-30 03:28:14.777  5861  5881 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007cd37af72cb005620cca1ceed30eb47b82ee5008275bece90a281c01000113000100
12-30 03:28:14.777  5861  5881 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:28:14.777  5861  5881 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:28:14.777  5861  5881 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 03:28:14.912   571   590 V WindowManager:         {WCT{RemoteToken{3d91d59 Task{8b3a79b #10 type=standard A=10212:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=10)/@0xadc46a3 sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 03:28:14.962   571  1712 D CoreBackPreview: Window{f884303 u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 03:28:14.964   571  1016 W InputManager-JNI: Input channel object 'f884303 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 03:28:15.305  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/base.apk' with 1 weak references
12-30 03:28:15.493  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:28:15.503  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/split_config.en.apk' with 1 weak references
12-30 03:28:15.503  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/split_config.mdpi.apk' with 1 weak references
12-30 03:28:15.503  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pBI5dfzCfHZvQDugYam3PQ==/com.supercell.brawlstars-emNv3WoU7_YkA--zG3J9kA==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:28:15.686  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~oYxhOPyIuiq5Lkj3P1QVBg==/com.supercell.brawlstars-E4aZVBnAimipfTM0N9dG-g==/base.apk' with 1 weak references
12-30 03:28:15.686  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~oYxhOPyIuiq5Lkj3P1QVBg==/com.supercell.brawlstars-E4aZVBnAimipfTM0N9dG-g==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:28:15.687  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~oYxhOPyIuiq5Lkj3P1QVBg==/com.supercell.brawlstars-E4aZVBnAimipfTM0N9dG-g==/split_config.en.apk' with 1 weak references
12-30 03:28:15.687  1231  1252 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~oYxhOPyIuiq5Lkj3P1QVBg==/com.supercell.brawlstars-E4aZVBnAimipfTM0N9dG-g==/split_config.mdpi.apk' with 1 weak references
12-30 03:28:21.105  4391  4391 I artd    : Dex parent of /data/app/~~oYxhOPyIuiq5Lkj3P1QVBg==/com.supercell.brawlstars-E4aZVBnAimipfTM0N9dG-g==/base.apk is not writable: Permission denied
12-30 03:28:21.105  4391  4391 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~oYxhOPyIuiq5Lkj3P1QVBg==@com.supercell.brawlstars-E4aZVBnAimipfTM0N9dG-g==@base.apk@classes.dex)
12-30 03:28:21.105  4391  4391 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~oYxhOPyIuiq5Lkj3P1QVBg==@com.supercell.brawlstars-E4aZVBnAimipfTM0N9dG-g==@base.apk@classes.dex with executable: 0
12-30 03:28:21.105  4391  4391 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~oYxhOPyIuiq5Lkj3P1QVBg==@com.supercell.brawlstars-E4aZVBnAimipfTM0N9dG-g==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~oYxhOPyIuiq5Lkj3P1QVBg==@com.supercell.brawlstars-E4aZVBnAimipfTM0N9dG-g==@base.apk@classes.vdex does not exist.
12-30 03:28:21.105  4391  4391 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~oYxhOPyIuiq5Lkj3P1QVBg==/com.supercell.brawlstars-E4aZVBnAimipfTM0N9dG-g==/oat/x86_64/base.odex)
12-30 03:28:21.105  4391  4391 I artd    : Loading /data/app/~~oYxhOPyIuiq5Lkj3P1QVBg==/com.supercell.brawlstars-E4aZVBnAimipfTM0N9dG-g==/oat/x86_64/base.odex with executable: 0
12-30 03:28:21.106  4391  4391 I artd    : Successfully loaded /data/app/~~oYxhOPyIuiq5Lkj3P1QVBg==/com.supercell.brawlstars-E4aZVBnAimipfTM0N9dG-g==/oat/x86_64/base.odex with executable: 0
12-30 03:28:21.106  4391  4391 I artd    : /data/app/~~oYxhOPyIuiq5Lkj3P1QVBg==/com.supercell.brawlstars-E4aZVBnAimipfTM0N9dG-g==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy nopack/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full method=session files=5
install-create out: Success: created install session [1455350371]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~e9otps0CtbKhpzAYhavvnw==/com.supercell.brawlstars-OWABo4cyo2ncM8ASPrCIQw==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{e31cc60 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=20
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 03:28:24.013
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10213
        ApplicationExitInfo #0:
          timestamp=2026-12-30 03:28:43.208 pid=6843 realUid=10213 packageUid=10213 definingUid=10213 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 03:28:43.207  6843  6860 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:28:43.207  6843  6860 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6843
12-30 03:28:43.207  6843  6860 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007cd37dd7bcb005620cca1ceed30eb47b82ee5008275bece629981c01000113000100
12-30 03:28:43.207  6843  6860 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:28:43.207  6843  6860 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:28:43.207  6843  6860 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 03:28:43.207  6194  6668 I BugleRcsProvisioning: BugleSystemBindingManager: onBuglePhenotypeFlagChanged
12-30 03:28:43.208   571  6911 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 03:28:43.210  6843  6860 I Process : Sending signal. PID: 6843 SIG: 9
12-30 03:28:43.213  6194  6275 I BugleRcsEngine: SystemBinding enabled: true [CONTEXT log_prefix="SystemBindingManager" thread_id=52 ]
12-30 03:28:43.213  6194  6275 I BugleRcsEngine: System Binding updated [CONTEXT thread_id=52 ]
12-30 03:28:43.214  6194  6682 W BugleRcsEngine: Unable to send diagnostic log [CONTEXT thread_id=84 ]
12-30 03:28:43.214  6194  6678 W BugleRcsEngine: Unable to send diagnostic log [CONTEXT thread_id=82 ]
12-30 03:28:43.215   571   586 D ConnectivityService: requestNetwork for uid/pid:10142/6194 activeRequest: null callbackRequest: 224 [NetworkRequest [ TRACK_DEFAULT id=225, [ Capabilities: INTERNET&NOT_RESTRICTED&TRUSTED&NOT_VCN_MANAGED&NOT_BANDWIDTH_CONSTRAINED Uid: 10142 RequestorUid: 10142 RequestorPkg: com.google.android.apps.messaging UnderlyingNetworks: Null] ], NetworkRequest [ REQUEST id=226, [ Transports: SATELLITE Capabilities: INTERNET&TRUSTED&NOT_VCN_MANAGED Uid: 10142 RequestorUid: 10142 RequestorPkg: com.google.android.apps.messaging UnderlyingNetworks: Null] ]] callback flags: 0 order: 2147483647 isUidTracked: false
12-30 03:28:43.216   571   895 D ConnectivityService: NetReassign [225 : null → 100] [c 0] [a 0] [i 0]
12-30 03:28:43.224   571   601 W IPCThreadState: Sending oneway calls to frozen process.
12-30 03:28:43.224   571   586 I ActivityManager: Process com.supercell.brawlstars (pid 6843) has died: fg  TOP 
12-30 03:28:43.224   571   586 W ActivityTaskManager: ProcessRecord{aeb0a3e 6843:com.supercell.brawlstars/u0a213} is removed with pending start ActivityRecord{bb13cd u0 com.supercell.brawlstars/.GameApp t11}
12-30 03:28:43.226  1231  1231 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
--- brawlstars log tail (probe) ---
12-30 03:28:45.001  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~EQ7kNg1kVGL9V95VYay3mw==/com.google.android.gms--HotMjq58YMHMYWJmBvmlQ==/split_DynamiteLoader_installtime.apk' with 1 weak references
12-30 03:28:45.001  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~EQ7kNg1kVGL9V95VYay3mw==/com.google.android.gms--HotMjq58YMHMYWJmBvmlQ==/split_DynamiteModulesA_installtime.apk' with 1 weak references
12-30 03:28:45.001  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~EQ7kNg1kVGL9V95VYay3mw==/com.google.android.gms--HotMjq58YMHMYWJmBvmlQ==/split_DynamiteModulesC_installtime.apk' with 1 weak references
12-30 03:28:45.001  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~EQ7kNg1kVGL9V95VYay3mw==/com.google.android.gms--HotMjq58YMHMYWJmBvmlQ==/split_GoogleCertificates_installtime.apk' with 1 weak references
12-30 03:28:45.001  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~EQ7kNg1kVGL9V95VYay3mw==/com.google.android.gms--HotMjq58YMHMYWJmBvmlQ==/split_MapsDynamite_installtime.apk' with 1 weak references
12-30 03:28:45.001  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~EQ7kNg1kVGL9V95VYay3mw==/com.google.android.gms--HotMjq58YMHMYWJmBvmlQ==/split_MeasurementDynamite_installtime.apk' with 1 weak references
12-30 03:28:45.001  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~EQ7kNg1kVGL9V95VYay3mw==/com.google.android.gms--HotMjq58YMHMYWJmBvmlQ==/split_all_locale_splits.apk' with 1 weak references
12-30 03:28:46.225  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~EQ7kNg1kVGL9V95VYay3mw==/com.google.android.gms--HotMjq58YMHMYWJmBvmlQ==/split_AdsDynamite_installtime.apk' with 1 weak references
12-30 03:28:46.225  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~EQ7kNg1kVGL9V95VYay3mw==/com.google.android.gms--HotMjq58YMHMYWJmBvmlQ==/split_CronetDynamite_installtime.apk' with 1 weak references
12-30 03:28:46.225  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~EQ7kNg1kVGL9V95VYay3mw==/com.google.android.gms--HotMjq58YMHMYWJmBvmlQ==/split_DynamiteLoader_installtime.apk' with 1 weak references
12-30 03:28:46.225  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~EQ7kNg1kVGL9V95VYay3mw==/com.google.android.gms--HotMjq58YMHMYWJmBvmlQ==/split_DynamiteModulesA_installtime.apk' with 1 weak references
12-30 03:28:46.225  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~EQ7kNg1kVGL9V95VYay3mw==/com.google.android.gms--HotMjq58YMHMYWJmBvmlQ==/split_DynamiteModulesC_installtime.apk' with 1 weak references
12-30 03:28:46.225  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~EQ7kNg1kVGL9V95VYay3mw==/com.google.android.gms--HotMjq58YMHMYWJmBvmlQ==/split_GoogleCertificates_installtime.apk' with 1 weak references
12-30 03:28:46.225  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~EQ7kNg1kVGL9V95VYay3mw==/com.google.android.gms--HotMjq58YMHMYWJmBvmlQ==/split_MapsDynamite_installtime.apk' with 1 weak references
12-30 03:28:46.225  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~EQ7kNg1kVGL9V95VYay3mw==/com.google.android.gms--HotMjq58YMHMYWJmBvmlQ==/split_MeasurementDynamite_installtime.apk' with 1 weak references
12-30 03:28:46.225  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~EQ7kNg1kVGL9V95VYay3mw==/com.google.android.gms--HotMjq58YMHMYWJmBvmlQ==/split_all_locale_splits.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 03:28:41.030  6843  6843 W cell.brawlstars: Entry not found
12-30 03:28:41.030  6843  6843 W cell.brawlstars: Entry not found
12-30 03:28:41.031  6843  6843 W cell.brawlstars: Entry not found
12-30 03:28:41.031  6843  6843 W cell.brawlstars: Entry not found
12-30 03:28:43.207  6843  6860 E Report  : Exiting: 
12-30 03:28:43.562  6684  6690 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 03:28:47.946  6194  6678 F libc    : Fatal signal 11 (SIGSEGV), code 1 (SEGV_MAPERR), fault addr 0x4b26b000 in tid 6678 (Blocking Thread), pid 6194 (.apps.messaging)
--- tombstones (probe) ---
total 1176
-rw-rw-r-- 1 tombstoned system 712731 2026-12-30 03:28 tombstone_00
-rw-rw-r-- 1 tombstoned system 477937 2026-12-30 03:28 tombstone_00.pb
--- package splits/installer (probe) ---
package:/data/app/~~VsanTG-oO29yASQr-7tddg==/com.brawldns.app-UmNdBlEmHJLRBiOeT5QMCw==/base.apk=com.brawldns.app
package:/data/app/~~e9otps0CtbKhpzAYhavvnw==/com.supercell.brawlstars-OWABo4cyo2ncM8ASPrCIQw==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        8dffe9 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 81e339c
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        8dffe9 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 7a5246e
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        8dffe9 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter d7e370f
--- external data (probe) ---
--- crash buffer (probe) ---
12-30 03:28:48.837  6968  6968 F DEBUG   :       #12 pc 00000000002089a8  /apex/com.android.art/lib64/libart.so (nterp_helper+56) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #13 pc 000000000001a938  /apex/com.android.conscrypt/javalib/conscrypt.jar (com.android.org.conscrypt.ConscryptEngineSocket.doHandshake+108)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #14 pc 0000000000209808  /apex/com.android.art/lib64/libart.so (nterp_helper+3736) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #15 pc 000000000001acc2  /apex/com.android.conscrypt/javalib/conscrypt.jar (com.android.org.conscrypt.ConscryptEngineSocket.startHandshake+58)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #16 pc 0000000000209808  /apex/com.android.art/lib64/libart.so (nterp_helper+3736) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #17 pc 000000000045ca26  /product/priv-app/PrebuiltBugle/PrebuiltBugle.apk (edns.b+10)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #18 pc 0000000000209808  /apex/com.android.art/lib64/libart.so (nterp_helper+3736) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #19 pc 000000000045c404  /product/priv-app/PrebuiltBugle/PrebuiltBugle.apk (ednr.b+12)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #20 pc 0000000000209808  /apex/com.android.art/lib64/libart.so (nterp_helper+3736) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #21 pc 00000000004593b6  /product/priv-app/PrebuiltBugle/PrebuiltBugle.apk (ednk.run+2090)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #22 pc 000000000020a565  /apex/com.android.art/lib64/libart.so (nterp_helper+7157) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #23 pc 0000000000453aa4  /product/priv-app/PrebuiltBugle/PrebuiltBugle.apk (edjo.run+32)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #24 pc 000000000020a565  /apex/com.android.art/lib64/libart.so (nterp_helper+7157) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #25 pc 0000000000217a44  /product/priv-app/PrebuiltBugle/PrebuiltBugle.apk (cunp.run+12)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #26 pc 000000000005029c  [anon_shmem:dalvik-jit-code-cache] (offset 0x2000000) (dkqk.run+252)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #27 pc 000000000020a5ca  /apex/com.android.art/lib64/libart.so (nterp_helper+7258) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #28 pc 00000000005c48fc  /product/priv-app/PrebuiltBugle/PrebuiltBugle.apk (crzm.run+4)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #29 pc 000000000028a1c1  /system/framework/x86_64/boot.oat (java.util.concurrent.ThreadPoolExecutor.runWorker+769) (BuildId: 68b5d9df423be4ebd4a6c38087fc90e635afb135)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #30 pc 000000000028795b  /system/framework/x86_64/boot.oat (java.util.concurrent.ThreadPoolExecutor$Worker.run+59) (BuildId: 68b5d9df423be4ebd4a6c38087fc90e635afb135)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #31 pc 000000000020a5ca  /apex/com.android.art/lib64/libart.so (nterp_helper+7258) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #32 pc 00000000005c3f46  /product/priv-app/PrebuiltBugle/PrebuiltBugle.apk (cryq.run+10)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #33 pc 000000000015c3ba  /system/framework/x86_64/boot.oat (java.lang.Thread.run+74) (BuildId: 68b5d9df423be4ebd4a6c38087fc90e635afb135)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #34 pc 000000000020986d  /apex/com.android.art/lib64/libart.so (nterp_helper+3837) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #35 pc 00000000005c614a  /product/priv-app/PrebuiltBugle/PrebuiltBugle.apk (csaw.run+126)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #36 pc 0000000000212154  /apex/com.android.art/lib64/libart.so (art_quick_invoke_stub+756) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #37 pc 0000000000474bf5  /apex/com.android.art/lib64/libart.so (art::ArtMethod::Invoke(art::Thread*, unsigned int*, unsigned int, art::JValue*, char const*)+181) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #38 pc 00000000008c5cc3  /apex/com.android.art/lib64/libart.so (art::Thread::CreateCallback(void*)+1427) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #39 pc 00000000008c5725  /apex/com.android.art/lib64/libart.so (art::Thread::CreateCallbackWithUffdGc(void*)+5) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #40 pc 000000000006d62a  /apex/com.android.runtime/lib64/bionic/libc.so (__pthread_start(void*)+58) (BuildId: eb58b4d427279994f00c0e1818477e4f)
12-30 03:28:48.837  6968  6968 F DEBUG   :       #41 pc 0000000000060348  /apex/com.android.runtime/lib64/bionic/libc.so (__start_thread+56) (BuildId: eb58b4d427279994f00c0e1818477e4f)
--- playcore/finsky/supercell lines (probe) ---
12-30 03:28:43.224   571   586 W ActivityTaskManager: ProcessRecord{aeb0a3e 6843:com.supercell.brawlstars/u0a213} is removed with pending start ActivityRecord{bb13cd u0 com.supercell.brawlstars/.GameApp t11}
12-30 03:28:43.226   975  1028 V WindowManagerShell: Transition requested (#30): android.os.BinderProxy@56462c TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=11 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=172380 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@2578f5} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 30 }
12-30 03:28:43.242   571   671 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 96943944)
12-30 03:28:43.514   571   590 V WindowManager: Sent Transition (#30) createdAt=12-30 03:28:43.225 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=11 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=172380 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{b9638f5 Task{632b5eb #11 type=standard A=10213:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 30 }
12-30 03:28:43.515   571   590 V WindowManager:         {WCT{RemoteToken{b9638f5 Task{632b5eb #11 type=standard A=10213:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=11)/@0x7a0707e sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 03:28:43.608   571  1337 D CoreBackPreview: Window{9a895ec u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 03:28:43.613  6684  6690 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~e9otps0CtbKhpzAYhavvnw==/com.supercell.brawlstars-OWABo4cyo2ncM8ASPrCIQw==/base.apk' with 1 weak references
12-30 03:28:43.613  6684  6690 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~e9otps0CtbKhpzAYhavvnw==/com.supercell.brawlstars-OWABo4cyo2ncM8ASPrCIQw==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:28:43.613  6684  6690 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~e9otps0CtbKhpzAYhavvnw==/com.supercell.brawlstars-OWABo4cyo2ncM8ASPrCIQw==/split_config.en.apk' with 1 weak references
12-30 03:28:43.613  6684  6690 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~e9otps0CtbKhpzAYhavvnw==/com.supercell.brawlstars-OWABo4cyo2ncM8ASPrCIQw==/split_config.mdpi.apk' with 1 weak references
12-30 03:28:43.613  6684  6690 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~e9otps0CtbKhpzAYhavvnw==/com.supercell.brawlstars-OWABo4cyo2ncM8ASPrCIQw==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:28:43.618   571  1726 W InputManager-JNI: Input channel object '9a895ec Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 03:28:49.319  4391  4391 I artd    : Dex parent of /data/app/~~e9otps0CtbKhpzAYhavvnw==/com.supercell.brawlstars-OWABo4cyo2ncM8ASPrCIQw==/base.apk is not writable: Permission denied
12-30 03:28:49.319  4391  4391 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~e9otps0CtbKhpzAYhavvnw==@com.supercell.brawlstars-OWABo4cyo2ncM8ASPrCIQw==@base.apk@classes.dex)
12-30 03:28:49.319  4391  4391 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~e9otps0CtbKhpzAYhavvnw==@com.supercell.brawlstars-OWABo4cyo2ncM8ASPrCIQw==@base.apk@classes.dex with executable: 0
12-30 03:28:49.319  4391  4391 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~e9otps0CtbKhpzAYhavvnw==@com.supercell.brawlstars-OWABo4cyo2ncM8ASPrCIQw==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~e9otps0CtbKhpzAYhavvnw==@com.supercell.brawlstars-OWABo4cyo2ncM8ASPrCIQw==@base.apk@classes.vdex does not exist.
12-30 03:28:49.319  4391  4391 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~e9otps0CtbKhpzAYhavvnw==/com.supercell.brawlstars-OWABo4cyo2ncM8ASPrCIQw==/oat/x86_64/base.odex)
12-30 03:28:49.319  4391  4391 I artd    : Loading /data/app/~~e9otps0CtbKhpzAYhavvnw==/com.supercell.brawlstars-OWABo4cyo2ncM8ASPrCIQw==/oat/x86_64/base.odex with executable: 0
12-30 03:28:49.322  4391  4391 I artd    : Successfully loaded /data/app/~~e9otps0CtbKhpzAYhavvnw==/com.supercell.brawlstars-OWABo4cyo2ncM8ASPrCIQw==/oat/x86_64/base.odex with executable: 0
12-30 03:28:49.323  4391  4391 I artd    : /data/app/~~e9otps0CtbKhpzAYhavvnw==/com.supercell.brawlstars-OWABo4cyo2ncM8ASPrCIQw==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy full/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
Success
installerPackageName:     installerPackageName=null
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{e31cc60 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=20
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 03:28:49.583
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10214
        ApplicationExitInfo #0:
          timestamp=2026-12-30 03:29:00.491 pid=7166 realUid=10214 packageUid=10214 definingUid=10214 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 03:29:00.490  7166  7202 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:29:00.490  7166  7202 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7166
12-30 03:29:00.490  7166  7202 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007cd37ef91cb005620cca1ceed30eb47b82ee5008275bece508381c01000113000100
12-30 03:29:00.490  7166  7202 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:29:00.490  7166  7202 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:29:00.490  7166  7202 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 03:29:00.491   571  7207 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 03:29:00.493  7166  7202 I Process : Sending signal. PID: 7166 SIG: 9
12-30 03:29:00.502   571  1337 I ActivityManager: Process com.supercell.brawlstars (pid 7166) has died: fg  TOP 
12-30 03:29:00.502   571  1337 W ActivityTaskManager: ProcessRecord{f89e43b 7166:com.supercell.brawlstars/u0a214} is removed with pending start ActivityRecord{bbbd24b u0 com.supercell.brawlstars/.GameApp t12}
12-30 03:29:00.503   975  1028 V WindowManagerShell: Transition requested (#34): android.os.BinderProxy@61601ab TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=12 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=190104 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@1230008} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 34 }
12-30 03:29:00.504  1231  1231 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 03:29:00.505   571   604 I libprocessgroup: Removed cgroup /sys/fs/cgroup/uid_10214/pid_7166
12-30 03:29:00.505   373   373 I Zygote  : Process 7166 exited due to signal 9 (Killed)
12-30 03:29:00.508   571   591 D DisplayManagerService: Drop pending events for gone uid 10214
12-30 03:29:00.509   571   671 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 165442881)
12-30 03:29:00.510   975  1028 D WindowManagerShell: onFixedRotationStarted: null, state=PipTransitionState(mState=undefined, mInSwipePipToHomeTransition=false)
12-30 03:29:00.510   571   895 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET, states=14
12-30 03:29:00.511   571   895 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET6, states=14
--- brawlstars log tail (probe) ---
12-30 03:29:05.607  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/LatinIMEGooglePrebuilt/LatinIMEGooglePrebuilt.apk' with 1 weak references
12-30 03:29:05.607  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/GoogleRestorePrebuilt-v526684/GoogleRestorePrebuilt-v526684.apk' with 1 weak references
12-30 03:29:05.607  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/base.apk' with 1 weak references
12-30 03:29:05.607  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:29:05.607  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/split_config.en.apk' with 1 weak references
12-30 03:29:05.607  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/split_config.mdpi.apk' with 1 weak references
12-30 03:29:05.607  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:29:05.608  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/PrebuiltBugle/PrebuiltBugle.apk' with 1 weak references
12-30 03:29:05.806  4391  7129 I artd    : Dex parent of /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/base.apk is not writable: Permission denied
12-30 03:29:05.806  4391  7129 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~Vl3sxRfW23wQRaNfiAawbg==@com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==@base.apk@classes.dex)
12-30 03:29:05.806  4391  7129 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~Vl3sxRfW23wQRaNfiAawbg==@com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==@base.apk@classes.dex with executable: 0
12-30 03:29:05.806  4391  7129 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~Vl3sxRfW23wQRaNfiAawbg==@com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~Vl3sxRfW23wQRaNfiAawbg==@com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==@base.apk@classes.vdex does not exist.
12-30 03:29:05.806  4391  7129 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/oat/x86_64/base.odex)
12-30 03:29:05.806  4391  7129 I artd    : Loading /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/oat/x86_64/base.odex with executable: 0
12-30 03:29:05.807  4391  7129 I artd    : Successfully loaded /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/oat/x86_64/base.odex with executable: 0
12-30 03:29:05.807  4391  7129 I artd    : /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- translation/abort lines (probe) ---
12-30 03:28:59.440  7166  7166 W cell.brawlstars: Entry not found
12-30 03:28:59.441  7166  7166 W cell.brawlstars: Entry not found
12-30 03:28:59.441  7166  7166 W cell.brawlstars: Entry not found
12-30 03:28:59.445  7166  7166 W cell.brawlstars: Entry not found
12-30 03:29:00.490  7166  7202 E Report  : Exiting: 
12-30 03:29:01.348  6684  6690 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
--- tombstones (probe) ---
total 1176
-rw-rw-r-- 1 tombstoned system 712731 2026-12-30 03:28 tombstone_00
-rw-rw-r-- 1 tombstoned system 477937 2026-12-30 03:28 tombstone_00.pb
--- package splits/installer (probe) ---
package:/data/app/~~VsanTG-oO29yASQr-7tddg==/com.brawldns.app-UmNdBlEmHJLRBiOeT5QMCw==/base.apk=com.brawldns.app
package:/data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        e84c2aa com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 6d8a211
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        e84c2aa com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter b52de9b
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        e84c2aa com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 8fe3238
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 03:29:00.490  7166  7202 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:29:00.490  7166  7202 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7166
12-30 03:29:00.490  7166  7202 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007cd37ef91cb005620cca1ceed30eb47b82ee5008275bece508381c01000113000100
12-30 03:29:00.490  7166  7202 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:29:00.490  7166  7202 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:29:00.490  7166  7202 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 03:29:05.607  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:29:05.607  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/split_config.en.apk' with 1 weak references
12-30 03:29:05.607  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/split_config.mdpi.apk' with 1 weak references
12-30 03:29:05.607  6035  6049 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:29:05.806  4391  7129 I artd    : Dex parent of /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/base.apk is not writable: Permission denied
12-30 03:29:05.806  4391  7129 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~Vl3sxRfW23wQRaNfiAawbg==@com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==@base.apk@classes.dex)
12-30 03:29:05.806  4391  7129 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~Vl3sxRfW23wQRaNfiAawbg==@com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==@base.apk@classes.dex with executable: 0
12-30 03:29:05.806  4391  7129 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~Vl3sxRfW23wQRaNfiAawbg==@com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~Vl3sxRfW23wQRaNfiAawbg==@com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==@base.apk@classes.vdex does not exist.
12-30 03:29:05.806  4391  7129 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/oat/x86_64/base.odex)
12-30 03:29:05.806  4391  7129 I artd    : Loading /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/oat/x86_64/base.odex with executable: 0
12-30 03:29:05.807  4391  7129 I artd    : Successfully loaded /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/oat/x86_64/base.odex with executable: 0
12-30 03:29:05.807  4391  7129 I artd    : /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/oat/x86_64/base.odex is kOatUpToDate with filter verify
12-30 03:29:06.622  4391  7129 I artd    : Dex parent of /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/base.apk is not writable: Permission denied
12-30 03:29:06.622  4391  7129 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~Vl3sxRfW23wQRaNfiAawbg==@com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==@base.apk@classes.dex)
12-30 03:29:06.622  4391  7129 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~Vl3sxRfW23wQRaNfiAawbg==@com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==@base.apk@classes.dex with executable: 0
12-30 03:29:06.622  4391  7129 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~Vl3sxRfW23wQRaNfiAawbg==@com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~Vl3sxRfW23wQRaNfiAawbg==@com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==@base.apk@classes.vdex does not exist.
12-30 03:29:06.622  4391  7129 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/oat/x86_64/base.odex)
12-30 03:29:06.622  4391  7129 I artd    : Loading /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/oat/x86_64/base.odex with executable: 0
12-30 03:29:06.624  4391  7129 I artd    : Successfully loaded /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/oat/x86_64/base.odex with executable: 0
12-30 03:29:06.624  4391  7129 I artd    : /data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> game install strategy used: none
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
game version:     versionName=56.250
game paths: package:/data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/base.apk package:/data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/split_config.arm64_v8a.apk package:/data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/split_config.en.apk package:/data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/split_config.mdpi.apk package:/data/app/~~Vl3sxRfW23wQRaNfiAawbg==/com.supercell.brawlstars-vz7m3XhFBCbOeut1w2k9Rw==/split_googleplay_asset_pack.apk 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)

---
## Run 52672319642 (Linux/X64) — 2026-12-30T03:49:46Z — sha 6face86
=== host-side system image build.prop patch (v13) ===
debugfs=/usr/sbin/debugfs
sdkmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/sdkmanager
yes: standard output: Broken pipe
Loading package information...                                                  Loading local repository...                                                     [                                       ] 3% Loading local repository...        [                                       ] 3% Fetch remote repository...         [=                                      ] 3% Fetch remote repository...         [=                                      ] 4% Fetch remote repository...         [=                                      ] 5% Fetch remote repository...         [==                                     ] 5% Fetch remote repository...         [==                                     ] 6% Fetch remote repository...         [==                                     ] 7% Fetch remote repository...         [==                                     ] 7% Computing updates...               [===                                    ] 8% Computing updates...               [===                                    ] 10% Computing updates...              [===                                    ] 10% Installing Android Emulator       [===                                    ] 10% Downloading emulator-linux_x64-169[====                                   ] 10% Downloading emulator-linux_x64-169[====                                   ] 11% Downloading emulator-linux_x64-169[====                                   ] 12% Downloading emulator-linux_x64-169[=====                                  ] 13% Downloading emulator-linux_x64-169[=====                                  ] 14% Downloading emulator-linux_x64-169[=====                                  ] 15% Downloading emulator-linux_x64-169[======                                 ] 15% Downloading emulator-linux_x64-169[======                                 ] 16% Downloading emulator-linux_x64-169[======                                 ] 17% Downloading emulator-linux_x64-169[=======                                ] 18% Downloading emulator-linux_x64-169[=======                                ] 19% Downloading emulator-linux_x64-169[=======                                ] 20% Downloading emulator-linux_x64-169[========                               ] 20% Downloading emulator-linux_x64-169[========                               ] 21% Downloading emulator-linux_x64-169[========                               ] 21% Unzipping...                      [========                               ] 21% Unzipping... emulator/            [========                               ] 21% Unzipping... emulator/resources/  [========                               ] 21% Unzipping... emulator/qsn         [========                               ] 21% Unzipping... emulator/emulator    [========                               ] 21% Unzipping... emulator/netsimd     [========                               ] 22% Unzipping... emulator/netsimd     [========                               ] 22% Unzipping... emulator/bin64/      [========                               ] 22% Unzipping... emulator/qemu/       [========                               ] 22% Unzipping... emulator/NOTICE.txt  [========                               ] 22% Unzipping... emulator/crashpad_han[========                               ] 22% Unzipping... emulator/source.prope[========                               ] 22% Unzipping... emulator/nimble_bridg[========                               ] 22% Unzipping... emulator/LICENSE     [========                               ] 22% Unzipping... emulator/lib/        [========                               ] 22% Unzipping... emulator/qemu-img    [========                               ] 22% Unzipping... emulator/include/    [========                               ] 22% Unzipping... emulator/NOTICE.csv  [========                               ] 22% Unzipping... emulator/lib64/      [========                               ] 22% Unzipping... emulator/emulator-che[========                               ] 22% Unzipping... emulator/crashreport [========                               ] 22% Unzipping... emulator/mksdcard    [========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/ma[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/sk[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/ma[========                               ] 22% Unzipping... emulator/resources/po[========                               ] 22% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/resources/sk[=========                              ] 23% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/bin64/e2fsck[=========                              ] 23% Unzipping... emulator/bin64/fsck.e[=========                              ] 23% Unzipping... emulator/bin64/tune2f[=========                              ] 23% Unzipping... emulator/bin64/resize[=========                              ] 23% Unzipping... emulator/bin64/mkfs.e[=========                              ] 23% Unzipping... emulator/qemu/linux-x[=========                              ] 24% Unzipping... emulator/qemu/linux-x[=========                              ] 25% Unzipping... emulator/qemu/linux-x[==========                             ] 25% Unzipping... emulator/qemu/linux-x[==========                             ] 26% Unzipping... emulator/qemu/linux-x[==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/rtc_serv[==========                             ] 26% Unzipping... emulator/lib/advanced[==========                             ] 26% Unzipping... emulator/lib/cmake/  [==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/control_[==========                             ] 26% Unzipping... emulator/lib/emulated[==========                             ] 26% Unzipping... emulator/lib/rtc_serv[==========                             ] 26% Unzipping... emulator/lib/emu-orig[==========                             ] 26% Unzipping... emulator/lib/hardware[==========                             ] 26% Unzipping... emulator/lib/pkgconfi[==========                             ] 26% Unzipping... emulator/lib/pc-bios/[==========                             ] 26% Unzipping... emulator/lib/snapshot[==========                             ] 26% Unzipping... emulator/lib/adb_serv[==========                             ] 26% Unzipping... emulator/lib/hostapd.[==========                             ] 26% Unzipping... emulator/lib/grpc_end[==========                             ] 26% Unzipping... emulator/lib/ca-bundl[==========                             ] 26% Unzipping... emulator/lib/ui_contr[==========                             ] 26% Unzipping... emulator/lib/snapshot[==========                             ] 26% Unzipping... emulator/lib/ice_conf[==========                             ] 26% Unzipping... emulator/lib/libflatb[==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/waterfal[==========                             ] 26% Unzipping... emulator/lib/emulated[==========                             ] 26% Unzipping... emulator/lib/cmake/fl[==========                             ] 26% Unzipping... emulator/lib/pkgconfi[==========                             ] 26% Unzipping... emulator/lib/pc-bios/[==========                             ] 26% Unzipping... emulator/include/flat[==========                             ] 26% Unzipping... emulator/lib64/libgli[==========                             ] 26% Unzipping... emulator/lib64/libpro[==========                             ] 26% Unzipping... emulator/lib64/qt/   [==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libgfx[==========                             ] 26% Unzipping... emulator/lib64/gles_l[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/vulkan[==========                             ] 26% Unzipping... emulator/lib64/gles_s[==========                             ] 26% Unzipping... emulator/lib64/libemu[==========                             ] 26% Unzipping... emulator/lib64/libpro[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libtcm[==========                             ] 26% Unzipping... emulator/lib64/libima[==========                             ] 26% Unzipping... emulator/lib64/libc++[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libabs[==========                             ] 26% Unzipping... emulator/lib64/gles_a[==========                             ] 26% Unzipping... emulator/lib64/libsha[==========                             ] 26% Unzipping... emulator/lib64/libc++[==========                             ] 26% Unzipping... emulator/lib64/qt/res[==========                             ] 26% Unzipping... emulator/lib64/qt/lib[==========                             ] 26% Unzipping... emulator/lib64/qt/tra[==========                             ] 26% Unzipping... emulator/lib64/qt/plu[==========                             ] 26% Unzipping... emulator/lib64/qt/res[==========                             ] 27% Unzipping... emulator/lib64/qt/res[==========                             ] 27% Unzipping... emulator/lib64/qt/lib[===========                            ] 28% Unzipping... emulator/lib64/qt/lib[===========                            ] 29% Unzipping... emulator/lib64/qt/lib[===========                            ] 30% Unzipping... emulator/lib64/qt/lib[============                           ] 30% Unzipping... emulator/lib64/qt/lib[============                           ] 30% Unzipping... emulator/lib64/qt/tra[============                           ] 30% Unzipping... emulator/lib64/qt/plu[============                           ] 30% Unzipping... emulator/lib64/gles_l[============                           ] 31% Unzipping... emulator/lib64/gles_l[============                           ] 31% Unzipping... emulator/lib64/vulkan[============                           ] 32% Unzipping... emulator/lib64/vulkan[============                           ] 32% Unzipping... emulator/lib64/gles_s[============                           ] 32% Unzipping... emulator/lib64/gles_a[=============                          ] 33% Unzipping... emulator/lib64/gles_a[=====================                  ] 55% Unzipping... emulator/lib64/gles_a[=====================                  ] 55% Installing Google Play Intel x86_6[=====================                  ] 55% Downloading x86_64-35_r09.zip... e[======================                 ] 55% Downloading x86_64-35_r09.zip... e[======================                 ] 56% Downloading x86_64-35_r09.zip... e[======================                 ] 57% Downloading x86_64-35_r09.zip... e[=======================                ] 58% Downloading x86_64-35_r09.zip... e[=======================                ] 59% Downloading x86_64-35_r09.zip... e[=======================                ] 60% Downloading x86_64-35_r09.zip... e[========================               ] 60% Downloading x86_64-35_r09.zip... e[========================               ] 61% Downloading x86_64-35_r09.zip... e[========================               ] 62% Downloading x86_64-35_r09.zip... e[=========================              ] 63% Downloading x86_64-35_r09.zip... e[=========================              ] 64% Downloading x86_64-35_r09.zip... e[=========================              ] 65% Downloading x86_64-35_r09.zip... e[==========================             ] 65% Downloading x86_64-35_r09.zip... e[==========================             ] 66% Downloading x86_64-35_r09.zip... e[==========================             ] 66% Unzipping... emulator/lib64/gles_a[==========================             ] 66% Unzipping... x86_64/NOTICE.txt    [==========================             ] 66% Unzipping... x86_64/VerifiedBootPa[==========================             ] 66% Unzipping... x86_64/advancedFeatur[==========================             ] 66% Unzipping... x86_64/build.prop    [==========================             ] 66% Unzipping... x86_64/data/         [==========================             ] 66% Unzipping... x86_64/data/empty_dat[==========================             ] 66% Unzipping... x86_64/data/misc/    [==========================             ] 66% Unzipping... x86_64/data/misc/emul[==========================             ] 66% Unzipping... x86_64/data/misc/apns[==========================             ] 66% Unzipping... x86_64/data/misc/Gold[==========================             ] 66% Unzipping... x86_64/data/misc/pixe[==========================             ] 66% Unzipping... x86_64/data/misc/mode[==========================             ] 66% Unzipping... x86_64/data/misc/pixe[==========================             ] 66% Unzipping... x86_64/data/local.pro[==========================             ] 66% Unzipping... x86_64/encryptionkey.[==========================             ] 66% Unzipping... x86_64/kernel-ranchu [==========================             ] 66% Unzipping... x86_64/kernel_cmdline[==========================             ] 66% Unzipping... x86_64/ramdisk.img   [==========================             ] 66% Unzipping... x86_64/source.propert[==========================             ] 66% Unzipping... x86_64/system.img    [==========================             ] 67% Unzipping... x86_64/system.img    [===========================            ] 68% Unzipping... x86_64/system.img    [===========================            ] 69% Unzipping... x86_64/system.img    [===========================            ] 70% Unzipping... x86_64/system.img    [============================           ] 70% Unzipping... x86_64/system.img    [============================           ] 71% Unzipping... x86_64/system.img    [============================           ] 72% Unzipping... x86_64/system.img    [=============================          ] 73% Unzipping... x86_64/system.img    [=============================          ] 74% Unzipping... x86_64/system.img    [=============================          ] 75% Unzipping... x86_64/system.img    [==============================         ] 75% Unzipping... x86_64/system.img    [==============================         ] 76% Unzipping... x86_64/system.img    [==============================         ] 77% Unzipping... x86_64/system.img    [==============================         ] 77% Unzipping... x86_64/vendor.img    [==============================         ] 78% Unzipping... x86_64/vendor.img    [=======================================] 100% Unzipping... x86_64/vendor.img   

IMG_DIR=/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64
total 2213052
drwxr-xr-x 3 runner runner       4096 Dec 30 03:45 .
drwxr-xr-x 3 runner runner       4096 Dec 30 03:45 ..
-rw-r--r-- 1 runner runner   20019141 Dec 30 03:44 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 03:44 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 30 03:44 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 30 03:44 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 03:44 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 03:44 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 30 03:44 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 03:44 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 30 03:45 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 30 03:44 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 30 03:44 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 30 03:45 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 30 03:45 vendor.img
no /build.prop in system.img (skipped)
no /build.prop in vendor.img (skipped)
host build.prop after patch:
ro.system.build.fingerprint=google/pixel_6/pixel_6:13/TQ3A.230805.001/10316587:user/release-keys
ro.build.version.preview_sdk_fingerprint=REL
# ro.build.product is obsolete; use ro.product.device
build.prop host patch done
GAME_TEST_SCRIPT v7 (session install with Play installer + deep qo.G death capture) host_date=2026-12-30T03:46:05Z
==> waiting for boot_completed (up to 600s, bounded polling)...
sys.boot_completed=1
libndk_translation_lib: -rw-r--r-- 1 root root 3612176 2009-01-01 00:00 /system/lib64/libndk_translation.so ls: /system/lib/libndk_translation.so: No such file or directory 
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
[ro.boot.qemu.adb.pubkey]: [QAAAAP2PjKarutbqoFzZBEeVtsaJ26YvNHpkIRjv/l0Ekb/nXmRePY+9TFb5LBeTXQI8FhTUZxFaG1+cvn5ABoYzGpryo+JWIxEkydgZthnCpV1NNrqZmp1Iy24ym8JBqiCpuQ8j/Ks9iLWmR/B4gwxpYkbuqijpYMYZ/364EDZI4hrd4zA0FnQnx62PqMogHjRXr0iat3wMSaNWtS+0/K/EdjVguE+21JU53bIBbFU+4KWSJ+71vE4AzH+XgrmH0IgyhdYzHfzPliEG9ALbj29E7z9k0ZVmINMOlyYSqP63/IX5HCm/1Vl7dmQuHkx2xBA088sCOQlyxutPKmX87hkc2sSRJAy25hR0pl5ijWhyKBa8GJSr+nFwYfCXAYlcin8mRvIgmDcST/uVaDR8kM8pjrzqW3noGV7s/Xr/cvg/QmtGoYalUj7wiAA6vDafUX8HoOxQie0RRcW5jm+N8UbO+pNUxnGsJIA941Uwruc/uLcujqhioe5wquTWrLU09lwoiyop6bAILKfcgx9oy85HaX6/nEdWogpzAit89QkZMcvawsBS/p0f2FHhuZssyc1IfLMva+M6XeTQCESoaxDhppPdknAFmC+ZzslvEaMdjuWB1lzYJgWoZzB2u9sGosCazH3x/q+t6yuhciVUksVk2GK4vCDDIMnuh9GZ516JinR5j5pwRAEAAQA= runner@unknown]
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
[ro.boot.qemu.adb.pubkey]: [QAAAAP2PjKarutbqoFzZBEeVtsaJ26YvNHpkIRjv/l0Ekb/nXmRePY+9TFb5LBeTXQI8FhTUZxFaG1+cvn5ABoYzGpryo+JWIxEkydgZthnCpV1NNrqZmp1Iy24ym8JBqiCpuQ8j/Ks9iLWmR/B4gwxpYkbuqijpYMYZ/364EDZI4hrd4zA0FnQnx62PqMogHjRXr0iat3wMSaNWtS+0/K/EdjVguE+21JU53bIBbFU+4KWSJ+71vE4AzH+XgrmH0IgyhdYzHfzPliEG9ALbj29E7z9k0ZVmINMOlyYSqP63/IX5HCm/1Vl7dmQuHkx2xBA088sCOQlyxutPKmX87hkc2sSRJAy25hR0pl5ijWhyKBa8GJSr+nFwYfCXAYlcin8mRvIgmDcST/uVaDR8kM8pjrzqW3noGV7s/Xr/cvg/QmtGoYalUj7wiAA6vDafUX8HoOxQie0RRcW5jm+N8UbO+pNUxnGsJIA941Uwruc/uLcujqhioe5wquTWrLU09lwoiyop6bAILKfcgx9oy85HaX6/nEdWogpzAit89QkZMcvawsBS/p0f2FHhuZssyc1IfLMva+M6XeTQCESoaxDhppPdknAFmC+ZzslvEaMdjuWB1lzYJgWoZzB2u9sGosCazH3x/q+t6yuhciVUksVk2GK4vCDDIMnuh9GZ516JinR5j5pwRAEAAQA= runner@unknown]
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
install-create out: Success: created install session [1811408492]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~mCug7cuQm1SkKVPfNt8qug==/com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{8e7bc73 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=18
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10210
        ApplicationExitInfo #0:
          timestamp=2026-12-30 03:47:22.918 pid=4640 realUid=10210 packageUid=10210 definingUid=10210 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 03:47:22.889  4640  4660 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:47:22.889  4640  4660 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4640
12-30 03:47:22.889  4640  4660 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000761d87d7acb005620cca1ceed30eb47b82ee5008275bec6491a81c01000113000100
12-30 03:47:22.889  4640  4660 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:47:22.889  4640  4660 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:47:22.889  4640  4660 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 03:47:22.904  1249  4695 W HWUI    : Failed to initialize 101010-2 format, error = EGL_SUCCESS
12-30 03:47:22.905  3593  3689 E MDD     : DownloadProgressMonitor: Can't find file group for uri: android://com.google.android.apps.messaging/files/datadownload/shared/public/datadownloadfile_1798602403980
12-30 03:47:22.912   569  4696 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 03:47:22.918   569   592 D CompatChangeReporter: Compat change id reported: 296060945; UID 10144; state: ENABLED
12-30 03:47:22.921  2666  4488 I Finsky:background: [78] acnz.a(24): SCH: job service finished with id 10003.
12-30 03:47:22.927  1280  2085 W GlsClientGrpc: Voilatile gRPC failure INVALID_ARGUMENT: Application credential header not valid. Please fix the client to pass a valid application credential header. [CONTEXT service_id=6 ]
12-30 03:47:22.927  1280  2085 W GlsClientGrpc: gbzz: INVALID_ARGUMENT: Application credential header not valid. Please fix the client to pass a valid application credential header.
12-30 03:47:22.927  1280  2085 W GlsClientGrpc: 	at gbzy.h(:com.google.android.gms@242335041@24.23.35 (190800-646585959):3)
12-30 03:47:22.927  1280  2085 W GlsClientGrpc: 	at anbi.u(:com.google.android.gms@242335041@24.23.35 (190800-646585959):29)
12-30 03:47:22.927  1280  2085 W GlsClientGrpc: 	at anbi.g(:com.google.android.gms@242335041@24.23.35 (190800-646585959):97)
12-30 03:47:22.927  1280  2085 W GlsClientGrpc: 	at efkz.b(:com.google.android.gms@242335041@24.23.35 (190800-646585959):39)
12-30 03:47:22.927  1280  2085 W GlsClientGrpc: 	at efkr.a(:com.google.android.gms@242335041@24.23.35 (190800-646585959):274)
12-30 03:47:22.927  1280  2085 W GlsClientGrpc: 	at ehaz.call(:com.google.android.gms@242335041@24.23.35 (190800-646585959):1026)
--- brawlstars log tail (probe) ---
12-30 03:47:27.053   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mCug7cuQm1SkKVPfNt8qug==/com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:47:27.053   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mCug7cuQm1SkKVPfNt8qug==/com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==/split_config.en.apk' with 1 weak references
12-30 03:47:27.053   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mCug7cuQm1SkKVPfNt8qug==/com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==/split_config.mdpi.apk' with 1 weak references
12-30 03:47:27.053   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mCug7cuQm1SkKVPfNt8qug==/com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:47:27.661   569   626 I PackageManager: Integrity check passed for file:///data/app/vmdl136128075.tmp
12-30 03:47:29.608   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/PrebuiltGmsCore/PrebuiltGmsCore.apk' with 1 weak references
12-30 03:47:30.013  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/YouTube/YouTube.apk' with 1 weak references
12-30 03:47:30.015  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/Velvet/Velvet.apk' with 1 weak references
12-30 03:47:30.018  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/PrebuiltBugle/PrebuiltBugle.apk' with 1 weak references
12-30 03:47:30.019  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/SoundPickerPrebuilt/SoundPickerPrebuilt.apk' with 1 weak references
12-30 03:47:30.020  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/ConfigUpdater/ConfigUpdater.apk' with 1 weak references
12-30 03:47:30.020  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/SafetyHubPrebuilt/SafetyHubPrebuilt.apk' with 1 weak references
12-30 03:47:30.021  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/talkback/talkback.apk' with 1 weak references
12-30 03:47:30.021  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/EmulatorTalkBackOverlay/EmulatorTalkBackOverlay.apk' with 1 weak references
12-30 03:47:30.021  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/PrebuiltDeskClockGoogle/PrebuiltDeskClockGoogle.apk' with 1 weak references
12-30 03:47:30.021  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/DevicePersonalizationPrebuiltPixel2021-aiai_20240329.00_RC16/DevicePersonalizationPrebuiltPixel2021-aiai_20240329.00_RC16.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 03:47:19.663  4640  4640 W cell.brawlstars: Entry not found
12-30 03:47:19.664  4640  4640 W cell.brawlstars: Entry not found
12-30 03:47:19.664  4640  4640 W cell.brawlstars: Entry not found
12-30 03:47:19.667  4640  4640 W cell.brawlstars: Entry not found
12-30 03:47:21.579  1402  1408 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 03:47:22.889  4640  4660 E Report  : Exiting: 
12-30 03:47:25.321  1563  1731 W earchbox:search: Entry not found
12-30 03:47:26.221  4719  4719 W webview_service: Entry not found
12-30 03:47:26.571  4770  4770 W iew:webview_apk: Entry not found
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~mCug7cuQm1SkKVPfNt8qug==/com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==/base.apk=com.supercell.brawlstars
package:/data/app/~~tgwoJUW4bt8w_51MAOcgtQ==/com.brawldns.app-5b7WJAbBUdYWOXZeXb6N8A==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        986b596 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter adab2ed
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        986b596 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 1b33517
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        986b596 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter a44cd04
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 03:47:22.889  4640  4660 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:47:22.889  4640  4660 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4640
12-30 03:47:22.889  4640  4660 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000761d87d7acb005620cca1ceed30eb47b82ee5008275bec6491a81c01000113000100
12-30 03:47:22.889  4640  4660 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:47:22.889  4640  4660 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:47:22.889  4640  4660 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 03:47:22.978   569   656 W ActivityTaskManager: ProcessRecord{a9afe24 4640:com.supercell.brawlstars/u0a210} is removed with pending start ActivityRecord{eb3d760 u0 com.supercell.brawlstars/.GameApp t8}
12-30 03:47:22.983   973  1026 V WindowManagerShell: Transition requested (#18): android.os.BinderProxy@b6dba06 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=8 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=120888 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@30a38c7} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 18 }
12-30 03:47:23.025   569   669 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 99560670)
12-30 03:47:23.402   569   592 V WindowManager: Sent Transition (#18) createdAt=12-30 03:47:22.979 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=8 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=120888 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{3acb17a Task{2722419 #8 type=standard A=10210:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 18 }
12-30 03:47:23.402   569   592 V WindowManager:         {WCT{RemoteToken{3acb17a Task{2722419 #8 type=standard A=10210:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=8)/@0xb95d870 sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 03:47:23.459   569  2038 W InputManager-JNI: Input channel object '64fe712 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 03:47:27.053   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mCug7cuQm1SkKVPfNt8qug==/com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==/base.apk' with 1 weak references
12-30 03:47:27.053   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mCug7cuQm1SkKVPfNt8qug==/com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:47:27.053   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mCug7cuQm1SkKVPfNt8qug==/com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==/split_config.en.apk' with 1 weak references
12-30 03:47:27.053   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mCug7cuQm1SkKVPfNt8qug==/com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==/split_config.mdpi.apk' with 1 weak references
12-30 03:47:27.053   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mCug7cuQm1SkKVPfNt8qug==/com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:47:27.661   569   626 I PackageManager: Integrity check passed for file:///data/app/vmdl136128075.tmp
12-30 03:47:30.740  4455  4817 I artd    : Dex parent of /data/app/~~mCug7cuQm1SkKVPfNt8qug==/com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==/base.apk is not writable: Permission denied
12-30 03:47:30.740  4455  4817 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~mCug7cuQm1SkKVPfNt8qug==@com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==@base.apk@classes.dex)
12-30 03:47:30.740  4455  4817 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~mCug7cuQm1SkKVPfNt8qug==@com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==@base.apk@classes.dex with executable: 0
12-30 03:47:30.740  4455  4817 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~mCug7cuQm1SkKVPfNt8qug==@com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~mCug7cuQm1SkKVPfNt8qug==@com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==@base.apk@classes.vdex does not exist.
12-30 03:47:30.740  4455  4817 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~mCug7cuQm1SkKVPfNt8qug==/com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==/oat/x86_64/base.odex)
12-30 03:47:30.740  4455  4817 I artd    : Loading /data/app/~~mCug7cuQm1SkKVPfNt8qug==/com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==/oat/x86_64/base.odex with executable: 0
12-30 03:47:30.744  4455  4817 I artd    : Successfully loaded /data/app/~~mCug7cuQm1SkKVPfNt8qug==/com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==/oat/x86_64/base.odex with executable: 0
12-30 03:47:30.744  4455  4817 I artd    : /data/app/~~mCug7cuQm1SkKVPfNt8qug==/com.supercell.brawlstars-_LIOswEjCb7hAo_OudunFA==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy filtered/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
Success
installerPackageName:     installerPackageName=null
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~cYCgl3uJiPlGOsdmI05nwg==/com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{8e7bc73 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=24
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 03:47:36.404
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10211
        ApplicationExitInfo #0:
          timestamp=2026-12-30 03:48:11.805 pid=5711 realUid=10211 packageUid=10211 definingUid=10211 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 03:48:11.803  5711  5731 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:48:11.803  5711  5731 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5711
12-30 03:48:11.803  5711  5731 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000761d8ab7ccb005620cca1ceed30eb47b82ee5008275bec61b1881c01000113000100
12-30 03:48:11.803  5711  5731 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:48:11.803  5711  5731 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:48:11.803  5711  5731 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 03:48:11.805   569  5762 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 03:48:11.808   569   592 D CompatChangeReporter: Compat change id reported: 296060945; UID 10144; state: ENABLED
12-30 03:48:11.809  5390  5539 I GmsSyncPolicyEngine: (REDACTED) Periodic sync %d disabled by policy, cancelled.
12-30 03:48:11.809  5711  5731 I Process : Sending signal. PID: 5711 SIG: 9
12-30 03:48:11.809  5042  5620 I Finsky:background: [115] CronetDownloader: onRedirectReceived
12-30 03:48:11.810  5390  5539 I GmsSyncPolicyEngine: (REDACTED) Periodic sync %d disabled by policy, cancelled.
12-30 03:48:11.810  5042  5557 I Finsky:background: [100] RF::PP-Copy: Finished copying from input stream for DynamiteModulesC_installtime
12-30 03:48:11.814  5042  5124 I Finsky:background: [61] IV2: onTaskProgress com.google.android.gms[iid:0] [isid:6mDfSH5UTXOhSUKhCrFHGQ] status:RESOURCE_FETCH_PROGRESS, size: 30243276/115121717
12-30 03:48:11.815  5042  5634 I Finsky:background: [120] DU: Stored data usage stats for package com.google.android.gms; completed bytes: 20829.
12-30 03:48:11.855  5042  5048 I ding:background: Background concurrent mark compact GC freed 6667KB AllocSpace bytes, 58(3736KB) LOS objects, 49% free, 10MB/20MB, paused 661us,3.817ms total 197.656ms
12-30 03:48:11.861   569  2523 I ActivityManager: Process com.supercell.brawlstars (pid 5711) has died: fg  TOP 
12-30 03:48:11.862  5390  5689 I Icing   : updateResources: need to parse bfgz{com.google.android.gms}
12-30 03:48:11.862   569  2523 W ActivityTaskManager: ProcessRecord{e9121e0 5711:com.supercell.brawlstars/u0a211} is removed with pending start ActivityRecord{985faa8 u0 com.supercell.brawlstars/.GameApp t9}
--- brawlstars log tail (probe) ---
12-30 03:48:18.923  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/WellbeingPrebuilt/WellbeingPrebuilt.apk' with 1 weak references
12-30 03:48:18.923  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/GoogleDialer/GoogleDialer.apk' with 1 weak references
12-30 03:48:18.924  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Drive/Drive.apk' with 1 weak references
12-30 03:48:18.933  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Maps/Maps.apk' with 1 weak references
12-30 03:48:18.933  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/GoogleContacts/GoogleContacts.apk' with 1 weak references
12-30 03:48:18.934  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~f-gXAAx9-WdMRcxCi4JhLQ==/com.android.chrome-oRlpEHvY-m_QWPB8Nw6Tiw==/Chrome.apk' with 1 weak references
12-30 03:48:18.934  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~gggGsInFo7XztUDuSw3HCQ==/com.google.android.trichromelibrary_636771938-ZraEmo1qW-oM3J_cnInKfA==/TrichromeLibrary.apk' with 1 weak references
12-30 03:48:18.934  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/GoogleTTS/GoogleTTS.apk' with 1 weak references
12-30 03:48:18.935  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/PartnerSetupPrebuilt/PartnerSetupPrebuilt.apk' with 1 weak references
12-30 03:48:18.935  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Photos/Photos.apk' with 1 weak references
12-30 03:48:18.935  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/CalendarGooglePrebuilt/CalendarGooglePrebuilt.apk' with 1 weak references
12-30 03:48:18.936  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/SettingsIntelligenceGooglePrebuilt/SettingsIntelligenceGooglePrebuilt.apk' with 1 weak references
12-30 03:48:18.936  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/AndroidAutoStubPrebuilt/AndroidAutoStubPrebuilt.apk' with 1 weak references
12-30 03:48:18.937  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/YouTubeMusicPrebuilt/YouTubeMusicPrebuilt.apk' with 1 weak references
12-30 03:48:18.938  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/LatinIMEGooglePrebuilt/LatinIMEGooglePrebuilt.apk' with 1 weak references
12-30 03:48:18.939  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/GoogleRestorePrebuilt-v526684/GoogleRestorePrebuilt-v526684.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 03:48:08.724  5711  5711 W cell.brawlstars: Entry not found
12-30 03:48:08.725  5711  5711 W cell.brawlstars: Entry not found
12-30 03:48:08.725  5711  5711 W cell.brawlstars: Entry not found
12-30 03:48:08.732  5711  5711 W cell.brawlstars: Entry not found
12-30 03:48:11.803  5711  5731 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~cYCgl3uJiPlGOsdmI05nwg==/com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==/base.apk=com.supercell.brawlstars
package:/data/app/~~tgwoJUW4bt8w_51MAOcgtQ==/com.brawldns.app-5b7WJAbBUdYWOXZeXb6N8A==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        8a80753 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter eb9498e
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        8a80753 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter ef89890
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        8a80753 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter db50589
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 03:48:11.803  5711  5731 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:48:11.803  5711  5731 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5711
12-30 03:48:11.803  5711  5731 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000761d8ab7ccb005620cca1ceed30eb47b82ee5008275bec61b1881c01000113000100
12-30 03:48:11.803  5711  5731 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:48:11.803  5711  5731 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:48:11.803  5711  5731 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 03:48:12.370   569   592 V WindowManager:         {WCT{RemoteToken{c610727 Task{af3bce5 #9 type=standard A=10211:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=9)/@0x8e8537b sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 03:48:12.764   569   588 W InputManager-JNI: Input channel object '837003c Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 03:48:13.070  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cYCgl3uJiPlGOsdmI05nwg==/com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==/base.apk' with 1 weak references
12-30 03:48:13.070  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cYCgl3uJiPlGOsdmI05nwg==/com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:48:13.070  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cYCgl3uJiPlGOsdmI05nwg==/com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==/split_config.en.apk' with 1 weak references
12-30 03:48:13.070  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cYCgl3uJiPlGOsdmI05nwg==/com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==/split_config.mdpi.apk' with 1 weak references
12-30 03:48:13.070  1280  1288 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cYCgl3uJiPlGOsdmI05nwg==/com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:48:16.029   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cYCgl3uJiPlGOsdmI05nwg==/com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==/base.apk' with 1 weak references
12-30 03:48:16.029   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cYCgl3uJiPlGOsdmI05nwg==/com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:48:16.029   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cYCgl3uJiPlGOsdmI05nwg==/com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==/split_config.en.apk' with 1 weak references
12-30 03:48:16.029   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cYCgl3uJiPlGOsdmI05nwg==/com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==/split_config.mdpi.apk' with 1 weak references
12-30 03:48:16.029   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cYCgl3uJiPlGOsdmI05nwg==/com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:48:19.659  5587  5591 I artd    : Dex parent of /data/app/~~cYCgl3uJiPlGOsdmI05nwg==/com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==/base.apk is not writable: Permission denied
12-30 03:48:19.659  5587  5591 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~cYCgl3uJiPlGOsdmI05nwg==@com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==@base.apk@classes.dex)
12-30 03:48:19.659  5587  5591 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~cYCgl3uJiPlGOsdmI05nwg==@com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==@base.apk@classes.dex with executable: 0
12-30 03:48:19.659  5587  5591 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~cYCgl3uJiPlGOsdmI05nwg==@com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~cYCgl3uJiPlGOsdmI05nwg==@com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==@base.apk@classes.vdex does not exist.
12-30 03:48:19.659  5587  5591 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~cYCgl3uJiPlGOsdmI05nwg==/com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==/oat/x86_64/base.odex)
12-30 03:48:19.659  5587  5591 I artd    : Loading /data/app/~~cYCgl3uJiPlGOsdmI05nwg==/com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==/oat/x86_64/base.odex with executable: 0
12-30 03:48:19.662  5587  5591 I artd    : Successfully loaded /data/app/~~cYCgl3uJiPlGOsdmI05nwg==/com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==/oat/x86_64/base.odex with executable: 0
12-30 03:48:19.662  5587  5591 I artd    : /data/app/~~cYCgl3uJiPlGOsdmI05nwg==/com.supercell.brawlstars-4sw7_meRTcCNbp7ffbRwGA==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy filtered/plain did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack method=session files=4
install-create out: Success: created install session [1078379940]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~fDmGwVH1DDsQpyNO9RN1Cg==/com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{8e7bc73 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=21
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 03:48:20.509
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10212
        ApplicationExitInfo #0:
          timestamp=2026-12-30 03:48:37.735 pid=6059 realUid=10212 packageUid=10212 definingUid=10212 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 03:48:37.733  6059  6080 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:48:37.733  6059  6080 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6059
12-30 03:48:37.733  6059  6080 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000761d8958dcb005620cca1ceed30eb47b82ee5008275bec6310781c01000113000100
12-30 03:48:37.733  6059  6080 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:48:37.733  6059  6080 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:48:37.733  6059  6080 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 03:48:37.735   569  6086 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 03:48:37.736  6059  6080 I Process : Sending signal. PID: 6059 SIG: 9
12-30 03:48:37.745   569  1956 I ActivityManager: Process com.supercell.brawlstars (pid 6059) has died: fg  TOP 
12-30 03:48:37.745   569  1956 W ActivityTaskManager: ProcessRecord{4faa176 6059:com.supercell.brawlstars/u0a212} is removed with pending start ActivityRecord{d5d6eab u0 com.supercell.brawlstars/.GameApp t10}
12-30 03:48:37.747   973  1026 V WindowManagerShell: Transition requested (#26): android.os.BinderProxy@b509b49 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=10 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=197108 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@4188c4e} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 26 }
12-30 03:48:37.747  1249  1249 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 03:48:37.751   569   605 I libprocessgroup: Removed cgroup /sys/fs/cgroup/uid_10212/pid_6059
12-30 03:48:37.751   372   372 I Zygote  : Process 6059 exited due to signal 9 (Killed)
12-30 03:48:37.753   569   593 D DisplayManagerService: Drop pending events for gone uid 10212
12-30 03:48:37.753   973  1026 D WindowManagerShell: onFixedRotationStarted: null, state=PipTransitionState(mState=undefined, mInSwipePipToHomeTransition=false)
12-30 03:48:37.755   569   893 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET, states=14
12-30 03:48:37.755   569   893 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET6, states=14
12-30 03:48:37.756   569   893 D InetDiagMessage: Destroyed live tcp sockets for uids={10212} in 1ms
--- brawlstars log tail (probe) ---
12-30 03:48:36.414  1402  1408 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/LatinIMEGooglePrebuilt/LatinIMEGooglePrebuilt.apk' with 1 weak references
12-30 03:48:36.414  1402  1408 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/GoogleRestorePrebuilt-v526684/GoogleRestorePrebuilt-v526684.apk' with 1 weak references
12-30 03:48:36.414  1402  1408 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~fDmGwVH1DDsQpyNO9RN1Cg==/com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==/base.apk' with 1 weak references
12-30 03:48:36.414  1402  1408 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~fDmGwVH1DDsQpyNO9RN1Cg==/com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:48:36.414  1402  1408 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~fDmGwVH1DDsQpyNO9RN1Cg==/com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==/split_config.en.apk' with 1 weak references
12-30 03:48:36.414  1402  1408 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~fDmGwVH1DDsQpyNO9RN1Cg==/com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==/split_config.mdpi.apk' with 1 weak references
12-30 03:48:36.416  6059  6059 D nativeloader: Load /data/app/~~fDmGwVH1DDsQpyNO9RN1Cg==/com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==/lib/arm64/libsupercell_brawlstars.so using ns clns-7 from class loader (caller=/data/app/~~fDmGwVH1DDsQpyNO9RN1Cg==/com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==/base.apk!classes3.dex): ok
12-30 03:48:37.733  6059  6080 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6059
12-30 03:48:37.745   569  1956 I ActivityManager: Process com.supercell.brawlstars (pid 6059) has died: fg  TOP 
12-30 03:48:37.745   569  1956 W ActivityTaskManager: ProcessRecord{4faa176 6059:com.supercell.brawlstars/u0a212} is removed with pending start ActivityRecord{d5d6eab u0 com.supercell.brawlstars/.GameApp t10}
12-30 03:48:37.747   973  1026 V WindowManagerShell: Transition requested (#26): android.os.BinderProxy@b509b49 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=10 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=197108 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@4188c4e} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 26 }
12-30 03:48:37.760   569   669 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 32987297)
12-30 03:48:37.937   569   592 V WindowManager: Sent Transition (#26) createdAt=12-30 03:48:37.746 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=10 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=197108 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{dc8175e Task{bc26908 #10 type=standard A=10212:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 26 }
12-30 03:48:37.937   569   592 V WindowManager:         {WCT{RemoteToken{dc8175e Task{bc26908 #10 type=standard A=10212:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=10)/@0x3e8dd86 sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 03:48:37.989   569  2529 W InputManager-JNI: Input channel object 'a662438 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 03:48:38.928   569   626 I PackageManager: Integrity check passed for file:///data/app/vmdl769176319.tmp
--- translation/abort lines (probe) ---
12-30 03:48:35.621  6059  6059 W cell.brawlstars: Entry not found
12-30 03:48:35.621  6059  6059 W cell.brawlstars: Entry not found
12-30 03:48:35.622  6059  6059 W cell.brawlstars: Entry not found
12-30 03:48:36.408  1402  1408 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 03:48:37.733  6059  6080 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~fDmGwVH1DDsQpyNO9RN1Cg==/com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==/base.apk=com.supercell.brawlstars
package:/data/app/~~tgwoJUW4bt8w_51MAOcgtQ==/com.brawldns.app-5b7WJAbBUdYWOXZeXb6N8A==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        5cefdce com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 256e285
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        5cefdce com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 5cb04ef
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        5cefdce com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 2cc1bfc
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 03:48:37.733  6059  6080 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:48:37.733  6059  6080 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6059
12-30 03:48:37.733  6059  6080 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000761d8958dcb005620cca1ceed30eb47b82ee5008275bec6310781c01000113000100
12-30 03:48:37.733  6059  6080 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:48:37.733  6059  6080 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:48:37.733  6059  6080 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 03:48:36.414  1402  1408 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~fDmGwVH1DDsQpyNO9RN1Cg==/com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==/split_config.en.apk' with 1 weak references
12-30 03:48:36.414  1402  1408 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~fDmGwVH1DDsQpyNO9RN1Cg==/com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==/split_config.mdpi.apk' with 1 weak references
12-30 03:48:36.416  6059  6059 D nativeloader: Load /data/app/~~fDmGwVH1DDsQpyNO9RN1Cg==/com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==/lib/arm64/libsupercell_brawlstars.so using ns clns-7 from class loader (caller=/data/app/~~fDmGwVH1DDsQpyNO9RN1Cg==/com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==/base.apk!classes3.dex): ok
12-30 03:48:37.733  6059  6080 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6059
12-30 03:48:37.745   569  1956 I ActivityManager: Process com.supercell.brawlstars (pid 6059) has died: fg  TOP 
12-30 03:48:37.745   569  1956 W ActivityTaskManager: ProcessRecord{4faa176 6059:com.supercell.brawlstars/u0a212} is removed with pending start ActivityRecord{d5d6eab u0 com.supercell.brawlstars/.GameApp t10}
12-30 03:48:37.747   973  1026 V WindowManagerShell: Transition requested (#26): android.os.BinderProxy@b509b49 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=10 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=197108 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@4188c4e} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 26 }
12-30 03:48:37.760   569   669 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 32987297)
12-30 03:48:37.937   569   592 V WindowManager: Sent Transition (#26) createdAt=12-30 03:48:37.746 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=10 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=197108 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{dc8175e Task{bc26908 #10 type=standard A=10212:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 26 }
12-30 03:48:37.937   569   592 V WindowManager:         {WCT{RemoteToken{dc8175e Task{bc26908 #10 type=standard A=10212:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=10)/@0x3e8dd86 sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 03:48:37.989   569  2529 W InputManager-JNI: Input channel object 'a662438 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 03:48:38.928   569   626 I PackageManager: Integrity check passed for file:///data/app/vmdl769176319.tmp
12-30 03:48:44.460  5587  6093 I artd    : Dex parent of /data/app/~~fDmGwVH1DDsQpyNO9RN1Cg==/com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==/base.apk is not writable: Permission denied
12-30 03:48:44.460  5587  6093 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~fDmGwVH1DDsQpyNO9RN1Cg==@com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==@base.apk@classes.dex)
12-30 03:48:44.460  5587  6093 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~fDmGwVH1DDsQpyNO9RN1Cg==@com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==@base.apk@classes.dex with executable: 0
12-30 03:48:44.460  5587  6093 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~fDmGwVH1DDsQpyNO9RN1Cg==@com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~fDmGwVH1DDsQpyNO9RN1Cg==@com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==@base.apk@classes.vdex does not exist.
12-30 03:48:44.460  5587  6093 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~fDmGwVH1DDsQpyNO9RN1Cg==/com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==/oat/x86_64/base.odex)
12-30 03:48:44.460  5587  6093 I artd    : Loading /data/app/~~fDmGwVH1DDsQpyNO9RN1Cg==/com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==/oat/x86_64/base.odex with executable: 0
12-30 03:48:44.462  5587  6093 I artd    : Successfully loaded /data/app/~~fDmGwVH1DDsQpyNO9RN1Cg==/com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==/oat/x86_64/base.odex with executable: 0
12-30 03:48:44.462  5587  6093 I artd    : /data/app/~~fDmGwVH1DDsQpyNO9RN1Cg==/com.supercell.brawlstars-QXHVfIU4X1RmY4I2OefCDw==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy nopack/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full method=session files=5
install-create out: Success: created install session [1250730643]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{8e7bc73 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=19
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 03:48:52.050
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10213
        ApplicationExitInfo #0:
          timestamp=2026-12-30 03:49:17.866 pid=7083 realUid=10213 packageUid=10213 definingUid=10213 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 03:49:17.864  7083  7104 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:49:17.864  7083  7104 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7083
12-30 03:49:17.864  7083  7104 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000761d8537bcb005620cca1ceed30eb47b82ee5008275bec6731981c01000113000100
12-30 03:49:17.864  7083  7104 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:49:17.864  7083  7104 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:49:17.864  7083  7104 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 03:49:17.865   569  7120 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 03:49:17.867  7083  7104 I Process : Sending signal. PID: 7083 SIG: 9
12-30 03:49:17.882   569  1907 I ActivityManager: Process com.supercell.brawlstars (pid 7083) has died: fg  TOP 
12-30 03:49:17.882   569  1907 W ActivityTaskManager: ProcessRecord{4a8797e 7083:com.supercell.brawlstars/u0a213} is removed with pending start ActivityRecord{e2451a3 u0 com.supercell.brawlstars/.GameApp t11}
12-30 03:49:17.883   973  1026 V WindowManagerShell: Transition requested (#33): android.os.BinderProxy@8e4a4a9 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=11 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=237449 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@73bca2e} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 33 }
12-30 03:49:17.884  1249  1249 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 03:49:17.888   569   605 I libprocessgroup: Removed cgroup /sys/fs/cgroup/uid_10213/pid_7083
12-30 03:49:17.888   372   372 I Zygote  : Process 7083 exited due to signal 9 (Killed)
12-30 03:49:17.894   443   443 I BpBinder: onLastStrongRef automatically unlinking death recipients: 
12-30 03:49:17.894   973  1026 D WindowManagerShell: onFixedRotationStarted: null, state=PipTransitionState(mState=undefined, mInSwipePipToHomeTransition=false)
12-30 03:49:17.895   569   593 D DisplayManagerService: Drop pending events for gone uid 10213
12-30 03:49:17.896   569   669 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 151232601)
12-30 03:49:17.897   569   893 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET, states=14
--- brawlstars log tail (probe) ---
12-30 03:49:19.958   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~I8fcvX0VPPwD4xMmVYC2vw==/com.google.android.gms-89cP3PStL7TXtjkwV-MwrA==/split_DynamiteLoader_installtime.apk' with 1 weak references
12-30 03:49:19.958   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~I8fcvX0VPPwD4xMmVYC2vw==/com.google.android.gms-89cP3PStL7TXtjkwV-MwrA==/split_DynamiteModulesA_installtime.apk' with 1 weak references
12-30 03:49:19.958   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~I8fcvX0VPPwD4xMmVYC2vw==/com.google.android.gms-89cP3PStL7TXtjkwV-MwrA==/split_DynamiteModulesC_installtime.apk' with 1 weak references
12-30 03:49:19.958   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~I8fcvX0VPPwD4xMmVYC2vw==/com.google.android.gms-89cP3PStL7TXtjkwV-MwrA==/split_GoogleCertificates_installtime.apk' with 1 weak references
12-30 03:49:19.959   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~I8fcvX0VPPwD4xMmVYC2vw==/com.google.android.gms-89cP3PStL7TXtjkwV-MwrA==/split_MapsDynamite_installtime.apk' with 1 weak references
12-30 03:49:19.959   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~I8fcvX0VPPwD4xMmVYC2vw==/com.google.android.gms-89cP3PStL7TXtjkwV-MwrA==/split_MeasurementDynamite_installtime.apk' with 1 weak references
12-30 03:49:19.959   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~I8fcvX0VPPwD4xMmVYC2vw==/com.google.android.gms-89cP3PStL7TXtjkwV-MwrA==/split_all_locale_splits.apk' with 1 weak references
12-30 03:49:19.959   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~I8fcvX0VPPwD4xMmVYC2vw==/com.google.android.gms-89cP3PStL7TXtjkwV-MwrA==/split_config.en.apk' with 1 weak references
12-30 03:49:19.959   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~I8fcvX0VPPwD4xMmVYC2vw==/com.google.android.gms-89cP3PStL7TXtjkwV-MwrA==/split_config.xxhdpi.apk' with 1 weak references
12-30 03:49:19.959   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/LatinIMEGooglePrebuilt/LatinIMEGooglePrebuilt.apk' with 1 weak references
12-30 03:49:19.959   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/GoogleTTS/GoogleTTS.apk' with 1 weak references
12-30 03:49:19.959   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/base.apk' with 1 weak references
12-30 03:49:19.959   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:49:19.960   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/split_config.en.apk' with 1 weak references
12-30 03:49:19.960   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/split_config.mdpi.apk' with 1 weak references
12-30 03:49:19.960   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/split_googleplay_asset_pack.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 03:49:15.827  7083  7083 W cell.brawlstars: Entry not found
12-30 03:49:15.827  7083  7083 W cell.brawlstars: Entry not found
12-30 03:49:15.827  7083  7083 W cell.brawlstars: Entry not found
12-30 03:49:15.829  7083  7083 W cell.brawlstars: Entry not found
12-30 03:49:16.718  6847  6854 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 03:49:17.863  7083  7104 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/base.apk=com.supercell.brawlstars
package:/data/app/~~tgwoJUW4bt8w_51MAOcgtQ==/com.brawldns.app-5b7WJAbBUdYWOXZeXb6N8A==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        c52d34b com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter c5d9fe6
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        c52d34b com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 2a70128
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        c52d34b com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 65de41
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 03:49:17.864  7083  7104 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:49:17.864  7083  7104 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7083
12-30 03:49:17.864  7083  7104 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000761d8537bcb005620cca1ceed30eb47b82ee5008275bec6731981c01000113000100
12-30 03:49:17.864  7083  7104 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:49:17.864  7083  7104 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:49:17.864  7083  7104 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 03:49:17.882   569  1907 W ActivityTaskManager: ProcessRecord{4a8797e 7083:com.supercell.brawlstars/u0a213} is removed with pending start ActivityRecord{e2451a3 u0 com.supercell.brawlstars/.GameApp t11}
12-30 03:49:17.883   973  1026 V WindowManagerShell: Transition requested (#33): android.os.BinderProxy@8e4a4a9 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=11 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=237449 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@73bca2e} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 33 }
12-30 03:49:17.896   569   669 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 151232601)
12-30 03:49:18.022   569   592 V WindowManager: Sent Transition (#33) createdAt=12-30 03:49:17.883 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=11 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=237449 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{c893948 Task{d689ca0 #11 type=standard A=10213:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 33 }
12-30 03:49:18.022   569   592 V WindowManager:         {WCT{RemoteToken{c893948 Task{d689ca0 #11 type=standard A=10213:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=11)/@0x543e665 sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 03:49:18.375   569  2780 D CoreBackPreview: Window{4228bef u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 03:49:18.376   569  2780 W InputManager-JNI: Input channel object '4228bef Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 03:49:19.959   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/base.apk' with 1 weak references
12-30 03:49:19.959   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:49:19.960   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/split_config.en.apk' with 1 weak references
12-30 03:49:19.960   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/split_config.mdpi.apk' with 1 weak references
12-30 03:49:19.960   569   585 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:49:24.031  5587  5591 I artd    : Dex parent of /data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/base.apk is not writable: Permission denied
12-30 03:49:24.031  5587  5591 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~Cb8ugLDqb-_A3Rg6fmKdow==@com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==@base.apk@classes.dex)
12-30 03:49:24.031  5587  5591 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~Cb8ugLDqb-_A3Rg6fmKdow==@com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==@base.apk@classes.dex with executable: 0
12-30 03:49:24.031  5587  5591 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~Cb8ugLDqb-_A3Rg6fmKdow==@com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~Cb8ugLDqb-_A3Rg6fmKdow==@com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==@base.apk@classes.vdex does not exist.
12-30 03:49:24.031  5587  5591 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/oat/x86_64/base.odex)
12-30 03:49:24.031  5587  5591 I artd    : Loading /data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/oat/x86_64/base.odex with executable: 0
12-30 03:49:24.033  5587  5591 I artd    : Successfully loaded /data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/oat/x86_64/base.odex with executable: 0
12-30 03:49:24.033  5587  5591 I artd    : /data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy full/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
Success
installerPackageName:     installerPackageName=null
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{8e7bc73 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=11
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 03:49:24.277
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10214
        ApplicationExitInfo #0:
          timestamp=2026-12-30 03:49:38.166 pid=7303 realUid=10214 packageUid=10214 definingUid=10214 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 03:49:38.163  7303  7341 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:49:38.163  7303  7341 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7303
12-30 03:49:38.163  7303  7341 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000761d86591cb005620cca1ceed30eb47b82ee5008275bec6610381c01000113000100
12-30 03:49:38.163  7303  7341 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:49:38.163  7303  7341 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:49:38.163  7303  7341 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 03:49:38.167   569  7347 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 03:49:38.170  7303  7341 I Process : Sending signal. PID: 7303 SIG: 9
12-30 03:49:38.186  7346  7346 I webview_service: Using CollectorTypeCMC GC.
12-30 03:49:38.186  7346  7346 W webview_service: Unexpected CPU variant for x86: x86_64.
12-30 03:49:38.186  7346  7346 W webview_service: Known variants: atom, sandybridge, silvermont, goldmont, goldmont-plus, goldmont-without-sha-xsaves, tremont, kabylake, default
12-30 03:49:38.188  7346  7346 E webview_service: Not starting debugger since process cannot load the jdwp agent.
12-30 03:49:38.190  7346  7346 D nativeloader: Load libframework-connectivity-tiramisu-jni.so using APEX ns com_android_tethering for caller /apex/com.android.tethering/javalib/framework-connectivity-t.jar: ok
12-30 03:49:38.194   569  2691 D OomAdjuster: Not killing cached processes
12-30 03:49:38.195   569  1055 I ActivityManager: Process com.supercell.brawlstars (pid 7303) has died: fg  TOP 
12-30 03:49:38.195   569  1055 W ActivityTaskManager: ProcessRecord{26242d3 7303:com.supercell.brawlstars/u0a214} is removed with pending start ActivityRecord{a09429d u0 com.supercell.brawlstars/.GameApp t12}
12-30 03:49:38.196   973  1026 V WindowManagerShell: Transition requested (#37): android.os.BinderProxy@73572b6 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=12 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=257563 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@9797bb7} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 37 }
12-30 03:49:38.197  1249  1249 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 03:49:38.197  7346  7346 D CompatChangeReporter: Compat change id reported: 242716250; UID 10162; state: ENABLED
--- brawlstars log tail (probe) ---
12-30 03:49:39.254  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/WellbeingPrebuilt/WellbeingPrebuilt.apk' with 1 weak references
12-30 03:49:39.255  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/YouTubeMusicPrebuilt/YouTubeMusicPrebuilt.apk' with 1 weak references
12-30 03:49:39.255  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/CalendarGooglePrebuilt/CalendarGooglePrebuilt.apk' with 1 weak references
12-30 03:49:39.255  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/GoogleContacts/GoogleContacts.apk' with 1 weak references
12-30 03:49:39.258  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/PrebuiltDeskClockGoogle/PrebuiltDeskClockGoogle.apk' with 1 weak references
12-30 03:49:39.258  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/SettingsIntelligenceGooglePrebuilt/SettingsIntelligenceGooglePrebuilt.apk' with 1 weak references
12-30 03:49:39.259  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/YouTube/YouTube.apk' with 1 weak references
12-30 03:49:39.259  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~f-gXAAx9-WdMRcxCi4JhLQ==/com.android.chrome-oRlpEHvY-m_QWPB8Nw6Tiw==/Chrome.apk' with 1 weak references
12-30 03:49:39.259  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~gggGsInFo7XztUDuSw3HCQ==/com.google.android.trichromelibrary_636771938-ZraEmo1qW-oM3J_cnInKfA==/TrichromeLibrary.apk' with 1 weak references
12-30 03:49:39.259  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/PrebuiltGmail/PrebuiltGmail.apk' with 1 weak references
12-30 03:49:39.260  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /system/priv-app/DocumentsUIGoogle/DocumentsUIGoogle.apk' with 1 weak references
12-30 03:49:39.260  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/base.apk' with 1 weak references
12-30 03:49:39.260  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:49:39.260  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/split_config.en.apk' with 1 weak references
12-30 03:49:39.260  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/split_config.mdpi.apk' with 1 weak references
12-30 03:49:39.260  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/split_googleplay_asset_pack.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 03:49:36.097  7303  7303 W cell.brawlstars: Entry not found
12-30 03:49:36.113  7303  7303 W cell.brawlstars: Entry not found
12-30 03:49:36.118  7303  7303 W cell.brawlstars: Entry not found
12-30 03:49:36.120  7303  7303 W cell.brawlstars: Entry not found
12-30 03:49:37.734  6847  6854 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 03:49:38.157  7303  7341 E Report  : Exiting: 
12-30 03:49:38.219  7346  7346 W webview_service: Entry not found
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/base.apk=com.supercell.brawlstars
package:/data/app/~~tgwoJUW4bt8w_51MAOcgtQ==/com.brawldns.app-5b7WJAbBUdYWOXZeXb6N8A==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        97e0565 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter b652448
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        97e0565 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 16b423a
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        97e0565 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter bb50eeb
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 03:49:38.163  7303  7341 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 03:49:38.163  7303  7341 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7303
12-30 03:49:38.163  7303  7341 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000761d86591cb005620cca1ceed30eb47b82ee5008275bec6610381c01000113000100
12-30 03:49:38.163  7303  7341 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 03:49:38.163  7303  7341 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 03:49:38.163  7303  7341 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 03:49:38.933  1249  1265 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/split_config.mdpi.apk' with 1 weak references
12-30 03:49:38.933  1249  1265 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:49:38.940  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/base.apk' with 1 weak references
12-30 03:49:39.046  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:49:39.064  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/split_config.en.apk' with 1 weak references
12-30 03:49:39.067  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/split_config.mdpi.apk' with 1 weak references
12-30 03:49:39.067  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Cb8ugLDqb-_A3Rg6fmKdow==/com.supercell.brawlstars-aRu4tRiMD4XnYUZNttp-9g==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:49:39.260  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/base.apk' with 1 weak references
12-30 03:49:39.260  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/split_config.arm64_v8a.apk' with 1 weak references
12-30 03:49:39.260  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/split_config.en.apk' with 1 weak references
12-30 03:49:39.260  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/split_config.mdpi.apk' with 1 weak references
12-30 03:49:39.260  1464  1488 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 03:49:44.367  5587  6216 I artd    : Dex parent of /data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/base.apk is not writable: Permission denied
12-30 03:49:44.367  5587  6216 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~cmPMDu0J-RHwn7ZLN6D2pA==@com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==@base.apk@classes.dex)
12-30 03:49:44.367  5587  6216 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~cmPMDu0J-RHwn7ZLN6D2pA==@com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==@base.apk@classes.dex with executable: 0
12-30 03:49:44.367  5587  6216 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~cmPMDu0J-RHwn7ZLN6D2pA==@com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~cmPMDu0J-RHwn7ZLN6D2pA==@com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==@base.apk@classes.vdex does not exist.
12-30 03:49:44.367  5587  6216 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/oat/x86_64/base.odex)
12-30 03:49:44.367  5587  6216 I artd    : Loading /data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/oat/x86_64/base.odex with executable: 0
12-30 03:49:44.369  5587  6216 I artd    : Successfully loaded /data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/oat/x86_64/base.odex with executable: 0
12-30 03:49:44.369  5587  6216 I artd    : /data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> game install strategy used: none
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
game version:     versionName=56.250
game paths: package:/data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/base.apk package:/data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/split_config.arm64_v8a.apk package:/data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/split_config.en.apk package:/data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/split_config.mdpi.apk package:/data/app/~~cmPMDu0J-RHwn7ZLN6D2pA==/com.supercell.brawlstars-XqsEHa6_NRtXCGk-kpBvYg==/split_googleplay_asset_pack.apk 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)

---
## Run 52674801631 (Linux/X64) — 2026-12-30T04:05:45Z — sha dac0d2b
=== host-side system image build.prop patch (v13) ===
debugfs=/usr/sbin/debugfs
sdkmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/sdkmanager
yes: standard output: Broken pipe
Loading package information...                                                  Loading local repository...                                                     [                                       ] 3% Loading local repository...        [                                       ] 3% Fetch remote repository...         [=                                      ] 3% Fetch remote repository...         [=                                      ] 4% Fetch remote repository...         [=                                      ] 5% Fetch remote repository...         [==                                     ] 5% Fetch remote repository...         [==                                     ] 6% Fetch remote repository...         [==                                     ] 7% Fetch remote repository...         [==                                     ] 7% Computing updates...               [===                                    ] 8% Computing updates...               [===                                    ] 10% Computing updates...              [===                                    ] 10% Installing Android Emulator       [===                                    ] 10% Downloading emulator-linux_x64-169[====                                   ] 10% Downloading emulator-linux_x64-169[====                                   ] 11% Downloading emulator-linux_x64-169[====                                   ] 12% Downloading emulator-linux_x64-169[=====                                  ] 13% Downloading emulator-linux_x64-169[=====                                  ] 14% Downloading emulator-linux_x64-169[=====                                  ] 15% Downloading emulator-linux_x64-169[======                                 ] 15% Downloading emulator-linux_x64-169[======                                 ] 16% Downloading emulator-linux_x64-169[======                                 ] 17% Downloading emulator-linux_x64-169[=======                                ] 18% Downloading emulator-linux_x64-169[=======                                ] 19% Downloading emulator-linux_x64-169[=======                                ] 20% Downloading emulator-linux_x64-169[========                               ] 20% Downloading emulator-linux_x64-169[========                               ] 21% Downloading emulator-linux_x64-169[========                               ] 21% Unzipping...                      [========                               ] 21% Unzipping... emulator/            [========                               ] 21% Unzipping... emulator/resources/  [========                               ] 21% Unzipping... emulator/qsn         [========                               ] 21% Unzipping... emulator/emulator    [========                               ] 21% Unzipping... emulator/netsimd     [========                               ] 22% Unzipping... emulator/netsimd     [========                               ] 22% Unzipping... emulator/bin64/      [========                               ] 22% Unzipping... emulator/qemu/       [========                               ] 22% Unzipping... emulator/NOTICE.txt  [========                               ] 22% Unzipping... emulator/crashpad_han[========                               ] 22% Unzipping... emulator/source.prope[========                               ] 22% Unzipping... emulator/nimble_bridg[========                               ] 22% Unzipping... emulator/LICENSE     [========                               ] 22% Unzipping... emulator/lib/        [========                               ] 22% Unzipping... emulator/qemu-img    [========                               ] 22% Unzipping... emulator/include/    [========                               ] 22% Unzipping... emulator/NOTICE.csv  [========                               ] 22% Unzipping... emulator/lib64/      [========                               ] 22% Unzipping... emulator/emulator-che[========                               ] 22% Unzipping... emulator/crashreport [========                               ] 22% Unzipping... emulator/mksdcard    [========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/ma[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/sk[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/ma[========                               ] 22% Unzipping... emulator/resources/po[========                               ] 22% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/resources/sk[=========                              ] 23% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/bin64/e2fsck[=========                              ] 23% Unzipping... emulator/bin64/fsck.e[=========                              ] 23% Unzipping... emulator/bin64/tune2f[=========                              ] 23% Unzipping... emulator/bin64/resize[=========                              ] 23% Unzipping... emulator/bin64/mkfs.e[=========                              ] 23% Unzipping... emulator/qemu/linux-x[=========                              ] 24% Unzipping... emulator/qemu/linux-x[=========                              ] 25% Unzipping... emulator/qemu/linux-x[==========                             ] 25% Unzipping... emulator/qemu/linux-x[==========                             ] 26% Unzipping... emulator/qemu/linux-x[==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/rtc_serv[==========                             ] 26% Unzipping... emulator/lib/advanced[==========                             ] 26% Unzipping... emulator/lib/cmake/  [==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/control_[==========                             ] 26% Unzipping... emulator/lib/emulated[==========                             ] 26% Unzipping... emulator/lib/rtc_serv[==========                             ] 26% Unzipping... emulator/lib/emu-orig[==========                             ] 26% Unzipping... emulator/lib/hardware[==========                             ] 26% Unzipping... emulator/lib/pkgconfi[==========                             ] 26% Unzipping... emulator/lib/pc-bios/[==========                             ] 26% Unzipping... emulator/lib/snapshot[==========                             ] 26% Unzipping... emulator/lib/adb_serv[==========                             ] 26% Unzipping... emulator/lib/hostapd.[==========                             ] 26% Unzipping... emulator/lib/grpc_end[==========                             ] 26% Unzipping... emulator/lib/ca-bundl[==========                             ] 26% Unzipping... emulator/lib/ui_contr[==========                             ] 26% Unzipping... emulator/lib/snapshot[==========                             ] 26% Unzipping... emulator/lib/ice_conf[==========                             ] 26% Unzipping... emulator/lib/libflatb[==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/waterfal[==========                             ] 26% Unzipping... emulator/lib/emulated[==========                             ] 26% Unzipping... emulator/lib/cmake/fl[==========                             ] 26% Unzipping... emulator/lib/pkgconfi[==========                             ] 26% Unzipping... emulator/lib/pc-bios/[==========                             ] 26% Unzipping... emulator/include/flat[==========                             ] 26% Unzipping... emulator/lib64/libgli[==========                             ] 26% Unzipping... emulator/lib64/libpro[==========                             ] 26% Unzipping... emulator/lib64/qt/   [==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libgfx[==========                             ] 26% Unzipping... emulator/lib64/gles_l[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/vulkan[==========                             ] 26% Unzipping... emulator/lib64/gles_s[==========                             ] 26% Unzipping... emulator/lib64/libemu[==========                             ] 26% Unzipping... emulator/lib64/libpro[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libtcm[==========                             ] 26% Unzipping... emulator/lib64/libima[==========                             ] 26% Unzipping... emulator/lib64/libc++[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libabs[==========                             ] 26% Unzipping... emulator/lib64/gles_a[==========                             ] 26% Unzipping... emulator/lib64/libsha[==========                             ] 26% Unzipping... emulator/lib64/libc++[==========                             ] 26% Unzipping... emulator/lib64/qt/res[==========                             ] 26% Unzipping... emulator/lib64/qt/lib[==========                             ] 26% Unzipping... emulator/lib64/qt/tra[==========                             ] 26% Unzipping... emulator/lib64/qt/plu[==========                             ] 26% Unzipping... emulator/lib64/qt/res[==========                             ] 27% Unzipping... emulator/lib64/qt/res[==========                             ] 27% Unzipping... emulator/lib64/qt/lib[===========                            ] 28% Unzipping... emulator/lib64/qt/lib[===========                            ] 29% Unzipping... emulator/lib64/qt/lib[===========                            ] 30% Unzipping... emulator/lib64/qt/lib[============                           ] 30% Unzipping... emulator/lib64/qt/lib[============                           ] 30% Unzipping... emulator/lib64/qt/tra[============                           ] 30% Unzipping... emulator/lib64/qt/plu[============                           ] 30% Unzipping... emulator/lib64/gles_l[============                           ] 31% Unzipping... emulator/lib64/gles_l[============                           ] 31% Unzipping... emulator/lib64/vulkan[============                           ] 32% Unzipping... emulator/lib64/vulkan[============                           ] 32% Unzipping... emulator/lib64/gles_s[============                           ] 32% Unzipping... emulator/lib64/gles_a[=============                          ] 33% Unzipping... emulator/lib64/gles_a[=====================                  ] 55% Unzipping... emulator/lib64/gles_a[=====================                  ] 55% Installing Google Play Intel x86_6[=====================                  ] 55% Downloading x86_64-35_r09.zip... e[======================                 ] 55% Downloading x86_64-35_r09.zip... e[======================                 ] 56% Downloading x86_64-35_r09.zip... e[======================                 ] 57% Downloading x86_64-35_r09.zip... e[=======================                ] 58% Downloading x86_64-35_r09.zip... e[=======================                ] 59% Downloading x86_64-35_r09.zip... e[=======================                ] 60% Downloading x86_64-35_r09.zip... e[========================               ] 60% Downloading x86_64-35_r09.zip... e[========================               ] 61% Downloading x86_64-35_r09.zip... e[========================               ] 62% Downloading x86_64-35_r09.zip... e[=========================              ] 63% Downloading x86_64-35_r09.zip... e[=========================              ] 64% Downloading x86_64-35_r09.zip... e[=========================              ] 65% Downloading x86_64-35_r09.zip... e[==========================             ] 65% Downloading x86_64-35_r09.zip... e[==========================             ] 66% Downloading x86_64-35_r09.zip... e[==========================             ] 66% Unzipping... emulator/lib64/gles_a[==========================             ] 66% Unzipping... x86_64/NOTICE.txt    [==========================             ] 66% Unzipping... x86_64/VerifiedBootPa[==========================             ] 66% Unzipping... x86_64/advancedFeatur[==========================             ] 66% Unzipping... x86_64/build.prop    [==========================             ] 66% Unzipping... x86_64/data/         [==========================             ] 66% Unzipping... x86_64/data/empty_dat[==========================             ] 66% Unzipping... x86_64/data/misc/    [==========================             ] 66% Unzipping... x86_64/data/misc/emul[==========================             ] 66% Unzipping... x86_64/data/misc/apns[==========================             ] 66% Unzipping... x86_64/data/misc/Gold[==========================             ] 66% Unzipping... x86_64/data/misc/pixe[==========================             ] 66% Unzipping... x86_64/data/misc/mode[==========================             ] 66% Unzipping... x86_64/data/misc/pixe[==========================             ] 66% Unzipping... x86_64/data/local.pro[==========================             ] 66% Unzipping... x86_64/encryptionkey.[==========================             ] 66% Unzipping... x86_64/kernel-ranchu [==========================             ] 66% Unzipping... x86_64/kernel_cmdline[==========================             ] 66% Unzipping... x86_64/ramdisk.img   [==========================             ] 66% Unzipping... x86_64/source.propert[==========================             ] 66% Unzipping... x86_64/system.img    [==========================             ] 67% Unzipping... x86_64/system.img    [===========================            ] 68% Unzipping... x86_64/system.img    [===========================            ] 69% Unzipping... x86_64/system.img    [===========================            ] 70% Unzipping... x86_64/system.img    [============================           ] 70% Unzipping... x86_64/system.img    [============================           ] 71% Unzipping... x86_64/system.img    [============================           ] 72% Unzipping... x86_64/system.img    [=============================          ] 73% Unzipping... x86_64/system.img    [=============================          ] 74% Unzipping... x86_64/system.img    [=============================          ] 75% Unzipping... x86_64/system.img    [==============================         ] 75% Unzipping... x86_64/system.img    [==============================         ] 76% Unzipping... x86_64/system.img    [==============================         ] 77% Unzipping... x86_64/system.img    [==============================         ] 77% Unzipping... x86_64/vendor.img    [==============================         ] 78% Unzipping... x86_64/vendor.img    [=======================================] 100% Unzipping... x86_64/vendor.img   

IMG_DIR=/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64
total 2213052
drwxr-xr-x 3 runner runner       4096 Dec 30 04:01 .
drwxr-xr-x 3 runner runner       4096 Dec 30 04:01 ..
-rw-r--r-- 1 runner runner   20019141 Dec 30 04:01 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 04:01 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 30 04:01 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 30 04:01 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 04:01 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 04:01 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 30 04:01 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 04:01 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 30 04:01 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 30 04:01 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 30 04:01 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 30 04:01 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 30 04:01 vendor.img
--- ls -l / in system.img ---
--- ls -l / in vendor.img ---
host build.prop after patch:
ro.system.build.fingerprint=google/pixel_6/pixel_6:13/TQ3A.230805.001/10316587:user/release-keys
ro.build.version.preview_sdk_fingerprint=REL
# ro.build.product is obsolete; use ro.product.device
build.prop host patch done
GAME_TEST_SCRIPT v7 (session install with Play installer + deep qo.G death capture) host_date=2026-12-30T04:02:31Z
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
[ro.boot.qemu.adb.pubkey]: [QAAAACdkUhJpNFtquCCQLaw23ViTpOjYbXCbHSdciHPjzBQVbK9dAd4EvVQzFnwQfBA3L1wD5m+s5ugm4yCOxGNsZVDltYZZQ9an1yu7CUBW3AOpraVUTAK5n5IZ+Vxwc3lm0yZLTapz3i37Kde7WNWwaKWRhMejMgAtZvOlOvcbVvAzZ2Wu9iDDfk7eyWl0Wqq2GCGsYM+jFHb2d/Rv+iO8ikGU0WtQ3/F0kCxxEtaXPxGhRB9JoczwVHM40M/bSSrQnzGJ6W1LisJ9RCw+YlkwLzQj2771bVT3R1u9xb0vHDInYZhh1Ftq9Ed+b4KWcaX5taSJCCs6POqeJRmHtfQ3BtzMQO2dx3RVnPOrKaUSiEnqv89+VSDrKCejTJhZZx9yRBpUYsIF4bcJIIUKfoGBzJoRCdfIPYMuPvBuLUnyfRd5+BeJZ/DZFyLtatNKoyziaN/UIWK1i0HaM0gPKnXZk4WqkIWWPFEzt9ffE++JEYKfWWhIVTO0IW2u8a1trugm+xGv8t2iGJaNOeHozDFZ4MbZWwW3sf8dWl5PfshZ6Ofc68i/ehf0ZM8dRUK/3Ti6pTwGhGAMMXol7rbUxGa8ebefqQxirfoOCH7YKTuFvjQbBxyC0OXp/qPhnN0r51C4dsjVhsC3dVNvUuqfWdqD//asRzYw/jLWVh07rnyUp+pmF4kCTAEAAQA= runner@unknown]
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
cpuinfo_head: processor	: 0 vendor_id	: GenuineIntel cpu family	: 6 model		: 6 model name	: Android virtual processor 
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
[ro.boot.qemu.adb.pubkey]: [QAAAACdkUhJpNFtquCCQLaw23ViTpOjYbXCbHSdciHPjzBQVbK9dAd4EvVQzFnwQfBA3L1wD5m+s5ugm4yCOxGNsZVDltYZZQ9an1yu7CUBW3AOpraVUTAK5n5IZ+Vxwc3lm0yZLTapz3i37Kde7WNWwaKWRhMejMgAtZvOlOvcbVvAzZ2Wu9iDDfk7eyWl0Wqq2GCGsYM+jFHb2d/Rv+iO8ikGU0WtQ3/F0kCxxEtaXPxGhRB9JoczwVHM40M/bSSrQnzGJ6W1LisJ9RCw+YlkwLzQj2771bVT3R1u9xb0vHDInYZhh1Ftq9Ed+b4KWcaX5taSJCCs6POqeJRmHtfQ3BtzMQO2dx3RVnPOrKaUSiEnqv89+VSDrKCejTJhZZx9yRBpUYsIF4bcJIIUKfoGBzJoRCdfIPYMuPvBuLUnyfRd5+BeJZ/DZFyLtatNKoyziaN/UIWK1i0HaM0gPKnXZk4WqkIWWPFEzt9ffE++JEYKfWWhIVTO0IW2u8a1trugm+xGv8t2iGJaNOeHozDFZ4MbZWwW3sf8dWl5PfshZ6Ofc68i/ehf0ZM8dRUK/3Ti6pTwGhGAMMXol7rbUxGa8ebefqQxirfoOCH7YKTuFvjQbBxyC0OXp/qPhnN0r51C4dsjVhsC3dVNvUuqfWdqD//asRzYw/jLWVh07rnyUp+pmF4kCTAEAAQA= runner@unknown]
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
cpuinfo_head: processor	: 0 vendor_id	: GenuineIntel cpu family	: 6 model		: 6 model name	: Android virtual processor 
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
install-create out: Success: created install session [446257010]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{979da4a u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=17
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10210
        ApplicationExitInfo #0:
          timestamp=2026-12-30 04:03:19.413 pid=4318 realUid=10210 packageUid=10210 definingUid=10210 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 04:03:19.403  4318  4344 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 04:03:19.403  4318  4344 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4318
12-30 04:03:19.403  4318  4344 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007bf4aad8fcb005620cca1ceed30eb47b82ee5008275bec0134581c01000113000100
12-30 04:03:19.403  4318  4344 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 04:03:19.403  4318  4344 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 04:03:19.403  4318  4344 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 04:03:19.412   571  4413 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 04:03:19.415   571  1578 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-30 04:03:19.416   978  1043 V WindowManagerShell: Transition requested (#19): android.os.BinderProxy@2263f6 TransitionRequestInfo { type = CLOSE, triggerTask = null, pipTask = null, remoteTransition = null, displayChange = null, flags = 16, debugId = 19 }
12-30 04:03:19.418   571  1578 W OptProp : Cannot read opt property android.window.PROPERTY_CAMERA_COMPAT_ALLOW_REFRESH
12-30 04:03:19.422  1235  1235 D b/254119092: mActivity onDeviceProfileChanged
12-30 04:03:19.422  1235  1235 D b/254119092: mActivity and mContext agree taskbarIsPresent=false
12-30 04:03:19.425   571   591 D CompatChangeReporter: Compat change id reported: 296060945; UID 10144; state: ENABLED
12-30 04:03:19.426  4318  4344 I Process : Sending signal. PID: 4318 SIG: 9
12-30 04:03:19.427   443   443 I BpBinder: onLastStrongRef automatically unlinking death recipients: 
12-30 04:03:19.439  1235  1235 D b/254119092: QuickstepLauncher#onDeviceProfileChanged
12-30 04:03:19.439  1235  1235 D b/254119092: mActivity and mContext agree taskbarIsPresent=false
12-30 04:03:19.444  1235  1235 D OverviewActionsView: updateActionButtonsVisibility() called: showSingleTaskActions = [true], showGroupActions = [false]
12-30 04:03:19.453  1235  1235 D StatsLog: LAUNCHER_GOOGLE_SEARCH_RESTORE_LIST_SIZE_AFTER_ACTIVITY_RESTART
--- brawlstars log tail (probe) ---
12-30 04:03:20.614   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/LatinIMEGooglePrebuilt/LatinIMEGooglePrebuilt.apk' with 1 weak references
12-30 04:03:20.701   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/GoogleTTS/GoogleTTS.apk' with 1 weak references
12-30 04:03:20.727   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/PrebuiltGmsCore/PrebuiltGmsCore.apk' with 1 weak references
12-30 04:03:20.730   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/base.apk' with 1 weak references
12-30 04:03:20.730   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:03:20.730   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/split_config.en.apk' with 1 weak references
12-30 04:03:20.730   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/split_config.mdpi.apk' with 1 weak references
12-30 04:03:20.730   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:03:20.733   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/Velvet/Velvet.apk' with 1 weak references
12-30 04:03:21.709  1484  1498 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/base.apk' with 1 weak references
12-30 04:03:21.709  1484  1498 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:03:21.709  1484  1498 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/split_config.en.apk' with 1 weak references
12-30 04:03:21.709  1484  1498 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/split_config.mdpi.apk' with 1 weak references
12-30 04:03:21.709  1484  1498 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:03:24.737  1280  4430 W PlatformConfigurator: Update for unknown DeviceConfig package com.google.android.gms.playintegrityautoprotect#com.google.android.gms [CONTEXT service_id=204 ]
12-30 04:03:24.737  1280  4430 W PlatformConfigurator: daaf: No package exists for config package: com.google.android.gms.playintegrityautoprotect#com.google.android.gms
--- translation/abort lines (probe) ---
12-30 04:03:16.364  4318  4318 W cell.brawlstars: Entry not found
12-30 04:03:16.365  4318  4318 W cell.brawlstars: Entry not found
12-30 04:03:16.373  4318  4318 W cell.brawlstars: Entry not found
12-30 04:03:16.376  4318  4318 W cell.brawlstars: Entry not found
12-30 04:03:17.244  1399  1409 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 04:03:19.402  4318  4344 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~VejD0Hnj_7lCU2tri6M1Mg==/com.brawldns.app-bTDM5baK0hfVdPU48brOVA==/base.apk=com.brawldns.app
package:/data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        c69be91 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 2876064
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        c69be91 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 63c81f6
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        c69be91 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 1a079f7
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 04:03:19.403  4318  4344 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 04:03:19.403  4318  4344 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4318
12-30 04:03:19.403  4318  4344 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007bf4aad8fcb005620cca1ceed30eb47b82ee5008275bec0134581c01000113000100
12-30 04:03:19.403  4318  4344 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 04:03:19.403  4318  4344 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 04:03:19.403  4318  4344 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 04:03:20.730   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/base.apk' with 1 weak references
12-30 04:03:20.730   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:03:20.730   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/split_config.en.apk' with 1 weak references
12-30 04:03:20.730   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/split_config.mdpi.apk' with 1 weak references
12-30 04:03:20.730   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:03:21.709  1484  1498 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/base.apk' with 1 weak references
12-30 04:03:21.709  1484  1498 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:03:21.709  1484  1498 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/split_config.en.apk' with 1 weak references
12-30 04:03:21.709  1484  1498 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/split_config.mdpi.apk' with 1 weak references
12-30 04:03:21.709  1484  1498 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:03:24.737  1280  4430 W PlatformConfigurator: Update for unknown DeviceConfig package com.google.android.gms.playintegrityautoprotect#com.google.android.gms [CONTEXT service_id=204 ]
12-30 04:03:24.737  1280  4430 W PlatformConfigurator: daaf: No package exists for config package: com.google.android.gms.playintegrityautoprotect#com.google.android.gms
12-30 04:03:26.874   716   729 I artd    : Dex parent of /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/base.apk is not writable: Permission denied
12-30 04:03:26.874   716   729 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~Zr0fs9S8Qohp4rXPbmnLyQ==@com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==@base.apk@classes.dex)
12-30 04:03:26.874   716   729 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~Zr0fs9S8Qohp4rXPbmnLyQ==@com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==@base.apk@classes.dex with executable: 0
12-30 04:03:26.874   716   729 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~Zr0fs9S8Qohp4rXPbmnLyQ==@com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~Zr0fs9S8Qohp4rXPbmnLyQ==@com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==@base.apk@classes.vdex does not exist.
12-30 04:03:26.874   716   729 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/oat/x86_64/base.odex)
12-30 04:03:26.874   716   729 I artd    : Loading /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/oat/x86_64/base.odex with executable: 0
12-30 04:03:26.877   716   729 I artd    : Successfully loaded /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/oat/x86_64/base.odex with executable: 0
12-30 04:03:26.878   716   729 I artd    : /data/app/~~Zr0fs9S8Qohp4rXPbmnLyQ==/com.supercell.brawlstars-0XYOCIEp-ugo9aeujxKJlg==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy filtered/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
Success
installerPackageName:     installerPackageName=null
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~QkXksoFGuM_IPCr-79Mn4w==/com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{979da4a u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=20
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 04:03:27.624
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10211
        ApplicationExitInfo #0:
          timestamp=2026-12-30 04:04:05.252 pid=5083 realUid=10211 packageUid=10211 definingUid=10211 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 04:04:05.247  5083  5102 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 04:04:05.247  5083  5102 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5083
12-30 04:04:05.247  5083  5102 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007bf4a5f8acb005620cca1ceed30eb47b82ee5008275bec0614a81c01000113000100
12-30 04:04:05.247  5083  5102 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 04:04:05.247  5083  5102 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 04:04:05.247  5083  5102 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 04:04:05.248  3615  3817 E MDD     : DownloadProgressMonitor: Can't find file group for uri: android://com.google.android.apps.messaging/files/datadownload/shared/public/datadownloadfile_1798603384327
12-30 04:04:05.252   571  5149 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 04:04:05.252   571  2589 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-30 04:04:05.253   978  1043 V WindowManagerShell: Transition requested (#26): android.os.BinderProxy@cfa909 TransitionRequestInfo { type = CLOSE, triggerTask = null, pipTask = null, remoteTransition = null, displayChange = null, flags = 16, debugId = 26 }
12-30 04:04:05.257  1235  1235 D b/254119092: mActivity onDeviceProfileChanged
12-30 04:04:05.257  1235  1235 D b/254119092: mActivity and mContext agree taskbarIsPresent=false
12-30 04:04:05.260   443   443 I BpBinder: onLastStrongRef automatically unlinking death recipients: 
12-30 04:04:05.263  1235  1235 D b/254119092: QuickstepLauncher#onDeviceProfileChanged
12-30 04:04:05.263  1235  1235 D b/254119092: mActivity and mContext agree taskbarIsPresent=false
12-30 04:04:05.263  1235  1235 D OverviewActionsView: updateActionButtonsVisibility() called: showSingleTaskActions = [true], showGroupActions = [false]
12-30 04:04:05.264  1235  1235 D StatsLog: LAUNCHER_GOOGLE_SEARCH_RESTORE_LIST_SIZE_AFTER_ACTIVITY_RESTART
12-30 04:04:05.280  1235  1235 D ModelCallbacks: startBinding: hotseat layout was vertical: false and is setting to true
12-30 04:04:05.282   571   591 D CompatChangeReporter: Compat change id reported: 296060945; UID 10144; state: ENABLED
--- brawlstars log tail (probe) ---
12-30 04:04:09.556   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/CalendarGooglePrebuilt/CalendarGooglePrebuilt.apk' with 1 weak references
12-30 04:04:10.919  4705  4711 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/Velvet/Velvet.apk' with 1 weak references
12-30 04:04:10.920  4705  4711 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~rwYZPr8Mtf0iKx8875-Qmg==/com.android.vending-i3ze0_GsYlBi8Nqbr0E9ZQ==/base.apk' with 1 weak references
12-30 04:04:10.920  4705  4711 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~rwYZPr8Mtf0iKx8875-Qmg==/com.android.vending-i3ze0_GsYlBi8Nqbr0E9ZQ==/split_config.en.apk' with 1 weak references
12-30 04:04:10.920  4705  4711 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~rwYZPr8Mtf0iKx8875-Qmg==/com.android.vending-i3ze0_GsYlBi8Nqbr0E9ZQ==/split_config.x86_64.apk' with 1 weak references
12-30 04:04:10.920  4705  4711 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~rwYZPr8Mtf0iKx8875-Qmg==/com.android.vending-i3ze0_GsYlBi8Nqbr0E9ZQ==/split_phonesky_data_loader.apk' with 1 weak references
12-30 04:04:10.920  4705  4711 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~rwYZPr8Mtf0iKx8875-Qmg==/com.android.vending-i3ze0_GsYlBi8Nqbr0E9ZQ==/split_phonesky_data_loader.config.x86_64.apk' with 1 weak references
12-30 04:04:10.920  4705  4711 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~rwYZPr8Mtf0iKx8875-Qmg==/com.android.vending-i3ze0_GsYlBi8Nqbr0E9ZQ==/split_phonesky_webrtc_native_lib.apk' with 1 weak references
12-30 04:04:10.920  4705  4711 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~rwYZPr8Mtf0iKx8875-Qmg==/com.android.vending-i3ze0_GsYlBi8Nqbr0E9ZQ==/split_phonesky_webrtc_native_lib.config.x86_64.apk' with 1 weak references
12-30 04:04:11.963  1280  1291 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~rwYZPr8Mtf0iKx8875-Qmg==/com.android.vending-i3ze0_GsYlBi8Nqbr0E9ZQ==/base.apk' with 1 weak references
12-30 04:04:11.964  1280  1291 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~rwYZPr8Mtf0iKx8875-Qmg==/com.android.vending-i3ze0_GsYlBi8Nqbr0E9ZQ==/split_config.en.apk' with 1 weak references
12-30 04:04:11.964  1280  1291 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~rwYZPr8Mtf0iKx8875-Qmg==/com.android.vending-i3ze0_GsYlBi8Nqbr0E9ZQ==/split_config.x86_64.apk' with 1 weak references
12-30 04:04:11.964  1280  1291 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~rwYZPr8Mtf0iKx8875-Qmg==/com.android.vending-i3ze0_GsYlBi8Nqbr0E9ZQ==/split_phonesky_data_loader.apk' with 1 weak references
12-30 04:04:11.964  1280  1291 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~rwYZPr8Mtf0iKx8875-Qmg==/com.android.vending-i3ze0_GsYlBi8Nqbr0E9ZQ==/split_phonesky_data_loader.config.x86_64.apk' with 1 weak references
12-30 04:04:11.964  1280  1291 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~rwYZPr8Mtf0iKx8875-Qmg==/com.android.vending-i3ze0_GsYlBi8Nqbr0E9ZQ==/split_phonesky_webrtc_native_lib.apk' with 1 weak references
12-30 04:04:11.964  1280  1291 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~rwYZPr8Mtf0iKx8875-Qmg==/com.android.vending-i3ze0_GsYlBi8Nqbr0E9ZQ==/split_phonesky_webrtc_native_lib.config.x86_64.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 04:04:01.728  1399  1409 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 04:04:02.199  5083  5083 W cell.brawlstars: Entry not found
12-30 04:04:02.200  5083  5083 W cell.brawlstars: Entry not found
12-30 04:04:02.200  5083  5083 W cell.brawlstars: Entry not found
12-30 04:04:02.201  5083  5083 W cell.brawlstars: Entry not found
12-30 04:04:05.243  5083  5102 E Report  : Exiting: 
12-30 04:04:08.039  1399  1409 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 04:04:09.423  5187  5187 W android.vending: Entry not found
12-30 04:04:09.424  5187  5187 W android.vending: Entry not found
12-30 04:04:09.424  5187  5187 W android.vending: Entry not found
12-30 04:04:09.424  5187  5187 W android.vending: Entry not found
12-30 04:04:09.425  5187  5187 W android.vending: Entry not found
12-30 04:04:09.425  5187  5187 W android.vending: Entry not found
12-30 04:04:09.658  5217  5217 W ding:background: Entry not found
12-30 04:04:09.658  5217  5217 W ding:background: Entry not found
12-30 04:04:09.658  5217  5217 W ding:background: Entry not found
12-30 04:04:09.676  5217  5217 W ding:background: Entry not found
12-30 04:04:09.677  5217  5217 W ding:background: Entry not found
12-30 04:04:09.677  5217  5217 W ding:background: Entry not found
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~VejD0Hnj_7lCU2tri6M1Mg==/com.brawldns.app-bTDM5baK0hfVdPU48brOVA==/base.apk=com.brawldns.app
package:/data/app/~~QkXksoFGuM_IPCr-79Mn4w==/com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        80cb309 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 6de593c
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        80cb309 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter deb290e
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        80cb309 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 276ef2f
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 04:04:05.247  5083  5102 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 04:04:05.247  5083  5102 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5083
12-30 04:04:05.247  5083  5102 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007bf4a5f8acb005620cca1ceed30eb47b82ee5008275bec0614a81c01000113000100
12-30 04:04:05.247  5083  5102 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 04:04:05.247  5083  5102 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 04:04:05.247  5083  5102 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 04:04:08.045  1399  1409 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~QkXksoFGuM_IPCr-79Mn4w==/com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==/split_config.mdpi.apk' with 1 weak references
12-30 04:04:08.045  1399  1409 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~QkXksoFGuM_IPCr-79Mn4w==/com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:04:08.141  4705  4711 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~QkXksoFGuM_IPCr-79Mn4w==/com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==/base.apk' with 1 weak references
12-30 04:04:08.142  4705  4711 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~QkXksoFGuM_IPCr-79Mn4w==/com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:04:08.142  4705  4711 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~QkXksoFGuM_IPCr-79Mn4w==/com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==/split_config.en.apk' with 1 weak references
12-30 04:04:08.142  4705  4711 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~QkXksoFGuM_IPCr-79Mn4w==/com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==/split_config.mdpi.apk' with 1 weak references
12-30 04:04:08.142  4705  4711 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~QkXksoFGuM_IPCr-79Mn4w==/com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:04:09.391   978  1001 W ndroid.systemui: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~QkXksoFGuM_IPCr-79Mn4w==/com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==/base.apk' with 2 weak references
12-30 04:04:09.391   978  1001 W ndroid.systemui: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~QkXksoFGuM_IPCr-79Mn4w==/com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==/split_config.arm64_v8a.apk' with 2 weak references
12-30 04:04:09.391   978  1001 W ndroid.systemui: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~QkXksoFGuM_IPCr-79Mn4w==/com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==/split_config.en.apk' with 2 weak references
12-30 04:04:09.391   978  1001 W ndroid.systemui: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~QkXksoFGuM_IPCr-79Mn4w==/com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==/split_config.mdpi.apk' with 2 weak references
12-30 04:04:09.392   978  1001 W ndroid.systemui: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~QkXksoFGuM_IPCr-79Mn4w==/com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==/split_googleplay_asset_pack.apk' with 2 weak references
12-30 04:04:12.546   716   729 I artd    : Dex parent of /data/app/~~QkXksoFGuM_IPCr-79Mn4w==/com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==/base.apk is not writable: Permission denied
12-30 04:04:12.546   716   729 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~QkXksoFGuM_IPCr-79Mn4w==@com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==@base.apk@classes.dex)
12-30 04:04:12.547   716   729 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~QkXksoFGuM_IPCr-79Mn4w==@com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==@base.apk@classes.dex with executable: 0
12-30 04:04:12.547   716   729 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~QkXksoFGuM_IPCr-79Mn4w==@com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~QkXksoFGuM_IPCr-79Mn4w==@com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==@base.apk@classes.vdex does not exist.
12-30 04:04:12.547   716   729 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~QkXksoFGuM_IPCr-79Mn4w==/com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==/oat/x86_64/base.odex)
12-30 04:04:12.547   716   729 I artd    : Loading /data/app/~~QkXksoFGuM_IPCr-79Mn4w==/com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==/oat/x86_64/base.odex with executable: 0
12-30 04:04:12.551   716   729 I artd    : Successfully loaded /data/app/~~QkXksoFGuM_IPCr-79Mn4w==/com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==/oat/x86_64/base.odex with executable: 0
12-30 04:04:12.551   716   729 I artd    : /data/app/~~QkXksoFGuM_IPCr-79Mn4w==/com.supercell.brawlstars-lmmGIYnbzbal1j00t85Cwg==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy filtered/plain did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack method=session files=4
install-create out: Success: created install session [814576327]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{979da4a u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=20
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 04:04:12.863
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10212
        ApplicationExitInfo #0:
          timestamp=2026-12-30 04:04:29.081 pid=5764 realUid=10212 packageUid=10212 definingUid=10212 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 04:04:29.070  5764  5785 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 04:04:29.070  5764  5785 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5764
12-30 04:04:29.070  5764  5785 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007bf4aab84cb005620cca1ceed30eb47b82ee5008275bec0155081c01000113000100
12-30 04:04:29.070  5764  5785 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 04:04:29.070  5764  5785 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 04:04:29.070  5764  5785 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 04:04:29.081  5217  5686 I Finsky:background: [97] DSC::L: Update all listeners for download <11:RUNNING:0%[0%]> in group com.google.android.gms:DjL_54C1SA6uxHtNRkNvHQ
12-30 04:04:29.081  5217  5686 I Finsky:background: [97] DSC::L: Updating listener DownloadServiceManagerListener::vnc@37a9a05 for download
12-30 04:04:29.081  5217  5686 I Finsky:background: [97] DSC::L: Updating listener yng@aff4a5a for download
12-30 04:04:29.081  5217  5686 I Finsky:background: [97] DSC::L: Updating listener DownloadServiceManagerListener::avkg@a0b0414 for download
12-30 04:04:29.081  5217  5686 I Finsky:background: [97] DS: Received onProgress request_id=11
12-30 04:04:29.081  5217  5686 I Finsky:background: [97] RM: receive resource status onProgress download_request_id=11, pkg_id=com.google.android.gms artifact_id=AdsDynamite_installtime.dm reason=auto_update isid=DjL_54C1SA6uxHtNRkNvHQ, status_code=RESOURCE_STATUS_IN_PROGRESS, legacy_status_code=192, size: 0/53252
12-30 04:04:29.081  5217  5686 I Finsky:background: [97] DS::IDC: updateWith: <11:RUNNING:0%[0%]>
12-30 04:04:29.084  5764  5785 I Process : Sending signal. PID: 5764 SIG: 9
12-30 04:04:29.090  5217  5261 I Finsky:background: [55] RM: getStatus resource_request=b87dad79-09f7-476d-9d39-0ec110008ab1 request_id=11 pkg_id=com.google.android.gms artifact_id=AdsDynamite_installtime.dm isid=DjL_54C1SA6uxHtNRkNvHQ
12-30 04:04:29.090  5217  5261 I Finsky:background: [55] DSC: reviveDownload(11)
12-30 04:04:29.091  5217  5261 I Finsky:background: [55] DS: reviveDownload(request_id=11)
12-30 04:04:29.103  5217  5686 I Finsky:background: [97] DSC::L: Update all listeners for download <11:RUNNING:100%[100%]> in group com.google.android.gms:DjL_54C1SA6uxHtNRkNvHQ
12-30 04:04:29.103  5217  5686 I Finsky:background: [97] DSC::L: Updating listener DownloadServiceManagerListener::vnc@37a9a05 for download
--- brawlstars log tail (probe) ---
12-30 04:04:30.348  1235  1248 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~rwYZPr8Mtf0iKx8875-Qmg==/com.android.vending-i3ze0_GsYlBi8Nqbr0E9ZQ==/split_phonesky_data_loader.config.x86_64.apk' with 1 weak references
12-30 04:04:30.348  1235  1248 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~rwYZPr8Mtf0iKx8875-Qmg==/com.android.vending-i3ze0_GsYlBi8Nqbr0E9ZQ==/split_phonesky_webrtc_native_lib.apk' with 1 weak references
12-30 04:04:30.348  1235  1248 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~rwYZPr8Mtf0iKx8875-Qmg==/com.android.vending-i3ze0_GsYlBi8Nqbr0E9ZQ==/split_phonesky_webrtc_native_lib.config.x86_64.apk' with 1 weak references
12-30 04:04:30.348  1235  1248 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/base.apk' with 1 weak references
12-30 04:04:30.348  1235  1248 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:04:30.348  1235  1248 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/split_config.en.apk' with 1 weak references
12-30 04:04:30.348  1235  1248 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/split_config.mdpi.apk' with 1 weak references
12-30 04:04:32.382   716   730 I artd    : Dex parent of /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/base.apk is not writable: Permission denied
12-30 04:04:32.382   716   730 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~aaesaWa7vEyNlDBSGynACw==@com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==@base.apk@classes.dex)
12-30 04:04:32.382   716   730 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~aaesaWa7vEyNlDBSGynACw==@com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==@base.apk@classes.dex with executable: 0
12-30 04:04:32.382   716   730 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~aaesaWa7vEyNlDBSGynACw==@com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~aaesaWa7vEyNlDBSGynACw==@com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==@base.apk@classes.vdex does not exist.
12-30 04:04:32.382   716   730 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/oat/x86_64/base.odex)
12-30 04:04:32.382   716   730 I artd    : Loading /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/oat/x86_64/base.odex with executable: 0
12-30 04:04:32.391   716   730 I artd    : Successfully loaded /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/oat/x86_64/base.odex with executable: 0
12-30 04:04:32.391   716   730 I artd    : /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/oat/x86_64/base.odex is kOatUpToDate with filter verify
12-30 04:04:33.805   983  1006 W ssioncontroller: ApkAssets: Deleting an ApkAssets object '<empty> and /system/framework/framework-res.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 04:04:24.932  5764  5764 W cell.brawlstars: Entry not found
12-30 04:04:24.937  5764  5764 W cell.brawlstars: Entry not found
12-30 04:04:24.938  5764  5764 W cell.brawlstars: Entry not found
12-30 04:04:25.513  1399  1409 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 04:04:29.070  5764  5785 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~VejD0Hnj_7lCU2tri6M1Mg==/com.brawldns.app-bTDM5baK0hfVdPU48brOVA==/base.apk=com.brawldns.app
package:/data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        1176cad com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter dc0a30
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        1176cad com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 4e42be2
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        1176cad com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter d51bb73
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 04:04:29.070  5764  5785 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 04:04:29.070  5764  5785 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5764
12-30 04:04:29.070  5764  5785 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007bf4aab84cb005620cca1ceed30eb47b82ee5008275bec0155081c01000113000100
12-30 04:04:29.070  5764  5785 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 04:04:29.070  5764  5785 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 04:04:29.070  5764  5785 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 04:04:32.382   716   730 I artd    : Dex parent of /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/base.apk is not writable: Permission denied
12-30 04:04:32.382   716   730 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~aaesaWa7vEyNlDBSGynACw==@com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==@base.apk@classes.dex)
12-30 04:04:32.382   716   730 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~aaesaWa7vEyNlDBSGynACw==@com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==@base.apk@classes.dex with executable: 0
12-30 04:04:32.382   716   730 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~aaesaWa7vEyNlDBSGynACw==@com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~aaesaWa7vEyNlDBSGynACw==@com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==@base.apk@classes.vdex does not exist.
12-30 04:04:32.382   716   730 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/oat/x86_64/base.odex)
12-30 04:04:32.382   716   730 I artd    : Loading /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/oat/x86_64/base.odex with executable: 0
12-30 04:04:32.391   716   730 I artd    : Successfully loaded /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/oat/x86_64/base.odex with executable: 0
12-30 04:04:32.391   716   730 I artd    : /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/oat/x86_64/base.odex is kOatUpToDate with filter verify
12-30 04:04:36.645   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/base.apk' with 1 weak references
12-30 04:04:36.651   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:04:36.651   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/split_config.en.apk' with 1 weak references
12-30 04:04:36.651   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/split_config.mdpi.apk' with 1 weak references
12-30 04:04:36.868   716   730 I artd    : Dex parent of /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/base.apk is not writable: Permission denied
12-30 04:04:36.868   716   730 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~aaesaWa7vEyNlDBSGynACw==@com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==@base.apk@classes.dex)
12-30 04:04:36.868   716   730 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~aaesaWa7vEyNlDBSGynACw==@com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==@base.apk@classes.dex with executable: 0
12-30 04:04:36.868   716   730 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~aaesaWa7vEyNlDBSGynACw==@com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~aaesaWa7vEyNlDBSGynACw==@com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==@base.apk@classes.vdex does not exist.
12-30 04:04:36.868   716   730 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/oat/x86_64/base.odex)
12-30 04:04:36.868   716   730 I artd    : Loading /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/oat/x86_64/base.odex with executable: 0
12-30 04:04:36.870   716   730 I artd    : Successfully loaded /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/oat/x86_64/base.odex with executable: 0
12-30 04:04:36.870   716   730 I artd    : /data/app/~~aaesaWa7vEyNlDBSGynACw==/com.supercell.brawlstars-0KejBZC4FJ76v1O2v6-XrQ==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy nopack/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full method=session files=5
install-create out: Success: created install session [1973191475]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~B2Bz94UizOhjn2N_9x9lew==/com.supercell.brawlstars-a9sDkYkZx5az4uRMAdhI2A==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{979da4a u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=17
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 04:04:37.639
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10213
        ApplicationExitInfo #0:
          timestamp=2026-12-30 04:05:12.209 pid=6245 realUid=10213 packageUid=10213 definingUid=10213 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 04:05:12.188  6245  6284 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 04:05:12.188  6245  6284 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6245
12-30 04:05:12.188  6245  6284 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007bf4a978acb005620cca1ceed30eb47b82ee5008275bec0294a81c01000113000100
12-30 04:05:12.188  6245  6284 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 04:05:12.188  6245  6284 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 04:05:12.188  6245  6284 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 04:05:12.191  6469  6513 I GMS_MM_Logger: (REDACTED) Start time: %s
12-30 04:05:12.191  6469  6513 I GMS_MM_Logger: Started.
12-30 04:05:12.191  6469  6469 D BoundBrokerSvc: onBind: Intent { act=com.google.android.gms.droidguard.DroidGuardFastRefreshGmsTaskBoundService.ACTION_TASK_READY dat=chimera-action:/... cmp=com.google.android.gms/.chimera.UnstableInternalBoundBrokerService }
12-30 04:05:12.191  6469  6469 D BoundBrokerSvc: Loading bound service for intent: Intent { act=com.google.android.gms.droidguard.DroidGuardFastRefreshGmsTaskBoundService.ACTION_TASK_READY dat=chimera-action:/... cmp=com.google.android.gms/.chimera.UnstableInternalBoundBrokerService }
12-30 04:05:12.192   571   891 D ConnectivityService: NetReassign [no changes] [c 12] [a 3] [i 7]
12-30 04:05:12.197  6185  6362 W ProviderHelper: Unknown dynamite feature providerinstaller.dynamite
12-30 04:05:12.197  6185  6362 I DynamiteModule: Considering local module com.google.android.gms.providerinstaller.dynamite:1 and remote module com.google.android.gms.providerinstaller.dynamite:0
12-30 04:05:12.197  6185  6362 I DynamiteModule: Selected local version of com.google.android.gms.providerinstaller.dynamite
12-30 04:05:12.202  6185  6319 W NearbySharing: No supported accounts found.
12-30 04:05:12.207   571  6532 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 04:05:12.209   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /system/priv-app/InputDevices/InputDevices.apk' with 1 weak references
12-30 04:05:12.209  6245  6284 I Process : Sending signal. PID: 6245 SIG: 9
12-30 04:05:12.217   571   591 D CompatChangeReporter: Compat change id reported: 296060945; UID 10144; state: ENABLED
--- brawlstars log tail (probe) ---
12-30 04:05:17.140   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_config.en.apk' with 1 weak references
12-30 04:05:17.140   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_config.xxhdpi.apk' with 1 weak references
12-30 04:05:17.140   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/PrebuiltGmail/PrebuiltGmail.apk' with 1 weak references
12-30 04:05:17.140   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Drive/Drive.apk' with 1 weak references
12-30 04:05:17.141   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/CalendarGooglePrebuilt/CalendarGooglePrebuilt.apk' with 1 weak references
12-30 04:05:17.990  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_AdsDynamite_installtime.apk' with 1 weak references
12-30 04:05:17.995  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_CronetDynamite_installtime.apk' with 1 weak references
12-30 04:05:17.995  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_DynamiteLoader_installtime.apk' with 1 weak references
12-30 04:05:17.995  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_DynamiteModulesA_installtime.apk' with 1 weak references
12-30 04:05:17.996  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_DynamiteModulesC_installtime.apk' with 1 weak references
12-30 04:05:17.997  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_GoogleCertificates_installtime.apk' with 1 weak references
12-30 04:05:17.997  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_MapsDynamite_installtime.apk' with 1 weak references
12-30 04:05:17.997  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_MeasurementDynamite_installtime.apk' with 1 weak references
12-30 04:05:17.997  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_all_locale_splits.apk' with 1 weak references
12-30 04:05:17.999  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/PrebuiltBugle/PrebuiltBugle.apk' with 1 weak references
12-30 04:05:18.000  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/PrebuiltGmsCore/PrebuiltGmsCore.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 04:05:10.127  6245  6245 W cell.brawlstars: Entry not found
12-30 04:05:10.128  6245  6245 W cell.brawlstars: Entry not found
12-30 04:05:10.128  6245  6245 W cell.brawlstars: Entry not found
12-30 04:05:10.129  6245  6245 W cell.brawlstars: Entry not found
12-30 04:05:11.240  6330  6330 W android.vending: Entry not found
12-30 04:05:11.243  6330  6330 W android.vending: Entry not found
12-30 04:05:11.243  6330  6330 W android.vending: Entry not found
12-30 04:05:11.245  6330  6330 W android.vending: Entry not found
12-30 04:05:11.246  6330  6330 W android.vending: Entry not found
12-30 04:05:11.247  6330  6330 W android.vending: Entry not found
12-30 04:05:12.187  6245  6284 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~VejD0Hnj_7lCU2tri6M1Mg==/com.brawldns.app-bTDM5baK0hfVdPU48brOVA==/base.apk=com.brawldns.app
package:/data/app/~~B2Bz94UizOhjn2N_9x9lew==/com.supercell.brawlstars-a9sDkYkZx5az4uRMAdhI2A==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        a1d1af3 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 609a9ae
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        a1d1af3 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 78cb3b0
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        a1d1af3 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter fc85229
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 04:05:12.188  6245  6284 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 04:05:12.188  6245  6284 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6245
12-30 04:05:12.188  6245  6284 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007bf4a978acb005620cca1ceed30eb47b82ee5008275bec0294a81c01000113000100
12-30 04:05:12.188  6245  6284 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 04:05:12.188  6245  6284 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 04:05:12.188  6245  6284 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 04:05:14.734  6505  6636 I PlayCore: UID: [10156]  PID: [6505] SplitInstallService : Already connected to the service.
12-30 04:05:14.734  6505  6636 I PlayCore: UID: [10156]  PID: [6505] SplitInstallService : Waiting to bind to the service.
12-30 04:05:14.734  6505  6636 I PlayCore: UID: [10156]  PID: [6505] SplitInstallService : linkToDeath
12-30 04:05:14.968  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~B2Bz94UizOhjn2N_9x9lew==/com.supercell.brawlstars-a9sDkYkZx5az4uRMAdhI2A==/base.apk' with 1 weak references
12-30 04:05:14.970  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~B2Bz94UizOhjn2N_9x9lew==/com.supercell.brawlstars-a9sDkYkZx5az4uRMAdhI2A==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:05:14.970  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~B2Bz94UizOhjn2N_9x9lew==/com.supercell.brawlstars-a9sDkYkZx5az4uRMAdhI2A==/split_config.en.apk' with 1 weak references
12-30 04:05:14.970  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~B2Bz94UizOhjn2N_9x9lew==/com.supercell.brawlstars-a9sDkYkZx5az4uRMAdhI2A==/split_config.mdpi.apk' with 1 weak references
12-30 04:05:14.970  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~B2Bz94UizOhjn2N_9x9lew==/com.supercell.brawlstars-a9sDkYkZx5az4uRMAdhI2A==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:05:15.050  6505  6655 I PlayCore: UID: [10156]  PID: [6505] SplitInstallService : onDeferredInstall
12-30 04:05:15.050  6505  6636 I PlayCore: UID: [10156]  PID: [6505] SplitInstallService : Leaving the connection open for other ongoing calls.
12-30 04:05:15.052  6505  6530 I PlayCore: UID: [10156]  PID: [6505] SplitInstallService : onDeferredInstall
12-30 04:05:15.052  6505  6636 I PlayCore: UID: [10156]  PID: [6505] SplitInstallService : Unbind from service.
12-30 04:05:19.009   716   800 I artd    : Dex parent of /data/app/~~B2Bz94UizOhjn2N_9x9lew==/com.supercell.brawlstars-a9sDkYkZx5az4uRMAdhI2A==/base.apk is not writable: Permission denied
12-30 04:05:19.009   716   800 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~B2Bz94UizOhjn2N_9x9lew==@com.supercell.brawlstars-a9sDkYkZx5az4uRMAdhI2A==@base.apk@classes.dex)
12-30 04:05:19.009   716   800 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~B2Bz94UizOhjn2N_9x9lew==@com.supercell.brawlstars-a9sDkYkZx5az4uRMAdhI2A==@base.apk@classes.dex with executable: 0
12-30 04:05:19.009   716   800 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~B2Bz94UizOhjn2N_9x9lew==@com.supercell.brawlstars-a9sDkYkZx5az4uRMAdhI2A==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~B2Bz94UizOhjn2N_9x9lew==@com.supercell.brawlstars-a9sDkYkZx5az4uRMAdhI2A==@base.apk@classes.vdex does not exist.
12-30 04:05:19.009   716   800 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~B2Bz94UizOhjn2N_9x9lew==/com.supercell.brawlstars-a9sDkYkZx5az4uRMAdhI2A==/oat/x86_64/base.odex)
12-30 04:05:19.009   716   800 I artd    : Loading /data/app/~~B2Bz94UizOhjn2N_9x9lew==/com.supercell.brawlstars-a9sDkYkZx5az4uRMAdhI2A==/oat/x86_64/base.odex with executable: 0
12-30 04:05:19.012   716   800 I artd    : Successfully loaded /data/app/~~B2Bz94UizOhjn2N_9x9lew==/com.supercell.brawlstars-a9sDkYkZx5az4uRMAdhI2A==/oat/x86_64/base.odex with executable: 0
12-30 04:05:19.012   716   800 I artd    : /data/app/~~B2Bz94UizOhjn2N_9x9lew==/com.supercell.brawlstars-a9sDkYkZx5az4uRMAdhI2A==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy full/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
Success
installerPackageName:     installerPackageName=null
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{979da4a u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=23
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 04:05:19.389
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10214
        ApplicationExitInfo #0:
          timestamp=2026-12-30 04:05:37.045 pid=7202 realUid=10214 packageUid=10214 definingUid=10214 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 04:05:37.041  7202  7226 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 04:05:37.041  7202  7226 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7202
12-30 04:05:37.041  7202  7226 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007bf4a8974cb005620cca1ceed30eb47b82ee5008275bec0376081c01000113000100
12-30 04:05:37.041  7202  7226 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 04:05:37.041  7202  7226 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 04:05:37.041  7202  7226 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 04:05:37.045   571  7255 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 04:05:37.051  7202  7226 I Process : Sending signal. PID: 7202 SIG: 9
12-30 04:05:37.088   571  3050 E TaskPersister: File error accessing recents directory (directory doesn't exist?).
12-30 04:05:37.096   571  1713 I ActivityManager: Process com.supercell.brawlstars (pid 7202) has died: fg  TOP 
12-30 04:05:37.097   571  1713 W ActivityTaskManager: ProcessRecord{acc8a8d 7202:com.supercell.brawlstars/u0a214} is removed with pending start ActivityRecord{590e437 u0 com.supercell.brawlstars/.GameApp t12}
12-30 04:05:37.105   978  1043 V WindowManagerShell: Transition requested (#41): android.os.BinderProxy@e99427b TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=12 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=224943 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@fa4f898} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 41 }
12-30 04:05:37.108  1235  1235 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 04:05:37.108   372   372 I Zygote  : Process 7202 exited due to signal 9 (Killed)
12-30 04:05:37.109   571   605 I libprocessgroup: Removed cgroup /sys/fs/cgroup/uid_10214/pid_7202
12-30 04:05:37.113  1235  1235 D NexusLauncherModelDelegate: notifySmartspaceEvent: SmartspaceTargetEvent{mSmartspaceTarget=null, mSmartspaceActionId='null', mEventType=6}
12-30 04:05:37.141   571   592 D DisplayManagerService: Drop pending events for gone uid 10214
12-30 04:05:37.143   571   891 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET, states=14
12-30 04:05:37.143   571   891 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET6, states=14
--- brawlstars log tail (probe) ---
12-30 04:05:37.994   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/CalendarGooglePrebuilt/CalendarGooglePrebuilt.apk' with 1 weak references
12-30 04:05:37.994   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/base.apk' with 1 weak references
12-30 04:05:37.994   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:05:37.994   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/split_config.en.apk' with 1 weak references
12-30 04:05:37.994   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/split_config.mdpi.apk' with 1 weak references
12-30 04:05:37.994   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:05:38.709  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_AdsDynamite_installtime.apk' with 1 weak references
12-30 04:05:38.709  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_CronetDynamite_installtime.apk' with 1 weak references
12-30 04:05:38.709  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_DynamiteLoader_installtime.apk' with 1 weak references
12-30 04:05:38.709  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_DynamiteModulesA_installtime.apk' with 1 weak references
12-30 04:05:38.709  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_DynamiteModulesC_installtime.apk' with 1 weak references
12-30 04:05:38.709  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_GoogleCertificates_installtime.apk' with 1 weak references
12-30 04:05:38.709  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_MapsDynamite_installtime.apk' with 1 weak references
12-30 04:05:38.710  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_MeasurementDynamite_installtime.apk' with 1 weak references
12-30 04:05:38.710  6185  6193 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/split_all_locale_splits.apk' with 1 weak references
12-30 04:05:39.740   571  2589 W ActivityManager: Scheduling restart of crashed service com.google.android.gms/.play.integrity.api.service.IntegrityApiPersistentService in 220999ms for start-requested
--- translation/abort lines (probe) ---
12-30 04:05:34.939  7202  7202 W cell.brawlstars: Entry not found
12-30 04:05:34.940  7202  7202 W cell.brawlstars: Entry not found
12-30 04:05:34.940  7202  7202 W cell.brawlstars: Entry not found
12-30 04:05:34.988  7202  7202 W cell.brawlstars: Entry not found
12-30 04:05:36.240  6327  6345 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 04:05:37.040  7202  7226 E Report  : Exiting: 
12-30 04:05:38.814  6185  7210 F libc    : Fatal signal 11 (SIGSEGV), code 1 (SEGV_MAPERR), fault addr 0x4b5ae008 in tid 7210 (lowpool[20]), pid 6185 (gle.android.gms)
--- tombstones (probe) ---
total 1600
-rw-rw-r-- 1 tombstoned system 960906 2026-12-30 04:05 tombstone_00
-rw-rw-r-- 1 tombstoned system 664468 2026-12-30 04:05 tombstone_00.pb
--- package splits/installer (probe) ---
package:/data/app/~~VejD0Hnj_7lCU2tri6M1Mg==/com.brawldns.app-bTDM5baK0hfVdPU48brOVA==/base.apk=com.brawldns.app
package:/data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        845db96 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 5e890ed
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        845db96 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter aaa6317
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        845db96 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter f876304
--- external data (probe) ---
--- crash buffer (probe) ---
12-30 04:05:39.627  7263  7263 F DEBUG   :       #19 pc 00000000004cd862  /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/base.apk (aihc.a+102)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #20 pc 0000000000209808  /apex/com.android.art/lib64/libart.so (nterp_helper+3736) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #21 pc 00000000004cd516  /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/base.apk (aihc.x+214)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #22 pc 0000000000209808  /apex/com.android.art/lib64/libart.so (nterp_helper+3736) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #23 pc 00000000004cd354  /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/base.apk (aihc.h+0)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #24 pc 000000000020acfd  /apex/com.android.art/lib64/libart.so (nterp_helper+9101) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #25 pc 0000000000554d9e  /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/base.apk (bntn.d+6)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #26 pc 0000000000209808  /apex/com.android.art/lib64/libart.so (nterp_helper+3736) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #27 pc 0000000000553dd4  /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/base.apk (bnsz.i+56)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #28 pc 0000000000209808  /apex/com.android.art/lib64/libart.so (nterp_helper+3736) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #29 pc 00000000002a12ea  /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/base.apk (bnsw.a+38)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #30 pc 0000000000209808  /apex/com.android.art/lib64/libart.so (nterp_helper+3736) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #31 pc 00000000002a1060  /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/base.apk (bnsu.a+0)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #32 pc 000000000020a565  /apex/com.android.art/lib64/libart.so (nterp_helper+7157) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #33 pc 000000000053b892  /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/base.apk (horc.h+102)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #34 pc 0000000000209fbe  /apex/com.android.art/lib64/libart.so (nterp_helper+5710) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #35 pc 000000000044b6b2  /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/base.apk (hoqy.run+3582)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #36 pc 00000000006344f5  /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/oat/x86_64/base.odex (bvrm.d+277)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #37 pc 0000000000633d30  /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/oat/x86_64/base.odex (bvrm.c+80)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #38 pc 0000000000635b13  /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/oat/x86_64/base.odex (bvrm.run+4451)
12-30 04:05:39.627  7263  7263 F DEBUG   :       #39 pc 000000000028a1c1  /system/framework/x86_64/boot.oat (java.util.concurrent.ThreadPoolExecutor.runWorker+769) (BuildId: 68b5d9df423be4ebd4a6c38087fc90e635afb135)
12-30 04:05:39.628  7263  7263 F DEBUG   :       #40 pc 000000000028795b  /system/framework/x86_64/boot.oat (java.util.concurrent.ThreadPoolExecutor$Worker.run+59) (BuildId: 68b5d9df423be4ebd4a6c38087fc90e635afb135)
12-30 04:05:39.628  7263  7263 F DEBUG   :       #41 pc 0000000000641a60  /data/app/~~BUGBvzP50KgoE6S0Ucj2Xg==/com.google.android.gms-JF8uriImsq52o8b8Y2G1Nw==/oat/x86_64/base.odex (bvxq.run+80)
12-30 04:05:39.628  7263  7263 F DEBUG   :       #42 pc 000000000015c3ba  /system/framework/x86_64/boot.oat (java.lang.Thread.run+74) (BuildId: 68b5d9df423be4ebd4a6c38087fc90e635afb135)
12-30 04:05:39.628  7263  7263 F DEBUG   :       #43 pc 0000000000212154  /apex/com.android.art/lib64/libart.so (art_quick_invoke_stub+756) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 04:05:39.628  7263  7263 F DEBUG   :       #44 pc 0000000000474bf5  /apex/com.android.art/lib64/libart.so (art::ArtMethod::Invoke(art::Thread*, unsigned int*, unsigned int, art::JValue*, char const*)+181) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 04:05:39.628  7263  7263 F DEBUG   :       #45 pc 00000000008c5cc3  /apex/com.android.art/lib64/libart.so (art::Thread::CreateCallback(void*)+1427) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 04:05:39.628  7263  7263 F DEBUG   :       #46 pc 00000000008c5725  /apex/com.android.art/lib64/libart.so (art::Thread::CreateCallbackWithUffdGc(void*)+5) (BuildId: 62338b1c62e3991543c9b8b8bae2b361)
12-30 04:05:39.628  7263  7263 F DEBUG   :       #47 pc 000000000006d62a  /apex/com.android.runtime/lib64/bionic/libc.so (__pthread_start(void*)+58) (BuildId: eb58b4d427279994f00c0e1818477e4f)
12-30 04:05:39.628  7263  7263 F DEBUG   :       #48 pc 0000000000060348  /apex/com.android.runtime/lib64/bionic/libc.so (__start_thread+56) (BuildId: eb58b4d427279994f00c0e1818477e4f)
--- playcore/finsky/supercell lines (probe) ---
12-30 04:05:37.185   571   673 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 241223437)
12-30 04:05:37.424   571   591 V WindowManager: Sent Transition (#41) createdAt=12-30 04:05:37.103 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=12 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=224943 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{c93fcc0 Task{dc41da4 #12 type=standard A=10214:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 41 }
12-30 04:05:37.424   571   591 V WindowManager:         {WCT{RemoteToken{c93fcc0 Task{dc41da4 #12 type=standard A=10214:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=12)/@0x8a377ea sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 04:05:37.667   571  1974 W InputManager-JNI: Input channel object 'ceb2fff Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 04:05:37.994   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/base.apk' with 1 weak references
12-30 04:05:37.994   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:05:37.994   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/split_config.en.apk' with 1 weak references
12-30 04:05:37.994   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/split_config.mdpi.apk' with 1 weak references
12-30 04:05:37.994   571   586 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:05:39.740   571  2589 W ActivityManager: Scheduling restart of crashed service com.google.android.gms/.play.integrity.api.service.IntegrityApiPersistentService in 220999ms for start-requested
12-30 04:05:41.295  7272  7338 I PlayCore: UID: [10144]  PID: [7272] SplitInstallListenerRegistry : registerListener
12-30 04:05:41.297  7272  7338 I PlayCore: UID: [10144]  PID: [7272] SplitInstallListenerRegistry : registerListener
12-30 04:05:43.455   716   729 I artd    : Dex parent of /data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/base.apk is not writable: Permission denied
12-30 04:05:43.455   716   729 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~mHl8K-0Xf3RmyDB48UDKWw==@com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==@base.apk@classes.dex)
12-30 04:05:43.455   716   729 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~mHl8K-0Xf3RmyDB48UDKWw==@com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==@base.apk@classes.dex with executable: 0
12-30 04:05:43.455   716   729 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~mHl8K-0Xf3RmyDB48UDKWw==@com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~mHl8K-0Xf3RmyDB48UDKWw==@com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==@base.apk@classes.vdex does not exist.
12-30 04:05:43.455   716   729 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/oat/x86_64/base.odex)
12-30 04:05:43.455   716   729 I artd    : Loading /data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/oat/x86_64/base.odex with executable: 0
12-30 04:05:43.457   716   729 I artd    : Successfully loaded /data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/oat/x86_64/base.odex with executable: 0
12-30 04:05:43.457   716   729 I artd    : /data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> game install strategy used: none
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
game version:     versionName=56.250
game paths: package:/data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/base.apk package:/data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/split_config.arm64_v8a.apk package:/data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/split_config.en.apk package:/data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/split_config.mdpi.apk package:/data/app/~~mHl8K-0Xf3RmyDB48UDKWw==/com.supercell.brawlstars-rqds2aimdNHZP2QCLpNUZg==/split_googleplay_asset_pack.apk 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)

---
## Run 52677294310 (Linux/X64) — 2026-12-30T04:32:17Z — sha e9ee709
=== host-side system image build.prop patch (v13) ===
debugfs=/usr/sbin/debugfs
sdkmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/sdkmanager
yes: standard output: Broken pipe
Loading package information...                                                  Loading local repository...                                                     [                                       ] 3% Loading local repository...        [                                       ] 3% Fetch remote repository...         [=                                      ] 3% Fetch remote repository...         [=                                      ] 4% Fetch remote repository...         [=                                      ] 5% Fetch remote repository...         [==                                     ] 5% Fetch remote repository...         [==                                     ] 6% Fetch remote repository...         [==                                     ] 7% Fetch remote repository...         [==                                     ] 7% Computing updates...               [===                                    ] 8% Computing updates...               [===                                    ] 10% Computing updates...              [===                                    ] 10% Installing Android Emulator       [===                                    ] 10% Downloading emulator-linux_x64-169[====                                   ] 10% Downloading emulator-linux_x64-169[====                                   ] 11% Downloading emulator-linux_x64-169[====                                   ] 12% Downloading emulator-linux_x64-169[=====                                  ] 13% Downloading emulator-linux_x64-169[=====                                  ] 14% Downloading emulator-linux_x64-169[=====                                  ] 15% Downloading emulator-linux_x64-169[======                                 ] 15% Downloading emulator-linux_x64-169[======                                 ] 16% Downloading emulator-linux_x64-169[======                                 ] 17% Downloading emulator-linux_x64-169[=======                                ] 18% Downloading emulator-linux_x64-169[=======                                ] 19% Downloading emulator-linux_x64-169[=======                                ] 20% Downloading emulator-linux_x64-169[========                               ] 20% Downloading emulator-linux_x64-169[========                               ] 21% Downloading emulator-linux_x64-169[========                               ] 21% Unzipping...                      [========                               ] 21% Unzipping... emulator/            [========                               ] 21% Unzipping... emulator/resources/  [========                               ] 21% Unzipping... emulator/qsn         [========                               ] 21% Unzipping... emulator/emulator    [========                               ] 21% Unzipping... emulator/netsimd     [========                               ] 22% Unzipping... emulator/netsimd     [========                               ] 22% Unzipping... emulator/bin64/      [========                               ] 22% Unzipping... emulator/qemu/       [========                               ] 22% Unzipping... emulator/NOTICE.txt  [========                               ] 22% Unzipping... emulator/crashpad_han[========                               ] 22% Unzipping... emulator/source.prope[========                               ] 22% Unzipping... emulator/nimble_bridg[========                               ] 22% Unzipping... emulator/LICENSE     [========                               ] 22% Unzipping... emulator/lib/        [========                               ] 22% Unzipping... emulator/qemu-img    [========                               ] 22% Unzipping... emulator/include/    [========                               ] 22% Unzipping... emulator/NOTICE.csv  [========                               ] 22% Unzipping... emulator/lib64/      [========                               ] 22% Unzipping... emulator/emulator-che[========                               ] 22% Unzipping... emulator/crashreport [========                               ] 22% Unzipping... emulator/mksdcard    [========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/ma[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/sk[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/ma[========                               ] 22% Unzipping... emulator/resources/po[========                               ] 22% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/resources/sk[=========                              ] 23% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/bin64/e2fsck[=========                              ] 23% Unzipping... emulator/bin64/fsck.e[=========                              ] 23% Unzipping... emulator/bin64/tune2f[=========                              ] 23% Unzipping... emulator/bin64/resize[=========                              ] 23% Unzipping... emulator/bin64/mkfs.e[=========                              ] 23% Unzipping... emulator/qemu/linux-x[=========                              ] 24% Unzipping... emulator/qemu/linux-x[=========                              ] 25% Unzipping... emulator/qemu/linux-x[==========                             ] 25% Unzipping... emulator/qemu/linux-x[==========                             ] 26% Unzipping... emulator/qemu/linux-x[==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/rtc_serv[==========                             ] 26% Unzipping... emulator/lib/advanced[==========                             ] 26% Unzipping... emulator/lib/cmake/  [==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/control_[==========                             ] 26% Unzipping... emulator/lib/emulated[==========                             ] 26% Unzipping... emulator/lib/rtc_serv[==========                             ] 26% Unzipping... emulator/lib/emu-orig[==========                             ] 26% Unzipping... emulator/lib/hardware[==========                             ] 26% Unzipping... emulator/lib/pkgconfi[==========                             ] 26% Unzipping... emulator/lib/pc-bios/[==========                             ] 26% Unzipping... emulator/lib/snapshot[==========                             ] 26% Unzipping... emulator/lib/adb_serv[==========                             ] 26% Unzipping... emulator/lib/hostapd.[==========                             ] 26% Unzipping... emulator/lib/grpc_end[==========                             ] 26% Unzipping... emulator/lib/ca-bundl[==========                             ] 26% Unzipping... emulator/lib/ui_contr[==========                             ] 26% Unzipping... emulator/lib/snapshot[==========                             ] 26% Unzipping... emulator/lib/ice_conf[==========                             ] 26% Unzipping... emulator/lib/libflatb[==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/waterfal[==========                             ] 26% Unzipping... emulator/lib/emulated[==========                             ] 26% Unzipping... emulator/lib/cmake/fl[==========                             ] 26% Unzipping... emulator/lib/pkgconfi[==========                             ] 26% Unzipping... emulator/lib/pc-bios/[==========                             ] 26% Unzipping... emulator/include/flat[==========                             ] 26% Unzipping... emulator/lib64/libgli[==========                             ] 26% Unzipping... emulator/lib64/libpro[==========                             ] 26% Unzipping... emulator/lib64/qt/   [==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libgfx[==========                             ] 26% Unzipping... emulator/lib64/gles_l[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/vulkan[==========                             ] 26% Unzipping... emulator/lib64/gles_s[==========                             ] 26% Unzipping... emulator/lib64/libemu[==========                             ] 26% Unzipping... emulator/lib64/libpro[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libtcm[==========                             ] 26% Unzipping... emulator/lib64/libima[==========                             ] 26% Unzipping... emulator/lib64/libc++[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libabs[==========                             ] 26% Unzipping... emulator/lib64/gles_a[==========                             ] 26% Unzipping... emulator/lib64/libsha[==========                             ] 26% Unzipping... emulator/lib64/libc++[==========                             ] 26% Unzipping... emulator/lib64/qt/res[==========                             ] 26% Unzipping... emulator/lib64/qt/lib[==========                             ] 26% Unzipping... emulator/lib64/qt/tra[==========                             ] 26% Unzipping... emulator/lib64/qt/plu[==========                             ] 26% Unzipping... emulator/lib64/qt/res[==========                             ] 27% Unzipping... emulator/lib64/qt/res[==========                             ] 27% Unzipping... emulator/lib64/qt/lib[===========                            ] 28% Unzipping... emulator/lib64/qt/lib[===========                            ] 29% Unzipping... emulator/lib64/qt/lib[===========                            ] 30% Unzipping... emulator/lib64/qt/lib[============                           ] 30% Unzipping... emulator/lib64/qt/lib[============                           ] 30% Unzipping... emulator/lib64/qt/tra[============                           ] 30% Unzipping... emulator/lib64/qt/plu[============                           ] 30% Unzipping... emulator/lib64/gles_l[============                           ] 31% Unzipping... emulator/lib64/gles_l[============                           ] 31% Unzipping... emulator/lib64/vulkan[============                           ] 32% Unzipping... emulator/lib64/vulkan[============                           ] 32% Unzipping... emulator/lib64/gles_s[============                           ] 32% Unzipping... emulator/lib64/gles_a[=============                          ] 33% Unzipping... emulator/lib64/gles_a[=====================                  ] 55% Unzipping... emulator/lib64/gles_a[=====================                  ] 55% Installing Google Play Intel x86_6[=====================                  ] 55% Downloading x86_64-35_r09.zip... e[======================                 ] 55% Downloading x86_64-35_r09.zip... e[======================                 ] 56% Downloading x86_64-35_r09.zip... e[======================                 ] 57% Downloading x86_64-35_r09.zip... e[=======================                ] 58% Downloading x86_64-35_r09.zip... e[=======================                ] 59% Downloading x86_64-35_r09.zip... e[=======================                ] 60% Downloading x86_64-35_r09.zip... e[========================               ] 60% Downloading x86_64-35_r09.zip... e[========================               ] 61% Downloading x86_64-35_r09.zip... e[========================               ] 62% Downloading x86_64-35_r09.zip... e[=========================              ] 63% Downloading x86_64-35_r09.zip... e[=========================              ] 64% Downloading x86_64-35_r09.zip... e[=========================              ] 65% Downloading x86_64-35_r09.zip... e[==========================             ] 65% Downloading x86_64-35_r09.zip... e[==========================             ] 66% Downloading x86_64-35_r09.zip... e[==========================             ] 66% Unzipping... emulator/lib64/gles_a[==========================             ] 66% Unzipping... x86_64/NOTICE.txt    [==========================             ] 66% Unzipping... x86_64/VerifiedBootPa[==========================             ] 66% Unzipping... x86_64/advancedFeatur[==========================             ] 66% Unzipping... x86_64/build.prop    [==========================             ] 66% Unzipping... x86_64/data/         [==========================             ] 66% Unzipping... x86_64/data/empty_dat[==========================             ] 66% Unzipping... x86_64/data/misc/    [==========================             ] 66% Unzipping... x86_64/data/misc/emul[==========================             ] 66% Unzipping... x86_64/data/misc/apns[==========================             ] 66% Unzipping... x86_64/data/misc/Gold[==========================             ] 66% Unzipping... x86_64/data/misc/pixe[==========================             ] 66% Unzipping... x86_64/data/misc/mode[==========================             ] 66% Unzipping... x86_64/data/misc/pixe[==========================             ] 66% Unzipping... x86_64/data/local.pro[==========================             ] 66% Unzipping... x86_64/encryptionkey.[==========================             ] 66% Unzipping... x86_64/kernel-ranchu [==========================             ] 66% Unzipping... x86_64/kernel_cmdline[==========================             ] 66% Unzipping... x86_64/ramdisk.img   [==========================             ] 66% Unzipping... x86_64/source.propert[==========================             ] 66% Unzipping... x86_64/system.img    [==========================             ] 67% Unzipping... x86_64/system.img    [===========================            ] 68% Unzipping... x86_64/system.img    [===========================            ] 69% Unzipping... x86_64/system.img    [===========================            ] 70% Unzipping... x86_64/system.img    [============================           ] 70% Unzipping... x86_64/system.img    [============================           ] 71% Unzipping... x86_64/system.img    [============================           ] 72% Unzipping... x86_64/system.img    [=============================          ] 73% Unzipping... x86_64/system.img    [=============================          ] 74% Unzipping... x86_64/system.img    [=============================          ] 75% Unzipping... x86_64/system.img    [==============================         ] 75% Unzipping... x86_64/system.img    [==============================         ] 76% Unzipping... x86_64/system.img    [==============================         ] 77% Unzipping... x86_64/system.img    [==============================         ] 77% Unzipping... x86_64/vendor.img    [==============================         ] 78% Unzipping... x86_64/vendor.img    [=======================================] 100% Unzipping... x86_64/vendor.img   

IMG_DIR=/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64
total 2213052
drwxr-xr-x 3 runner runner       4096 Dec 30 04:21 .
drwxr-xr-x 3 runner runner       4096 Dec 30 04:21 ..
-rw-r--r-- 1 runner runner   20019141 Dec 30 04:21 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 04:21 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 30 04:21 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 30 04:21 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 04:21 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 04:21 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 30 04:21 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 04:21 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 30 04:21 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 30 04:21 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 30 04:21 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 30 04:21 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 30 04:21 vendor.img
Selecting previously unselected package erofs-utils.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 214874 files and directories currently installed.)
Preparing to unpack .../erofs-utils_1.9.1-1_amd64v3.deb ...
Unpacking erofs-utils (1.9.1-1) ...
Setting up erofs-utils (1.9.1-1) ...
Processing triggers for man-db (2.13.1-1build1) ...
Not building database; man-db/auto-update is not 'true'.

Running kernel seems to be up-to-date.

Restarting services...

Service restarts being deferred:
 systemctl restart hosted-compute-agent.service

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
file types:
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/system.img: DOS/MBR boot sector; partition 1 : ID=0xee, start-CHS (0x0,0,2), end-CHS (0x15,248,51), startsector 1, 4208639 sectors, extended partition table (last)
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/vendor.img: DOS/MBR boot sector; partition 1 : ID=0xee, start-CHS (0x0,0,2), end-CHS (0x6,62,56), startsector 1, 100351 sectors, extended partition table (last)
dump.erofs (erofs-utils) 1.9
mkfs.erofs (erofs-utils) 1.9
available compressors: lz4, lz4hc, lzma, deflate, libdeflate, zstd
extracting system.img ...
dump.erofs: unrecognized option '--extract-to=/tmp/ero_src_system'
Try 'dump.erofs --help' for more information.
extract system rc=234 files=0
repacking system.img ...
mkfs.erofs 1.9
Processing / ...
Build completed.

------
Filesystem UUID: cddcd923-13e8-4f5a-8111-32dda3868c6a
Filesystem total blocks: 1 (of 4096-byte blocks)
Filesystem total inodes: 1
Filesystem total metadata blocks: 1
Filesystem total deduplicated bytes (of source files): 0
repacked system.img OK size=4096
extracting vendor.img ...
dump.erofs: unrecognized option '--extract-to=/tmp/ero_src_vendor'
Try 'dump.erofs --help' for more information.
extract vendor rc=234 files=0
repacking vendor.img ...
mkfs.erofs 1.9
Processing / ...
Build completed.

------
Filesystem UUID: 39514a4d-6b08-4bc4-8ff3-b3e409ae5993
Filesystem total blocks: 1 (of 4096-byte blocks)
Filesystem total inodes: 1
Filesystem total metadata blocks: 1
Filesystem total deduplicated bytes (of source files): 0
repacked vendor.img OK size=4096
host build.prop after patch:
ro.system.build.fingerprint=google/pixel_6/pixel_6:13/TQ3A.230805.001/10316587:user/release-keys
ro.build.version.preview_sdk_fingerprint=REL
# ro.build.product is obsolete; use ro.product.device
build.prop host patch done

---
## Run 52680041640 (Linux/X64) — 2026-12-30T04:46:45Z — sha cd70d51
=== host-side GPT partition build.prop patch (v17) ===
debugfs=/usr/sbin/debugfs dump_erofs=MISSING mkfs_erofs=MISSING
/home/runner/work/_temp/e1cf6e84-1f63-4d25-8e82-45549f7db0d1.sh: line 6: dump.erofs: command not found
Selecting previously unselected package erofs-utils.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 214874 files and directories currently installed.)
Preparing to unpack .../erofs-utils_1.9.1-1_amd64v3.deb ...
Unpacking erofs-utils (1.9.1-1) ...
Setting up erofs-utils (1.9.1-1) ...
Processing triggers for man-db (2.13.1-1build1) ...
Not building database; man-db/auto-update is not 'true'.

Running kernel seems to be up-to-date.

Restarting services...

Service restarts being deferred:
 systemctl restart hosted-compute-agent.service

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
total 2213052
drwxr-xr-x 3 runner runner       4096 Dec 30 04:43 .
drwxr-xr-x 3 runner runner       4096 Dec 30 04:43 ..
-rw-r--r-- 1 runner runner   20019141 Dec 30 04:42 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 04:42 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 30 04:42 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 30 04:42 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 04:42 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 04:42 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 30 04:42 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 04:42 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 30 04:43 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 30 04:42 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 30 04:42 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 30 04:43 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 30 04:43 vendor.img
--- partition manifest ---
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/vendor.img	2048	49283072	/tmp/part_vendor.img_vendor.img	vendor
part vendor fs: EROFS filesystem, compat: SB_CHKSUM MTIME, blocksize=12, exslots=0, uuid=85F2141A-FC7D-835C-A87D-BAB510F4F30E, incompat: LZ4_0PADDING BIG_PCLUSTER
Try 'dump.erofs --help' for more information.
dump.erofs: invalid option -- '='
Try 'dump.erofs --help' for more information.
erofs extract vendor files=0
erofs repack SKIPPED for vendor (extract incomplete)
wrote back vendor into /usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/vendor.img at sector 2048 newsize=49283072 max=49283072
host build.prop after patch:
ro.system.build.fingerprint=google/pixel_6/pixel_6:13/TQ3A.230805.001/10316587:user/release-keys
ro.build.version.preview_sdk_fingerprint=REL
# ro.build.product is obsolete; use ro.product.device
GPT build.prop patch done
GAME_TEST_SCRIPT v7 (session install with Play installer + deep qo.G death capture) host_date=2026-12-30T04:44:03Z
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
[ro.boot.qemu.adb.pubkey]: [QAAAAC1yOalbUkrVzP3s/t3miEnoG5FXI4JSABoUy2dn0CHA3uhyPsmrX2lcbrcrft1vHhp5MSrNdiAvPKT51CJEByLUr4zLbePLGYgOExJBy4vawWTnpXdFBrA72fLLSw/juRgFOfo7BEN/a2o9EfyEQX508RBDiFsmZuS6mz+k1ZrX8jx/PJ99zt9Obm1951z0+5/CEidAUfExJyyqKGRRkemHZ41Wala+UiY7hgkHMKlC2JeYj0RJCib1wEzob0Oxfnyyz5AOF9MdAw/kXRNf6dTTU/fOUMhITDwn7kVIZj0ppPbuSr0upVt9UwZjUFtDTOTxa+kCJfFovG01srHCt3TNK8qzOPzI9k4CPoMTipUDQpKtIBgIkd5vjv+EHPNZj3niKOw45vQIT8FxiAq/cDrwLvVIZjdxxdg2+jMLf6P2euGieAEz6fFI3XHydYz+oS/s+FFNjNLdIQMA8+wZsEc9+/3JUfcXukATBpTpSqc33ghmSscNYh8P3eKXO6KqjQSkZvtJWH4gkyo6ssEG0iWKgY9YRk2HkigwDb5LZm/IxcMGWIz1y8AgH9AnZOT5o+Na5mfRUF6PQACY3l1f7AJb8+GvAEvxhEQ6lTzUvlQmS2cJ+yXuQ5CcPAbsppgszShEpcDYFDGSEi8UNjEh1ISAG8ABEwGoQtB754yvgjmFldLYLwEAAQA= runner@unknown]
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
[ro.boot.qemu.adb.pubkey]: [QAAAAC1yOalbUkrVzP3s/t3miEnoG5FXI4JSABoUy2dn0CHA3uhyPsmrX2lcbrcrft1vHhp5MSrNdiAvPKT51CJEByLUr4zLbePLGYgOExJBy4vawWTnpXdFBrA72fLLSw/juRgFOfo7BEN/a2o9EfyEQX508RBDiFsmZuS6mz+k1ZrX8jx/PJ99zt9Obm1951z0+5/CEidAUfExJyyqKGRRkemHZ41Wala+UiY7hgkHMKlC2JeYj0RJCib1wEzob0Oxfnyyz5AOF9MdAw/kXRNf6dTTU/fOUMhITDwn7kVIZj0ppPbuSr0upVt9UwZjUFtDTOTxa+kCJfFovG01srHCt3TNK8qzOPzI9k4CPoMTipUDQpKtIBgIkd5vjv+EHPNZj3niKOw45vQIT8FxiAq/cDrwLvVIZjdxxdg2+jMLf6P2euGieAEz6fFI3XHydYz+oS/s+FFNjNLdIQMA8+wZsEc9+/3JUfcXukATBpTpSqc33ghmSscNYh8P3eKXO6KqjQSkZvtJWH4gkyo6ssEG0iWKgY9YRk2HkigwDb5LZm/IxcMGWIz1y8AgH9AnZOT5o+Na5mfRUF6PQACY3l1f7AJb8+GvAEvxhEQ6lTzUvlQmS2cJ+yXuQ5CcPAbsppgszShEpcDYFDGSEi8UNjEh1ISAG8ABEwGoQtB754yvgjmFldLYLwEAAQA= runner@unknown]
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
install-create out: Success: created install session [1523233778]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{5427d68 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=19
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10210
        ApplicationExitInfo #0:
          timestamp=2026-12-30 04:45:08.108 pid=4703 realUid=10210 packageUid=10210 definingUid=10210 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 04:45:08.106  4703  4718 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 04:45:08.106  4703  4718 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4703
12-30 04:45:08.106  4703  4718 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007c25ab17bcb005620cca1ceed30eb47b82ee5008275becda79981c01000113000100
12-30 04:45:08.106  4703  4718 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 04:45:08.106  4703  4718 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 04:45:08.106  4703  4718 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 04:45:08.110   567  4732 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 04:45:08.110  4703  4718 I Process : Sending signal. PID: 4703 SIG: 9
12-30 04:45:08.121  1261  4707 W PlatformConfigurator: Update for unknown DeviceConfig package com.google.android.gms.telephonyspam [CONTEXT service_id=204 ]
12-30 04:45:08.121  1261  4707 W PlatformConfigurator: daaf: No package exists for config package: com.google.android.gms.telephonyspam
12-30 04:45:08.121  1261  4707 W PlatformConfigurator: 	at com.google.android.gms.platformconfigurator.PhenotypeConfigurationUpdateListener.b(:com.google.android.gms@242335041@24.23.35 (190800-646585959):233)
12-30 04:45:08.121  1261  4707 W PlatformConfigurator: 	at com.google.android.gms.platformconfigurator.PhenotypeConfigurationUpdateListener.a(:com.google.android.gms@242335041@24.23.35 (190800-646585959):29)
12-30 04:45:08.121  1261  4707 W PlatformConfigurator: 	at com.google.android.gms.platformconfigurator.PhenotypeConfigurationUpdateListener.onHandleIntent(:com.google.android.gms@242335041@24.23.35 (190800-646585959):207)
12-30 04:45:08.121  1261  4707 W PlatformConfigurator: 	at com.google.android.chimera.IntentOperation.onHandleIntent(:com.google.android.gms@242335041@24.23.35 (190800-646585959):2)
12-30 04:45:08.121  1261  4707 W PlatformConfigurator: 	at ajom.onHandleIntent(:com.google.android.gms@242335041@24.23.35 (190800-646585959):8)
12-30 04:45:08.121  1261  4707 W PlatformConfigurator: 	at pkf.run(:com.google.android.gms@242335041@24.23.35 (190800-646585959):70)
12-30 04:45:08.121  1261  4707 W PlatformConfigurator: 	at pke.run(:com.google.android.gms@242335041@24.23.35 (190800-646585959):152)
12-30 04:45:08.121  1261  4707 W PlatformConfigurator: 	at emsz.run(:com.google.android.gms@242335041@24.23.35 (190800-646585959):21)
12-30 04:45:08.121  1261  4707 W PlatformConfigurator: 	at java.util.concurrent.ThreadPoolExecutor.runWorker(ThreadPoolExecutor.java:1145)
--- brawlstars log tail (probe) ---
12-30 04:45:14.716  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /system_ext/priv-app/SettingsGoogle/SettingsGoogle.apk' with 1 weak references
12-30 04:45:14.716  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '/product/overlay/SettingsGoogle__sdk_gphone64_x86_64__auto_generated_rro_product.apk' with 1 weak references
12-30 04:45:14.716  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/PrebuiltBugle/PrebuiltBugle.apk' with 1 weak references
12-30 04:45:14.716  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/Phonesky/Phonesky.apk' with 1 weak references
12-30 04:45:14.777  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/base.apk' with 1 weak references
12-30 04:45:14.795  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:45:14.796  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/split_config.en.apk' with 1 weak references
12-30 04:45:14.796  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/split_config.mdpi.apk' with 1 weak references
12-30 04:45:14.796  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:45:14.803  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~zdmhLYzASHS2G4cn5vmFbg==/com.android.vending-bQhDs2DIhHwk6AHu8vZU5w==/base.apk' with 1 weak references
12-30 04:45:14.804  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~zdmhLYzASHS2G4cn5vmFbg==/com.android.vending-bQhDs2DIhHwk6AHu8vZU5w==/split_config.en.apk' with 1 weak references
12-30 04:45:14.804  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~zdmhLYzASHS2G4cn5vmFbg==/com.android.vending-bQhDs2DIhHwk6AHu8vZU5w==/split_config.x86_64.apk' with 1 weak references
12-30 04:45:14.804  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~zdmhLYzASHS2G4cn5vmFbg==/com.android.vending-bQhDs2DIhHwk6AHu8vZU5w==/split_phonesky_data_loader.apk' with 1 weak references
12-30 04:45:14.804  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~zdmhLYzASHS2G4cn5vmFbg==/com.android.vending-bQhDs2DIhHwk6AHu8vZU5w==/split_phonesky_data_loader.config.x86_64.apk' with 1 weak references
12-30 04:45:14.804  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~zdmhLYzASHS2G4cn5vmFbg==/com.android.vending-bQhDs2DIhHwk6AHu8vZU5w==/split_phonesky_webrtc_native_lib.apk' with 1 weak references
12-30 04:45:14.804  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~zdmhLYzASHS2G4cn5vmFbg==/com.android.vending-bQhDs2DIhHwk6AHu8vZU5w==/split_phonesky_webrtc_native_lib.config.x86_64.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 04:45:06.031  4703  4703 W cell.brawlstars: Entry not found
12-30 04:45:06.031  4703  4703 W cell.brawlstars: Entry not found
12-30 04:45:06.037  4703  4703 W cell.brawlstars: Entry not found
12-30 04:45:06.040  4703  4703 W cell.brawlstars: Entry not found
12-30 04:45:08.106  4703  4718 E Report  : Exiting: 
12-30 04:45:12.208  4786  4786 W android.vending: Entry not found
12-30 04:45:12.208  4786  4786 W android.vending: Entry not found
12-30 04:45:12.209  4786  4786 W android.vending: Entry not found
12-30 04:45:12.209  4786  4786 W android.vending: Entry not found
12-30 04:45:12.209  4786  4786 W android.vending: Entry not found
12-30 04:45:12.209  4786  4786 W android.vending: Entry not found
12-30 04:45:12.657  4827  4827 W ding:background: Entry not found
12-30 04:45:12.688  4827  4827 W ding:background: Entry not found
12-30 04:45:12.688  4827  4827 W ding:background: Entry not found
12-30 04:45:12.688  4827  4827 W ding:background: Entry not found
12-30 04:45:12.688  4827  4827 W ding:background: Entry not found
12-30 04:45:12.688  4827  4827 W ding:background: Entry not found
12-30 04:45:13.269  1438  1453 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/base.apk=com.supercell.brawlstars
package:/data/app/~~dekYoR9He_YdpMk5VG4XuQ==/com.brawldns.app-_sp2AuqUGN3FLeOAnzRYrQ==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        925ce4d com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter dd89050
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        925ce4d com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 6827d02
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        925ce4d com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 9320613
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 04:45:08.106  4703  4718 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 04:45:08.106  4703  4718 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4703
12-30 04:45:08.106  4703  4718 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007c25ab17bcb005620cca1ceed30eb47b82ee5008275becda79981c01000113000100
12-30 04:45:08.106  4703  4718 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 04:45:08.106  4703  4718 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 04:45:08.106  4703  4718 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 04:45:13.332  1438  1453 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/split_config.mdpi.apk' with 1 weak references
12-30 04:45:13.333  1438  1453 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:45:14.777  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/base.apk' with 1 weak references
12-30 04:45:14.795  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:45:14.796  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/split_config.en.apk' with 1 weak references
12-30 04:45:14.796  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/split_config.mdpi.apk' with 1 weak references
12-30 04:45:14.796  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:45:15.883  4465  4466 I artd    : Dex parent of /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/base.apk is not writable: Permission denied
12-30 04:45:15.883  4465  4466 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~q9HtnzOBeLGxZvP9glCOKg==@com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==@base.apk@classes.dex)
12-30 04:45:15.883  4465  4466 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~q9HtnzOBeLGxZvP9glCOKg==@com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==@base.apk@classes.dex with executable: 0
12-30 04:45:15.883  4465  4466 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~q9HtnzOBeLGxZvP9glCOKg==@com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~q9HtnzOBeLGxZvP9glCOKg==@com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==@base.apk@classes.vdex does not exist.
12-30 04:45:15.883  4465  4466 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/oat/x86_64/base.odex)
12-30 04:45:15.883  4465  4466 I artd    : Loading /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/oat/x86_64/base.odex with executable: 0
12-30 04:45:15.885  4465  4466 I artd    : Successfully loaded /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/oat/x86_64/base.odex with executable: 0
12-30 04:45:15.885  4465  4466 I artd    : /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/oat/x86_64/base.odex is kOatUpToDate with filter verify
12-30 04:45:15.909  1438  1453 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/base.apk' with 1 weak references
12-30 04:45:15.909  1438  1453 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:45:15.909  1438  1453 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/split_config.en.apk' with 1 weak references
12-30 04:45:15.909  1438  1453 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/split_config.mdpi.apk' with 1 weak references
12-30 04:45:15.909  1438  1453 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~q9HtnzOBeLGxZvP9glCOKg==/com.supercell.brawlstars-ZUZbpptqXZ3gNMHkNfOz-A==/split_googleplay_asset_pack.apk' with 1 weak references
--- logcat crashed pid 2026 (probe) ---
==> strategy filtered/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
Success
installerPackageName:     installerPackageName=null
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{5427d68 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=23
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 04:45:16.299
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10211
        ApplicationExitInfo #0:
          timestamp=2026-12-30 04:45:32.674 pid=5417 realUid=10211 packageUid=10211 definingUid=10211 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 04:45:32.673  5417  5451 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 04:45:32.673  5417  5451 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5417
12-30 04:45:32.673  5417  5451 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007c25b0585cb005620cca1ceed30eb47b82ee5008275becd538f81c01000113000100
12-30 04:45:32.673  5417  5451 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 04:45:32.673  5417  5451 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 04:45:32.673  5417  5451 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 04:45:32.674   567  5467 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 04:45:32.675  5417  5451 I Process : Sending signal. PID: 5417 SIG: 9
12-30 04:45:32.676  3620  4281 E MDD     : DownloadProgressMonitor: Can't find file group for uri: android://com.google.android.apps.messaging/files/datadownload/shared/public/datadownloadfile_1798605872947
12-30 04:45:32.678  3620  3735 D dasx    : Starting download: https://fonts.gstatic.com/s/e/notoemoji/16.0/1f49f/lottie.json
12-30 04:45:32.678  3620  3735 V dasx    : Is http uri, downloading (uri: https://fonts.gstatic.com/s/e/notoemoji/16.0/1f49f/lottie.json)
12-30 04:45:32.680  3620  3731 E MDD     : DownloadProgressMonitor: Can't find file group for uri: android://com.google.android.apps.messaging/files/datadownload/shared/public/datadownloadfile_1798605872948
12-30 04:45:32.681  3620  4281 D dasx    : Starting download: https://fonts.gstatic.com/s/e/notoemoji/16.0/2763_fe0f/lottie.json
12-30 04:45:32.681  3620  4281 V dasx    : Is http uri, downloading (uri: https://fonts.gstatic.com/s/e/notoemoji/16.0/2763_fe0f/lottie.json)
12-30 04:45:32.684  4827  4906 I Finsky:background: [60] RM: getStatus resource_request=1b35ca87-0b1f-49c5-9eb3-d40da2be7eb1 request_id=11 pkg_id=com.google.android.gms artifact_id=AdsDynamite_installtime.dm isid=3dPKLfjTSGK9pzXMSubtSw
12-30 04:45:32.684  4827  4906 I Finsky:background: [60] DSC: reviveDownload(11)
12-30 04:45:32.686  4827  4906 I Finsky:background: [60] DS: reviveDownload(request_id=11)
12-30 04:45:32.699  4827  5301 I Finsky:background: [97] DS: Decremented runningDownloadsCount to: 1
12-30 04:45:32.699  4827  5301 I Finsky:background: [97] DS: Current runningDownloadsCount: 1, queuedCount: 18
--- brawlstars log tail (probe) ---
12-30 04:45:37.302   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/GoogleTTS/GoogleTTS.apk' with 1 weak references
12-30 04:45:37.302   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/base.apk' with 1 weak references
12-30 04:45:37.302   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:45:37.302   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/split_config.en.apk' with 1 weak references
12-30 04:45:37.302   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/split_config.mdpi.apk' with 1 weak references
12-30 04:45:37.302   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:45:37.659  5502  5541 V AconfigFlags: Read Aconfig default flag value android.content.res.asset_file_descriptor_frro = true
12-30 04:45:37.689  5502  5541 V AconfigFlags: Read Aconfig default flag value android.content.res.asset_file_descriptor_frro = true
12-30 04:45:38.645  1261  1274 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/base.apk' with 1 weak references
12-30 04:45:38.645  1261  1274 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:45:38.648  1261  1274 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/split_config.en.apk' with 1 weak references
12-30 04:45:38.648  1261  1274 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/split_config.mdpi.apk' with 1 weak references
12-30 04:45:38.648  1261  1274 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:45:39.418  4123  4129 W gs.intelligence: ApkAssets: Deleting an ApkAssets object '<empty> and /system_ext/priv-app/SettingsGoogle/SettingsGoogle.apk' with 1 weak references
12-30 04:45:39.418  4123  4129 W gs.intelligence: ApkAssets: Deleting an ApkAssets object '/product/overlay/SettingsGoogle__sdk_gphone64_x86_64__auto_generated_rro_product.apk' with 1 weak references
12-30 04:45:39.828  5502  5509 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /system_ext/priv-app/GoogleServicesFramework/GoogleServicesFramework.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 04:45:29.578  5417  5417 W cell.brawlstars: Entry not found
12-30 04:45:29.579  5417  5417 W cell.brawlstars: Entry not found
12-30 04:45:29.592  5417  5417 W cell.brawlstars: Entry not found
12-30 04:45:29.602  5417  5417 W cell.brawlstars: Entry not found
12-30 04:45:30.402  1438  1453 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 04:45:32.673  5417  5451 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/base.apk=com.supercell.brawlstars
package:/data/app/~~dekYoR9He_YdpMk5VG4XuQ==/com.brawldns.app-_sp2AuqUGN3FLeOAnzRYrQ==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        cae86c5 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 7931d28
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        cae86c5 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 4bd981a
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        cae86c5 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 72ddf4b
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 04:45:32.673  5417  5451 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 04:45:32.673  5417  5451 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5417
12-30 04:45:32.673  5417  5451 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007c25b0585cb005620cca1ceed30eb47b82ee5008275becd538f81c01000113000100
12-30 04:45:32.673  5417  5451 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 04:45:32.673  5417  5451 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 04:45:32.673  5417  5451 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 04:45:34.975  4465  4466 I artd    : Successfully loaded /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/oat/x86_64/base.odex with executable: 0
12-30 04:45:34.975  4465  4466 I artd    : /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/oat/x86_64/base.odex is kOatUpToDate with filter verify
12-30 04:45:37.302   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/base.apk' with 1 weak references
12-30 04:45:37.302   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:45:37.302   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/split_config.en.apk' with 1 weak references
12-30 04:45:37.302   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/split_config.mdpi.apk' with 1 weak references
12-30 04:45:37.302   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:45:38.645  1261  1274 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/base.apk' with 1 weak references
12-30 04:45:38.645  1261  1274 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:45:38.648  1261  1274 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/split_config.en.apk' with 1 weak references
12-30 04:45:38.648  1261  1274 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/split_config.mdpi.apk' with 1 weak references
12-30 04:45:38.648  1261  1274 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:45:40.384  4465  4465 I artd    : Dex parent of /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/base.apk is not writable: Permission denied
12-30 04:45:40.384  4465  4465 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~NdFFnJ0LVc7Qnl4-BT9kog==@com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==@base.apk@classes.dex)
12-30 04:45:40.384  4465  4465 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~NdFFnJ0LVc7Qnl4-BT9kog==@com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==@base.apk@classes.dex with executable: 0
12-30 04:45:40.385  4465  4465 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~NdFFnJ0LVc7Qnl4-BT9kog==@com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~NdFFnJ0LVc7Qnl4-BT9kog==@com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==@base.apk@classes.vdex does not exist.
12-30 04:45:40.385  4465  4465 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/oat/x86_64/base.odex)
12-30 04:45:40.385  4465  4465 I artd    : Loading /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/oat/x86_64/base.odex with executable: 0
12-30 04:45:40.387  4465  4465 I artd    : Successfully loaded /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/oat/x86_64/base.odex with executable: 0
12-30 04:45:40.387  4465  4465 I artd    : /data/app/~~NdFFnJ0LVc7Qnl4-BT9kog==/com.supercell.brawlstars-DYkI0tk_aL0MCbE_lsoo3g==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy filtered/plain did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack method=session files=4
install-create out: Success: created install session [455711106]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{5427d68 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=23
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 04:45:41.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10212
        ApplicationExitInfo #0:
          timestamp=2026-12-30 04:45:52.845 pid=5834 realUid=10212 packageUid=10212 definingUid=10212 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 04:45:52.844  5834  5848 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 04:45:52.844  5834  5848 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5834
12-30 04:45:52.844  5834  5848 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007c25a8587cb005620cca1ceed30eb47b82ee5008275becdd38d81c01000113000100
12-30 04:45:52.844  5834  5848 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 04:45:52.844  5834  5848 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 04:45:52.844  5834  5848 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 04:45:52.846   567  5876 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 04:45:52.847  5834  5848 I Process : Sending signal. PID: 5834 SIG: 9
12-30 04:45:52.847   567   586 D CompatChangeReporter: Compat change id reported: 296060945; UID 10144; state: ENABLED
12-30 04:45:52.854  5502  5502 D BoundBrokerSvc: onUnbind: Intent { act=com.google.android.mdd.service.START dat=chimera-action:/... cmp=com.google.android.gms/.chimera.GmsBoundBrokerService }
12-30 04:45:52.859   567  2584 I ActivityManager: Process com.supercell.brawlstars (pid 5834) has died: fg  TOP 
12-30 04:45:52.859   567  2584 W ActivityTaskManager: ProcessRecord{d080de3 5834:com.supercell.brawlstars/u0a212} is removed with pending start ActivityRecord{7aac1f3 u0 com.supercell.brawlstars/.GameApp t10}
12-30 04:45:52.861   964  1022 V WindowManagerShell: Transition requested (#23): android.os.BinderProxy@ae44d38 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=10 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=144338 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@40c2111} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 23 }
12-30 04:45:52.861   567   601 I libprocessgroup: Removed cgroup /sys/fs/cgroup/uid_10212/pid_5834
12-30 04:45:52.861   372   372 I Zygote  : Process 5834 exited due to signal 9 (Killed)
12-30 04:45:52.862  1219  1219 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 04:45:52.865   567   587 D DisplayManagerService: Drop pending events for gone uid 10212
12-30 04:45:52.866   964  1022 D WindowManagerShell: onFixedRotationStarted: null, state=PipTransitionState(mState=undefined, mInSwipePipToHomeTransition=false)
12-30 04:45:52.868   567   885 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET, states=14
--- brawlstars log tail (probe) ---
12-30 04:45:57.117   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/EmulatorTalkBackOverlay/EmulatorTalkBackOverlay.apk' with 1 weak references
12-30 04:45:57.117   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Drive/Drive.apk' with 1 weak references
12-30 04:45:57.117   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/LatinIMEGooglePrebuilt/LatinIMEGooglePrebuilt.apk' with 1 weak references
12-30 04:45:57.117   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/GoogleTTS/GoogleTTS.apk' with 1 weak references
12-30 04:45:57.118   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/base.apk' with 1 weak references
12-30 04:45:57.118   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:45:57.118   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/split_config.en.apk' with 1 weak references
12-30 04:45:57.118   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/split_config.mdpi.apk' with 1 weak references
12-30 04:45:57.482  4465  4466 I artd    : Dex parent of /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/base.apk is not writable: Permission denied
12-30 04:45:57.482  4465  4466 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~pGlRBYp93037iLpwsXSwww==@com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==@base.apk@classes.dex)
12-30 04:45:57.482  4465  4466 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~pGlRBYp93037iLpwsXSwww==@com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==@base.apk@classes.dex with executable: 0
12-30 04:45:57.482  4465  4466 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~pGlRBYp93037iLpwsXSwww==@com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~pGlRBYp93037iLpwsXSwww==@com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==@base.apk@classes.vdex does not exist.
12-30 04:45:57.482  4465  4466 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/oat/x86_64/base.odex)
12-30 04:45:57.482  4465  4466 I artd    : Loading /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/oat/x86_64/base.odex with executable: 0
12-30 04:45:57.483  4465  4466 I artd    : Successfully loaded /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/oat/x86_64/base.odex with executable: 0
12-30 04:45:57.483  4465  4466 I artd    : /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- translation/abort lines (probe) ---
12-30 04:45:50.809  5834  5834 W cell.brawlstars: Entry not found
12-30 04:45:50.809  5834  5834 W cell.brawlstars: Entry not found
12-30 04:45:50.809  5834  5834 W cell.brawlstars: Entry not found
12-30 04:45:52.844  5834  5848 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/base.apk=com.supercell.brawlstars
package:/data/app/~~dekYoR9He_YdpMk5VG4XuQ==/com.brawldns.app-_sp2AuqUGN3FLeOAnzRYrQ==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        339c37f com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter f6fa4aa
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        339c37f com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter c631f4c
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        339c37f com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter a85ab95
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 04:45:52.844  5834  5848 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 04:45:52.844  5834  5848 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5834
12-30 04:45:52.844  5834  5848 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007c25a8587cb005620cca1ceed30eb47b82ee5008275becdd38d81c01000113000100
12-30 04:45:52.844  5834  5848 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 04:45:52.844  5834  5848 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 04:45:52.844  5834  5848 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 04:45:57.118   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/base.apk' with 1 weak references
12-30 04:45:57.118   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:45:57.118   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/split_config.en.apk' with 1 weak references
12-30 04:45:57.118   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/split_config.mdpi.apk' with 1 weak references
12-30 04:45:57.482  4465  4466 I artd    : Dex parent of /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/base.apk is not writable: Permission denied
12-30 04:45:57.482  4465  4466 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~pGlRBYp93037iLpwsXSwww==@com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==@base.apk@classes.dex)
12-30 04:45:57.482  4465  4466 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~pGlRBYp93037iLpwsXSwww==@com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==@base.apk@classes.dex with executable: 0
12-30 04:45:57.482  4465  4466 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~pGlRBYp93037iLpwsXSwww==@com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~pGlRBYp93037iLpwsXSwww==@com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==@base.apk@classes.vdex does not exist.
12-30 04:45:57.482  4465  4466 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/oat/x86_64/base.odex)
12-30 04:45:57.482  4465  4466 I artd    : Loading /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/oat/x86_64/base.odex with executable: 0
12-30 04:45:57.483  4465  4466 I artd    : Successfully loaded /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/oat/x86_64/base.odex with executable: 0
12-30 04:45:57.483  4465  4466 I artd    : /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/oat/x86_64/base.odex is kOatUpToDate with filter verify
12-30 04:45:58.870  4465  4466 I artd    : Dex parent of /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/base.apk is not writable: Permission denied
12-30 04:45:58.870  4465  4466 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~pGlRBYp93037iLpwsXSwww==@com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==@base.apk@classes.dex)
12-30 04:45:58.870  4465  4466 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~pGlRBYp93037iLpwsXSwww==@com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==@base.apk@classes.dex with executable: 0
12-30 04:45:58.870  4465  4466 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~pGlRBYp93037iLpwsXSwww==@com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~pGlRBYp93037iLpwsXSwww==@com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==@base.apk@classes.vdex does not exist.
12-30 04:45:58.870  4465  4466 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/oat/x86_64/base.odex)
12-30 04:45:58.870  4465  4466 I artd    : Loading /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/oat/x86_64/base.odex with executable: 0
12-30 04:45:58.871  4465  4466 I artd    : Successfully loaded /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/oat/x86_64/base.odex with executable: 0
12-30 04:45:58.871  4465  4466 I artd    : /data/app/~~pGlRBYp93037iLpwsXSwww==/com.supercell.brawlstars-GF39qAgQdJwpvn0JcPKyIw==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy nopack/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full method=session files=5
install-create out: Success: created install session [499909088]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{5427d68 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=24
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 04:46:03.976
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10213
        ApplicationExitInfo #0:
          timestamp=2026-12-30 04:46:22.732 pid=6809 realUid=10213 packageUid=10213 definingUid=10213 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 04:46:22.731  6809  6829 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 04:46:22.731  6809  6829 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6809
12-30 04:46:22.731  6809  6829 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007c25abb87cb005620cca1ceed30eb47b82ee5008275becd9d8d81c01000113000100
12-30 04:46:22.731  6809  6829 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 04:46:22.731  6809  6829 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 04:46:22.731  6809  6829 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 04:46:22.732   567  6871 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 04:46:22.733  6809  6829 I Process : Sending signal. PID: 6809 SIG: 9
12-30 04:46:22.745   567  1642 I ActivityManager: Process com.supercell.brawlstars (pid 6809) has died: fg  TOP 
12-30 04:46:22.745   567  1642 W ActivityTaskManager: ProcessRecord{7bf6809 6809:com.supercell.brawlstars/u0a213} is removed with pending start ActivityRecord{278aaba u0 com.supercell.brawlstars/.GameApp t11}
12-30 04:46:22.746   964  1022 V WindowManagerShell: Transition requested (#27): android.os.BinderProxy@a623be3 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=11 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=174311 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@ea4d9e0} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 27 }
12-30 04:46:22.747  1219  1219 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 04:46:22.750   567   601 I libprocessgroup: Removed cgroup /sys/fs/cgroup/uid_10213/pid_6809
12-30 04:46:22.750   372   372 I Zygote  : Process 6809 exited due to signal 9 (Killed)
12-30 04:46:22.754   964  1022 D WindowManagerShell: onFixedRotationStarted: null, state=PipTransitionState(mState=undefined, mInSwipePipToHomeTransition=false)
12-30 04:46:22.755   567   587 D DisplayManagerService: Drop pending events for gone uid 10213
12-30 04:46:22.757   567   885 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET, states=14
12-30 04:46:22.757   567   885 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET6, states=14
12-30 04:46:22.757   567   885 D InetDiagMessage: Destroyed live tcp sockets for uids={10213} in 1ms
--- brawlstars log tail (probe) ---
12-30 04:46:28.083  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/PrebuiltBugle/PrebuiltBugle.apk' with 1 weak references
12-30 04:46:28.085  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/base.apk' with 1 weak references
12-30 04:46:28.087  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:46:28.087  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/split_config.en.apk' with 1 weak references
12-30 04:46:28.088  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/split_config.mdpi.apk' with 1 weak references
12-30 04:46:28.088  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:46:28.090  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/Velvet/Velvet.apk' with 1 weak references
12-30 04:46:28.090  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /system_ext/priv-app/SystemUIGoogle/SystemUIGoogle.apk' with 1 weak references
12-30 04:46:28.090  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/SystemUIGoogle__sdk_gphone64_x86_64__auto_generated_rro_vendor.apk' with 1 weak references
12-30 04:46:28.090  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '/product/overlay/SystemUIGoogle__sdk_gphone64_x86_64__auto_generated_rro_product.apk' with 1 weak references
12-30 04:46:28.090  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Drive/Drive.apk' with 1 weak references
12-30 04:46:28.090  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Maps/Maps.apk' with 1 weak references
12-30 04:46:28.090  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Photos/Photos.apk' with 1 weak references
12-30 04:46:28.091  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/WellbeingPrebuilt/WellbeingPrebuilt.apk' with 1 weak references
12-30 04:46:28.092  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/YouTubeMusicPrebuilt/YouTubeMusicPrebuilt.apk' with 1 weak references
12-30 04:46:28.097  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/CalendarGooglePrebuilt/CalendarGooglePrebuilt.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 04:46:20.655  6809  6809 W cell.brawlstars: Entry not found
12-30 04:46:20.656  6809  6809 W cell.brawlstars: Entry not found
12-30 04:46:20.656  6809  6809 W cell.brawlstars: Entry not found
12-30 04:46:20.670  6809  6809 W cell.brawlstars: Entry not found
12-30 04:46:22.731  6809  6829 E Report  : Exiting: 
12-30 04:46:23.484  6578  6585 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/base.apk=com.supercell.brawlstars
package:/data/app/~~dekYoR9He_YdpMk5VG4XuQ==/com.brawldns.app-_sp2AuqUGN3FLeOAnzRYrQ==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        35f54b3 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 7057e6e
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        35f54b3 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter d7ca70
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        35f54b3 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter e2f81e9
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 04:46:22.731  6809  6829 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 04:46:22.731  6809  6829 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6809
12-30 04:46:22.731  6809  6829 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007c25abb87cb005620cca1ceed30eb47b82ee5008275becd9d8d81c01000113000100
12-30 04:46:22.731  6809  6829 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 04:46:22.731  6809  6829 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 04:46:22.731  6809  6829 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 04:46:23.487  6578  6585 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/split_config.mdpi.apk' with 1 weak references
12-30 04:46:23.487  6578  6585 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:46:25.025   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/base.apk' with 1 weak references
12-30 04:46:25.028   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:46:25.028   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/split_config.en.apk' with 1 weak references
12-30 04:46:25.028   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/split_config.mdpi.apk' with 1 weak references
12-30 04:46:25.028   567   580 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:46:28.085  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/base.apk' with 1 weak references
12-30 04:46:28.087  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/split_config.arm64_v8a.apk' with 1 weak references
12-30 04:46:28.087  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/split_config.en.apk' with 1 weak references
12-30 04:46:28.088  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/split_config.mdpi.apk' with 1 weak references
12-30 04:46:28.088  1219  1229 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 04:46:28.992  4465  5791 I artd    : Dex parent of /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/base.apk is not writable: Permission denied
12-30 04:46:28.992  4465  5791 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~FA8XEiQhp_LorntBTREtAg==@com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==@base.apk@classes.dex)
12-30 04:46:28.992  4465  5791 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~FA8XEiQhp_LorntBTREtAg==@com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==@base.apk@classes.dex with executable: 0
12-30 04:46:28.992  4465  5791 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~FA8XEiQhp_LorntBTREtAg==@com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~FA8XEiQhp_LorntBTREtAg==@com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==@base.apk@classes.vdex does not exist.
12-30 04:46:28.992  4465  5791 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/oat/x86_64/base.odex)
12-30 04:46:28.992  4465  5791 I artd    : Loading /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/oat/x86_64/base.odex with executable: 0
12-30 04:46:28.993  4465  5791 I artd    : Successfully loaded /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/oat/x86_64/base.odex with executable: 0
12-30 04:46:28.993  4465  5791 I artd    : /data/app/~~FA8XEiQhp_LorntBTREtAg==/com.supercell.brawlstars-PMnXdO1aqIKFWSLean88Yg==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy full/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
Success
installerPackageName:     installerPackageName=null
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~hUgNRnPXH2xntFsyyXEyxQ==/com.supercell.brawlstars-2ZWNw0LdYgdMdH8mAA-hFA==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{5427d68 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=20
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 04:46:29.192
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10214
        ApplicationExitInfo #0:
          timestamp=2026-12-30 04:46:38.891 pid=7089 realUid=10214 packageUid=10214 definingUid=10214 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 04:46:38.890  7089  7112 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 04:46:38.890  7089  7112 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7089
12-30 04:46:38.890  7089  7112 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007c25ac975cb005620cca1ceed30eb47b82ee5008275becd8f9f81c01000113000100
12-30 04:46:38.890  7089  7112 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 04:46:38.890  7089  7112 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 04:46:38.890  7089  7112 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 04:46:38.891   567  7126 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 04:46:38.892  7089  7112 I Process : Sending signal. PID: 7089 SIG: 9
12-30 04:46:38.901   567  1632 I ActivityManager: Process com.supercell.brawlstars (pid 7089) has died: fg  TOP 
12-30 04:46:38.902   567  1632 W ActivityTaskManager: ProcessRecord{fd84fbb 7089:com.supercell.brawlstars/u0a214} is removed with pending start ActivityRecord{2105dcb u0 com.supercell.brawlstars/.GameApp t12}
12-30 04:46:38.903   964  1022 V WindowManagerShell: Transition requested (#34): android.os.BinderProxy@1c79ce1 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=12 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=190487 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@ad08a06} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 34 }
12-30 04:46:38.903  1219  1219 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 04:46:38.905   567   601 I libprocessgroup: Removed cgroup /sys/fs/cgroup/uid_10214/pid_7089
12-30 04:46:38.907   372   372 I Zygote  : Process 7089 exited due to signal 9 (Killed)
12-30 04:46:38.907   567   587 D DisplayManagerService: Drop pending events for gone uid 10214
12-30 04:46:38.908   442   442 I BpBinder: onLastStrongRef automatically unlinking death recipients: 
12-30 04:46:38.909  1219  1219 D NexusLauncherModelDelegate: notifySmartspaceEvent: SmartspaceTargetEvent{mSmartspaceTarget=null, mSmartspaceActionId='null', mEventType=6}
12-30 04:46:38.910   567   885 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET, states=14
12-30 04:46:38.911   567   885 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET6, states=14
--- brawlstars log tail (probe) ---
12-30 04:46:37.841  6578  6585 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/product/overlay/TelephonyProvider__sdk_gphone64_x86_64__auto_generated_rro_product.apk' with 1 weak references
12-30 04:46:37.841  6578  6585 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /system/priv-app/DynamicSystemInstallationService/DynamicSystemInstallationService.apk' with 1 weak references
12-30 04:46:37.841  6578  6585 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/Velvet/Velvet.apk' with 1 weak references
12-30 04:46:37.842  6578  6585 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /system/priv-app/CalendarProvider/CalendarProvider.apk' with 1 weak references
12-30 04:46:37.842  6578  6585 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/GoogleOneTimeInitializer/GoogleOneTimeInitializer.apk' with 1 weak references
12-30 04:46:37.842  6578  6585 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /system/app/GoogleExtShared/GoogleExtShared.apk' with 1 weak references
12-30 04:46:37.842  6578  6585 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /system/priv-app/ExternalStorageProvider/ExternalStorageProvider.apk' with 1 weak references
12-30 04:46:38.890  7089  7112 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7089
12-30 04:46:38.901   567  1632 I ActivityManager: Process com.supercell.brawlstars (pid 7089) has died: fg  TOP 
12-30 04:46:38.902   567  1632 W ActivityTaskManager: ProcessRecord{fd84fbb 7089:com.supercell.brawlstars/u0a214} is removed with pending start ActivityRecord{2105dcb u0 com.supercell.brawlstars/.GameApp t12}
12-30 04:46:38.903   964  1022 V WindowManagerShell: Transition requested (#34): android.os.BinderProxy@1c79ce1 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=12 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=190487 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@ad08a06} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 34 }
12-30 04:46:38.915   567   666 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 91532481)
12-30 04:46:39.009   567   586 V WindowManager: Sent Transition (#34) createdAt=12-30 04:46:38.902 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=12 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=190487 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{3fb349 Task{38df9a8 #12 type=standard A=10214:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 34 }
12-30 04:46:39.009   567   586 V WindowManager:         {WCT{RemoteToken{3fb349 Task{38df9a8 #12 type=standard A=10214:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=12)/@0xfee6f4d sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 04:46:39.098   567  2584 D CoreBackPreview: Window{ee2fb33 u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 04:46:39.098   567   660 W InputManager-JNI: Input channel object 'ee2fb33 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
--- translation/abort lines (probe) ---
12-30 04:46:36.783  7089  7089 W cell.brawlstars: Entry not found
12-30 04:46:36.783  7089  7089 W cell.brawlstars: Entry not found
12-30 04:46:36.783  7089  7089 W cell.brawlstars: Entry not found
12-30 04:46:36.784  7089  7089 W cell.brawlstars: Entry not found
12-30 04:46:37.802  6578  6585 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 04:46:38.890  7089  7112 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~hUgNRnPXH2xntFsyyXEyxQ==/com.supercell.brawlstars-2ZWNw0LdYgdMdH8mAA-hFA==/base.apk=com.supercell.brawlstars
package:/data/app/~~dekYoR9He_YdpMk5VG4XuQ==/com.brawldns.app-_sp2AuqUGN3FLeOAnzRYrQ==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        62b7345 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 51453a8
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        62b7345 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 9fd4a9a
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        62b7345 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter aafdfcb
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 04:46:38.890  7089  7112 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 04:46:38.890  7089  7112 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7089
12-30 04:46:38.890  7089  7112 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a00007c25ac975cb005620cca1ceed30eb47b82ee5008275becd8f9f81c01000113000100
12-30 04:46:38.890  7089  7112 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 04:46:38.890  7089  7112 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 04:46:38.890  7089  7112 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 04:46:37.190  6065  7098 I ProximityAuth: [RecentAppsMediator] Package added: (user=UserHandle{0}) com.supercell.brawlstars
12-30 04:46:37.288  6202  6202 I Finsky  : [2] Received an install/uninstall event for package com.supercell.brawlstars
12-30 04:46:37.744  7089  7089 D nativeloader: Load /data/app/~~hUgNRnPXH2xntFsyyXEyxQ==/com.supercell.brawlstars-2ZWNw0LdYgdMdH8mAA-hFA==/lib/arm64/libsupercell_brawlstars.so using ns clns-7 from class loader (caller=/data/app/~~hUgNRnPXH2xntFsyyXEyxQ==/com.supercell.brawlstars-2ZWNw0LdYgdMdH8mAA-hFA==/base.apk!classes3.dex): ok
12-30 04:46:38.890  7089  7112 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7089
12-30 04:46:38.901   567  1632 I ActivityManager: Process com.supercell.brawlstars (pid 7089) has died: fg  TOP 
12-30 04:46:38.902   567  1632 W ActivityTaskManager: ProcessRecord{fd84fbb 7089:com.supercell.brawlstars/u0a214} is removed with pending start ActivityRecord{2105dcb u0 com.supercell.brawlstars/.GameApp t12}
12-30 04:46:38.903   964  1022 V WindowManagerShell: Transition requested (#34): android.os.BinderProxy@1c79ce1 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=12 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=190487 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@ad08a06} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 34 }
12-30 04:46:38.915   567   666 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 91532481)
12-30 04:46:39.009   567   586 V WindowManager: Sent Transition (#34) createdAt=12-30 04:46:38.902 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=12 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=190487 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{3fb349 Task{38df9a8 #12 type=standard A=10214:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 34 }
12-30 04:46:39.009   567   586 V WindowManager:         {WCT{RemoteToken{3fb349 Task{38df9a8 #12 type=standard A=10214:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=12)/@0xfee6f4d sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 04:46:39.098   567  2584 D CoreBackPreview: Window{ee2fb33 u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 04:46:39.098   567   660 W InputManager-JNI: Input channel object 'ee2fb33 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 04:46:44.803  4465  5791 I artd    : Dex parent of /data/app/~~hUgNRnPXH2xntFsyyXEyxQ==/com.supercell.brawlstars-2ZWNw0LdYgdMdH8mAA-hFA==/base.apk is not writable: Permission denied
12-30 04:46:44.803  4465  5791 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~hUgNRnPXH2xntFsyyXEyxQ==@com.supercell.brawlstars-2ZWNw0LdYgdMdH8mAA-hFA==@base.apk@classes.dex)
12-30 04:46:44.803  4465  5791 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~hUgNRnPXH2xntFsyyXEyxQ==@com.supercell.brawlstars-2ZWNw0LdYgdMdH8mAA-hFA==@base.apk@classes.dex with executable: 0
12-30 04:46:44.803  4465  5791 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~hUgNRnPXH2xntFsyyXEyxQ==@com.supercell.brawlstars-2ZWNw0LdYgdMdH8mAA-hFA==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~hUgNRnPXH2xntFsyyXEyxQ==@com.supercell.brawlstars-2ZWNw0LdYgdMdH8mAA-hFA==@base.apk@classes.vdex does not exist.
12-30 04:46:44.803  4465  5791 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~hUgNRnPXH2xntFsyyXEyxQ==/com.supercell.brawlstars-2ZWNw0LdYgdMdH8mAA-hFA==/oat/x86_64/base.odex)
12-30 04:46:44.803  4465  5791 I artd    : Loading /data/app/~~hUgNRnPXH2xntFsyyXEyxQ==/com.supercell.brawlstars-2ZWNw0LdYgdMdH8mAA-hFA==/oat/x86_64/base.odex with executable: 0
12-30 04:46:44.804  4465  5791 I artd    : Successfully loaded /data/app/~~hUgNRnPXH2xntFsyyXEyxQ==/com.supercell.brawlstars-2ZWNw0LdYgdMdH8mAA-hFA==/oat/x86_64/base.odex with executable: 0
12-30 04:46:44.804  4465  5791 I artd    : /data/app/~~hUgNRnPXH2xntFsyyXEyxQ==/com.supercell.brawlstars-2ZWNw0LdYgdMdH8mAA-hFA==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> game install strategy used: none
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
game version:     versionName=56.250
game paths: package:/data/app/~~hUgNRnPXH2xntFsyyXEyxQ==/com.supercell.brawlstars-2ZWNw0LdYgdMdH8mAA-hFA==/base.apk package:/data/app/~~hUgNRnPXH2xntFsyyXEyxQ==/com.supercell.brawlstars-2ZWNw0LdYgdMdH8mAA-hFA==/split_config.arm64_v8a.apk package:/data/app/~~hUgNRnPXH2xntFsyyXEyxQ==/com.supercell.brawlstars-2ZWNw0LdYgdMdH8mAA-hFA==/split_config.en.apk package:/data/app/~~hUgNRnPXH2xntFsyyXEyxQ==/com.supercell.brawlstars-2ZWNw0LdYgdMdH8mAA-hFA==/split_config.mdpi.apk package:/data/app/~~hUgNRnPXH2xntFsyyXEyxQ==/com.supercell.brawlstars-2ZWNw0LdYgdMdH8mAA-hFA==/split_googleplay_asset_pack.apk 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)

---
## Run 52682751672 (Linux/X64) — 2026-12-30T05:08:29Z — sha cc932a7
=== host-side GPT partition build.prop patch (v17) ===
debugfs=/usr/sbin/debugfs dump_erofs=MISSING mkfs_erofs=MISSING
/home/runner/work/_temp/7bc150bc-5012-4e91-aafc-2477f35c1f57.sh: line 6: dump.erofs: command not found
Selecting previously unselected package erofs-utils.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 214874 files and directories currently installed.)
Preparing to unpack .../erofs-utils_1.9.1-1_amd64v3.deb ...
Unpacking erofs-utils (1.9.1-1) ...
Setting up erofs-utils (1.9.1-1) ...
Processing triggers for man-db (2.13.1-1build1) ...
Not building database; man-db/auto-update is not 'true'.

Running kernel seems to be up-to-date.

Restarting services...

Service restarts being deferred:
 systemctl restart hosted-compute-agent.service

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
--- dump.erofs help ---
Usage: dump.erofs [OPTIONS] IMAGE
Dump erofs layout from IMAGE.

General options:
 -V, --version   print the version number of dump.erofs and exit
 -h, --help      display this help and exit

 -S              show statistic information of the image
 -e              show extent info (INODE required)
 -s              show information about superblock
 --blkid-udev    print block device attributes for easy import into the udev environment
 --device=X      specify an extra device to be used together
 --ls            show directory contents (INODE required)
 --cat           show file contents (INODE required)
 --nid=#         show the target inode info of nid #
 --offset=#      skip # bytes at the beginning of IMAGE
 --path=X        show the target inode info of path X
total 2213052
drwxr-xr-x 3 runner runner       4096 Dec 30 05:03 .
drwxr-xr-x 3 runner runner       4096 Dec 30 05:03 ..
-rw-r--r-- 1 runner runner   20019141 Dec 30 05:03 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 05:03 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 30 05:03 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 30 05:03 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 05:03 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 05:03 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 30 05:03 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 05:03 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 30 05:03 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 30 05:03 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 30 05:03 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 30 05:03 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 30 05:03 vendor.img
# GPT system.img sector=512 name='vbmeta' start=2048 size=1048576
# GPT system.img sector=512 name='super' start=4096 size=2151677952
# GPT vendor.img sector=512 name='vendor' start=2048 size=49283072
--- partition manifest ---
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/system.img	4096	2151677952	/tmp/part_system.img_super.img	super
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/vendor.img	2048	49283072	/tmp/part_vendor.img_vendor.img	vendor
super tools: lpdump= lpunpack= lpmake=
super tools missing - skip
wrote back super into /usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/system.img at sector 4096 newsize=2151677952 max=2151677952
part vendor fs: EROFS filesystem, compat: SB_CHKSUM MTIME, blocksize=12, exslots=0, uuid=85F2141A-FC7D-835C-A87D-BAB510F4F30E, incompat: LZ4_0PADDING BIG_PCLUSTER
dump.erofs: unrecognized option '--extract=/tmp/ero_patch'
Try 'dump.erofs --help' for more information.
extract try1 rc=234 files=0
Try 'dump.erofs --help' for more information.
extract try2 rc=0 files=0
dump.erofs: invalid option -- '/'
Try 'dump.erofs --help' for more information.
extract try3 rc=234 files=0
erofs extract vendor files=0
erofs repack SKIPPED for vendor (extract incomplete)
wrote back vendor into /usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/vendor.img at sector 2048 newsize=49283072 max=49283072
host build.prop after patch:
ro.system.build.fingerprint=google/pixel_6/pixel_6:13/TQ3A.230805.001/10316587:user/release-keys
ro.build.version.preview_sdk_fingerprint=REL
# ro.build.product is obsolete; use ro.product.device
GPT build.prop patch done
GAME_TEST_SCRIPT v7 (session install with Play installer + deep qo.G death capture) host_date=2026-12-30T05:05:12Z
==> waiting for boot_completed (up to 600s, bounded polling)...
sys.boot_completed=1
libndk_translation_lib: -rw-r--r-- 1 root root 3612176 2009-01-01 00:00 /system/lib64/libndk_translation.so ls: /system/lib/libndk_translation.so: No such file or directory 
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
[ro.boot.qemu.adb.pubkey]: [QAAAAGNLF/e1cQtNvqv2Y49VmfQvXYNTCFMDMOkZRY7AKawBexJPmvcn5lhi3DHHIYsAeSmPuldOr9SPGlFVuJtAJk28VXIY9ZK2kX1HOdLbgWtU+44MwbzCsefGs6xq+1tiFdHyEsdPJkMMpENnJj2YF/558jrgtG93UBMqm7bAT3cZirU8T1Cc7/WJrIGFcIrC8z0giBVmp0WsM6ce7uC4osOLEkHWUZPc4BrPT9MQy3CdBgHr1prdQ1YvFlaTuwscmqubVom5f+JcQM4UMMG5Z24ma/TwQCFiSwNFjsuacp1GghBZY9OjzM+LASTGIKs4MdA0AVFJo0O5gmAPlJYo2bLJTFTUfjKmbqk7E0rHWX0zlrcZaW0OWBcsOgVHT00vk5dwgcE8y/4lal+V/bWTNe11i7UMmnwtSpbt4oVLdCIMuLjrwJ6XKzZXtyWrTcNQqCWbcL5GU5mddPLjmUwJRYi1hqJOsRENOdMT+W3bN4nLQErT4lKtsHP8w6IfWgXyhfzaeb1VWjNReow1kdO43d9t9g9Q/ibf0SQ3zbIr/Y9Su6m2wR0rjmQ+3m4/KrRfDfvxA2M96hs6GyWY1KcA0pbJOrCQmR/NOQANbYnKJilWBvlbJ27Kt+mePSQ3QV4QSQjvpVPWMi9NDFZ5byR4dhaYc8iFwCUBJ3tW9khzHWKBr1HyrwEAAQA= runner@unknown]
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
[ro.boot.qemu.adb.pubkey]: [QAAAAGNLF/e1cQtNvqv2Y49VmfQvXYNTCFMDMOkZRY7AKawBexJPmvcn5lhi3DHHIYsAeSmPuldOr9SPGlFVuJtAJk28VXIY9ZK2kX1HOdLbgWtU+44MwbzCsefGs6xq+1tiFdHyEsdPJkMMpENnJj2YF/558jrgtG93UBMqm7bAT3cZirU8T1Cc7/WJrIGFcIrC8z0giBVmp0WsM6ce7uC4osOLEkHWUZPc4BrPT9MQy3CdBgHr1prdQ1YvFlaTuwscmqubVom5f+JcQM4UMMG5Z24ma/TwQCFiSwNFjsuacp1GghBZY9OjzM+LASTGIKs4MdA0AVFJo0O5gmAPlJYo2bLJTFTUfjKmbqk7E0rHWX0zlrcZaW0OWBcsOgVHT00vk5dwgcE8y/4lal+V/bWTNe11i7UMmnwtSpbt4oVLdCIMuLjrwJ6XKzZXtyWrTcNQqCWbcL5GU5mddPLjmUwJRYi1hqJOsRENOdMT+W3bN4nLQErT4lKtsHP8w6IfWgXyhfzaeb1VWjNReow1kdO43d9t9g9Q/ibf0SQ3zbIr/Y9Su6m2wR0rjmQ+3m4/KrRfDfvxA2M96hs6GyWY1KcA0pbJOrCQmR/NOQANbYnKJilWBvlbJ27Kt+mePSQ3QV4QSQjvpVPWMi9NDFZ5byR4dhaYc8iFwCUBJ3tW9khzHWKBr1HyrwEAAQA= runner@unknown]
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
install-create out: Success: created install session [476098102]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~mzOJRJH2fJkZ2urSDs8jxw==/com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{905602b u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=18
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10210
        ApplicationExitInfo #0:
          timestamp=2026-12-30 05:06:31.122 pid=4616 realUid=10210 packageUid=10210 definingUid=10210 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 05:06:31.112  4616  4637 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 05:06:31.112  4616  4637 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4616
12-30 05:06:31.112  4616  4637 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a000076afa9378cb005620cca1ceed30eb47b82ee5008275becdab1c81c01000113000100
12-30 05:06:31.112  4616  4637 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 05:06:31.112  4616  4637 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 05:06:31.112  4616  4637 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 05:06:31.125  4616  4637 I Process : Sending signal. PID: 4616 SIG: 9
12-30 05:06:31.127   569  4666 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 05:06:31.135   569   589 D CompatChangeReporter: Compat change id reported: 296060945; UID 10144; state: ENABLED
12-30 05:06:31.139  1395  2537 W ProviderHelper: Unknown dynamite feature providerinstaller.dynamite
12-30 05:06:31.139  1395  2537 I DynamiteModule: Considering local module com.google.android.gms.providerinstaller.dynamite:1 and remote module com.google.android.gms.providerinstaller.dynamite:0
12-30 05:06:31.139  1395  2537 I DynamiteModule: Selected local version of com.google.android.gms.providerinstaller.dynamite
12-30 05:06:31.149  1395  2537 W ProviderHelper: Unknown dynamite feature providerinstaller.dynamite
12-30 05:06:31.149  1395  2537 I DynamiteModule: Considering local module com.google.android.gms.providerinstaller.dynamite:1 and remote module com.google.android.gms.providerinstaller.dynamite:0
12-30 05:06:31.149  1395  2537 I DynamiteModule: Selected local version of com.google.android.gms.providerinstaller.dynamite
12-30 05:06:31.155   569  1918 I ActivityManager: Process com.supercell.brawlstars (pid 4616) has died: fg  TOP 
12-30 05:06:31.155   569  1918 W ActivityTaskManager: ProcessRecord{b8a5b31 4616:com.supercell.brawlstars/u0a210} is removed with pending start ActivityRecord{b20cbfb u0 com.supercell.brawlstars/.GameApp t8}
12-30 05:06:31.160   969  1014 V WindowManagerShell: Transition requested (#15): android.os.BinderProxy@4669fde TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=8 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=118279 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@81be5bf} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 15 }
12-30 05:06:31.163  1310  1310 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
--- brawlstars log tail (probe) ---
12-30 05:06:35.319  1253  1262 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/PrebuiltGmail/PrebuiltGmail.apk' with 1 weak references
12-30 05:06:35.320  1253  1262 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/WellbeingPrebuilt/WellbeingPrebuilt.apk' with 1 weak references
12-30 05:06:35.320  1253  1262 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/GoogleDialer/GoogleDialer.apk' with 1 weak references
12-30 05:06:35.320  1253  1262 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Drive/Drive.apk' with 1 weak references
12-30 05:06:35.321  1253  1262 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Maps/Maps.apk' with 1 weak references
12-30 05:06:35.321  1253  1262 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/GoogleContacts/GoogleContacts.apk' with 1 weak references
12-30 05:06:35.321  1253  1262 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/GoogleTTS/GoogleTTS.apk' with 1 weak references
12-30 05:06:35.322  1253  1262 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/PartnerSetupPrebuilt/PartnerSetupPrebuilt.apk' with 1 weak references
12-30 05:06:35.322  1253  1262 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Photos/Photos.apk' with 1 weak references
12-30 05:06:35.322  1253  1262 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/CalendarGooglePrebuilt/CalendarGooglePrebuilt.apk' with 1 weak references
12-30 05:06:35.322  1253  1262 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/SettingsIntelligenceGooglePrebuilt/SettingsIntelligenceGooglePrebuilt.apk' with 1 weak references
12-30 05:06:35.323  1253  1262 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/AndroidAutoStubPrebuilt/AndroidAutoStubPrebuilt.apk' with 1 weak references
12-30 05:06:35.323  1253  1262 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/YouTubeMusicPrebuilt/YouTubeMusicPrebuilt.apk' with 1 weak references
12-30 05:06:35.966   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/PrebuiltGmsCore/PrebuiltGmsCore.apk' with 1 weak references
12-30 05:06:36.742  1253  4331 W PlatformConfigurator: Update for unknown DeviceConfig package com.google.android.gms.playintegrityautoprotect#com.google.android.gms [CONTEXT service_id=204 ]
12-30 05:06:36.742  1253  4331 W PlatformConfigurator: daaf: No package exists for config package: com.google.android.gms.playintegrityautoprotect#com.google.android.gms
--- translation/abort lines (probe) ---
12-30 05:06:28.035  4616  4616 W cell.brawlstars: Entry not found
12-30 05:06:28.035  4616  4616 W cell.brawlstars: Entry not found
12-30 05:06:28.036  4616  4616 W cell.brawlstars: Entry not found
12-30 05:06:28.037  4616  4616 W cell.brawlstars: Entry not found
12-30 05:06:31.112  4616  4637 E Report  : Exiting: 
12-30 05:06:32.976  1623  1801 W earchbox:search: Entry not found
12-30 05:06:33.621  4688  4688 W webview_service: Entry not found
12-30 05:06:34.147  4744  4744 W iew:webview_apk: Entry not found
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~mzOJRJH2fJkZ2urSDs8jxw==/com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==/base.apk=com.supercell.brawlstars
package:/data/app/~~0FFSTFd0PrayrdIfoRtJRQ==/com.brawldns.app-ESihyzvnQfFKtrio5sEd9w==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        f5baf3 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 2b2c9ae
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        f5baf3 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 288d3b0
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        f5baf3 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter ee1f229
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 05:06:31.112  4616  4637 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 05:06:31.112  4616  4637 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4616
12-30 05:06:31.112  4616  4637 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a000076afa9378cb005620cca1ceed30eb47b82ee5008275becdab1c81c01000113000100
12-30 05:06:31.112  4616  4637 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 05:06:31.112  4616  4637 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 05:06:31.112  4616  4637 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 05:06:32.944   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mzOJRJH2fJkZ2urSDs8jxw==/com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 05:06:32.944   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mzOJRJH2fJkZ2urSDs8jxw==/com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==/split_config.en.apk' with 1 weak references
12-30 05:06:32.944   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mzOJRJH2fJkZ2urSDs8jxw==/com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==/split_config.mdpi.apk' with 1 weak references
12-30 05:06:32.944   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mzOJRJH2fJkZ2urSDs8jxw==/com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 05:06:33.496  1395  1404 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mzOJRJH2fJkZ2urSDs8jxw==/com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==/base.apk' with 1 weak references
12-30 05:06:33.496  1395  1404 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mzOJRJH2fJkZ2urSDs8jxw==/com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 05:06:33.496  1395  1404 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mzOJRJH2fJkZ2urSDs8jxw==/com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==/split_config.en.apk' with 1 weak references
12-30 05:06:33.496  1395  1404 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mzOJRJH2fJkZ2urSDs8jxw==/com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==/split_config.mdpi.apk' with 1 weak references
12-30 05:06:33.496  1395  1404 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~mzOJRJH2fJkZ2urSDs8jxw==/com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 05:06:33.542   569   626 I PackageManager: Integrity check passed for file:///data/app/vmdl1955934009.tmp
12-30 05:06:36.742  1253  4331 W PlatformConfigurator: Update for unknown DeviceConfig package com.google.android.gms.playintegrityautoprotect#com.google.android.gms [CONTEXT service_id=204 ]
12-30 05:06:36.742  1253  4331 W PlatformConfigurator: daaf: No package exists for config package: com.google.android.gms.playintegrityautoprotect#com.google.android.gms
12-30 05:06:38.003  4371  4371 I artd    : Dex parent of /data/app/~~mzOJRJH2fJkZ2urSDs8jxw==/com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==/base.apk is not writable: Permission denied
12-30 05:06:38.003  4371  4371 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~mzOJRJH2fJkZ2urSDs8jxw==@com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==@base.apk@classes.dex)
12-30 05:06:38.003  4371  4371 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~mzOJRJH2fJkZ2urSDs8jxw==@com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==@base.apk@classes.dex with executable: 0
12-30 05:06:38.003  4371  4371 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~mzOJRJH2fJkZ2urSDs8jxw==@com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~mzOJRJH2fJkZ2urSDs8jxw==@com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==@base.apk@classes.vdex does not exist.
12-30 05:06:38.003  4371  4371 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~mzOJRJH2fJkZ2urSDs8jxw==/com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==/oat/x86_64/base.odex)
12-30 05:06:38.003  4371  4371 I artd    : Loading /data/app/~~mzOJRJH2fJkZ2urSDs8jxw==/com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==/oat/x86_64/base.odex with executable: 0
12-30 05:06:38.008  4371  4371 I artd    : Successfully loaded /data/app/~~mzOJRJH2fJkZ2urSDs8jxw==/com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==/oat/x86_64/base.odex with executable: 0
12-30 05:06:38.008  4371  4371 I artd    : /data/app/~~mzOJRJH2fJkZ2urSDs8jxw==/com.supercell.brawlstars-skkFOqTWZoYXlU3CAsrjlA==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy filtered/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
Success
installerPackageName:     installerPackageName=null
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{905602b u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=24
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 05:06:38.643
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10211
        ApplicationExitInfo #0:
          timestamp=2026-12-30 05:07:04.094 pid=5556 realUid=10211 packageUid=10211 definingUid=10211 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 05:07:04.088  5556  5583 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 05:07:04.088  5556  5583 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5556
12-30 05:07:04.088  5556  5583 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a000076afabb82cb005620cca1ceed30eb47b82ee5008275becd831281c01000113000100
12-30 05:07:04.088  5556  5583 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 05:07:04.088  5556  5583 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 05:07:04.088  5556  5583 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 05:07:04.095  4975  5390 I Finsky:background: [101] RF::PP-Copy: Starting copy of GoogleCertificates_installtime
12-30 05:07:04.095  4975  5390 I Finsky:background: [101] RF::PP-Copy: OutputStream opened for GoogleCertificates_installtime
12-30 05:07:04.095  4975  5390 I Finsky:background: [101] RF::PP-Copy: Start copying from input stream for GoogleCertificates_installtime
12-30 05:07:04.096  5556  5583 I Process : Sending signal. PID: 5556 SIG: 9
12-30 05:07:04.097   569  5614 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 05:07:04.097  4975  5035 I Finsky:background: [57] IV2: onTaskProgress com.google.android.gms[iid:0] [isid:d71brmz7Sw-lKRllEhR9JA] status:RESOURCE_FETCH_PROGRESS, size: 33486785/115121717
12-30 05:07:04.102   569   589 D CompatChangeReporter: Compat change id reported: 296060945; UID 10144; state: ENABLED
12-30 05:07:04.108  4975  5494 I Finsky:background: [121] DU: Stored data usage stats for package com.google.android.gms; completed bytes: 370142.
12-30 05:07:04.108  4885  5011 I Finsky  : [79] SCH: job service finished with id 9208.
12-30 05:07:04.115  4975  5474 I Finsky:background: [116] CronetDownloader: onRedirectReceived
12-30 05:07:04.124  4975  5072 I Finsky:background: [67] IQ: Notifying installation update. [Package:com.google.android.gms, isid:d71brmz7Sw-lKRllEhR9JA] state:DOWNLOADING, status=DOWNLOADING, status_code=0, reason=auto_update, tsc=PT15.684S, attempt=0
12-30 05:07:04.140   569  1921 I ActivityManager: Process com.supercell.brawlstars (pid 5556) has died: fg  TOP 
12-30 05:07:04.142   569  1921 W ActivityTaskManager: ProcessRecord{8f2724 5556:com.supercell.brawlstars/u0a211} is removed with pending start ActivityRecord{d548083 u0 com.supercell.brawlstars/.GameApp t9}
--- brawlstars log tail (probe) ---
12-30 05:07:04.548   569   589 V WindowManager:         {WCT{RemoteToken{29c04d9 Task{474d200 #9 type=standard A=10211:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=9)/@0x16b3312 sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 05:07:04.630   569  1943 D CoreBackPreview: Window{c6d0a89 u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 05:07:04.650   569  1783 W InputManager-JNI: Input channel object 'c6d0a89 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 05:07:07.767  5266  5272 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/base.apk' with 1 weak references
12-30 05:07:07.767  5266  5272 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 05:07:07.770  5266  5272 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/split_config.en.apk' with 1 weak references
12-30 05:07:07.770  5266  5272 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/split_config.mdpi.apk' with 1 weak references
12-30 05:07:07.774  5266  5272 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 05:07:09.371   976   992 W ssioncontroller: ApkAssets: Deleting an ApkAssets object '<empty> and /system/framework/framework-res.apk' with 1 weak references
12-30 05:07:10.665   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/LatinIMEGooglePrebuilt/LatinIMEGooglePrebuilt.apk' with 1 weak references
12-30 05:07:10.665   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/GoogleTTS/GoogleTTS.apk' with 1 weak references
12-30 05:07:10.666   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/base.apk' with 1 weak references
12-30 05:07:10.666   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 05:07:10.666   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/split_config.en.apk' with 1 weak references
12-30 05:07:10.666   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/split_config.mdpi.apk' with 1 weak references
12-30 05:07:10.666   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/split_googleplay_asset_pack.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 05:07:01.036  5556  5556 W cell.brawlstars: Entry not found
12-30 05:07:01.037  5556  5556 W cell.brawlstars: Entry not found
12-30 05:07:01.037  5556  5556 W cell.brawlstars: Entry not found
12-30 05:07:01.039  5556  5556 W cell.brawlstars: Entry not found
12-30 05:07:04.086  5556  5583 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/base.apk=com.supercell.brawlstars
package:/data/app/~~0FFSTFd0PrayrdIfoRtJRQ==/com.brawldns.app-ESihyzvnQfFKtrio5sEd9w==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        112f6dc com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 22416b
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        112f6dc com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 67253e5
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        112f6dc com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter c5baeba
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 05:07:04.088  5556  5583 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 05:07:04.088  5556  5583 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5556
12-30 05:07:04.088  5556  5583 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a000076afabb82cb005620cca1ceed30eb47b82ee5008275becd831281c01000113000100
12-30 05:07:04.088  5556  5583 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 05:07:04.088  5556  5583 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 05:07:04.088  5556  5583 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 05:07:04.630   569  1943 D CoreBackPreview: Window{c6d0a89 u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 05:07:04.650   569  1783 W InputManager-JNI: Input channel object 'c6d0a89 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 05:07:07.767  5266  5272 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/base.apk' with 1 weak references
12-30 05:07:07.767  5266  5272 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 05:07:07.770  5266  5272 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/split_config.en.apk' with 1 weak references
12-30 05:07:07.770  5266  5272 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/split_config.mdpi.apk' with 1 weak references
12-30 05:07:07.774  5266  5272 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 05:07:10.666   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/base.apk' with 1 weak references
12-30 05:07:10.666   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 05:07:10.666   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/split_config.en.apk' with 1 weak references
12-30 05:07:10.666   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/split_config.mdpi.apk' with 1 weak references
12-30 05:07:10.666   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 05:07:11.453  4371  4452 I artd    : Dex parent of /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/base.apk is not writable: Permission denied
12-30 05:07:11.453  4371  4452 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~cBXDl9BSmPOpOmo-X-fJdg==@com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==@base.apk@classes.dex)
12-30 05:07:11.453  4371  4452 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~cBXDl9BSmPOpOmo-X-fJdg==@com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==@base.apk@classes.dex with executable: 0
12-30 05:07:11.453  4371  4452 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~cBXDl9BSmPOpOmo-X-fJdg==@com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~cBXDl9BSmPOpOmo-X-fJdg==@com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==@base.apk@classes.vdex does not exist.
12-30 05:07:11.453  4371  4452 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/oat/x86_64/base.odex)
12-30 05:07:11.453  4371  4452 I artd    : Loading /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/oat/x86_64/base.odex with executable: 0
12-30 05:07:11.454  4371  4452 I artd    : Successfully loaded /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/oat/x86_64/base.odex with executable: 0
12-30 05:07:11.454  4371  4452 I artd    : /data/app/~~cBXDl9BSmPOpOmo-X-fJdg==/com.supercell.brawlstars-f_TcGWOcKX85_U49uDixUA==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy filtered/plain did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack method=session files=4
install-create out: Success: created install session [1661606548]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{905602b u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=22
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 05:07:11.909
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10212
        ApplicationExitInfo #0:
          timestamp=2026-12-30 05:07:25.410 pid=5890 realUid=10212 packageUid=10212 definingUid=10212 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 05:07:25.409  5890  5924 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 05:07:25.409  5890  5924 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5890
12-30 05:07:25.409  5890  5924 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a000076afa8d83cb005620cca1ceed30eb47b82ee5008275becdb11181c01000113000100
12-30 05:07:25.409  5890  5924 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 05:07:25.409  5890  5924 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 05:07:25.409  5890  5924 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 05:07:25.410  1253  1253 D BoundBrokerSvc: onUnbind: Intent { act=com.google.android.gms.phenotype.service.START dat=chimera-action:/... cmp=com.google.android.gms/.chimera.PersistentApiService }
12-30 05:07:25.410   569  5930 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 05:07:25.411  5890  5924 I Process : Sending signal. PID: 5890 SIG: 9
12-30 05:07:25.425   569  1921 I ActivityManager: Process com.supercell.brawlstars (pid 5890) has died: fg  TOP 
12-30 05:07:25.425   569  1921 W ActivityTaskManager: ProcessRecord{f3c80a0 5890:com.supercell.brawlstars/u0a212} is removed with pending start ActivityRecord{b8712cf u0 com.supercell.brawlstars/.GameApp t10}
12-30 05:07:25.427  1310  1310 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 05:07:25.428   969  1014 V WindowManagerShell: Transition requested (#23): android.os.BinderProxy@4b319c6 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=10 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=173487 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@7407d87} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 23 }
12-30 05:07:25.430  1310  1310 D NexusLauncherModelDelegate: notifySmartspaceEvent: SmartspaceTargetEvent{mSmartspaceTarget=null, mSmartspaceActionId='null', mEventType=6}
12-30 05:07:25.431   374   374 I Zygote  : Process 5890 exited due to signal 9 (Killed)
12-30 05:07:25.432   569   602 I libprocessgroup: Removed cgroup /sys/fs/cgroup/uid_10212/pid_5890
12-30 05:07:25.446   569   590 D DisplayManagerService: Drop pending events for gone uid 10212
12-30 05:07:25.451   569   889 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET, states=14
12-30 05:07:25.457   569   889 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET6, states=14
--- brawlstars log tail (probe) ---
12-30 05:07:29.087   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/Velvet/Velvet.apk' with 1 weak references
12-30 05:07:29.094   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/EmulatorTalkBackOverlay/EmulatorTalkBackOverlay.apk' with 1 weak references
12-30 05:07:29.094   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/PrebuiltGmail/PrebuiltGmail.apk' with 1 weak references
12-30 05:07:29.095   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Drive/Drive.apk' with 1 weak references
12-30 05:07:29.095   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/base.apk' with 1 weak references
12-30 05:07:29.095   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 05:07:29.095   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/split_config.en.apk' with 1 weak references
12-30 05:07:29.095   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/split_config.mdpi.apk' with 1 weak references
12-30 05:07:29.467  4371  4374 I artd    : Dex parent of /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/base.apk is not writable: Permission denied
12-30 05:07:29.467  4371  4374 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~WQg9e7NlFX6fjtLGmsl9og==@com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==@base.apk@classes.dex)
12-30 05:07:29.467  4371  4374 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~WQg9e7NlFX6fjtLGmsl9og==@com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==@base.apk@classes.dex with executable: 0
12-30 05:07:29.467  4371  4374 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~WQg9e7NlFX6fjtLGmsl9og==@com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~WQg9e7NlFX6fjtLGmsl9og==@com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==@base.apk@classes.vdex does not exist.
12-30 05:07:29.467  4371  4374 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/oat/x86_64/base.odex)
12-30 05:07:29.467  4371  4374 I artd    : Loading /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/oat/x86_64/base.odex with executable: 0
12-30 05:07:29.469  4371  4374 I artd    : Successfully loaded /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/oat/x86_64/base.odex with executable: 0
12-30 05:07:29.469  4371  4374 I artd    : /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- translation/abort lines (probe) ---
12-30 05:07:23.295  5890  5890 W cell.brawlstars: Entry not found
12-30 05:07:23.311  5890  5890 W cell.brawlstars: Entry not found
12-30 05:07:23.312  5890  5890 W cell.brawlstars: Entry not found
12-30 05:07:23.911  1443  1456 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 05:07:25.409  5890  5924 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/base.apk=com.supercell.brawlstars
package:/data/app/~~0FFSTFd0PrayrdIfoRtJRQ==/com.brawldns.app-ESihyzvnQfFKtrio5sEd9w==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        be2b96c com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 838913b
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        be2b96c com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 9900b35
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        be2b96c com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 5bd1bca
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 05:07:25.409  5890  5924 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 05:07:25.409  5890  5924 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5890
12-30 05:07:25.409  5890  5924 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a000076afa8d83cb005620cca1ceed30eb47b82ee5008275becdb11181c01000113000100
12-30 05:07:25.409  5890  5924 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 05:07:25.409  5890  5924 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 05:07:25.409  5890  5924 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 05:07:29.095   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/base.apk' with 1 weak references
12-30 05:07:29.095   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 05:07:29.095   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/split_config.en.apk' with 1 weak references
12-30 05:07:29.095   569   582 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/split_config.mdpi.apk' with 1 weak references
12-30 05:07:29.467  4371  4374 I artd    : Dex parent of /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/base.apk is not writable: Permission denied
12-30 05:07:29.467  4371  4374 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~WQg9e7NlFX6fjtLGmsl9og==@com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==@base.apk@classes.dex)
12-30 05:07:29.467  4371  4374 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~WQg9e7NlFX6fjtLGmsl9og==@com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==@base.apk@classes.dex with executable: 0
12-30 05:07:29.467  4371  4374 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~WQg9e7NlFX6fjtLGmsl9og==@com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~WQg9e7NlFX6fjtLGmsl9og==@com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==@base.apk@classes.vdex does not exist.
12-30 05:07:29.467  4371  4374 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/oat/x86_64/base.odex)
12-30 05:07:29.467  4371  4374 I artd    : Loading /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/oat/x86_64/base.odex with executable: 0
12-30 05:07:29.469  4371  4374 I artd    : Successfully loaded /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/oat/x86_64/base.odex with executable: 0
12-30 05:07:29.469  4371  4374 I artd    : /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/oat/x86_64/base.odex is kOatUpToDate with filter verify
12-30 05:07:31.968  4371  4374 I artd    : Dex parent of /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/base.apk is not writable: Permission denied
12-30 05:07:31.968  4371  4374 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~WQg9e7NlFX6fjtLGmsl9og==@com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==@base.apk@classes.dex)
12-30 05:07:31.968  4371  4374 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~WQg9e7NlFX6fjtLGmsl9og==@com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==@base.apk@classes.dex with executable: 0
12-30 05:07:31.968  4371  4374 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~WQg9e7NlFX6fjtLGmsl9og==@com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~WQg9e7NlFX6fjtLGmsl9og==@com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==@base.apk@classes.vdex does not exist.
12-30 05:07:31.968  4371  4374 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/oat/x86_64/base.odex)
12-30 05:07:31.968  4371  4374 I artd    : Loading /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/oat/x86_64/base.odex with executable: 0
12-30 05:07:31.969  4371  4374 I artd    : Successfully loaded /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/oat/x86_64/base.odex with executable: 0
12-30 05:07:31.969  4371  4374 I artd    : /data/app/~~WQg9e7NlFX6fjtLGmsl9og==/com.supercell.brawlstars-RKRNBT_8uz-cKVOPwLdZaA==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy nopack/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full method=session files=5
install-create out: Success: created install session [5455342]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~reWBMtdGNN9Y_hllaxdDzQ==/com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{905602b u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=21
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 05:07:38.715
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10213
        ApplicationExitInfo #0:
          timestamp=2026-12-30 05:08:03.166 pid=6898 realUid=10213 packageUid=10213 definingUid=10213 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 05:08:03.165  6898  6916 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 05:08:03.165  6898  6916 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6898
12-30 05:08:03.165  6898  6916 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a000076afa4b88cb005620cca1ceed30eb47b82ee5008275becdf30c81c01000113000100
12-30 05:08:03.165  6898  6916 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 05:08:03.165  6898  6916 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 05:08:03.165  6898  6916 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 05:08:03.166   569  6938 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 05:08:03.169  6898  6916 I Process : Sending signal. PID: 6898 SIG: 9
12-30 05:08:03.184   569  1943 I ActivityManager: Process com.supercell.brawlstars (pid 6898) has died: fg  TOP 
12-30 05:08:03.185   569  1943 W ActivityTaskManager: ProcessRecord{6fe49bf 6898:com.supercell.brawlstars/u0a213} is removed with pending start ActivityRecord{de96a63 u0 com.supercell.brawlstars/.GameApp t11}
12-30 05:08:03.187   969  1014 V WindowManagerShell: Transition requested (#30): android.os.BinderProxy@4fa56df TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=11 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=210369 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@4891f2c} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 30 }
12-30 05:08:03.187  1310  1310 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 05:08:03.193   374   374 I Zygote  : Process 6898 exited due to signal 9 (Killed)
12-30 05:08:03.194   569   590 D DisplayManagerService: Drop pending events for gone uid 10213
12-30 05:08:03.195   569   889 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET, states=14
12-30 05:08:03.196   569   889 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET6, states=14
12-30 05:08:03.196   569   889 D InetDiagMessage: Destroyed live tcp sockets for uids={10213} in 1ms
12-30 05:08:03.196   569   889 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET, states=14
12-30 05:08:03.197   569   667 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 188630809)
--- brawlstars log tail (probe) ---
12-30 05:08:04.718  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Maps/Maps.apk' with 1 weak references
12-30 05:08:04.718  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Photos/Photos.apk' with 1 weak references
12-30 05:08:04.718  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/WellbeingPrebuilt/WellbeingPrebuilt.apk' with 1 weak references
12-30 05:08:04.718  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/YouTubeMusicPrebuilt/YouTubeMusicPrebuilt.apk' with 1 weak references
12-30 05:08:04.718  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/CalendarGooglePrebuilt/CalendarGooglePrebuilt.apk' with 1 weak references
12-30 05:08:04.718  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/GoogleContacts/GoogleContacts.apk' with 1 weak references
12-30 05:08:04.719  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/PrebuiltDeskClockGoogle/PrebuiltDeskClockGoogle.apk' with 1 weak references
12-30 05:08:04.719  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/SettingsIntelligenceGooglePrebuilt/SettingsIntelligenceGooglePrebuilt.apk' with 1 weak references
12-30 05:08:04.719  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/YouTube/YouTube.apk' with 1 weak references
12-30 05:08:04.720  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/DevicePersonalizationPrebuiltPixel2021-aiai_20240329.00_RC16/DevicePersonalizationPrebuiltPixel2021-aiai_20240329.00_RC16.apk' with 1 weak references
12-30 05:08:04.720  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~reWBMtdGNN9Y_hllaxdDzQ==/com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==/base.apk' with 1 weak references
12-30 05:08:04.720  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~reWBMtdGNN9Y_hllaxdDzQ==/com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==/split_config.arm64_v8a.apk' with 1 weak references
12-30 05:08:04.720  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~reWBMtdGNN9Y_hllaxdDzQ==/com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==/split_config.en.apk' with 1 weak references
12-30 05:08:04.720  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~reWBMtdGNN9Y_hllaxdDzQ==/com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==/split_config.mdpi.apk' with 1 weak references
12-30 05:08:04.720  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~reWBMtdGNN9Y_hllaxdDzQ==/com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 05:08:06.529   976   992 W ssioncontroller: ApkAssets: Deleting an ApkAssets object '<empty> and /system/framework/framework-res.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 05:07:59.089  6672  6678 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 05:08:00.105  6898  6898 W cell.brawlstars: Entry not found
12-30 05:08:00.105  6898  6898 W cell.brawlstars: Entry not found
12-30 05:08:00.106  6898  6898 W cell.brawlstars: Entry not found
12-30 05:08:00.107  6898  6898 W cell.brawlstars: Entry not found
12-30 05:08:01.057  6672  6678 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 05:08:03.164  6898  6916 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~0FFSTFd0PrayrdIfoRtJRQ==/com.brawldns.app-ESihyzvnQfFKtrio5sEd9w==/base.apk=com.brawldns.app
package:/data/app/~~reWBMtdGNN9Y_hllaxdDzQ==/com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        d5f03f1 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter ec3ed44
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        d5f03f1 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 20e4bd6
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        d5f03f1 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 8b5ae57
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 05:08:03.165  6898  6916 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 05:08:03.165  6898  6916 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6898
12-30 05:08:03.165  6898  6916 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a000076afa4b88cb005620cca1ceed30eb47b82ee5008275becdf30c81c01000113000100
12-30 05:08:03.165  6898  6916 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 05:08:03.165  6898  6916 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 05:08:03.165  6898  6916 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 05:08:03.185   569  1943 W ActivityTaskManager: ProcessRecord{6fe49bf 6898:com.supercell.brawlstars/u0a213} is removed with pending start ActivityRecord{de96a63 u0 com.supercell.brawlstars/.GameApp t11}
12-30 05:08:03.187   969  1014 V WindowManagerShell: Transition requested (#30): android.os.BinderProxy@4fa56df TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=11 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=210369 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@4891f2c} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 30 }
12-30 05:08:03.197   569   667 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 188630809)
12-30 05:08:03.451   569   589 V WindowManager: Sent Transition (#30) createdAt=12-30 05:08:03.185 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=11 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=210369 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{99c2d68 Task{65ea660 #11 type=standard A=10213:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 30 }
12-30 05:08:03.451   569   589 V WindowManager:         {WCT{RemoteToken{99c2d68 Task{65ea660 #11 type=standard A=10213:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=11)/@0x993357c sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 05:08:03.656   569   584 D CoreBackPreview: Window{41cd4c0 u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 05:08:03.674   569  1922 W InputManager-JNI: Input channel object '41cd4c0 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 05:08:04.720  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~reWBMtdGNN9Y_hllaxdDzQ==/com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==/base.apk' with 1 weak references
12-30 05:08:04.720  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~reWBMtdGNN9Y_hllaxdDzQ==/com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==/split_config.arm64_v8a.apk' with 1 weak references
12-30 05:08:04.720  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~reWBMtdGNN9Y_hllaxdDzQ==/com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==/split_config.en.apk' with 1 weak references
12-30 05:08:04.720  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~reWBMtdGNN9Y_hllaxdDzQ==/com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==/split_config.mdpi.apk' with 1 weak references
12-30 05:08:04.720  1310  1316 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~reWBMtdGNN9Y_hllaxdDzQ==/com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 05:08:09.273  4371  4452 I artd    : Dex parent of /data/app/~~reWBMtdGNN9Y_hllaxdDzQ==/com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==/base.apk is not writable: Permission denied
12-30 05:08:09.273  4371  4452 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~reWBMtdGNN9Y_hllaxdDzQ==@com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==@base.apk@classes.dex)
12-30 05:08:09.273  4371  4452 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~reWBMtdGNN9Y_hllaxdDzQ==@com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==@base.apk@classes.dex with executable: 0
12-30 05:08:09.273  4371  4452 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~reWBMtdGNN9Y_hllaxdDzQ==@com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~reWBMtdGNN9Y_hllaxdDzQ==@com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==@base.apk@classes.vdex does not exist.
12-30 05:08:09.273  4371  4452 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~reWBMtdGNN9Y_hllaxdDzQ==/com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==/oat/x86_64/base.odex)
12-30 05:08:09.273  4371  4452 I artd    : Loading /data/app/~~reWBMtdGNN9Y_hllaxdDzQ==/com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==/oat/x86_64/base.odex with executable: 0
12-30 05:08:09.275  4371  4452 I artd    : Successfully loaded /data/app/~~reWBMtdGNN9Y_hllaxdDzQ==/com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==/oat/x86_64/base.odex with executable: 0
12-30 05:08:09.275  4371  4452 I artd    : /data/app/~~reWBMtdGNN9Y_hllaxdDzQ==/com.supercell.brawlstars-U06pot7q-8lYTfkSd4hZGw==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy full/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
Success
installerPackageName:     installerPackageName=null
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{905602b u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t7} tcp_lines=21
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 05:08:09.497
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10214
        ApplicationExitInfo #0:
          timestamp=2026-12-30 05:08:21.657 pid=7143 realUid=10214 packageUid=10214 definingUid=10214 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 05:08:21.656  7143  7168 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 05:08:21.656  7143  7168 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7143
12-30 05:08:21.656  7143  7168 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a000076afad97dcb005620cca1ceed30eb47b82ee5008275becd651781c01000113000100
12-30 05:08:21.656  7143  7168 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 05:08:21.656  7143  7168 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 05:08:21.656  7143  7168 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 05:08:21.657   569  7195 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 05:08:21.658  7143  7168 I Process : Sending signal. PID: 7143 SIG: 9
12-30 05:08:21.670   374   374 I Zygote  : Process 7143 exited due to signal 9 (Killed)
12-30 05:08:21.670   569  2655 I ActivityManager: Process com.supercell.brawlstars (pid 7143) has died: fg  TOP 
12-30 05:08:21.670   569  2655 W ActivityTaskManager: ProcessRecord{3a52c03 7143:com.supercell.brawlstars/u0a214} is removed with pending start ActivityRecord{d13104d u0 com.supercell.brawlstars/.GameApp t12}
12-30 05:08:21.670   569   602 I libprocessgroup: Removed cgroup /sys/fs/cgroup/uid_10214/pid_7143
12-30 05:08:21.671  1310  1310 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 05:08:21.673   969  1014 V WindowManagerShell: Transition requested (#34): android.os.BinderProxy@be5e042 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=12 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=230226 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@40c853} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 34 }
12-30 05:08:21.675   569   590 D DisplayManagerService: Drop pending events for gone uid 10214
12-30 05:08:21.676   969  1014 D WindowManagerShell: onFixedRotationStarted: null, state=PipTransitionState(mState=undefined, mInSwipePipToHomeTransition=false)
12-30 05:08:21.677   569   889 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET, states=14
12-30 05:08:21.677   569   889 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET6, states=14
12-30 05:08:21.677   569   889 D InetDiagMessage: Destroyed live tcp sockets for uids={10214} in 1ms
--- brawlstars log tail (probe) ---
12-30 05:08:20.786  6672  6678 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /system/app/PrintSpooler/PrintSpooler.apk' with 1 weak references
12-30 05:08:20.786  6672  6678 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /system/app/BasicDreams/BasicDreams.apk' with 1 weak references
12-30 05:08:20.786  6672  6678 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /system/priv-app/InputDevices/InputDevices.apk' with 1 weak references
12-30 05:08:20.786  6672  6678 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/base.apk' with 1 weak references
12-30 05:08:20.786  6672  6678 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/split_config.arm64_v8a.apk' with 1 weak references
12-30 05:08:20.786  6672  6678 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/split_config.en.apk' with 1 weak references
12-30 05:08:20.786  6672  6678 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/split_config.mdpi.apk' with 1 weak references
12-30 05:08:20.786  6672  6678 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 05:08:21.656  7143  7168 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7143
12-30 05:08:21.670   569  2655 I ActivityManager: Process com.supercell.brawlstars (pid 7143) has died: fg  TOP 
12-30 05:08:21.670   569  2655 W ActivityTaskManager: ProcessRecord{3a52c03 7143:com.supercell.brawlstars/u0a214} is removed with pending start ActivityRecord{d13104d u0 com.supercell.brawlstars/.GameApp t12}
12-30 05:08:21.673   969  1014 V WindowManagerShell: Transition requested (#34): android.os.BinderProxy@be5e042 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=12 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=230226 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@40c853} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 34 }
12-30 05:08:21.677   569   667 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 53876755)
12-30 05:08:21.825   569   589 V WindowManager: Sent Transition (#34) createdAt=12-30 05:08:21.670 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=12 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=230226 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{c259a35 Task{8a39702 #12 type=standard A=10214:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 34 }
12-30 05:08:21.825   569   589 V WindowManager:         {WCT{RemoteToken{c259a35 Task{8a39702 #12 type=standard A=10214:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=12)/@0x982ced4 sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 05:08:21.935   569  1943 W InputManager-JNI: Input channel object '16c0444 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
--- translation/abort lines (probe) ---
12-30 05:08:19.617  7143  7143 W cell.brawlstars: Entry not found
12-30 05:08:19.617  7143  7143 W cell.brawlstars: Entry not found
12-30 05:08:19.618  7143  7143 W cell.brawlstars: Entry not found
12-30 05:08:19.619  7143  7143 W cell.brawlstars: Entry not found
12-30 05:08:20.772  6672  6678 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 05:08:21.656  7143  7168 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/base.apk=com.supercell.brawlstars
package:/data/app/~~0FFSTFd0PrayrdIfoRtJRQ==/com.brawldns.app-ESihyzvnQfFKtrio5sEd9w==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        b245364 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter cc48d93
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        b245364 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 33829cd
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        b245364 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter d347282
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 05:08:21.656  7143  7168 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 05:08:21.656  7143  7168 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7143
12-30 05:08:21.656  7143  7168 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a000076afad97dcb005620cca1ceed30eb47b82ee5008275becd651781c01000113000100
12-30 05:08:21.656  7143  7168 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 05:08:21.656  7143  7168 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 05:08:21.656  7143  7168 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 05:08:20.786  6672  6678 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/split_config.arm64_v8a.apk' with 1 weak references
12-30 05:08:20.786  6672  6678 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/split_config.en.apk' with 1 weak references
12-30 05:08:20.786  6672  6678 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/split_config.mdpi.apk' with 1 weak references
12-30 05:08:20.786  6672  6678 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 05:08:21.656  7143  7168 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7143
12-30 05:08:21.670   569  2655 I ActivityManager: Process com.supercell.brawlstars (pid 7143) has died: fg  TOP 
12-30 05:08:21.670   569  2655 W ActivityTaskManager: ProcessRecord{3a52c03 7143:com.supercell.brawlstars/u0a214} is removed with pending start ActivityRecord{d13104d u0 com.supercell.brawlstars/.GameApp t12}
12-30 05:08:21.673   969  1014 V WindowManagerShell: Transition requested (#34): android.os.BinderProxy@be5e042 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=12 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=230226 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@40c853} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 34 }
12-30 05:08:21.677   569   667 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 53876755)
12-30 05:08:21.825   569   589 V WindowManager: Sent Transition (#34) createdAt=12-30 05:08:21.670 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=12 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=230226 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{c259a35 Task{8a39702 #12 type=standard A=10214:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=null topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 34 }
12-30 05:08:21.825   569   589 V WindowManager:         {WCT{RemoteToken{c259a35 Task{8a39702 #12 type=standard A=10214:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=12)/@0x982ced4 sb=Rect(0, 0 - 1920, 1080) eb=Rect(0, 0 - 1920, 1080) d=0 taskParent=-1},
12-30 05:08:21.935   569  1943 W InputManager-JNI: Input channel object '16c0444 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 05:08:27.969  4371  4452 I artd    : Dex parent of /data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/base.apk is not writable: Permission denied
12-30 05:08:27.969  4371  4452 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~CTnypbJNQjxIa1yiEzfwkw==@com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==@base.apk@classes.dex)
12-30 05:08:27.969  4371  4452 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~CTnypbJNQjxIa1yiEzfwkw==@com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==@base.apk@classes.dex with executable: 0
12-30 05:08:27.969  4371  4452 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~CTnypbJNQjxIa1yiEzfwkw==@com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~CTnypbJNQjxIa1yiEzfwkw==@com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==@base.apk@classes.vdex does not exist.
12-30 05:08:27.969  4371  4452 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/oat/x86_64/base.odex)
12-30 05:08:27.969  4371  4452 I artd    : Loading /data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/oat/x86_64/base.odex with executable: 0
12-30 05:08:27.970  4371  4452 I artd    : Successfully loaded /data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/oat/x86_64/base.odex with executable: 0
12-30 05:08:27.970  4371  4452 I artd    : /data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> game install strategy used: none
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
game version:     versionName=56.250
game paths: package:/data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/base.apk package:/data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/split_config.arm64_v8a.apk package:/data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/split_config.en.apk package:/data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/split_config.mdpi.apk package:/data/app/~~CTnypbJNQjxIa1yiEzfwkw==/com.supercell.brawlstars-NzQbupshFxehWTTHf24T-A==/split_googleplay_asset_pack.apk 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)

---
## Run 52715769006 (Linux/X64) — 2026-12-30T09:14:33Z — sha 5121b68
=== host-side GPT partition build.prop patch (v17) ===
debugfs=/usr/sbin/debugfs dump_erofs=MISSING mkfs_erofs=MISSING
/home/runner/work/_temp/d16da8db-f804-4043-8362-07664910b57f.sh: line 6: dump.erofs: command not found
Selecting previously unselected package erofs-utils.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 214874 files and directories currently installed.)
Preparing to unpack .../erofs-utils_1.9.1-1_amd64v3.deb ...
Unpacking erofs-utils (1.9.1-1) ...
Setting up erofs-utils (1.9.1-1) ...
Processing triggers for man-db (2.13.1-1build1) ...
Not building database; man-db/auto-update is not 'true'.

Running kernel seems to be up-to-date.

Restarting services...

Service restarts being deferred:
 systemctl restart hosted-compute-agent.service

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
--- dump.erofs help ---
Usage: dump.erofs [OPTIONS] IMAGE
Dump erofs layout from IMAGE.

General options:
 -V, --version   print the version number of dump.erofs and exit
 -h, --help      display this help and exit

 -S              show statistic information of the image
 -e              show extent info (INODE required)
 -s              show information about superblock
 --blkid-udev    print block device attributes for easy import into the udev environment
 --device=X      specify an extra device to be used together
 --ls            show directory contents (INODE required)
 --cat           show file contents (INODE required)
 --nid=#         show the target inode info of nid #
 --offset=#      skip # bytes at the beginning of IMAGE
 --path=X        show the target inode info of path X
total 2213056
drwxr-xr-x 3 runner runner       4096 Dec 30 09:03 .
drwxr-xr-x 3 runner runner       4096 Dec 30 09:03 ..
-rw-r--r-- 1 runner runner   20019141 Dec 30 09:03 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 09:03 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 30 09:03 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 30 09:03 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 09:03 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 09:03 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 30 09:03 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 09:03 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 30 09:03 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 30 09:03 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 30 09:03 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 30 09:03 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 30 09:03 vendor.img
# GPT system.img sector=512 name='vbmeta' start=2048 size=1048576
# GPT system.img sector=512 name='super' start=4096 size=2151677952
# GPT vendor.img sector=512 name='vendor' start=2048 size=49283072
--- partition manifest ---
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/system.img	4096	2151677952	/tmp/part_system.img_super.img	super
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/vendor.img	2048	49283072	/tmp/part_vendor.img_vendor.img	vendor
bytepatch super: b'sdk_gphone64_x86_64' x46
bytepatch super: b'sdk_gphone64' x1
bytepatch super: b'emu64xa' x29
bytepatch super: total=76 size=2151677952
wrote back super into /usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/system.img at sector 4096 newsize=2151677952 max=2151677952
part vendor fs: EROFS filesystem, compat: SB_CHKSUM MTIME, blocksize=12, exslots=0, uuid=85F2141A-FC7D-835C-A87D-BAB510F4F30E, incompat: LZ4_0PADDING BIG_PCLUSTER
bytepatch vendor: b'sdk_gphone64_x86_64' x17
bytepatch vendor: b'emu64xa' x16
bytepatch vendor: total=33 size=49283072
wrote back vendor into /usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/vendor.img at sector 2048 newsize=49283072 max=49283072
host build.prop after patch:
ro.system.build.fingerprint=google/pixel_6/pixel_6:13/TQ3A.230805.001/10316587:user/release-keys
ro.build.version.preview_sdk_fingerprint=REL
# ro.build.product is obsolete; use ro.product.device
GPT build.prop patch done

---
## Run 52722245038 (Linux/X64) — 2026-12-30T09:56:10Z — sha 2019d6a
=== host-side GPT partition build.prop patch (v17) ===
debugfs=/usr/sbin/debugfs dump_erofs=MISSING mkfs_erofs=MISSING
/home/runner/work/_temp/53631dce-bc00-4883-abcf-f3c2b7b3db31.sh: line 6: dump.erofs: command not found
Selecting previously unselected package erofs-utils.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 214874 files and directories currently installed.)
Preparing to unpack .../erofs-utils_1.9.1-1_amd64v3.deb ...
Unpacking erofs-utils (1.9.1-1) ...
Setting up erofs-utils (1.9.1-1) ...
Processing triggers for man-db (2.13.1-1build1) ...
Not building database; man-db/auto-update is not 'true'.

Running kernel seems to be up-to-date.

Restarting services...

Service restarts being deferred:
 systemctl restart hosted-compute-agent.service

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
--- dump.erofs help ---
Usage: dump.erofs [OPTIONS] IMAGE
Dump erofs layout from IMAGE.

General options:
 -V, --version   print the version number of dump.erofs and exit
 -h, --help      display this help and exit

 -S              show statistic information of the image
 -e              show extent info (INODE required)
 -s              show information about superblock
 --blkid-udev    print block device attributes for easy import into the udev environment
 --device=X      specify an extra device to be used together
 --ls            show directory contents (INODE required)
 --cat           show file contents (INODE required)
 --nid=#         show the target inode info of nid #
 --offset=#      skip # bytes at the beginning of IMAGE
 --path=X        show the target inode info of path X
total 2213052
drwxr-xr-x 3 runner runner       4096 Dec 30 09:44 .
drwxr-xr-x 3 runner runner       4096 Dec 30 09:44 ..
-rw-r--r-- 1 runner runner   20019141 Dec 30 09:44 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 09:44 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 30 09:44 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 30 09:44 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 09:44 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 09:44 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 30 09:44 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 09:44 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 30 09:44 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 30 09:44 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 30 09:44 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 30 09:44 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 30 09:44 vendor.img
# GPT system.img sector=512 name='vbmeta' start=2048 size=1048576
# GPT system.img sector=512 name='super' start=4096 size=2151677952
# GPT vendor.img sector=512 name='vendor' start=2048 size=49283072
--- partition manifest ---
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/system.img	4096	2151677952	/tmp/part_system.img_super.img	super
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/vendor.img	2048	49283072	/tmp/part_vendor.img_vendor.img	vendor
bytepatch super: target=b'sdk_gphone64' x1 line=b"ro.product.system.brand=google\x1f\x00\x00qdevice=\xab\x00/ic!\x00\x00\xefmanufacturer=GG\x00\x05\xdfmodel=mainlin!\x00\x01Iname \x00\x03\x18\x00\x04'\x00\xff\rcpu.abilist=x86_64,arm64-v8a/\x00\x0b?32=!\x00\x0b/64"
bytepatch super: target=b'emu64xa' x1 line=b"ro.product.system.brand=google\x1f\x00\x00qdevice=\xab\x00/ic!\x00\x00\xefmanufacturer=GG\x00\x05\xdfmodel=mainlin!\x00\x01Iname \x00\x03\x18\x00\x04'\x00\xff\rcpu.abilist=x86_64,arm64-v8a/\x00\x0b?32=!\x00\x0b/64"
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.vendor.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor.name=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.vendor_dlkm.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor_dlkm.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor_dlkm.name=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.vendor_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.vendor_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.odm.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm.name=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.odm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.odm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.odm_dlkm.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm_dlkm.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm_dlkm.name=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.odm_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.odm_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.system_ext.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.system_ext.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.system_ext.name=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.system_ext.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.system_ext.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.product.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.product.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.product.name=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.system_dlkm.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.system_dlkm.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.system_dlkm.name=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.system_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.system_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: total=37 size=2151677952
wrote back super into /usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/system.img at sector 4096 newsize=2151677952 max=2151677952
part vendor fs: EROFS filesystem, compat: SB_CHKSUM MTIME, blocksize=12, exslots=0, uuid=85F2141A-FC7D-835C-A87D-BAB510F4F30E, incompat: LZ4_0PADDING BIG_PCLUSTER
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.product.vendor.device=emu64xa'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor.model=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor.name=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.product.vendor_dlkm.device=emu64xa'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor_dlkm.model=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor_dlkm.name=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.vendor_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.vendor_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.product.odm.device=emu64xa'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm.model=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm.name=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.odm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.odm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.product.odm_dlkm.device=emu64xa'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm_dlkm.model=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm_dlkm.name=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.odm_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.odm_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: total=20 size=49283072
wrote back vendor into /usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/vendor.img at sector 2048 newsize=49283072 max=49283072
host build.prop after patch:
ro.system.build.fingerprint=google/pixel_6/pixel_6:13/TQ3A.230805.001/10316587:user/release-keys
ro.build.version.preview_sdk_fingerprint=REL
# ro.build.product is obsolete; use ro.product.device
--- ramdisk.img format ---
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/ramdisk.img: LZ4 compressed data (v0.1-v0.9)
-rw-r--r-- 1 runner runner 1860748 Dec 30 09:44 /usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/ramdisk.img
--- erofs superblock sanity (vendor part copy) ---
Filesystem magic number:                      0xE0F5E1E2
Filesystem blocksize:                         4096
Filesystem blocks:                            11656
Filesystem inode metadata start block:        0
Filesystem shared xattr metadata start block: 0
Filesystem root nid:                          45
Filesystem compr_algs:                        lz4
Filesystem sb_size:                           128
Filesystem inode count:                       785
Filesystem created:                           Thu Jan  1 00:00:00 2009
Filesystem compatible features:               sb_csum mtime xattr_filter 
Filesystem incompatible features:             lz4_0padding compr_cfgs big_pcluster 
Filesystem UUID:                              1a14f285-7dfc-5c83-a87d-bab510f4f30e
Required upstream Linux kernel version:       5.13
GPT build.prop patch done

---
## Run 52730079757 (Linux/X64) — 2026-12-30T10:44:41Z — sha 076fbdb
=== host-side GPT partition build.prop patch (v17) ===
debugfs=/usr/sbin/debugfs dump_erofs=MISSING mkfs_erofs=MISSING
/home/runner/work/_temp/655dacda-a766-47b7-8b60-596b2a18ffc1.sh: line 6: dump.erofs: command not found
Selecting previously unselected package erofs-utils.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 214874 files and directories currently installed.)
Preparing to unpack .../erofs-utils_1.9.1-1_amd64v3.deb ...
Unpacking erofs-utils (1.9.1-1) ...
Setting up erofs-utils (1.9.1-1) ...
Processing triggers for man-db (2.13.1-1build1) ...
Not building database; man-db/auto-update is not 'true'.

Running kernel seems to be up-to-date.

Restarting services...

Service restarts being deferred:
 systemctl restart hosted-compute-agent.service

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
--- dump.erofs help ---
Usage: dump.erofs [OPTIONS] IMAGE
Dump erofs layout from IMAGE.

General options:
 -V, --version   print the version number of dump.erofs and exit
 -h, --help      display this help and exit

 -S              show statistic information of the image
 -e              show extent info (INODE required)
 -s              show information about superblock
 --blkid-udev    print block device attributes for easy import into the udev environment
 --device=X      specify an extra device to be used together
 --ls            show directory contents (INODE required)
 --cat           show file contents (INODE required)
 --nid=#         show the target inode info of nid #
 --offset=#      skip # bytes at the beginning of IMAGE
 --path=X        show the target inode info of path X
total 2213052
drwxr-xr-x 3 runner runner       4096 Dec 30 10:33 .
drwxr-xr-x 3 runner runner       4096 Dec 30 10:33 ..
-rw-r--r-- 1 runner runner   20019141 Dec 30 10:33 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 10:33 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 30 10:33 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 30 10:33 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 10:33 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 10:33 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 30 10:33 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 10:33 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 30 10:33 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 30 10:33 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 30 10:33 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 30 10:33 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 30 10:33 vendor.img
# GPT system.img sector=512 name='vbmeta' start=2048 size=1048576
# GPT system.img sector=512 name='super' start=4096 size=2151677952
# GPT vendor.img sector=512 name='vendor' start=2048 size=49283072
--- partition manifest ---
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/system.img	4096	2151677952	/tmp/part_system.img_super.img	super
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/vendor.img	2048	49283072	/tmp/part_vendor.img_vendor.img	vendor
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.vendor.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor.name=sdk_gphone64_x86_64'
bytepatch super: abilist b'x86_64,arm64-v8a' -> b'arm64-v8a,arm64v' line=b'ro.vendor.product.cpu.abilist=x86_64,arm64-v8a'
bytepatch super: abilist b'x86_64,arm64-v8a' -> b'arm64-v8a,arm64v' line=b'ro.vendor.product.cpu.abilist64=x86_64,arm64-v8a'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.vendor_dlkm.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor_dlkm.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor_dlkm.name=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.vendor_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.vendor_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.odm.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm.name=sdk_gphone64_x86_64'
bytepatch super: abilist b'x86_64,arm64-v8a' -> b'arm64-v8a,arm64v' line=b'ro.odm.product.cpu.abilist=x86_64,arm64-v8a'
bytepatch super: abilist b'x86_64,arm64-v8a' -> b'arm64-v8a,arm64v' line=b'ro.odm.product.cpu.abilist64=x86_64,arm64-v8a'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.odm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.odm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.odm_dlkm.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm_dlkm.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm_dlkm.name=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.odm_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.odm_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.system_ext.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.system_ext.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.system_ext.name=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.system_ext.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.system_ext.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.product.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.product.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.product.name=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.system_dlkm.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.system_dlkm.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.system_dlkm.name=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.system_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.system_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: total=39 size=2151677952
wrote back super into /usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/system.img at sector 4096 newsize=2151677952 max=2151677952
part vendor fs: EROFS filesystem, compat: SB_CHKSUM MTIME, blocksize=12, exslots=0, uuid=85F2141A-FC7D-835C-A87D-BAB510F4F30E, incompat: LZ4_0PADDING BIG_PCLUSTER
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.product.vendor.device=emu64xa'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor.model=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor.name=sdk_gphone64_x86_64'
bytepatch vendor: abilist b'x86_64,arm64-v8a' -> b'arm64-v8a,arm64v' line=b'ro.vendor.product.cpu.abilist=x86_64,arm64-v8a'
bytepatch vendor: abilist b'x86_64,arm64-v8a' -> b'arm64-v8a,arm64v' line=b'ro.vendor.product.cpu.abilist64=x86_64,arm64-v8a'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.product.vendor_dlkm.device=emu64xa'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor_dlkm.model=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor_dlkm.name=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.vendor_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.vendor_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.product.odm.device=emu64xa'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm.model=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm.name=sdk_gphone64_x86_64'
bytepatch vendor: abilist b'x86_64,arm64-v8a' -> b'arm64-v8a,arm64v' line=b'ro.odm.product.cpu.abilist=x86_64,arm64-v8a'
bytepatch vendor: abilist b'x86_64,arm64-v8a' -> b'arm64-v8a,arm64v' line=b'ro.odm.product.cpu.abilist64=x86_64,arm64-v8a'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.odm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.odm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.product.odm_dlkm.device=emu64xa'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm_dlkm.model=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm_dlkm.name=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.odm_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.odm_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: total=24 size=49283072
wrote back vendor into /usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/vendor.img at sector 2048 newsize=49283072 max=49283072
host build.prop after patch:
ro.system.build.fingerprint=google/pixel_6/pixel_6:13/TQ3A.230805.001/10316587:user/release-keys
ro.build.version.preview_sdk_fingerprint=REL
# ro.build.product is obsolete; use ro.product.device
--- ramdisk.img format ---
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/ramdisk.img: LZ4 compressed data (v0.1-v0.9)
-rw-r--r-- 1 runner runner 1860748 Dec 30 10:33 /usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/ramdisk.img
--- erofs superblock sanity (vendor part copy) ---
Filesystem magic number:                      0xE0F5E1E2
Filesystem blocksize:                         4096
Filesystem blocks:                            11656
Filesystem inode metadata start block:        0
Filesystem shared xattr metadata start block: 0
Filesystem root nid:                          45
Filesystem compr_algs:                        lz4
Filesystem sb_size:                           128
Filesystem inode count:                       785
Filesystem created:                           Thu Jan  1 00:00:00 2009
Filesystem compatible features:               sb_csum mtime xattr_filter 
Filesystem incompatible features:             lz4_0padding compr_cfgs big_pcluster 
Filesystem UUID:                              1a14f285-7dfc-5c83-a87d-bab510f4f30e
Required upstream Linux kernel version:       5.13
--- plaintext probe-key scan (carved parts + images) ---
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/encryptionkey.img {'ro.bootimage.build.fingerprint': 0, 'ro.boot.serialno': 0, 'qemu.hw.mainkeys': 0, 'qemu.sf.lcd_density': 0, 'vendor.qemu.sf.fake_camera': 0, 'vendor.qemu.timezone': 0, 'ro.kernel.qemu': 0, 'sdk_gphone64_x86_64': 0, 'cpu.abilist': 0}
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/ramdisk.img {'ro.bootimage.build.fingerprint': 0, 'ro.boot.serialno': 0, 'qemu.hw.mainkeys': 0, 'qemu.sf.lcd_density': 0, 'vendor.qemu.sf.fake_camera': 0, 'vendor.qemu.timezone': 0, 'ro.kernel.qemu': 0, 'sdk_gphone64_x86_64': 1, 'cpu.abilist': 0}
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/system.img {'ro.bootimage.build.fingerprint': 0, 'ro.boot.serialno': 0, 'qemu.hw.mainkeys': 1, 'qemu.sf.lcd_density': 0, 'vendor.qemu.sf.fake_camera': 1, 'vendor.qemu.timezone': 1, 'ro.kernel.qemu': 2, 'sdk_gphone64_x86_64': 30, 'cpu.abilist': 20}
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/vendor.img {'ro.bootimage.build.fingerprint': 0, 'ro.boot.serialno': 0, 'qemu.hw.mainkeys': 0, 'qemu.sf.lcd_density': 0, 'vendor.qemu.sf.fake_camera': 1, 'vendor.qemu.timezone': 1, 'ro.kernel.qemu': 1, 'sdk_gphone64_x86_64': 5, 'cpu.abilist': 9}
GPT build.prop patch done

---
## Run 52733713421 (Linux/X64) — 2026-12-30T11:03:50Z — sha e903e3b
=== host-side GPT partition build.prop patch (v17) ===
debugfs=/usr/sbin/debugfs dump_erofs=MISSING mkfs_erofs=MISSING
/home/runner/work/_temp/de95f03d-9016-4ead-af72-91872d2b416f.sh: line 6: dump.erofs: command not found
Selecting previously unselected package erofs-utils.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 214874 files and directories currently installed.)
Preparing to unpack .../erofs-utils_1.9.1-1_amd64v3.deb ...
Unpacking erofs-utils (1.9.1-1) ...
Setting up erofs-utils (1.9.1-1) ...
Processing triggers for man-db (2.13.1-1build1) ...
Not building database; man-db/auto-update is not 'true'.

Running kernel seems to be up-to-date.

Restarting services...

Service restarts being deferred:
 systemctl restart hosted-compute-agent.service

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
--- dump.erofs help ---
Usage: dump.erofs [OPTIONS] IMAGE
Dump erofs layout from IMAGE.

General options:
 -V, --version   print the version number of dump.erofs and exit
 -h, --help      display this help and exit

 -S              show statistic information of the image
 -e              show extent info (INODE required)
 -s              show information about superblock
 --blkid-udev    print block device attributes for easy import into the udev environment
 --device=X      specify an extra device to be used together
 --ls            show directory contents (INODE required)
 --cat           show file contents (INODE required)
 --nid=#         show the target inode info of nid #
 --offset=#      skip # bytes at the beginning of IMAGE
 --path=X        show the target inode info of path X
total 2213052
drwxr-xr-x 3 runner runner       4096 Dec 30 10:52 .
drwxr-xr-x 3 runner runner       4096 Dec 30 10:52 ..
-rw-r--r-- 1 runner runner   20019141 Dec 30 10:52 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 10:52 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 30 10:52 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 30 10:52 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 10:52 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 10:52 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 30 10:52 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 10:52 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 30 10:52 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 30 10:52 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 30 10:52 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 30 10:52 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 30 10:52 vendor.img
# GPT system.img sector=512 name='vbmeta' start=2048 size=1048576
# GPT system.img sector=512 name='super' start=4096 size=2151677952
# GPT vendor.img sector=512 name='vendor' start=2048 size=49283072
--- partition manifest ---
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/system.img	4096	2151677952	/tmp/part_system.img_super.img	super
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/vendor.img	2048	49283072	/tmp/part_vendor.img_vendor.img	vendor
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.vendor.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor.name=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.vendor_dlkm.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor_dlkm.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor_dlkm.name=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.vendor_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.vendor_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.odm.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm.name=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.odm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.odm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.odm_dlkm.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm_dlkm.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm_dlkm.name=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.odm_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.odm_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.system_ext.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.system_ext.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.system_ext.name=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.system_ext.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.system_ext.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.product.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.product.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.product.name=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.product.system_dlkm.device=emu64xa'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.system_dlkm.model=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.system_dlkm.name=sdk_gphone64_x86_64'
bytepatch super: target=b'sdk_gphone64_x86_64' x1 line=b'ro.system_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: target=b'emu64xa' x1 line=b'ro.system_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch super: total=35 size=2151677952
wrote back super into /usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/system.img at sector 4096 newsize=2151677952 max=2151677952
part vendor fs: EROFS filesystem, compat: SB_CHKSUM MTIME, blocksize=12, exslots=0, uuid=85F2141A-FC7D-835C-A87D-BAB510F4F30E, incompat: LZ4_0PADDING BIG_PCLUSTER
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.product.vendor.device=emu64xa'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor.model=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor.name=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.product.vendor_dlkm.device=emu64xa'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor_dlkm.model=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.vendor_dlkm.name=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.vendor_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.vendor_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.product.odm.device=emu64xa'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm.model=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm.name=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.odm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.odm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.product.odm_dlkm.device=emu64xa'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm_dlkm.model=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.odm_dlkm.name=sdk_gphone64_x86_64'
bytepatch vendor: target=b'sdk_gphone64_x86_64' x1 line=b'ro.odm_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: target=b'emu64xa' x1 line=b'ro.odm_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys'
bytepatch vendor: total=20 size=49283072
wrote back vendor into /usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/vendor.img at sector 2048 newsize=49283072 max=49283072
host build.prop after patch:
ro.system.build.fingerprint=google/pixel_6/pixel_6:13/TQ3A.230805.001/10316587:user/release-keys
ro.build.version.preview_sdk_fingerprint=REL
# ro.build.product is obsolete; use ro.product.device
--- ramdisk.img format ---
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/ramdisk.img: LZ4 compressed data (v0.1-v0.9)
-rw-r--r-- 1 runner runner 1860748 Dec 30 10:52 /usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/ramdisk.img
--- erofs superblock sanity (vendor part copy) ---
Filesystem magic number:                      0xE0F5E1E2
Filesystem blocksize:                         4096
Filesystem blocks:                            11656
Filesystem inode metadata start block:        0
Filesystem shared xattr metadata start block: 0
Filesystem root nid:                          45
Filesystem compr_algs:                        lz4
Filesystem sb_size:                           128
Filesystem inode count:                       785
Filesystem created:                           Thu Jan  1 00:00:00 2009
Filesystem compatible features:               sb_csum mtime xattr_filter 
Filesystem incompatible features:             lz4_0padding compr_cfgs big_pcluster 
Filesystem UUID:                              1a14f285-7dfc-5c83-a87d-bab510f4f30e
Required upstream Linux kernel version:       5.13
--- plaintext probe-key scan (carved parts + images) ---
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/encryptionkey.img {'ro.bootimage.build.fingerprint': 0, 'ro.boot.serialno': 0, 'qemu.hw.mainkeys': 0, 'qemu.sf.lcd_density': 0, 'vendor.qemu.sf.fake_camera': 0, 'vendor.qemu.timezone': 0, 'ro.kernel.qemu': 0, 'sdk_gphone64_x86_64': 0, 'cpu.abilist': 0, 'lcd_density': 0}
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/ramdisk.img {'ro.bootimage.build.fingerprint': 0, 'ro.boot.serialno': 0, 'qemu.hw.mainkeys': 0, 'qemu.sf.lcd_density': 0, 'vendor.qemu.sf.fake_camera': 0, 'vendor.qemu.timezone': 0, 'ro.kernel.qemu': 0, 'sdk_gphone64_x86_64': 1, 'cpu.abilist': 0, 'lcd_density': 0}
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/system.img {'ro.bootimage.build.fingerprint': 0, 'ro.boot.serialno': 0, 'qemu.hw.mainkeys': 1, 'qemu.sf.lcd_density': 0, 'vendor.qemu.sf.fake_camera': 1, 'vendor.qemu.timezone': 1, 'ro.kernel.qemu': 2, 'sdk_gphone64_x86_64': 30, 'cpu.abilist': 20, 'lcd_density': 1}
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/vendor.img {'ro.bootimage.build.fingerprint': 0, 'ro.boot.serialno': 0, 'qemu.hw.mainkeys': 0, 'qemu.sf.lcd_density': 0, 'vendor.qemu.sf.fake_camera': 1, 'vendor.qemu.timezone': 1, 'ro.kernel.qemu': 1, 'sdk_gphone64_x86_64': 5, 'cpu.abilist': 9, 'lcd_density': 0}
--- ramdisk decompress scan ---
ramdisk.raw size=3806976
3540649:sdk_gphone64_x86_64
3540695:sdk_gphone64_x86_64
3540845:sdk_gphone64_x86_64
ro.product.bootimage.model=sdk_gphone64_x86_64
ro.product.bootimage.name=sdk_gphone64_x86_64
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys
--- emulator -help (serial opts) ---
GPT build.prop patch done

---
## Run 52759491345 (Linux/X64) — 2026-12-30T13:36:48Z — sha 7f1391e
--- IMG_DIR (google_apis userdebug) ---
ls: cannot access '/usr/local/lib/android/sdk/system-images/android-35/google_apis/x86_64': No such file or directory
--- kernel_cmdline.txt ---
cat: /usr/local/lib/android/sdk/system-images/android-35/google_apis/x86_64/kernel_cmdline.txt: No such file or directory
--- VerifiedBootParams.textproto ---
cat: /usr/local/lib/android/sdk/system-images/android-35/google_apis/x86_64/VerifiedBootParams.textproto: No such file or directory
build.prop absent
package.xml absent
source.properties absent
host aux-file scrub done (super/vendor EROFS untouched: dm-verity; guest overlay spoof in test script)

---
## Run 52761529374 (Linux/X64) — 2026-12-30T13:45:06Z — sha 3fb882f
--- SDK env ---
ANDROID_HOME=/usr/local/lib/android/sdk ANDROID_SDK_ROOT=/usr/local/lib/android/sdk HOME=/home/runner
--- /home/runner/android-sdk/system-images ---
ls: cannot access '/home/runner/android-sdk/system-images': No such file or directory
--- /usr/local/lib/android/sdk/system-images ---
ls: cannot access '/usr/local/lib/android/sdk/system-images': No such file or directory
--- /usr/local/lib/android/sdk/system-images ---
ls: cannot access '/usr/local/lib/android/sdk/system-images': No such file or directory
--- /usr/local/lib/android/sdk/system-images ---
ls: cannot access '/usr/local/lib/android/sdk/system-images': No such file or directory
--- /opt/android-sdk/system-images ---
ls: cannot access '/opt/android-sdk/system-images': No such file or directory
IMG_DIR resolved: NOT_FOUND (target image is installed by the boot step itself, so NOT_FOUND here is expected and harmless)

---
## Run 52762893191 (Linux/X64) — 2026-12-30T13:55:31Z — sha fd33600
--- v24 manual boot diag ---
ANDROID_HOME=/usr/local/lib/android/sdk ANDROID_SDK_ROOT=/usr/local/lib/android/sdk
Linux runnervmee2he 7.0.0-1024-azure #25-Ubuntu SMP PREEMPT Wed Dec  2 14:21:04 UTC 2026 x86_64 GNU/Linux
SDK_ROOT=/usr/local/lib/android/sdk
MISSING BINARY: emulator
binary ok: avdmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/avdmanager
binary ok: adb=/usr/local/lib/android/sdk/platform-tools/adb
binary ok: sdkmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/sdkmanager
installing google_apis x86_64 API35 image...
Loading package information...                                                  Loading local repository...                                                     [                                       ] 3% Loading local repository...        [                                       ] 3% Fetch remote repository...         [=                                      ] 3% Fetch remote repository...         [=                                      ] 4% Fetch remote repository...         [=                                      ] 5% Fetch remote repository...         [==                                     ] 5% Fetch remote repository...         [==                                     ] 6% Fetch remote repository...         [==                                     ] 7% Fetch remote repository...         [==                                     ] 7% Computing updates...               [===                                    ] 8% Computing updates...               [===                                    ] 10% Computing updates...              [===                                    ] 10% Installing Android Emulator       [===                                    ] 10% Downloading emulator-linux_x64-169[====                                   ] 10% Downloading emulator-linux_x64-169[====                                   ] 11% Downloading emulator-linux_x64-169[====                                   ] 12% Downloading emulator-linux_x64-169[=====                                  ] 13% Downloading emulator-linux_x64-169[=====                                  ] 14% Downloading emulator-linux_x64-169[=====                                  ] 15% Downloading emulator-linux_x64-169[======                                 ] 15% Downloading emulator-linux_x64-169[======                                 ] 16% Downloading emulator-linux_x64-169[======                                 ] 17% Downloading emulator-linux_x64-169[=======                                ] 18% Downloading emulator-linux_x64-169[=======                                ] 19% Downloading emulator-linux_x64-169[=======                                ] 20% Downloading emulator-linux_x64-169[========                               ] 20% Downloading emulator-linux_x64-169[========                               ] 21% Downloading emulator-linux_x64-169[========                               ] 21% Unzipping...                      [========                               ] 21% Unzipping... emulator/            [========                               ] 21% Unzipping... emulator/resources/  [========                               ] 21% Unzipping... emulator/qsn         [========                               ] 21% Unzipping... emulator/emulator    [========                               ] 21% Unzipping... emulator/netsimd     [========                               ] 22% Unzipping... emulator/netsimd     [========                               ] 22% Unzipping... emulator/bin64/      [========                               ] 22% Unzipping... emulator/qemu/       [========                               ] 22% Unzipping... emulator/NOTICE.txt  [========                               ] 22% Unzipping... emulator/crashpad_han[========                               ] 22% Unzipping... emulator/source.prope[========                               ] 22% Unzipping... emulator/nimble_bridg[========                               ] 22% Unzipping... emulator/LICENSE     [========                               ] 22% Unzipping... emulator/lib/        [========                               ] 22% Unzipping... emulator/qemu-img    [========                               ] 22% Unzipping... emulator/include/    [========                               ] 22% Unzipping... emulator/NOTICE.csv  [========                               ] 22% Unzipping... emulator/lib64/      [========                               ] 22% Unzipping... emulator/emulator-che[========                               ] 22% Unzipping... emulator/crashreport [========                               ] 22% Unzipping... emulator/mksdcard    [========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/ma[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/sk[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/ma[========                               ] 22% Unzipping... emulator/resources/po[========                               ] 22% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/resources/sk[=========                              ] 23% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/bin64/e2fsck[=========                              ] 23% Unzipping... emulator/bin64/fsck.e[=========                              ] 23% Unzipping... emulator/bin64/tune2f[=========                              ] 23% Unzipping... emulator/bin64/resize[=========                              ] 23% Unzipping... emulator/bin64/mkfs.e[=========                              ] 23% Unzipping... emulator/qemu/linux-x[=========                              ] 24% Unzipping... emulator/qemu/linux-x[=========                              ] 25% Unzipping... emulator/qemu/linux-x[==========                             ] 25% Unzipping... emulator/qemu/linux-x[==========                             ] 26% Unzipping... emulator/qemu/linux-x[==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/rtc_serv[==========                             ] 26% Unzipping... emulator/lib/advanced[==========                             ] 26% Unzipping... emulator/lib/cmake/  [==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/control_[==========                             ] 26% Unzipping... emulator/lib/emulated[==========                             ] 26% Unzipping... emulator/lib/rtc_serv[==========                             ] 26% Unzipping... emulator/lib/emu-orig[==========                             ] 26% Unzipping... emulator/lib/hardware[==========                             ] 26% Unzipping... emulator/lib/pkgconfi[==========                             ] 26% Unzipping... emulator/lib/pc-bios/[==========                             ] 26% Unzipping... emulator/lib/snapshot[==========                             ] 26% Unzipping... emulator/lib/adb_serv[==========                             ] 26% Unzipping... emulator/lib/hostapd.[==========                             ] 26% Unzipping... emulator/lib/grpc_end[==========                             ] 26% Unzipping... emulator/lib/ca-bundl[==========                             ] 26% Unzipping... emulator/lib/ui_contr[==========                             ] 26% Unzipping... emulator/lib/snapshot[==========                             ] 26% Unzipping... emulator/lib/ice_conf[==========                             ] 26% Unzipping... emulator/lib/libflatb[==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/waterfal[==========                             ] 26% Unzipping... emulator/lib/emulated[==========                             ] 26% Unzipping... emulator/lib/cmake/fl[==========                             ] 26% Unzipping... emulator/lib/pkgconfi[==========                             ] 26% Unzipping... emulator/lib/pc-bios/[==========                             ] 26% Unzipping... emulator/include/flat[==========                             ] 26% Unzipping... emulator/lib64/libgli[==========                             ] 26% Unzipping... emulator/lib64/libpro[==========                             ] 26% Unzipping... emulator/lib64/qt/   [==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libgfx[==========                             ] 26% Unzipping... emulator/lib64/gles_l[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/vulkan[==========                             ] 26% Unzipping... emulator/lib64/gles_s[==========                             ] 26% Unzipping... emulator/lib64/libemu[==========                             ] 26% Unzipping... emulator/lib64/libpro[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libtcm[==========                             ] 26% Unzipping... emulator/lib64/libima[==========                             ] 26% Unzipping... emulator/lib64/libc++[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libabs[==========                             ] 26% Unzipping... emulator/lib64/gles_a[==========                             ] 26% Unzipping... emulator/lib64/libsha[==========                             ] 26% Unzipping... emulator/lib64/libc++[==========                             ] 26% Unzipping... emulator/lib64/qt/res[==========                             ] 26% Unzipping... emulator/lib64/qt/lib[==========                             ] 26% Unzipping... emulator/lib64/qt/tra[==========                             ] 26% Unzipping... emulator/lib64/qt/plu[==========                             ] 26% Unzipping... emulator/lib64/qt/res[==========                             ] 27% Unzipping... emulator/lib64/qt/res[==========                             ] 27% Unzipping... emulator/lib64/qt/lib[===========                            ] 28% Unzipping... emulator/lib64/qt/lib[===========                            ] 29% Unzipping... emulator/lib64/qt/lib[===========                            ] 30% Unzipping... emulator/lib64/qt/lib[============                           ] 30% Unzipping... emulator/lib64/qt/lib[============                           ] 30% Unzipping... emulator/lib64/qt/tra[============                           ] 30% Unzipping... emulator/lib64/qt/plu[============                           ] 30% Unzipping... emulator/lib64/gles_l[============                           ] 31% Unzipping... emulator/lib64/gles_l[============                           ] 31% Unzipping... emulator/lib64/vulkan[============                           ] 32% Unzipping... emulator/lib64/vulkan[============                           ] 32% Unzipping... emulator/lib64/gles_s[============                           ] 32% Unzipping... emulator/lib64/gles_a[=============                          ] 33% Unzipping... emulator/lib64/gles_a[=====================                  ] 55% Unzipping... emulator/lib64/gles_a[=====================                  ] 55% Installing Google APIs Intel x86_6[=====================                  ] 55% Downloading x86_64-35_r09.zip... e[======================                 ] 55% Downloading x86_64-35_r09.zip... e[======================                 ] 56% Downloading x86_64-35_r09.zip... e[======================                 ] 57% Downloading x86_64-35_r09.zip... e[=======================                ] 58% Downloading x86_64-35_r09.zip... e[=======================                ] 59% Downloading x86_64-35_r09.zip... e[=======================                ] 60% Downloading x86_64-35_r09.zip... e[========================               ] 60% Downloading x86_64-35_r09.zip... e[========================               ] 61% Downloading x86_64-35_r09.zip... e[========================               ] 62% Downloading x86_64-35_r09.zip... e[=========================              ] 63% Downloading x86_64-35_r09.zip... e[=========================              ] 64% Downloading x86_64-35_r09.zip... e[=========================              ] 65% Downloading x86_64-35_r09.zip... e[==========================             ] 65% Downloading x86_64-35_r09.zip... e[==========================             ] 66% Downloading x86_64-35_r09.zip... e[==========================             ] 66% Unzipping... emulator/lib64/gles_a[==========================             ] 66% Unzipping... x86_64/NOTICE.txt    [==========================             ] 66% Unzipping... x86_64/VerifiedBootPa[==========================             ] 66% Unzipping... x86_64/advancedFeatur[==========================             ] 66% Unzipping... x86_64/build.prop    [==========================             ] 66% Unzipping... x86_64/encryptionkey.[==========================             ] 66% Unzipping... x86_64/kernel-ranchu [==========================             ] 66% Unzipping... x86_64/kernel_cmdline[==========================             ] 66% Unzipping... x86_64/ramdisk.img   [==========================             ] 66% Unzipping... x86_64/source.propert[==========================             ] 66% Unzipping... x86_64/system.img    [==========================             ] 67% Unzipping... x86_64/system.img    [===========================            ] 68% Unzipping... x86_64/system.img    [===========================            ] 69% Unzipping... x86_64/system.img    [===========================            ] 70% Unzipping... x86_64/system.img    [============================           ] 70% Unzipping... x86_64/system.img    [============================           ] 71% Unzipping... x86_64/system.img    [============================           ] 72% Unzipping... x86_64/system.img    [=============================          ] 73% Unzipping... x86_64/system.img    [=============================          ] 74% Unzipping... x86_64/system.img    [=============================          ] 75% Unzipping... x86_64/system.img    [==============================         ] 75% Unzipping... x86_64/system.img    [==============================         ] 76% Unzipping... x86_64/system.img    [==============================         ] 77% Unzipping... x86_64/system.img    [==============================         ] 77% Unzipping... x86_64/vendor.img    [==============================         ] 77% Unzipping... x86_64/data/empty_dat[==============================         ] 77% Unzipping... x86_64/data/local.pro[==============================         ] 77% Unzipping... x86_64/data/misc/Gold[==============================         ] 77% Unzipping... x86_64/data/misc/apns[==============================         ] 77% Unzipping... x86_64/data/misc/emul[==============================         ] 77% Unzipping... x86_64/data/misc/mode[==============================         ] 77% Unzipping... x86_64/data/misc/pixe[==============================         ] 78% Unzipping... x86_64/data/misc/pixe[=======================================] 100% Unzipping... x86_64/data/misc/pix

IMG_DIR=/usr/local/lib/android/sdk/system-images/android-35/google_apis/x86_64
total 3666676
drwxr-xr-x 3 runner runner       4096 Dec 30 13:55 .
drwxr-xr-x 3 runner runner       4096 Dec 30 13:55 ..
-rw-r--r-- 1 runner runner   20115976 Dec 30 13:55 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 13:55 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        758 Dec 30 13:55 advancedFeatures.ini
-rw-r--r-- 1 runner runner       5113 Dec 30 13:55 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 13:55 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 13:55 encryptionkey.img
-rw-r--r-- 1 runner runner   20374528 Dec 30 13:55 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 13:55 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19303 Dec 30 13:55 package.xml
-rw-r--r-- 1 runner runner    2154591 Dec 30 13:55 ramdisk.img
-rw-r--r-- 1 runner runner        357 Dec 30 13:55 source.properties
-rw-r--r-- 1 runner runner 3576692736 Dec 30 13:55 system.img
-rw-r--r-- 1 runner runner  116391936 Dec 30 13:55 vendor.img
Loading local repository...                                                     [=========                              ] 25% Loading local repository...       Auto-selecting single ABI x86_64
manual boot completed=0
--- emulator log tail (boot failed) ---
INFO         | Android emulator version 37.3.10.0 (build_id 16970787) (CL:N/A)
INFO         | Graphics backend: gfxstream
ERROR        | Unknown AVD name [game35], use -list-avds to see valid list.
ERROR        | HOME is defined but there is no file game35.ini in $HOME/.android/avd
ERROR        | (Note: Directories are searched in the order $ANDROID_AVD_HOME, $ANDROID_SDK_HOME/avd and $HOME/.android/avd)

---
## Run 52764551908 (Linux/X64) — 2026-12-30T14:08:45Z — sha f9b858d
--- v24 manual boot diag ---
ANDROID_HOME=/usr/local/lib/android/sdk ANDROID_SDK_ROOT=/usr/local/lib/android/sdk
Linux runnervmee2he 7.0.0-1024-azure #25-Ubuntu SMP PREEMPT Wed Dec  2 14:21:04 UTC 2026 x86_64 GNU/Linux
SDK_ROOT=/usr/local/lib/android/sdk
MISSING BINARY: emulator
binary ok: avdmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/avdmanager
binary ok: adb=/usr/local/lib/android/sdk/platform-tools/adb
binary ok: sdkmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/sdkmanager
installing google_apis x86_64 API35 image...
Loading package information...                                                  Loading local repository...                                                     [                                       ] 3% Loading local repository...        [                                       ] 3% Fetch remote repository...         [=                                      ] 3% Fetch remote repository...         [=                                      ] 4% Fetch remote repository...         [=                                      ] 5% Fetch remote repository...         [==                                     ] 5% Fetch remote repository...         [==                                     ] 6% Fetch remote repository...         [==                                     ] 7% Fetch remote repository...         [==                                     ] 7% Computing updates...               [===                                    ] 8% Computing updates...               [===                                    ] 10% Computing updates...              [===                                    ] 10% Installing Android Emulator       [===                                    ] 10% Downloading emulator-linux_x64-169[====                                   ] 10% Downloading emulator-linux_x64-169[====                                   ] 11% Downloading emulator-linux_x64-169[====                                   ] 12% Downloading emulator-linux_x64-169[=====                                  ] 13% Downloading emulator-linux_x64-169[=====                                  ] 14% Downloading emulator-linux_x64-169[=====                                  ] 15% Downloading emulator-linux_x64-169[======                                 ] 15% Downloading emulator-linux_x64-169[======                                 ] 16% Downloading emulator-linux_x64-169[======                                 ] 17% Downloading emulator-linux_x64-169[=======                                ] 18% Downloading emulator-linux_x64-169[=======                                ] 19% Downloading emulator-linux_x64-169[=======                                ] 20% Downloading emulator-linux_x64-169[========                               ] 20% Downloading emulator-linux_x64-169[========                               ] 21% Downloading emulator-linux_x64-169[========                               ] 21% Unzipping...                      [========                               ] 21% Unzipping... emulator/            [========                               ] 21% Unzipping... emulator/resources/  [========                               ] 21% Unzipping... emulator/qsn         [========                               ] 21% Unzipping... emulator/emulator    [========                               ] 21% Unzipping... emulator/netsimd     [========                               ] 22% Unzipping... emulator/netsimd     [========                               ] 22% Unzipping... emulator/bin64/      [========                               ] 22% Unzipping... emulator/qemu/       [========                               ] 22% Unzipping... emulator/NOTICE.txt  [========                               ] 22% Unzipping... emulator/crashpad_han[========                               ] 22% Unzipping... emulator/source.prope[========                               ] 22% Unzipping... emulator/nimble_bridg[========                               ] 22% Unzipping... emulator/LICENSE     [========                               ] 22% Unzipping... emulator/lib/        [========                               ] 22% Unzipping... emulator/qemu-img    [========                               ] 22% Unzipping... emulator/include/    [========                               ] 22% Unzipping... emulator/NOTICE.csv  [========                               ] 22% Unzipping... emulator/lib64/      [========                               ] 22% Unzipping... emulator/emulator-che[========                               ] 22% Unzipping... emulator/crashreport [========                               ] 22% Unzipping... emulator/mksdcard    [========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/ma[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/sk[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/ma[========                               ] 22% Unzipping... emulator/resources/po[========                               ] 22% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/resources/sk[=========                              ] 23% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/bin64/e2fsck[=========                              ] 23% Unzipping... emulator/bin64/fsck.e[=========                              ] 23% Unzipping... emulator/bin64/tune2f[=========                              ] 23% Unzipping... emulator/bin64/resize[=========                              ] 23% Unzipping... emulator/bin64/mkfs.e[=========                              ] 23% Unzipping... emulator/qemu/linux-x[=========                              ] 24% Unzipping... emulator/qemu/linux-x[=========                              ] 25% Unzipping... emulator/qemu/linux-x[==========                             ] 25% Unzipping... emulator/qemu/linux-x[==========                             ] 26% Unzipping... emulator/qemu/linux-x[==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/rtc_serv[==========                             ] 26% Unzipping... emulator/lib/advanced[==========                             ] 26% Unzipping... emulator/lib/cmake/  [==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/control_[==========                             ] 26% Unzipping... emulator/lib/emulated[==========                             ] 26% Unzipping... emulator/lib/rtc_serv[==========                             ] 26% Unzipping... emulator/lib/emu-orig[==========                             ] 26% Unzipping... emulator/lib/hardware[==========                             ] 26% Unzipping... emulator/lib/pkgconfi[==========                             ] 26% Unzipping... emulator/lib/pc-bios/[==========                             ] 26% Unzipping... emulator/lib/snapshot[==========                             ] 26% Unzipping... emulator/lib/adb_serv[==========                             ] 26% Unzipping... emulator/lib/hostapd.[==========                             ] 26% Unzipping... emulator/lib/grpc_end[==========                             ] 26% Unzipping... emulator/lib/ca-bundl[==========                             ] 26% Unzipping... emulator/lib/ui_contr[==========                             ] 26% Unzipping... emulator/lib/snapshot[==========                             ] 26% Unzipping... emulator/lib/ice_conf[==========                             ] 26% Unzipping... emulator/lib/libflatb[==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/waterfal[==========                             ] 26% Unzipping... emulator/lib/emulated[==========                             ] 26% Unzipping... emulator/lib/cmake/fl[==========                             ] 26% Unzipping... emulator/lib/pkgconfi[==========                             ] 26% Unzipping... emulator/lib/pc-bios/[==========                             ] 26% Unzipping... emulator/include/flat[==========                             ] 26% Unzipping... emulator/lib64/libgli[==========                             ] 26% Unzipping... emulator/lib64/libpro[==========                             ] 26% Unzipping... emulator/lib64/qt/   [==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libgfx[==========                             ] 26% Unzipping... emulator/lib64/gles_l[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/vulkan[==========                             ] 26% Unzipping... emulator/lib64/gles_s[==========                             ] 26% Unzipping... emulator/lib64/libemu[==========                             ] 26% Unzipping... emulator/lib64/libpro[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libtcm[==========                             ] 26% Unzipping... emulator/lib64/libima[==========                             ] 26% Unzipping... emulator/lib64/libc++[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libabs[==========                             ] 26% Unzipping... emulator/lib64/gles_a[==========                             ] 26% Unzipping... emulator/lib64/libsha[==========                             ] 26% Unzipping... emulator/lib64/libc++[==========                             ] 26% Unzipping... emulator/lib64/qt/res[==========                             ] 26% Unzipping... emulator/lib64/qt/lib[==========                             ] 26% Unzipping... emulator/lib64/qt/tra[==========                             ] 26% Unzipping... emulator/lib64/qt/plu[==========                             ] 26% Unzipping... emulator/lib64/qt/res[==========                             ] 27% Unzipping... emulator/lib64/qt/res[==========                             ] 27% Unzipping... emulator/lib64/qt/lib[===========                            ] 28% Unzipping... emulator/lib64/qt/lib[===========                            ] 29% Unzipping... emulator/lib64/qt/lib[===========                            ] 30% Unzipping... emulator/lib64/qt/lib[============                           ] 30% Unzipping... emulator/lib64/qt/lib[============                           ] 30% Unzipping... emulator/lib64/qt/tra[============                           ] 30% Unzipping... emulator/lib64/qt/plu[============                           ] 30% Unzipping... emulator/lib64/gles_l[============                           ] 31% Unzipping... emulator/lib64/gles_l[============                           ] 31% Unzipping... emulator/lib64/vulkan[============                           ] 32% Unzipping... emulator/lib64/vulkan[============                           ] 32% Unzipping... emulator/lib64/gles_s[============                           ] 32% Unzipping... emulator/lib64/gles_a[=============                          ] 33% Unzipping... emulator/lib64/gles_a[=====================                  ] 55% Unzipping... emulator/lib64/gles_a[=====================                  ] 55% Installing Google APIs Intel x86_6[=====================                  ] 55% Downloading x86_64-35_r09.zip... e[======================                 ] 55% Downloading x86_64-35_r09.zip... e[======================                 ] 56% Downloading x86_64-35_r09.zip... e[======================                 ] 57% Downloading x86_64-35_r09.zip... e[=======================                ] 58% Downloading x86_64-35_r09.zip... e[=======================                ] 59% Downloading x86_64-35_r09.zip... e[=======================                ] 60% Downloading x86_64-35_r09.zip... e[========================               ] 60% Downloading x86_64-35_r09.zip... e[========================               ] 61% Downloading x86_64-35_r09.zip... e[========================               ] 62% Downloading x86_64-35_r09.zip... e[=========================              ] 63% Downloading x86_64-35_r09.zip... e[=========================              ] 64% Downloading x86_64-35_r09.zip... e[=========================              ] 65% Downloading x86_64-35_r09.zip... e[==========================             ] 65% Downloading x86_64-35_r09.zip... e[==========================             ] 66% Downloading x86_64-35_r09.zip... e[==========================             ] 66% Unzipping... emulator/lib64/gles_a[==========================             ] 66% Unzipping... x86_64/NOTICE.txt    [==========================             ] 66% Unzipping... x86_64/VerifiedBootPa[==========================             ] 66% Unzipping... x86_64/advancedFeatur[==========================             ] 66% Unzipping... x86_64/build.prop    [==========================             ] 66% Unzipping... x86_64/encryptionkey.[==========================             ] 66% Unzipping... x86_64/kernel-ranchu [==========================             ] 66% Unzipping... x86_64/kernel_cmdline[==========================             ] 66% Unzipping... x86_64/ramdisk.img   [==========================             ] 66% Unzipping... x86_64/source.propert[==========================             ] 66% Unzipping... x86_64/system.img    [==========================             ] 67% Unzipping... x86_64/system.img    [===========================            ] 68% Unzipping... x86_64/system.img    [===========================            ] 69% Unzipping... x86_64/system.img    [===========================            ] 70% Unzipping... x86_64/system.img    [============================           ] 70% Unzipping... x86_64/system.img    [============================           ] 71% Unzipping... x86_64/system.img    [============================           ] 72% Unzipping... x86_64/system.img    [=============================          ] 73% Unzipping... x86_64/system.img    [=============================          ] 74% Unzipping... x86_64/system.img    [=============================          ] 75% Unzipping... x86_64/system.img    [==============================         ] 75% Unzipping... x86_64/system.img    [==============================         ] 76% Unzipping... x86_64/system.img    [==============================         ] 77% Unzipping... x86_64/system.img    [==============================         ] 77% Unzipping... x86_64/vendor.img    [==============================         ] 77% Unzipping... x86_64/data/empty_dat[==============================         ] 77% Unzipping... x86_64/data/local.pro[==============================         ] 77% Unzipping... x86_64/data/misc/Gold[==============================         ] 77% Unzipping... x86_64/data/misc/apns[==============================         ] 77% Unzipping... x86_64/data/misc/emul[==============================         ] 77% Unzipping... x86_64/data/misc/mode[==============================         ] 77% Unzipping... x86_64/data/misc/pixe[==============================         ] 78% Unzipping... x86_64/data/misc/pixe[=======================================] 100% Unzipping... x86_64/data/misc/pix

IMG_DIR=/usr/local/lib/android/sdk/system-images/android-35/google_apis/x86_64
total 3666676
drwxr-xr-x 3 runner runner       4096 Dec 30 14:04 .
drwxr-xr-x 3 runner runner       4096 Dec 30 14:04 ..
-rw-r--r-- 1 runner runner   20115976 Dec 30 14:04 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 14:04 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        758 Dec 30 14:04 advancedFeatures.ini
-rw-r--r-- 1 runner runner       5113 Dec 30 14:04 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 14:04 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 14:04 encryptionkey.img
-rw-r--r-- 1 runner runner   20374528 Dec 30 14:04 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 14:04 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19303 Dec 30 14:04 package.xml
-rw-r--r-- 1 runner runner    2154591 Dec 30 14:04 ramdisk.img
-rw-r--r-- 1 runner runner        357 Dec 30 14:04 source.properties
-rw-r--r-- 1 runner runner 3576692736 Dec 30 14:04 system.img
-rw-r--r-- 1 runner runner  116391936 Dec 30 14:04 vendor.img
ANDROID_AVD_HOME=/home/runner/.android/avd
Loading local repository...                                                     [=========                              ] 25% Loading local repository...       Auto-selecting single ABI x86_64
avdmanager create rc=0
--- avd list ---
Available Android Virtual Devices:
    Name: game35
  Device: pixel_6 (Google)
    Path: /home/runner/.android/avd/game35.avd
  Target: Google APIs (Google Inc.)
          Based on: Android 15.0 ("VanillaIceCream") Tag/ABI: google_apis/x86_64
  Sdcard: 512 MB
total 16
drwxr-xr-x 3 runner runner 4096 Dec 30 14:04 .
drwxr-xr-x 3 runner runner 4096 Dec 30 14:04 ..
drwxr-xr-x 2 runner runner 4096 Dec 30 14:04 game35.avd
-rw-r--r-- 1 runner runner   83 Dec 30 14:04 game35.ini
manual boot completed=1
GAME_TEST_SCRIPT v12 (google_apis userdebug + overlayfs guest spoof + serialno/vbmeta flag overrides) host_date=2026-12-30T14:05:19Z
==> waiting for boot_completed (up to 600s, bounded polling)...
sys.boot_completed=1
libndk_translation_lib: -rw-r--r-- 1 root root 3612288 2025-01-23 17:24 /system/lib64/libndk_translation.so ls: /system/lib/libndk_translation.so: No such file or directory 
==> device: sdk_gphone64_x86_64 Android 15 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so screen=1080x2400
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=13.0
==> spoofing emulator identity via build.prop rewrite + reboot
--- indicator props (before) ---
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
[ro.boot.qemu.adb.pubkey]: [QAAAAL+QxI/BIAkMnMyKDH9mRRGxAzJDrMRNEkQIToQI6chwFxWLTWMLgvesg388mPhbHGlw/kKVrnU2Nx/+UwcDzjUxKR2FCKEuLv3gC/xwO8uVjbCK7C+QcmGt8Xuo2mtH9lwOZwH36QiXHczwn/zJPeOomgl5AM4FfFEY2SLyuKQnzUDDyDqDYBfSMsO2gnbUF0RhtbnawkUW3Q+SYNLKZX+aKGS/01OXQd+GTGosKwtMWen904dP8+HExUT+9B5hAX/CsP6hYf8HZQwPijc5FyLxG83ySZgvM34NnImMnyDsAJ4nVbAF6/M1K3rhO3tgA5cRLWQlzo+OLckMfHPEwOAHqFuujYlNdvYMgNUEVCuV6o9HM0dPciiSGEFr4x3WuKgvbgEgqOVolQx8xeAb/jWW1d3/vw/C6sVtwsZdHu06ROnbmS9MyHQRkbYkK+FO8/yFourrHnn52URDFWRmBMKE6t61fZApZVLAShxKg5A0vu4VLt1rsJC+QiMcg65XmANDOAilvmrs7tZjyhNWNkpSwmG9viFfdeD6xlDeT2P+FpFuxEBMVYDrNgrY/AoMl4GFP8MO1/W9gRl2btSQD1nfT8PZ3ZbkFFSFIfmw65jJ4Sf2ZISkwNOWXnjs5teutHi7tVm5y3p71lAd1gH0OzZiutT4z1EMHz3He1wlLiVlwvqxCQEAAQA= runner@unknown]
[ro.boot.qemu.avd_name]: [game35]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4206592]
[ro.boot.qemu.gltransport.drawFlushInterval]: [800]
[ro.boot.qemu.gltransport.name]: [pipe]
[ro.boot.qemu.hwcodec.avcdec]: [2]
[ro.boot.qemu.hwcodec.hevcdec]: [2]
[ro.boot.qemu.hwcodec.vpxdec]: [2]
[ro.boot.qemu.settings.system.screen_off_timeout]: [2147483647]
[ro.boot.qemu.skin]: [1080x2400]
[ro.boot.qemu.virtiowifi]: [1]
[ro.boot.qemu.vsync]: [60]
[ro.boot.serialno]: [1A2B3C4D5E6F]
[ro.boot.verifiedbootstate]: [orange]
[ro.boot.veritymode]: [enforcing]
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.build.id]: [AE3A.240806.043]
[ro.build.tags]: [dev-keys]
[ro.build.type]: [userdebug]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [1]
[ro.hardware]: [ranchu]
[ro.hardware.egl]: [emulation]
[ro.hardware.gralloc]: [ranchu]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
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
[ro.serialno]: [1A2B3C4D5E6F]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.system_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[vendor.qemu.sf.fake_camera]: [none]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
selinux_enforce=Enforcing uname_m=x86_64
cpuinfo_head: processor	: 0 vendor_id	: AuthenticAMD cpu family	: 6 model		: 6 model name	: Android virtual processor 
cmdline: 
cpuinfo_hw: 
adb_root_out=restarting adbd as root 
uid_after_adb_root=0 su_probe=su: invalid uid/gid '-c' 
adb_remount_out=Successfully disabled verity virtual bool android::fiemap::ImageManagerBinder::MapImageDevice(const std::string &, const std::chrono::milliseconds &, std::string *) binder returned: Failed to map [libfs_mgr] could not map scratch image Fail
rebooting to activate remount (overlayfs needs it on google_apis)...
boot_completed after 30s
uid_after_root2=0 adb_remount2_out=Successfully disabled verity Remounted /system as RW Remounted /vendor as RW Remounted /product as RW Remounted /system_dlkm as RW Remounted /system_ext as RW Remount succeeded 
prop files: /system/build.prop
/vendor/build.prop
/product/etc/build.prop
/system_ext/etc/build.prop
/system_dlkm/etc/build.prop
/system/build.prop: ro.system.product.cpu.abilist=x86_64,arm64-v8a
/system/build.prop: ro.system.product.cpu.abilist32=
/system/build.prop: ro.system.product.cpu.abilist64=x86_64,arm64-v8a
/system/build.prop: ro.system.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/system/build.prop: # from out/target/product/emu64xa/obj/ETC/buildinfo.prop_intermediates/buildinfo.prop
/system/build.prop: ro.build.display.id=sdk_gphone64_x86_64-userdebug 15 AE3A.240806.043 12960925 dev-keys
/system/build.prop: ro.build.flavor=sdk_gphone64_x86_64-userdebug
/system/build.prop: # ro.product.cpu.abi and ro.product.cpu.abi2 are obsolete,
/system/build.prop: # use ro.product.cpu.abilist instead.
/system/build.prop: ro.product.cpu.abi=x86_64
/system/build.prop: ro.build.product=emu64xa
/system/build.prop: ro.build.description=sdk_gphone64_x86_64-userdebug 15 AE3A.240806.043 12960925 dev-keys
/vendor/build.prop: ro.product.vendor.device=emu64xa
/vendor/build.prop: ro.product.vendor.model=sdk_gphone64_x86_64
/vendor/build.prop: ro.product.vendor.name=sdk_gphone64_x86_64
/vendor/build.prop: ro.vendor.product.cpu.abilist=x86_64,arm64-v8a
/vendor/build.prop: ro.vendor.product.cpu.abilist32=
/vendor/build.prop: ro.vendor.product.cpu.abilist64=x86_64,arm64-v8a
/vendor/build.prop: ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/vendor/build.prop: # from out/target/product/emu64xa/obj/ETC/android_info_prop_intermediates/android_info.prop
/product/etc/build.prop: ro.product.product.device=emu64xa
/product/etc/build.prop: ro.product.product.model=sdk_gphone64_x86_64
/product/etc/build.prop: ro.product.product.name=sdk_gphone64_x86_64
/product/etc/build.prop: ro.product.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/system_ext/etc/build.prop: ro.product.system_ext.device=emu64xa
/system_ext/etc/build.prop: ro.product.system_ext.model=sdk_gphone64_x86_64
/system_ext/etc/build.prop: ro.product.system_ext.name=sdk_gphone64_x86_64
/system_ext/etc/build.prop: ro.system_ext.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/system_dlkm/etc/build.prop: ro.product.system_dlkm.device=emu64xa
/system_dlkm/etc/build.prop: ro.product.system_dlkm.model=sdk_gphone64_x86_64
/system_dlkm/etc/build.prop: ro.product.system_dlkm.name=sdk_gphone64_x86_64
/system_dlkm/etc/build.prop: ro.system_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
edited /system/build.prop OK
edited /vendor/build.prop OK
edited /product/etc/build.prop OK
edited /system_ext/etc/build.prop OK
edited /system_dlkm/etc/build.prop OK
build.prop files edited: 5
rebooting to apply spoofed identity...
boot_completed after 30s
post-spoof screen=1080x2400
--- indicator props (after) ---
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
[ro.boot.qemu.adb.pubkey]: [QAAAAL+QxI/BIAkMnMyKDH9mRRGxAzJDrMRNEkQIToQI6chwFxWLTWMLgvesg388mPhbHGlw/kKVrnU2Nx/+UwcDzjUxKR2FCKEuLv3gC/xwO8uVjbCK7C+QcmGt8Xuo2mtH9lwOZwH36QiXHczwn/zJPeOomgl5AM4FfFEY2SLyuKQnzUDDyDqDYBfSMsO2gnbUF0RhtbnawkUW3Q+SYNLKZX+aKGS/01OXQd+GTGosKwtMWen904dP8+HExUT+9B5hAX/CsP6hYf8HZQwPijc5FyLxG83ySZgvM34NnImMnyDsAJ4nVbAF6/M1K3rhO3tgA5cRLWQlzo+OLckMfHPEwOAHqFuujYlNdvYMgNUEVCuV6o9HM0dPciiSGEFr4x3WuKgvbgEgqOVolQx8xeAb/jWW1d3/vw/C6sVtwsZdHu06ROnbmS9MyHQRkbYkK+FO8/yFourrHnn52URDFWRmBMKE6t61fZApZVLAShxKg5A0vu4VLt1rsJC+QiMcg65XmANDOAilvmrs7tZjyhNWNkpSwmG9viFfdeD6xlDeT2P+FpFuxEBMVYDrNgrY/AoMl4GFP8MO1/W9gRl2btSQD1nfT8PZ3ZbkFFSFIfmw65jJ4Sf2ZISkwNOWXnjs5teutHi7tVm5y3p71lAd1gH0OzZiutT4z1EMHz3He1wlLiVlwvqxCQEAAQA= runner@unknown]
[ro.boot.qemu.avd_name]: [game35]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4206592]
[ro.boot.qemu.gltransport.drawFlushInterval]: [800]
[ro.boot.qemu.gltransport.name]: [pipe]
[ro.boot.qemu.hwcodec.avcdec]: [2]
[ro.boot.qemu.hwcodec.hevcdec]: [2]
[ro.boot.qemu.hwcodec.vpxdec]: [2]
[ro.boot.qemu.settings.system.screen_off_timeout]: [2147483647]
[ro.boot.qemu.skin]: [1080x2400]
[ro.boot.qemu.virtiowifi]: [1]
[ro.boot.qemu.vsync]: [60]
[ro.boot.serialno]: [1A2B3C4D5E6F]
[ro.boot.verifiedbootstate]: [orange]
[ro.boot.veritymode]: [enforcing]
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.build.fingerprint]: [google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys]
[ro.build.id]: [AE3A.240806.043]
[ro.build.tags]: [rel-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.egl]: [emulation]
[ro.hardware.gralloc]: [ranchu]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys]
[ro.product.cpu.abi]: [arm64-v8a]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [oriole_]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [Pixel_6]
[ro.product.name]: [Pixel_6]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [Pixel_6]
[ro.secure]: [1]
[ro.serialno]: [1A2B3C4D5E6F]
[ro.system.build.fingerprint]: [google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys]
[ro.system_dlkm.build.fingerprint]: [google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys]
[ro.system_ext.build.fingerprint]: [google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys]
[ro.vendor.build.fingerprint]: [google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[vendor.qemu.sf.fake_camera]: [none]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
selinux_enforce=Enforcing uname_m=x86_64
cpuinfo_head: processor	: 0 vendor_id	: AuthenticAMD cpu family	: 6 model		: 6 model name	: Android virtual processor 
cmdline: 
cpuinfo_hw: 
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
install-create out: Success: created install session [1800528547]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{489af55 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t6} tcp_lines=11
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10210
        ApplicationExitInfo #0:
          timestamp=2026-12-30 14:07:24.711 pid=3494 realUid=10210 packageUid=10210 definingUid=10210 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 14:07:24.685  3494  3513 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 14:07:24.685  3494  3513 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 3494
12-30 14:07:24.685  3494  3513 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000744f0d394cb005620cca1ceed30eb47b82ee5008275bec6c94081c01000113000100
12-30 14:07:24.685  3494  3513 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 14:07:24.685  3494  3513 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 14:07:24.685  3494  3513 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 14:07:24.687  1452  3272 W Conscrypt: Could not set socket write timeout: java.net.SocketException: Socket closed
12-30 14:07:24.687  1452  3272 W Conscrypt: 	at com.google.android.gms.org.conscrypt.Platform.setSocketWriteTimeout(:com.google.android.gms@242335041@24.23.35 (190800-646585959):204)
12-30 14:07:24.687  1452  3272 W Conscrypt: 	at com.google.android.gms.org.conscrypt.ConscryptFileDescriptorSocket.setSoWriteTimeout(:com.google.android.gms@242335041@24.23.35 (190800-646585959):4)
12-30 14:07:24.696  2019  2019 I ExoPlayerImpl: Init 9f25f34 [AndroidXMedia3/1.3.0] [oriole_, Pixel_6, Google, 35]
12-30 14:07:24.704   536  1799 D MediaMetricsManagerService: failed to get player_metrics_app_blocklist from DeviceConfig
12-30 14:07:24.705   536  1799 V MediaMetricsManagerService: Logging level blocked: Failed to get PLAYER_METRICS_APP_BLOCKLIST.
12-30 14:07:24.707  1311  1833 I AiAiTextClassifier: [VisualCortexAdapter]: provideRegistration: Registered Prominent Screen Entities for updates.
12-30 14:07:24.711   536  3547 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 14:07:24.713   536  1794 D MediaMetricsManagerService: failed to get player_metrics_app_blocklist from DeviceConfig
12-30 14:07:24.713   536  1794 V MediaMetricsManagerService: Logging level blocked: Failed to get PLAYER_METRICS_APP_BLOCKLIST.
12-30 14:07:24.721   536   556 D CompatChangeReporter: Compat change id reported: 296060945; UID 10143; state: ENABLED
12-30 14:07:24.725  3494  3513 I Process : Sending signal. PID: 3494 SIG: 9
12-30 14:07:24.734  1311  1549 I AiAiNowPlaying: Now Playing config changed. Refreshing FA controller
--- brawlstars log tail (probe) ---
12-30 14:07:27.424  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/GoogleTTS/GoogleTTS.apk' with 1 weak references
12-30 14:07:28.055  1913  1952 W d.process.media: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/ConfigUpdater/ConfigUpdater.apk' with 1 weak references
12-30 14:07:28.460  1085  2648 W PlatformConfigurator: Update for unknown DeviceConfig package com.google.android.gms.playintegrityapi#com.google.android.gms [CONTEXT service_id=204 ]
12-30 14:07:28.460  1085  2648 W PlatformConfigurator: daaf: No package exists for config package: com.google.android.gms.playintegrityapi#com.google.android.gms
12-30 14:07:28.720  1085  1091 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/PrebuiltBugle/PrebuiltBugle.apk' with 1 weak references
12-30 14:07:29.141   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/LatinIMEGooglePrebuilt/LatinIMEGooglePrebuilt.apk' with 1 weak references
12-30 14:07:29.142   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/GoogleTTS/GoogleTTS.apk' with 1 weak references
12-30 14:07:30.031  1452  1459 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/YouTube/YouTube.apk' with 1 weak references
12-30 14:07:30.032  1452  1459 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Maps/Maps.apk' with 1 weak references
12-30 14:07:30.032  1452  1459 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/base.apk' with 1 weak references
12-30 14:07:30.032  1452  1459 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/split_config.arm64_v8a.apk' with 1 weak references
12-30 14:07:30.032  1452  1459 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/split_config.en.apk' with 1 weak references
12-30 14:07:30.032  1452  1459 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/split_config.mdpi.apk' with 1 weak references
12-30 14:07:30.032  1452  1459 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 14:07:30.033  1452  1459 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/Velvet/Velvet.apk' with 1 weak references
12-30 14:07:30.034  1452  1459 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /system_ext/priv-app/GoogleServicesFramework/GoogleServicesFramework.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 14:07:21.621  3494  3494 W cell.brawlstars: Entry not found
12-30 14:07:21.621  3494  3494 W cell.brawlstars: Entry not found
12-30 14:07:21.621  3494  3494 W cell.brawlstars: Entry not found
12-30 14:07:21.622  3494  3494 W cell.brawlstars: Entry not found
12-30 14:07:24.685  3494  3513 E Report  : Exiting: 
12-30 14:07:25.498   375   375 I RanchuHwc: logCompositionFallbackIfChanged: layer 4 CompositionType fallback from 2 to 1
12-30 14:07:25.498   375   375 I RanchuHwc: logCompositionFallbackIfChanged: layer 3 CompositionType fallback from 2 to 1
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/base.apk=com.supercell.brawlstars
package:/data/app/~~nVfCYeNJ6VdPep2X74KgrA==/com.brawldns.app-FdM1hAP7GlU5w4CJahQc2w==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        2455140 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 5f19a1f
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        2455140 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter dc54879
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        2455140 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter faae9be
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 14:07:24.685  3494  3513 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 14:07:24.685  3494  3513 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 3494
12-30 14:07:24.685  3494  3513 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000744f0d394cb005620cca1ceed30eb47b82ee5008275bec6c94081c01000113000100
12-30 14:07:24.685  3494  3513 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 14:07:24.685  3494  3513 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 14:07:24.685  3494  3513 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 14:07:27.420  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/base.apk' with 1 weak references
12-30 14:07:27.420  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/split_config.arm64_v8a.apk' with 1 weak references
12-30 14:07:27.420  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/split_config.en.apk' with 1 weak references
12-30 14:07:27.420  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/split_config.mdpi.apk' with 1 weak references
12-30 14:07:27.420  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 14:07:28.460  1085  2648 W PlatformConfigurator: Update for unknown DeviceConfig package com.google.android.gms.playintegrityapi#com.google.android.gms [CONTEXT service_id=204 ]
12-30 14:07:28.460  1085  2648 W PlatformConfigurator: daaf: No package exists for config package: com.google.android.gms.playintegrityapi#com.google.android.gms
12-30 14:07:30.032  1452  1459 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/base.apk' with 1 weak references
12-30 14:07:30.032  1452  1459 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/split_config.arm64_v8a.apk' with 1 weak references
12-30 14:07:30.032  1452  1459 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/split_config.en.apk' with 1 weak references
12-30 14:07:30.032  1452  1459 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/split_config.mdpi.apk' with 1 weak references
12-30 14:07:30.032  1452  1459 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 14:07:31.213  2403  2415 I artd    : Dex parent of /data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/base.apk is not writable: Permission denied
12-30 14:07:31.213  2403  2415 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~qIbLcqWL2pLSEIkWH0ekSQ==@com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==@base.apk@classes.dex)
12-30 14:07:31.213  2403  2415 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~qIbLcqWL2pLSEIkWH0ekSQ==@com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==@base.apk@classes.dex with executable: 0
12-30 14:07:31.213  2403  2415 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~qIbLcqWL2pLSEIkWH0ekSQ==@com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~qIbLcqWL2pLSEIkWH0ekSQ==@com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==@base.apk@classes.vdex does not exist.
12-30 14:07:31.213  2403  2415 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/oat/x86_64/base.odex)
12-30 14:07:31.213  2403  2415 I artd    : Loading /data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/oat/x86_64/base.odex with executable: 0
12-30 14:07:31.222  2403  2415 I artd    : Successfully loaded /data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/oat/x86_64/base.odex with executable: 0
12-30 14:07:31.222  2403  2415 I artd    : /data/app/~~qIbLcqWL2pLSEIkWH0ekSQ==/com.supercell.brawlstars-5KU68sqJmla-xs1v1S_z9w==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy filtered/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
Success
installerPackageName:     installerPackageName=null
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~PSUmH72xBUzXgQEOnneDIQ==/com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{489af55 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t6} tcp_lines=15
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 14:07:31.545
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10211
        ApplicationExitInfo #0:
          timestamp=2026-12-30 14:07:47.561 pid=3999 realUid=10211 packageUid=10211 definingUid=10211 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 14:07:47.558  3999  4013 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 14:07:47.558  3999  4013 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 3999
12-30 14:07:47.558  3999  4013 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000744f09f99cb005620cca1ceed30eb47b82ee5008275bec6fd3b81c01000113000100
12-30 14:07:47.558  3999  4013 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 14:07:47.558  3999  4013 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 14:07:47.558  3999  4013 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 14:07:47.561   536  4020 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 14:07:47.562  3999  4013 I Process : Sending signal. PID: 3999 SIG: 9
12-30 14:07:47.571   536   536 D SdkSandboxManager: Property sdksandbox_next_activity_allowlist is empty.
12-30 14:07:47.571   536   536 D SdkSandboxManager: Property sdksandbox_next_contentprovider_allowlist is empty.
12-30 14:07:47.571   536   536 D SdkSandboxManager: Property sdksandbox_activity_allowlist_per_targetSdkVersion is empty.
12-30 14:07:47.571   536   536 D SdkSandboxManager: Property contentprovider_allowlist_per_targetSdkVersion is empty.
12-30 14:07:47.571   536   536 D SdkSandboxManager: Property services_allowlist_per_targetSdkVersion is empty.
12-30 14:07:47.571   536   628 I RescueParty: Starting to observe: [com.google.android.ext.services, android], updated namespace: adservices
12-30 14:07:47.571   536   536 D SelinuxAuditLogs: SelinuxAuditLogsService scheduled successfully.
12-30 14:07:47.572   536  1649 I ActivityManager: Process com.supercell.brawlstars (pid 3999) has died: fg  TOP 
12-30 14:07:47.573   536  1649 W ActivityTaskManager: ProcessRecord{e759386 3999:com.supercell.brawlstars/u0a211} is removed with pending start ActivityRecord{c9b48d6 u0 com.supercell.brawlstars/.GameApp t8}
12-30 14:07:47.574   779   827 V WindowManagerShell: Transition requested (#24): android.os.BinderProxy@f6d0d26 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=8 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=85053 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@cd45d67} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 24 }
12-30 14:07:47.574  1243  1243 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
--- brawlstars log tail (probe) ---
12-30 14:07:49.159  1254  1636 W putmethod.latin: Long monitor contention with owner Light-P0-1 (1635) at android.content.res.XmlBlock android.content.res.AssetManager.openXmlBlockAsset(int, java.lang.String)(AssetManager.java:1209) waiters=0 in void android.content.res.AssetManager.xmlBlockGone(int) for 122ms
12-30 14:07:50.061   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/PrebuiltGmsCore/PrebuiltGmsCore.apk' with 1 weak references
12-30 14:07:50.061   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/PrebuiltGmail/PrebuiltGmail.apk' with 1 weak references
12-30 14:07:50.062   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/Drive/Drive.apk' with 1 weak references
12-30 14:07:50.062   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/LatinIMEGooglePrebuilt/LatinIMEGooglePrebuilt.apk' with 1 weak references
12-30 14:07:50.062   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/GoogleTTS/GoogleTTS.apk' with 1 weak references
12-30 14:07:50.062   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/CalendarGooglePrebuilt/CalendarGooglePrebuilt.apk' with 1 weak references
12-30 14:07:50.063   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /system_ext/app/AccessibilityMenu/AccessibilityMenu.apk' with 1 weak references
12-30 14:07:50.063   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '/product/overlay/AccessibilityMenu__sdk_gphone64_x86_64__auto_generated_rro_product.apk' with 1 weak references
12-30 14:07:50.063   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/talkback/talkback.apk' with 1 weak references
12-30 14:07:50.063   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/EmulatorTalkBackOverlay/EmulatorTalkBackOverlay.apk' with 1 weak references
12-30 14:07:50.063   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~PSUmH72xBUzXgQEOnneDIQ==/com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==/base.apk' with 1 weak references
12-30 14:07:50.063   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~PSUmH72xBUzXgQEOnneDIQ==/com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==/split_config.arm64_v8a.apk' with 1 weak references
12-30 14:07:50.063   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~PSUmH72xBUzXgQEOnneDIQ==/com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==/split_config.en.apk' with 1 weak references
12-30 14:07:50.063   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~PSUmH72xBUzXgQEOnneDIQ==/com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==/split_config.mdpi.apk' with 1 weak references
12-30 14:07:50.063   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~PSUmH72xBUzXgQEOnneDIQ==/com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==/split_googleplay_asset_pack.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 14:07:45.431  3999  3999 W cell.brawlstars: Entry not found
12-30 14:07:45.432  3999  3999 W cell.brawlstars: Entry not found
12-30 14:07:45.432  3999  3999 W cell.brawlstars: Entry not found
12-30 14:07:45.432  3999  3999 W cell.brawlstars: Entry not found
12-30 14:07:46.090  1274  1280 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 14:07:47.558  3999  4013 E Report  : Exiting: 
12-30 14:07:47.930   375   375 I RanchuHwc: logCompositionFallbackIfChanged: layer 26 CompositionType fallback from 2 to 1
12-30 14:07:47.930   375   375 I RanchuHwc: logCompositionFallbackIfChanged: layer 25 CompositionType fallback from 2 to 1
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~nVfCYeNJ6VdPep2X74KgrA==/com.brawldns.app-FdM1hAP7GlU5w4CJahQc2w==/base.apk=com.brawldns.app
package:/data/app/~~PSUmH72xBUzXgQEOnneDIQ==/com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        3737e17 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 9803222
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        3737e17 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 561e204
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        3737e17 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter a2a3ed
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 14:07:47.558  3999  4013 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 14:07:47.558  3999  4013 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 3999
12-30 14:07:47.558  3999  4013 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000744f09f99cb005620cca1ceed30eb47b82ee5008275bec6fd3b81c01000113000100
12-30 14:07:47.558  3999  4013 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 14:07:47.558  3999  4013 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 14:07:47.558  3999  4013 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 14:07:47.573   536  1649 W ActivityTaskManager: ProcessRecord{e759386 3999:com.supercell.brawlstars/u0a211} is removed with pending start ActivityRecord{c9b48d6 u0 com.supercell.brawlstars/.GameApp t8}
12-30 14:07:47.574   779   827 V WindowManagerShell: Transition requested (#24): android.os.BinderProxy@f6d0d26 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=8 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=85053 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@cd45d67} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 24 }
12-30 14:07:47.576   536   557 W InputManager-JNI: Input channel object 'Letterbox_fullWindow_ActivityRecord{c9b48d6 u0 com.supercell.brawlstars/.GameApp t8} (client)' was disposed without first being removed with the input manager!
12-30 14:07:47.597   536   620 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 214544964)
12-30 14:07:47.704   536   556 V WindowManager: Sent Transition (#24) createdAt=12-30 14:07:47.573 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=8 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=85053 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{4b65221 Task{9d36757 #8 type=standard A=10211:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 24 }
12-30 14:07:47.705   536   556 V WindowManager:         {WCT{RemoteToken{4b65221 Task{9d36757 #8 type=standard A=10211:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=8)/@0xa766c2b sb=Rect(0, 0 - 2400, 1080) eb=Rect(0, 0 - 2400, 1080) d=0 taskParent=-1},
12-30 14:07:47.751   536  2753 W InputManager-JNI: Input channel object 'a726de3 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 14:07:50.063   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~PSUmH72xBUzXgQEOnneDIQ==/com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==/base.apk' with 1 weak references
12-30 14:07:50.063   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~PSUmH72xBUzXgQEOnneDIQ==/com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==/split_config.arm64_v8a.apk' with 1 weak references
12-30 14:07:50.063   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~PSUmH72xBUzXgQEOnneDIQ==/com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==/split_config.en.apk' with 1 weak references
12-30 14:07:50.063   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~PSUmH72xBUzXgQEOnneDIQ==/com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==/split_config.mdpi.apk' with 1 weak references
12-30 14:07:50.063   536   550 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~PSUmH72xBUzXgQEOnneDIQ==/com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 14:07:53.463  2403  2415 I artd    : Dex parent of /data/app/~~PSUmH72xBUzXgQEOnneDIQ==/com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==/base.apk is not writable: Permission denied
12-30 14:07:53.463  2403  2415 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~PSUmH72xBUzXgQEOnneDIQ==@com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==@base.apk@classes.dex)
12-30 14:07:53.463  2403  2415 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~PSUmH72xBUzXgQEOnneDIQ==@com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==@base.apk@classes.dex with executable: 0
12-30 14:07:53.463  2403  2415 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~PSUmH72xBUzXgQEOnneDIQ==@com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~PSUmH72xBUzXgQEOnneDIQ==@com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==@base.apk@classes.vdex does not exist.
12-30 14:07:53.463  2403  2415 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~PSUmH72xBUzXgQEOnneDIQ==/com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==/oat/x86_64/base.odex)
12-30 14:07:53.463  2403  2415 I artd    : Loading /data/app/~~PSUmH72xBUzXgQEOnneDIQ==/com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==/oat/x86_64/base.odex with executable: 0
12-30 14:07:53.469  2403  2415 I artd    : Successfully loaded /data/app/~~PSUmH72xBUzXgQEOnneDIQ==/com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==/oat/x86_64/base.odex with executable: 0
12-30 14:07:53.470  2403  2415 I artd    : /data/app/~~PSUmH72xBUzXgQEOnneDIQ==/com.supercell.brawlstars-UK8CJHALAvqzuwYo0L7zyw==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy filtered/plain did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack method=session files=4
install-create out: Success: created install session [111511265]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~v5VwcQZoE2ZhQawYA6oa8w==/com.supercell.brawlstars-fzEW6yGxK2KxWfzTSpyvyw==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{489af55 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t6} tcp_lines=16
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 14:07:53.630
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10212
        ApplicationExitInfo #0:
          timestamp=2026-12-30 14:08:02.928 pid=4219 realUid=10212 packageUid=10212 definingUid=10212 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 14:08:02.926  4219  4242 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 14:08:02.926  4219  4242 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4219
12-30 14:08:02.926  4219  4242 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000744f0c59acb005620cca1ceed30eb47b82ee5008275bec6d73a81c01000113000100
12-30 14:08:02.926  4219  4242 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 14:08:02.926  4219  4242 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 14:08:02.926  4219  4242 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 14:08:02.928   536  4274 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 14:08:02.930  4219  4242 I Process : Sending signal. PID: 4219 SIG: 9
12-30 14:08:02.936   536  1691 I ActivityManager: Process com.supercell.brawlstars (pid 4219) has died: fg  TOP 
12-30 14:08:02.936   536  1691 W ActivityTaskManager: ProcessRecord{eb6b36d 4219:com.supercell.brawlstars/u0a212} is removed with pending start ActivityRecord{a4afe9a u0 com.supercell.brawlstars/.GameApp t9}
12-30 14:08:02.938   779   827 D WindowManagerShell: onFixedRotationStarted: null, state=PipTransitionState(mState=undefined, mInSwipePipToHomeTransition=false)
12-30 14:08:02.939   536   569 I libprocessgroup: Removed cgroup /sys/fs/cgroup/uid_10212/pid_4219
12-30 14:08:02.941  1243  1243 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 14:08:02.942   536   557 W InputManager-JNI: Input channel object 'Letterbox_fullWindow_ActivityRecord{a4afe9a u0 com.supercell.brawlstars/.GameApp t9} (client)' was disposed without first being removed with the input manager!
12-30 14:08:02.943   536   695 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET, states=14
12-30 14:08:02.943   536   695 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET6, states=14
12-30 14:08:02.943   536   695 D InetDiagMessage: Destroyed live tcp sockets for uids={10212} in 1ms
12-30 14:08:02.943   536   695 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET, states=14
12-30 14:08:02.943   536   695 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET6, states=14
--- brawlstars log tail (probe) ---
12-30 14:08:03.065   536   556 V WindowManager: Sent Transition (#28) createdAt=12-30 14:08:02.937 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=9 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=100196 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{1df40f6 Task{938299c #9 type=standard A=10212:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 28 }
12-30 14:08:03.066   536   556 V WindowManager:         {WCT{RemoteToken{1df40f6 Task{938299c #9 type=standard A=10212:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=9)/@0x306d7b8 sb=Rect(0, 0 - 2400, 1080) eb=Rect(0, 0 - 2400, 1080) d=0 taskParent=-1},
12-30 14:08:03.094   536  1799 W InputManager-JNI: Input channel object '9b54033 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 14:08:04.465  1254  1254 W putmethod.latin: Long monitor contention with owner Light-P0-2 (1636) at android.content.res.XmlBlock android.content.res.AssetManager.openXmlBlockAsset(int, java.lang.String)(AssetManager.java:1209) waiters=0 in void android.content.res.AssetManager.applyStyle(long, int, int, android.content.res.XmlBlock$Parser, int[], long, long) for 424ms
12-30 14:08:04.763  1438  2013 I A       : (REDACTED) NGA Sync: isNgaSyncEnabled: %s; enableFileGroupPopulator: %s; requiresMddAssets: %s
12-30 14:08:07.952   919   930 W ndroid.settings: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~nVfCYeNJ6VdPep2X74KgrA==/com.brawldns.app-FdM1hAP7GlU5w4CJahQc2w==/base.apk' with 1 weak references
12-30 14:08:07.952   919   930 W ndroid.settings: ApkAssets: Deleting an ApkAssets object '<empty> and /system_ext/app/AccessibilityMenu/AccessibilityMenu.apk' with 1 weak references
12-30 14:08:07.952   919   930 W ndroid.settings: ApkAssets: Deleting an ApkAssets object '/product/overlay/AccessibilityMenu__sdk_gphone64_x86_64__auto_generated_rro_product.apk' with 1 weak references
12-30 14:08:07.952   919   930 W ndroid.settings: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/talkback/talkback.apk' with 1 weak references
12-30 14:08:07.952   919   930 W ndroid.settings: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/GoogleTTS/GoogleTTS.apk' with 1 weak references
12-30 14:08:07.953   919   930 W ndroid.settings: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/PrebuiltGmsCore/PrebuiltGmsCore.apk' with 1 weak references
12-30 14:08:07.953   919   930 W ndroid.settings: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/DevicePersonalizationPrebuiltPixel2021-aiai_20240329.00_RC16/DevicePersonalizationPrebuiltPixel2021-aiai_20240329.00_RC16.apk' with 1 weak references
12-30 14:08:07.953   919   930 W ndroid.settings: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/EmulatorTalkBackOverlay/EmulatorTalkBackOverlay.apk' with 1 weak references
12-30 14:08:07.953   919   930 W ndroid.settings: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/AndroidAutoStubPrebuilt/AndroidAutoStubPrebuilt.apk' with 1 weak references
12-30 14:08:07.953   919   930 W ndroid.settings: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/WellbeingPrebuilt/WellbeingPrebuilt.apk' with 1 weak references
12-30 14:08:07.953   919   930 W ndroid.settings: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/SafetyHubPrebuilt/SafetyHubPrebuilt.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 14:08:00.690  1274  1280 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 14:08:00.782  4219  4219 W cell.brawlstars: Entry not found
12-30 14:08:00.782  4219  4219 W cell.brawlstars: Entry not found
12-30 14:08:00.782  4219  4219 W cell.brawlstars: Entry not found
12-30 14:08:02.926  4219  4242 E Report  : Exiting: 
12-30 14:08:03.096   375   375 I RanchuHwc: logCompositionFallbackIfChanged: layer 34 CompositionType fallback from 2 to 1
12-30 14:08:03.096   375   375 I RanchuHwc: logCompositionFallbackIfChanged: layer 33 CompositionType fallback from 2 to 1
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~nVfCYeNJ6VdPep2X74KgrA==/com.brawldns.app-FdM1hAP7GlU5w4CJahQc2w==/base.apk=com.brawldns.app
package:/data/app/~~v5VwcQZoE2ZhQawYA6oa8w==/com.supercell.brawlstars-fzEW6yGxK2KxWfzTSpyvyw==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        7bc6a10 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 6eee52f
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        7bc6a10 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter bea3909
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        7bc6a10 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 611370e
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 14:08:02.926  4219  4242 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 14:08:02.926  4219  4242 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4219
12-30 14:08:02.926  4219  4242 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000744f0c59acb005620cca1ceed30eb47b82ee5008275bec6d73a81c01000113000100
12-30 14:08:02.926  4219  4242 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 14:08:02.926  4219  4242 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 14:08:02.926  4219  4242 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 14:08:01.278  1311  2534 I AiAiEcho: AppFetcherImplV2 updateApps package:[com.supercell.brawlstars], userId:[0], reason:[package is updated.].
12-30 14:08:01.472  1243  1319 D PackageUpdatedTask: Package updated: mOp=UPDATE packages=[com.supercell.brawlstars]
12-30 14:08:01.511  4219  4219 D nativeloader: Load /data/app/~~v5VwcQZoE2ZhQawYA6oa8w==/com.supercell.brawlstars-fzEW6yGxK2KxWfzTSpyvyw==/lib/arm64/libsupercell_brawlstars.so using ns clns-7 from class loader (caller=/data/app/~~v5VwcQZoE2ZhQawYA6oa8w==/com.supercell.brawlstars-fzEW6yGxK2KxWfzTSpyvyw==/base.apk!classes3.dex): ok
12-30 14:08:02.926  4219  4242 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4219
12-30 14:08:02.936   536  1691 I ActivityManager: Process com.supercell.brawlstars (pid 4219) has died: fg  TOP 
12-30 14:08:02.936   536  1691 W ActivityTaskManager: ProcessRecord{eb6b36d 4219:com.supercell.brawlstars/u0a212} is removed with pending start ActivityRecord{a4afe9a u0 com.supercell.brawlstars/.GameApp t9}
12-30 14:08:02.942   536   557 W InputManager-JNI: Input channel object 'Letterbox_fullWindow_ActivityRecord{a4afe9a u0 com.supercell.brawlstars/.GameApp t9} (client)' was disposed without first being removed with the input manager!
12-30 14:08:02.944   779   827 V WindowManagerShell: Transition requested (#28): android.os.BinderProxy@5088d8c TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=9 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=100196 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@60d1cd5} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 28 }
12-30 14:08:02.945   536   620 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 71266213)
12-30 14:08:03.065   536   556 V WindowManager: Sent Transition (#28) createdAt=12-30 14:08:02.937 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=9 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=100196 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{1df40f6 Task{938299c #9 type=standard A=10212:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 28 }
12-30 14:08:03.066   536   556 V WindowManager:         {WCT{RemoteToken{1df40f6 Task{938299c #9 type=standard A=10212:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=9)/@0x306d7b8 sb=Rect(0, 0 - 2400, 1080) eb=Rect(0, 0 - 2400, 1080) d=0 taskParent=-1},
12-30 14:08:03.094   536  1799 W InputManager-JNI: Input channel object '9b54033 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 14:08:08.766  2403  3955 I artd    : Dex parent of /data/app/~~v5VwcQZoE2ZhQawYA6oa8w==/com.supercell.brawlstars-fzEW6yGxK2KxWfzTSpyvyw==/base.apk is not writable: Permission denied
12-30 14:08:08.766  2403  3955 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~v5VwcQZoE2ZhQawYA6oa8w==@com.supercell.brawlstars-fzEW6yGxK2KxWfzTSpyvyw==@base.apk@classes.dex)
12-30 14:08:08.766  2403  3955 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~v5VwcQZoE2ZhQawYA6oa8w==@com.supercell.brawlstars-fzEW6yGxK2KxWfzTSpyvyw==@base.apk@classes.dex with executable: 0
12-30 14:08:08.766  2403  3955 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~v5VwcQZoE2ZhQawYA6oa8w==@com.supercell.brawlstars-fzEW6yGxK2KxWfzTSpyvyw==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~v5VwcQZoE2ZhQawYA6oa8w==@com.supercell.brawlstars-fzEW6yGxK2KxWfzTSpyvyw==@base.apk@classes.vdex does not exist.
12-30 14:08:08.766  2403  3955 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~v5VwcQZoE2ZhQawYA6oa8w==/com.supercell.brawlstars-fzEW6yGxK2KxWfzTSpyvyw==/oat/x86_64/base.odex)
12-30 14:08:08.766  2403  3955 I artd    : Loading /data/app/~~v5VwcQZoE2ZhQawYA6oa8w==/com.supercell.brawlstars-fzEW6yGxK2KxWfzTSpyvyw==/oat/x86_64/base.odex with executable: 0
12-30 14:08:08.767  2403  3955 I artd    : Successfully loaded /data/app/~~v5VwcQZoE2ZhQawYA6oa8w==/com.supercell.brawlstars-fzEW6yGxK2KxWfzTSpyvyw==/oat/x86_64/base.odex with executable: 0
12-30 14:08:08.767  2403  3955 I artd    : /data/app/~~v5VwcQZoE2ZhQawYA6oa8w==/com.supercell.brawlstars-fzEW6yGxK2KxWfzTSpyvyw==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy nopack/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full method=session files=5
install-create out: Success: created install session [1693853422]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{489af55 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t6} tcp_lines=16
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 14:08:08.954
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10213
        ApplicationExitInfo #0:
          timestamp=2026-12-30 14:08:22.069 pid=4476 realUid=10213 packageUid=10213 definingUid=10213 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 14:08:22.067  4476  4510 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 14:08:22.067  4476  4510 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4476
12-30 14:08:22.067  4476  4510 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000744f0cd93cb005620cca1ceed30eb47b82ee5008275bec6cf4181c01000113000100
12-30 14:08:22.067  4476  4510 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 14:08:22.067  4476  4510 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 14:08:22.067  4476  4510 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 14:08:22.069   536  4516 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 14:08:22.070  4476  4510 I Process : Sending signal. PID: 4476 SIG: 9
12-30 14:08:22.080   536   569 I libprocessgroup: Removed cgroup /sys/fs/cgroup/uid_10213/pid_4476
12-30 14:08:22.080   536   832 I ActivityManager: Process com.supercell.brawlstars (pid 4476) has died: fg  TOP 
12-30 14:08:22.080   536   832 W ActivityTaskManager: ProcessRecord{595f7ae 4476:com.supercell.brawlstars/u0a213} is removed with pending start ActivityRecord{46a4880 u0 com.supercell.brawlstars/.GameApp t10}
12-30 14:08:22.082   342   342 I Zygote  : Process 4476 exited due to signal 9 (Killed)
12-30 14:08:22.082  1243  1243 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 14:08:22.082   779   827 V WindowManagerShell: Transition requested (#32): android.os.BinderProxy@e8b308 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=10 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=119109 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@9d0daa1} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 32 }
12-30 14:08:22.084   536   557 W InputManager-JNI: Input channel object 'Letterbox_fullWindow_ActivityRecord{46a4880 u0 com.supercell.brawlstars/.GameApp t10} (client)' was disposed without first being removed with the input manager!
12-30 14:08:22.085   536   557 D DisplayManagerService: Drop pending events for gone uid 10213
12-30 14:08:22.086   779   827 D WindowManagerShell: onFixedRotationStarted: null, state=PipTransitionState(mState=undefined, mInSwipePipToHomeTransition=false)
12-30 14:08:22.087   536   695 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET, states=14
12-30 14:08:22.088   536   620 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 241921196)
--- brawlstars log tail (probe) ---
12-30 14:08:19.992  4476  4476 D nativeloader: Configuring clns-7 for other apk /data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/base.apk:/data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/split_config.arm64_v8a.apk:/data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/split_config.en.apk:/data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/split_config.mdpi.apk:/data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/split_googleplay_asset_pack.apk. target_sdk_version=33, uses_libraries=, library_path=/data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/lib/arm64:/data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/base.apk!/lib/arm64-v8a:/data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/split_config.arm64_v8a.apk!/lib/arm64-v8a:/data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.bra
12-30 14:08:20.143  1311  1311 I AiAiEcho: AppFetcherImpl onPackageChanged com.supercell.brawlstars.
12-30 14:08:20.146  1311  2025 I AiAiEcho: AppIndexer Package:[com.supercell.brawlstars] UserProfile:[0] Enabled:[true].
12-30 14:08:20.146  1311  2025 I AiAiEcho: AppFetcherImplV2 updateApps package:[com.supercell.brawlstars], userId:[0], reason:[package is updated.].
12-30 14:08:20.174  1243  1319 D PackageUpdatedTask: Package updated: mOp=UPDATE packages=[com.supercell.brawlstars]
12-30 14:08:20.630  4476  4476 D nativeloader: Load /data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/lib/arm64/libsupercell_brawlstars.so using ns clns-7 from class loader (caller=/data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/base.apk!classes3.dex): ok
12-30 14:08:22.067  4476  4510 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4476
12-30 14:08:22.080   536   832 I ActivityManager: Process com.supercell.brawlstars (pid 4476) has died: fg  TOP 
12-30 14:08:22.080   536   832 W ActivityTaskManager: ProcessRecord{595f7ae 4476:com.supercell.brawlstars/u0a213} is removed with pending start ActivityRecord{46a4880 u0 com.supercell.brawlstars/.GameApp t10}
12-30 14:08:22.082   779   827 V WindowManagerShell: Transition requested (#32): android.os.BinderProxy@e8b308 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=10 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=119109 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@9d0daa1} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 32 }
12-30 14:08:22.084   536   557 W InputManager-JNI: Input channel object 'Letterbox_fullWindow_ActivityRecord{46a4880 u0 com.supercell.brawlstars/.GameApp t10} (client)' was disposed without first being removed with the input manager!
12-30 14:08:22.088   536   620 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 241921196)
12-30 14:08:22.184   536   556 V WindowManager: Sent Transition (#32) createdAt=12-30 14:08:22.081 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=10 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=119109 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{2a4a21b Task{6580eb9 #10 type=standard A=10213:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 32 }
12-30 14:08:22.184   536   556 V WindowManager:         {WCT{RemoteToken{2a4a21b Task{6580eb9 #10 type=standard A=10213:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=10)/@0x37cb915 sb=Rect(0, 0 - 2400, 1080) eb=Rect(0, 0 - 2400, 1080) d=0 taskParent=-1},
12-30 14:08:22.197   536  3036 D CoreBackPreview: Window{dcedb88 u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 14:08:22.197   536   950 W InputManager-JNI: Input channel object 'dcedb88 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
--- translation/abort lines (probe) ---
12-30 14:08:19.644  1274  1280 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 14:08:19.990  4476  4476 W cell.brawlstars: Entry not found
12-30 14:08:19.990  4476  4476 W cell.brawlstars: Entry not found
12-30 14:08:19.991  4476  4476 W cell.brawlstars: Entry not found
12-30 14:08:19.992  4476  4476 W cell.brawlstars: Entry not found
12-30 14:08:22.067  4476  4510 E Report  : Exiting: 
12-30 14:08:22.316   375   375 I RanchuHwc: logCompositionFallbackIfChanged: layer 41 CompositionType fallback from 2 to 1
12-30 14:08:22.316   375   375 I RanchuHwc: logCompositionFallbackIfChanged: layer 42 CompositionType fallback from 2 to 1
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~nVfCYeNJ6VdPep2X74KgrA==/com.brawldns.app-FdM1hAP7GlU5w4CJahQc2w==/base.apk=com.brawldns.app
package:/data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        86274a6 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 758893d
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        86274a6 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter fda6ee7
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        86274a6 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter b75ca94
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 14:08:22.067  4476  4510 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 14:08:22.067  4476  4510 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4476
12-30 14:08:22.067  4476  4510 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000744f0cd93cb005620cca1ceed30eb47b82ee5008275bec6cf4181c01000113000100
12-30 14:08:22.067  4476  4510 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 14:08:22.067  4476  4510 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 14:08:22.067  4476  4510 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 14:08:20.174  1243  1319 D PackageUpdatedTask: Package updated: mOp=UPDATE packages=[com.supercell.brawlstars]
12-30 14:08:20.630  4476  4476 D nativeloader: Load /data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/lib/arm64/libsupercell_brawlstars.so using ns clns-7 from class loader (caller=/data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/base.apk!classes3.dex): ok
12-30 14:08:22.067  4476  4510 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4476
12-30 14:08:22.080   536   832 I ActivityManager: Process com.supercell.brawlstars (pid 4476) has died: fg  TOP 
12-30 14:08:22.080   536   832 W ActivityTaskManager: ProcessRecord{595f7ae 4476:com.supercell.brawlstars/u0a213} is removed with pending start ActivityRecord{46a4880 u0 com.supercell.brawlstars/.GameApp t10}
12-30 14:08:22.082   779   827 V WindowManagerShell: Transition requested (#32): android.os.BinderProxy@e8b308 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=10 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=119109 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@9d0daa1} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 32 }
12-30 14:08:22.084   536   557 W InputManager-JNI: Input channel object 'Letterbox_fullWindow_ActivityRecord{46a4880 u0 com.supercell.brawlstars/.GameApp t10} (client)' was disposed without first being removed with the input manager!
12-30 14:08:22.088   536   620 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 241921196)
12-30 14:08:22.184   536   556 V WindowManager: Sent Transition (#32) createdAt=12-30 14:08:22.081 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=10 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=119109 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{2a4a21b Task{6580eb9 #10 type=standard A=10213:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 32 }
12-30 14:08:22.184   536   556 V WindowManager:         {WCT{RemoteToken{2a4a21b Task{6580eb9 #10 type=standard A=10213:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=10)/@0x37cb915 sb=Rect(0, 0 - 2400, 1080) eb=Rect(0, 0 - 2400, 1080) d=0 taskParent=-1},
12-30 14:08:22.197   536  3036 D CoreBackPreview: Window{dcedb88 u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 14:08:22.197   536   950 W InputManager-JNI: Input channel object 'dcedb88 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 14:08:27.879  2403  2415 I artd    : Dex parent of /data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/base.apk is not writable: Permission denied
12-30 14:08:27.879  2403  2415 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~uXKRIPUXH8ZM_gpInIYp-g==@com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==@base.apk@classes.dex)
12-30 14:08:27.879  2403  2415 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~uXKRIPUXH8ZM_gpInIYp-g==@com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==@base.apk@classes.dex with executable: 0
12-30 14:08:27.879  2403  2415 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~uXKRIPUXH8ZM_gpInIYp-g==@com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~uXKRIPUXH8ZM_gpInIYp-g==@com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==@base.apk@classes.vdex does not exist.
12-30 14:08:27.879  2403  2415 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/oat/x86_64/base.odex)
12-30 14:08:27.879  2403  2415 I artd    : Loading /data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/oat/x86_64/base.odex with executable: 0
12-30 14:08:27.880  2403  2415 I artd    : Successfully loaded /data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/oat/x86_64/base.odex with executable: 0
12-30 14:08:27.881  2403  2415 I artd    : /data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy full/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
Success
installerPackageName:     installerPackageName=null
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{489af55 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t6} tcp_lines=16
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 14:08:28.088
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10214
        ApplicationExitInfo #0:
          timestamp=2026-12-30 14:08:38.714 pid=4686 realUid=10214 packageUid=10214 definingUid=10214 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 14:08:38.710  4686  4717 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 14:08:38.710  4686  4717 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4686
12-30 14:08:38.710  4686  4717 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000744f0d172cb005620cca1ceed30eb47b82ee5008275bec6cb6281c01000113000100
12-30 14:08:38.710  4686  4717 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 14:08:38.710  4686  4717 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 14:08:38.710  4686  4717 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 14:08:38.713   536  4723 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 14:08:38.715  4686  4717 I Process : Sending signal. PID: 4686 SIG: 9
12-30 14:08:38.731   536   832 I ActivityManager: Process com.supercell.brawlstars (pid 4686) has died: fg  TOP 
12-30 14:08:38.731   536   832 W ActivityTaskManager: ProcessRecord{4d28010 4686:com.supercell.brawlstars/u0a214} is removed with pending start ActivityRecord{f7d45e5 u0 com.supercell.brawlstars/.GameApp t11}
12-30 14:08:38.732   779   827 V WindowManagerShell: Transition requested (#36): android.os.BinderProxy@13cca2d TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=11 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=136283 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@849fb62} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 36 }
12-30 14:08:38.734   536   569 I libprocessgroup: Removed cgroup /sys/fs/cgroup/uid_10214/pid_4686
12-30 14:08:38.737  1243  1243 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 14:08:38.737   342   342 I Zygote  : Process 4686 exited due to signal 9 (Killed)
12-30 14:08:38.737   536   557 W InputManager-JNI: Input channel object 'Letterbox_fullWindow_ActivityRecord{f7d45e5 u0 com.supercell.brawlstars/.GameApp t11} (client)' was disposed without first being removed with the input manager!
12-30 14:08:38.741   536   557 D DisplayManagerService: Drop pending events for gone uid 10214
12-30 14:08:38.741   779   827 D WindowManagerShell: onFixedRotationStarted: null, state=PipTransitionState(mState=undefined, mInSwipePipToHomeTransition=false)
12-30 14:08:38.743   536   695 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET, states=14
12-30 14:08:38.746   407   407 I BpBinder: onLastStrongRef automatically unlinking death recipients: 
--- brawlstars log tail (probe) ---
12-30 14:08:39.207  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /system_ext/priv-app/SystemUIGoogle/SystemUIGoogle.apk' with 1 weak references
12-30 14:08:39.207  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/SystemUIGoogle__sdk_gphone64_x86_64__auto_generated_rro_vendor.apk' with 1 weak references
12-30 14:08:39.207  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '/product/overlay/SystemUIGoogle__sdk_gphone64_x86_64__auto_generated_rro_product.apk' with 1 weak references
12-30 14:08:39.207  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '/product/overlay/SystemUIEmulationPixel6/SystemUIEmulationPixel6Overlay.apk' with 1 weak references
12-30 14:08:39.207  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/WellbeingPrebuilt/WellbeingPrebuilt.apk' with 1 weak references
12-30 14:08:39.207  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/SettingsIntelligenceGooglePrebuilt/SettingsIntelligenceGooglePrebuilt.apk' with 1 weak references
12-30 14:08:39.207  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/base.apk' with 1 weak references
12-30 14:08:39.210  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/split_config.arm64_v8a.apk' with 1 weak references
12-30 14:08:39.210  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/split_config.en.apk' with 1 weak references
12-30 14:08:39.210  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/split_config.mdpi.apk' with 1 weak references
12-30 14:08:39.210  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 14:08:39.210  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/base.apk' with 1 weak references
12-30 14:08:39.211  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/split_config.arm64_v8a.apk' with 1 weak references
12-30 14:08:39.211  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/split_config.en.apk' with 1 weak references
12-30 14:08:39.211  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/split_config.mdpi.apk' with 1 weak references
12-30 14:08:39.211  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/split_googleplay_asset_pack.apk' with 1 weak references
--- translation/abort lines (probe) ---
12-30 14:08:36.625  4686  4686 W cell.brawlstars: Entry not found
12-30 14:08:36.625  4686  4686 W cell.brawlstars: Entry not found
12-30 14:08:36.625  4686  4686 W cell.brawlstars: Entry not found
12-30 14:08:36.626  4686  4686 W cell.brawlstars: Entry not found
12-30 14:08:36.974  1274  1280 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 14:08:38.710  4686  4717 E Report  : Exiting: 
12-30 14:08:38.963   375   375 I RanchuHwc: logCompositionFallbackIfChanged: layer 49 CompositionType fallback from 2 to 1
12-30 14:08:38.963   375   375 I RanchuHwc: logCompositionFallbackIfChanged: layer 50 CompositionType fallback from 2 to 1
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/base.apk=com.supercell.brawlstars
package:/data/app/~~nVfCYeNJ6VdPep2X74KgrA==/com.brawldns.app-FdM1hAP7GlU5w4CJahQc2w==/base.apk=com.brawldns.app
      androidx.profileinstaller.action.SAVE_PROFILE:
        79c83b0 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 652834f
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        79c83b0 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 7e3e229
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        79c83b0 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter fa5f9ae
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 14:08:38.710  4686  4717 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 14:08:38.710  4686  4717 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4686
12-30 14:08:38.710  4686  4717 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000744f0d172cb005620cca1ceed30eb47b82ee5008275bec6cb6281c01000113000100
12-30 14:08:38.710  4686  4717 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 14:08:38.710  4686  4717 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 14:08:38.710  4686  4717 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 14:08:39.190  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~v5VwcQZoE2ZhQawYA6oa8w==/com.supercell.brawlstars-fzEW6yGxK2KxWfzTSpyvyw==/split_config.en.apk' with 1 weak references
12-30 14:08:39.190  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~v5VwcQZoE2ZhQawYA6oa8w==/com.supercell.brawlstars-fzEW6yGxK2KxWfzTSpyvyw==/split_config.mdpi.apk' with 1 weak references
12-30 14:08:39.207  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/base.apk' with 1 weak references
12-30 14:08:39.210  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/split_config.arm64_v8a.apk' with 1 weak references
12-30 14:08:39.210  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/split_config.en.apk' with 1 weak references
12-30 14:08:39.210  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/split_config.mdpi.apk' with 1 weak references
12-30 14:08:39.210  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~uXKRIPUXH8ZM_gpInIYp-g==/com.supercell.brawlstars-3b8JuczFwVGmxdFs7jtiPQ==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 14:08:39.210  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/base.apk' with 1 weak references
12-30 14:08:39.211  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/split_config.arm64_v8a.apk' with 1 weak references
12-30 14:08:39.211  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/split_config.en.apk' with 1 weak references
12-30 14:08:39.211  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/split_config.mdpi.apk' with 1 weak references
12-30 14:08:39.211  1311  1325 W ogle.android.as: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 14:08:44.550  2403  2415 I artd    : Dex parent of /data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/base.apk is not writable: Permission denied
12-30 14:08:44.550  2403  2415 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~NK5dlsNlJeMLGp9GS9dKag==@com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==@base.apk@classes.dex)
12-30 14:08:44.550  2403  2415 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~NK5dlsNlJeMLGp9GS9dKag==@com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==@base.apk@classes.dex with executable: 0
12-30 14:08:44.550  2403  2415 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~NK5dlsNlJeMLGp9GS9dKag==@com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~NK5dlsNlJeMLGp9GS9dKag==@com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==@base.apk@classes.vdex does not exist.
12-30 14:08:44.550  2403  2415 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/oat/x86_64/base.odex)
12-30 14:08:44.550  2403  2415 I artd    : Loading /data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/oat/x86_64/base.odex with executable: 0
12-30 14:08:44.552  2403  2415 I artd    : Successfully loaded /data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/oat/x86_64/base.odex with executable: 0
12-30 14:08:44.552  2403  2415 I artd    : /data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> game install strategy used: none
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
game version:     versionName=56.250
game paths: package:/data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/base.apk package:/data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/split_config.arm64_v8a.apk package:/data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/split_config.en.apk package:/data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/split_config.mdpi.apk package:/data/app/~~NK5dlsNlJeMLGp9GS9dKag==/com.supercell.brawlstars-s7WvpdYW3kbgrliwPkR7qg==/split_googleplay_asset_pack.apk 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)
game test rc=1

---
## Run 52766901770 (Linux/X64) — 2026-12-30T14:23:48Z — sha d07e8b4
--- v24 manual boot diag ---
ANDROID_HOME=/usr/local/lib/android/sdk ANDROID_SDK_ROOT=/usr/local/lib/android/sdk
Linux runnervmee2he 7.0.0-1024-azure #25-Ubuntu SMP PREEMPT Wed Dec  2 14:21:04 UTC 2026 x86_64 GNU/Linux
SDK_ROOT=/usr/local/lib/android/sdk
MISSING BINARY: emulator
binary ok: avdmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/avdmanager
binary ok: adb=/usr/local/lib/android/sdk/platform-tools/adb
binary ok: sdkmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/sdkmanager
installing google_apis x86_64 API35 image...
Loading package information...                                                  Loading local repository...                                                     [                                       ] 3% Loading local repository...        [                                       ] 3% Fetch remote repository...         [=                                      ] 3% Fetch remote repository...         [=                                      ] 4% Fetch remote repository...         [=                                      ] 5% Fetch remote repository...         [==                                     ] 5% Fetch remote repository...         [==                                     ] 6% Fetch remote repository...         [==                                     ] 7% Fetch remote repository...         [==                                     ] 7% Computing updates...               [===                                    ] 8% Computing updates...               [===                                    ] 10% Computing updates...              [===                                    ] 10% Installing Android Emulator       [===                                    ] 10% Downloading emulator-linux_x64-169[====                                   ] 10% Downloading emulator-linux_x64-169[====                                   ] 11% Downloading emulator-linux_x64-169[====                                   ] 12% Downloading emulator-linux_x64-169[=====                                  ] 13% Downloading emulator-linux_x64-169[=====                                  ] 14% Downloading emulator-linux_x64-169[=====                                  ] 15% Downloading emulator-linux_x64-169[======                                 ] 15% Downloading emulator-linux_x64-169[======                                 ] 16% Downloading emulator-linux_x64-169[======                                 ] 17% Downloading emulator-linux_x64-169[=======                                ] 18% Downloading emulator-linux_x64-169[=======                                ] 19% Downloading emulator-linux_x64-169[=======                                ] 20% Downloading emulator-linux_x64-169[========                               ] 20% Downloading emulator-linux_x64-169[========                               ] 21% Downloading emulator-linux_x64-169[========                               ] 21% Unzipping...                      [========                               ] 21% Unzipping... emulator/            [========                               ] 21% Unzipping... emulator/resources/  [========                               ] 21% Unzipping... emulator/qsn         [========                               ] 21% Unzipping... emulator/emulator    [========                               ] 21% Unzipping... emulator/netsimd     [========                               ] 22% Unzipping... emulator/netsimd     [========                               ] 22% Unzipping... emulator/bin64/      [========                               ] 22% Unzipping... emulator/qemu/       [========                               ] 22% Unzipping... emulator/NOTICE.txt  [========                               ] 22% Unzipping... emulator/crashpad_han[========                               ] 22% Unzipping... emulator/source.prope[========                               ] 22% Unzipping... emulator/nimble_bridg[========                               ] 22% Unzipping... emulator/LICENSE     [========                               ] 22% Unzipping... emulator/lib/        [========                               ] 22% Unzipping... emulator/qemu-img    [========                               ] 22% Unzipping... emulator/include/    [========                               ] 22% Unzipping... emulator/NOTICE.csv  [========                               ] 22% Unzipping... emulator/lib64/      [========                               ] 22% Unzipping... emulator/emulator-che[========                               ] 22% Unzipping... emulator/crashreport [========                               ] 22% Unzipping... emulator/mksdcard    [========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/ma[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/sk[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/ma[========                               ] 22% Unzipping... emulator/resources/po[========                               ] 22% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/resources/sk[=========                              ] 23% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/bin64/e2fsck[=========                              ] 23% Unzipping... emulator/bin64/fsck.e[=========                              ] 23% Unzipping... emulator/bin64/tune2f[=========                              ] 23% Unzipping... emulator/bin64/resize[=========                              ] 23% Unzipping... emulator/bin64/mkfs.e[=========                              ] 23% Unzipping... emulator/qemu/linux-x[=========                              ] 24% Unzipping... emulator/qemu/linux-x[=========                              ] 25% Unzipping... emulator/qemu/linux-x[==========                             ] 25% Unzipping... emulator/qemu/linux-x[==========                             ] 26% Unzipping... emulator/qemu/linux-x[==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/rtc_serv[==========                             ] 26% Unzipping... emulator/lib/advanced[==========                             ] 26% Unzipping... emulator/lib/cmake/  [==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/control_[==========                             ] 26% Unzipping... emulator/lib/emulated[==========                             ] 26% Unzipping... emulator/lib/rtc_serv[==========                             ] 26% Unzipping... emulator/lib/emu-orig[==========                             ] 26% Unzipping... emulator/lib/hardware[==========                             ] 26% Unzipping... emulator/lib/pkgconfi[==========                             ] 26% Unzipping... emulator/lib/pc-bios/[==========                             ] 26% Unzipping... emulator/lib/snapshot[==========                             ] 26% Unzipping... emulator/lib/adb_serv[==========                             ] 26% Unzipping... emulator/lib/hostapd.[==========                             ] 26% Unzipping... emulator/lib/grpc_end[==========                             ] 26% Unzipping... emulator/lib/ca-bundl[==========                             ] 26% Unzipping... emulator/lib/ui_contr[==========                             ] 26% Unzipping... emulator/lib/snapshot[==========                             ] 26% Unzipping... emulator/lib/ice_conf[==========                             ] 26% Unzipping... emulator/lib/libflatb[==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/waterfal[==========                             ] 26% Unzipping... emulator/lib/emulated[==========                             ] 26% Unzipping... emulator/lib/cmake/fl[==========                             ] 26% Unzipping... emulator/lib/pkgconfi[==========                             ] 26% Unzipping... emulator/lib/pc-bios/[==========                             ] 26% Unzipping... emulator/include/flat[==========                             ] 26% Unzipping... emulator/lib64/libgli[==========                             ] 26% Unzipping... emulator/lib64/libpro[==========                             ] 26% Unzipping... emulator/lib64/qt/   [==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libgfx[==========                             ] 26% Unzipping... emulator/lib64/gles_l[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/vulkan[==========                             ] 26% Unzipping... emulator/lib64/gles_s[==========                             ] 26% Unzipping... emulator/lib64/libemu[==========                             ] 26% Unzipping... emulator/lib64/libpro[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libtcm[==========                             ] 26% Unzipping... emulator/lib64/libima[==========                             ] 26% Unzipping... emulator/lib64/libc++[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libabs[==========                             ] 26% Unzipping... emulator/lib64/gles_a[==========                             ] 26% Unzipping... emulator/lib64/libsha[==========                             ] 26% Unzipping... emulator/lib64/libc++[==========                             ] 26% Unzipping... emulator/lib64/qt/res[==========                             ] 26% Unzipping... emulator/lib64/qt/lib[==========                             ] 26% Unzipping... emulator/lib64/qt/tra[==========                             ] 26% Unzipping... emulator/lib64/qt/plu[==========                             ] 26% Unzipping... emulator/lib64/qt/res[==========                             ] 27% Unzipping... emulator/lib64/qt/res[==========                             ] 27% Unzipping... emulator/lib64/qt/lib[===========                            ] 28% Unzipping... emulator/lib64/qt/lib[===========                            ] 29% Unzipping... emulator/lib64/qt/lib[===========                            ] 30% Unzipping... emulator/lib64/qt/lib[============                           ] 30% Unzipping... emulator/lib64/qt/lib[============                           ] 30% Unzipping... emulator/lib64/qt/tra[============                           ] 30% Unzipping... emulator/lib64/qt/plu[============                           ] 30% Unzipping... emulator/lib64/gles_l[============                           ] 31% Unzipping... emulator/lib64/gles_l[============                           ] 31% Unzipping... emulator/lib64/vulkan[============                           ] 32% Unzipping... emulator/lib64/vulkan[============                           ] 32% Unzipping... emulator/lib64/gles_s[============                           ] 32% Unzipping... emulator/lib64/gles_a[=============                          ] 33% Unzipping... emulator/lib64/gles_a[=====================                  ] 55% Unzipping... emulator/lib64/gles_a[=====================                  ] 55% Installing Google APIs Intel x86_6[=====================                  ] 55% Downloading x86_64-35_r09.zip... e[======================                 ] 55% Downloading x86_64-35_r09.zip... e[======================                 ] 56% Downloading x86_64-35_r09.zip... e[======================                 ] 57% Downloading x86_64-35_r09.zip... e[=======================                ] 58% Downloading x86_64-35_r09.zip... e[=======================                ] 59% Downloading x86_64-35_r09.zip... e[=======================                ] 60% Downloading x86_64-35_r09.zip... e[========================               ] 60% Downloading x86_64-35_r09.zip... e[========================               ] 61% Downloading x86_64-35_r09.zip... e[========================               ] 62% Downloading x86_64-35_r09.zip... e[=========================              ] 63% Downloading x86_64-35_r09.zip... e[=========================              ] 64% Downloading x86_64-35_r09.zip... e[=========================              ] 65% Downloading x86_64-35_r09.zip... e[==========================             ] 65% Downloading x86_64-35_r09.zip... e[==========================             ] 66% Downloading x86_64-35_r09.zip... e[==========================             ] 66% Unzipping... emulator/lib64/gles_a[==========================             ] 66% Unzipping... x86_64/NOTICE.txt    [==========================             ] 66% Unzipping... x86_64/VerifiedBootPa[==========================             ] 66% Unzipping... x86_64/advancedFeatur[==========================             ] 66% Unzipping... x86_64/build.prop    [==========================             ] 66% Unzipping... x86_64/encryptionkey.[==========================             ] 66% Unzipping... x86_64/kernel-ranchu [==========================             ] 66% Unzipping... x86_64/kernel_cmdline[==========================             ] 66% Unzipping... x86_64/ramdisk.img   [==========================             ] 66% Unzipping... x86_64/source.propert[==========================             ] 66% Unzipping... x86_64/system.img    [==========================             ] 67% Unzipping... x86_64/system.img    [===========================            ] 68% Unzipping... x86_64/system.img    [===========================            ] 69% Unzipping... x86_64/system.img    [===========================            ] 70% Unzipping... x86_64/system.img    [============================           ] 70% Unzipping... x86_64/system.img    [============================           ] 71% Unzipping... x86_64/system.img    [============================           ] 72% Unzipping... x86_64/system.img    [=============================          ] 73% Unzipping... x86_64/system.img    [=============================          ] 74% Unzipping... x86_64/system.img    [=============================          ] 75% Unzipping... x86_64/system.img    [==============================         ] 75% Unzipping... x86_64/system.img    [==============================         ] 76% Unzipping... x86_64/system.img    [==============================         ] 77% Unzipping... x86_64/system.img    [==============================         ] 77% Unzipping... x86_64/vendor.img    [==============================         ] 77% Unzipping... x86_64/data/empty_dat[==============================         ] 77% Unzipping... x86_64/data/local.pro[==============================         ] 77% Unzipping... x86_64/data/misc/Gold[==============================         ] 77% Unzipping... x86_64/data/misc/apns[==============================         ] 77% Unzipping... x86_64/data/misc/emul[==============================         ] 77% Unzipping... x86_64/data/misc/mode[==============================         ] 77% Unzipping... x86_64/data/misc/pixe[==============================         ] 78% Unzipping... x86_64/data/misc/pixe[=======================================] 100% Unzipping... x86_64/data/misc/pix

IMG_DIR=/usr/local/lib/android/sdk/system-images/android-35/google_apis/x86_64
total 3666676
drwxr-xr-x 3 runner runner       4096 Dec 30 14:19 .
drwxr-xr-x 3 runner runner       4096 Dec 30 14:19 ..
-rw-r--r-- 1 runner runner   20115976 Dec 30 14:19 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 14:19 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        758 Dec 30 14:19 advancedFeatures.ini
-rw-r--r-- 1 runner runner       5113 Dec 30 14:19 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 14:19 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 14:19 encryptionkey.img
-rw-r--r-- 1 runner runner   20374528 Dec 30 14:19 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 14:19 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19303 Dec 30 14:19 package.xml
-rw-r--r-- 1 runner runner    2154591 Dec 30 14:19 ramdisk.img
-rw-r--r-- 1 runner runner        357 Dec 30 14:19 source.properties
-rw-r--r-- 1 runner runner 3576692736 Dec 30 14:19 system.img
-rw-r--r-- 1 runner runner  116391936 Dec 30 14:19 vendor.img
ANDROID_AVD_HOME=/home/runner/.android/avd
Loading local repository...                                                     [=========                              ] 25% Loading local repository...       Auto-selecting single ABI x86_64
avdmanager create rc=0
--- avd list ---
Available Android Virtual Devices:
    Name: game35
  Device: pixel_6 (Google)
    Path: /home/runner/.android/avd/game35.avd
  Target: Google APIs (Google Inc.)
          Based on: Android 15.0 ("VanillaIceCream") Tag/ABI: google_apis/x86_64
  Sdcard: 512 MB
total 16
drwxr-xr-x 3 runner runner 4096 Dec 30 14:19 .
drwxr-xr-x 3 runner runner 4096 Dec 30 14:19 ..
drwxr-xr-x 2 runner runner 4096 Dec 30 14:19 game35.avd
-rw-r--r-- 1 runner runner   83 Dec 30 14:19 game35.ini
manual boot completed=1
GAME_TEST_SCRIPT v13 (google_apis userdebug + overlayfs guest spoof + serialno/vbmeta flag overrides) host_date=2026-12-30T14:20:11Z
==> waiting for boot_completed (up to 600s, bounded polling)...
sys.boot_completed=1
libndk_translation_lib: -rw-r--r-- 1 root root 3612288 2025-01-23 20:54 /system/lib64/libndk_translation.so ls: /system/lib/libndk_translation.so: No such file or directory 
==> device: sdk_gphone64_x86_64 Android 15 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so screen=1080x2400
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=13.0
==> spoofing emulator identity via build.prop rewrite + reboot
--- indicator props (before) ---
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
[ro.boot.qemu.adb.pubkey]: [QAAAALeEcTD5ZvO7tkVh23RZCx5BWQkhZZEC/1yZbtlQR2H68v37dk+wPTKzD+ul320LoFGihLZCNFoeJjodx4MTYhpFsP60HHqfErOktzulHpZ1YbCeyPVm+1IZohcS7t7fsTI4s71jFw3zrErsbQFC+EstXJdAUyQq8I3eGgGKKShp2L8KP6pvkhINt8zjBGzmcjifi8p9+/8MhO8FX5e3kxRn3p43104AZ4WMikmb51a7vlroRhCJ1eNnDjwtf9fN+ToqxrZOqY078ud82sBGFyXt4VDLB4+917Om075Lomw+bk4LuLpVVpJgQvNU0c3nOBvSfn3jkjgc+miwm59/y+d/8TDmWm1Sahvb39qnjPkZyHUnTo2UDe6nM6wJb018KUBFQkotgm27oJ2vk1Wnaef7nZ9L8PY0cZVsfSWKy16WFETKNTZr22wFC8qefDMUl0aqk8PKtH15puRbS3TLk3X+NmV5ANNNSd6OiA3/9jcIKNs8XDw0lAqzdsN2squMzW4GUHKk1PS3r/SdgMezACzizHHD+U9BL5Nf2tn5KB7Xn9lrYcOzSBtI4H6vzsRt1nW6U2f5+kWW0BQUl2H/NuNA6qyVIuTSTB0qSSzzaqMqbYFNObOq7R7isFgI/Bf6YdOYNvTv0ibxg7WU8apD9jR5dkgspsUjk1Y3yPB05ml7+E8uoAEAAQA= runner@unknown]
[ro.boot.qemu.avd_name]: [game35]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4206592]
[ro.boot.qemu.gltransport.drawFlushInterval]: [800]
[ro.boot.qemu.gltransport.name]: [pipe]
[ro.boot.qemu.hwcodec.avcdec]: [2]
[ro.boot.qemu.hwcodec.hevcdec]: [2]
[ro.boot.qemu.hwcodec.vpxdec]: [2]
[ro.boot.qemu.settings.system.screen_off_timeout]: [2147483647]
[ro.boot.qemu.skin]: [1080x2400]
[ro.boot.qemu.virtiowifi]: [1]
[ro.boot.qemu.vsync]: [60]
[ro.boot.serialno]: [1A2B3C4D5E6F]
[ro.boot.verifiedbootstate]: [green]
[ro.boot.veritymode]: [enforcing]
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.build.id]: [AE3A.240806.043]
[ro.build.tags]: [dev-keys]
[ro.build.type]: [userdebug]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [1]
[ro.hardware]: [ranchu]
[ro.hardware.egl]: [emulation]
[ro.hardware.gralloc]: [ranchu]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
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
[ro.serialno]: [1A2B3C4D5E6F]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.system_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[vendor.qemu.sf.fake_camera]: [none]
[vendor.qemu.timezone]: [Asia/Tehran]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
selinux_enforce=Enforcing uname_m=x86_64
cpuinfo_head: processor	: 0 vendor_id	: AuthenticAMD cpu family	: 6 model		: 6 model name	: Android virtual processor 
cmdline: 
cpuinfo_hw: 
adb_root_out=adb: unable to connect for root: closed 
uid_after_adb_root=0 su_probe=su: invalid uid/gid '-c' 
adb_remount_out=Device must be bootloader unlocked 
rebooting to activate remount (overlayfs needs it on google_apis)...
boot_completed after 40s
uid_after_root2=0 adb_remount2_out=Device must be bootloader unlocked 
prop files: /system/build.prop
/vendor/vendor_dlkm/etc/build.prop
/vendor/build.prop
/vendor/odm/etc/build.prop
/vendor/odm_dlkm/etc/build.prop
/product/etc/build.prop
/system_ext/etc/build.prop
/system_dlkm/etc/build.prop
--- identity source hunt (pre-edit) ---
/system/build.prop: 10:ro.system.product.cpu.abilist=x86_64,arm64-v8a
/system/build.prop: 11:ro.system.product.cpu.abilist32=
/system/build.prop: 12:ro.system.product.cpu.abilist64=x86_64,arm64-v8a
/system/build.prop: 15:ro.system.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/system/build.prop: 24:# from out/target/product/emu64xa/obj/ETC/buildinfo.prop_intermediates/buildinfo.prop
/system/build.prop: 29:ro.build.display.id=sdk_gphone64_x86_64-userdebug 15 AE3A.240806.043 12960925 dev-keys
/system/build.prop: 49:ro.build.flavor=sdk_gphone64_x86_64-userdebug
/system/build.prop: 50:# ro.product.cpu.abi and ro.product.cpu.abi2 are obsolete,
/system/build.prop: 51:# use ro.product.cpu.abilist instead.
/system/build.prop: 52:ro.product.cpu.abi=x86_64
/system/build.prop: 56:ro.build.product=emu64xa
/system/build.prop: 58:ro.build.description=sdk_gphone64_x86_64-userdebug 15 AE3A.240806.043 12960925 dev-keys
/vendor/vendor_dlkm/etc/build.prop: 6:ro.product.vendor_dlkm.device=emu64xa
/vendor/vendor_dlkm/etc/build.prop: 8:ro.product.vendor_dlkm.model=sdk_gphone64_x86_64
/vendor/vendor_dlkm/etc/build.prop: 9:ro.product.vendor_dlkm.name=sdk_gphone64_x86_64
/vendor/vendor_dlkm/etc/build.prop: 12:ro.vendor_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/vendor/build.prop: 6:ro.product.vendor.device=emu64xa
/vendor/build.prop: 8:ro.product.vendor.model=sdk_gphone64_x86_64
/vendor/build.prop: 9:ro.product.vendor.name=sdk_gphone64_x86_64
/vendor/build.prop: 10:ro.vendor.product.cpu.abilist=x86_64,arm64-v8a
/vendor/build.prop: 11:ro.vendor.product.cpu.abilist32=
/vendor/build.prop: 12:ro.vendor.product.cpu.abilist64=x86_64,arm64-v8a
/vendor/build.prop: 15:ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/vendor/build.prop: 24:# from out/target/product/emu64xa/obj/ETC/android_info_prop_intermediates/android_info.prop
/vendor/odm/etc/build.prop: 6:ro.product.odm.device=emu64xa
/vendor/odm/etc/build.prop: 8:ro.product.odm.model=sdk_gphone64_x86_64
/vendor/odm/etc/build.prop: 9:ro.product.odm.name=sdk_gphone64_x86_64
/vendor/odm/etc/build.prop: 10:ro.odm.product.cpu.abilist=x86_64,arm64-v8a
/vendor/odm/etc/build.prop: 11:ro.odm.product.cpu.abilist32=
/vendor/odm/etc/build.prop: 12:ro.odm.product.cpu.abilist64=x86_64,arm64-v8a
/vendor/odm/etc/build.prop: 15:ro.odm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/vendor/odm_dlkm/etc/build.prop: 6:ro.product.odm_dlkm.device=emu64xa
/vendor/odm_dlkm/etc/build.prop: 8:ro.product.odm_dlkm.model=sdk_gphone64_x86_64
/vendor/odm_dlkm/etc/build.prop: 9:ro.product.odm_dlkm.name=sdk_gphone64_x86_64
/vendor/odm_dlkm/etc/build.prop: 12:ro.odm_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/product/etc/build.prop: 6:ro.product.product.device=emu64xa
/product/etc/build.prop: 8:ro.product.product.model=sdk_gphone64_x86_64
/product/etc/build.prop: 9:ro.product.product.name=sdk_gphone64_x86_64
/product/etc/build.prop: 12:ro.product.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/system_ext/etc/build.prop: 6:ro.product.system_ext.device=emu64xa
/system_ext/etc/build.prop: 8:ro.product.system_ext.model=sdk_gphone64_x86_64
/system_ext/etc/build.prop: 9:ro.product.system_ext.name=sdk_gphone64_x86_64
/system_ext/etc/build.prop: 12:ro.system_ext.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/system_dlkm/etc/build.prop: 6:ro.product.system_dlkm.device=emu64xa
/system_dlkm/etc/build.prop: 8:ro.product.system_dlkm.model=sdk_gphone64_x86_64
/system_dlkm/etc/build.prop: 9:ro.product.system_dlkm.name=sdk_gphone64_x86_64
/system_dlkm/etc/build.prop: 12:ro.system_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
--- all .prop files under partition roots (maxdepth 4) ---
/system/build.prop
/vendor/vendor_dlkm/etc/build.prop
/vendor/build.prop
/vendor/odm/etc/build.prop
/vendor/odm_dlkm/etc/build.prop
/product/etc/build.prop
/system_ext/etc/build.prop
/system_dlkm/etc/build.prop
--- grep sdk_gphone across /system/etc /vendor/etc (abilist source?) ---
/product/etc/build.prop:8:ro.product.product.model=sdk_gphone64_x86_64
/product/etc/build.prop:9:ro.product.product.name=sdk_gphone64_x86_64
/product/etc/build.prop:12:ro.product.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
--- mount info for odm/vendor_dlkm ---
/dev/block/dm-1 on /system_dlkm type erofs (ro,seclabel,relatime,user_xattr,acl,cache_strategy=readaround)
/system/build.prop: ro.system.product.cpu.abilist=x86_64,arm64-v8a
/system/build.prop: ro.system.product.cpu.abilist32=
/system/build.prop: ro.system.product.cpu.abilist64=x86_64,arm64-v8a
/system/build.prop: ro.system.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/system/build.prop: # from out/target/product/emu64xa/obj/ETC/buildinfo.prop_intermediates/buildinfo.prop
/system/build.prop: ro.build.display.id=sdk_gphone64_x86_64-userdebug 15 AE3A.240806.043 12960925 dev-keys
/system/build.prop: ro.build.flavor=sdk_gphone64_x86_64-userdebug
/system/build.prop: # ro.product.cpu.abi and ro.product.cpu.abi2 are obsolete,
/system/build.prop: # use ro.product.cpu.abilist instead.
/system/build.prop: ro.product.cpu.abi=x86_64
/system/build.prop: ro.build.product=emu64xa
/system/build.prop: ro.build.description=sdk_gphone64_x86_64-userdebug 15 AE3A.240806.043 12960925 dev-keys
/vendor/vendor_dlkm/etc/build.prop: ro.product.vendor_dlkm.device=emu64xa
/vendor/vendor_dlkm/etc/build.prop: ro.product.vendor_dlkm.model=sdk_gphone64_x86_64
/vendor/vendor_dlkm/etc/build.prop: ro.product.vendor_dlkm.name=sdk_gphone64_x86_64
/vendor/vendor_dlkm/etc/build.prop: ro.vendor_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/vendor/build.prop: ro.product.vendor.device=emu64xa
/vendor/build.prop: ro.product.vendor.model=sdk_gphone64_x86_64
/vendor/build.prop: ro.product.vendor.name=sdk_gphone64_x86_64
/vendor/build.prop: ro.vendor.product.cpu.abilist=x86_64,arm64-v8a
/vendor/build.prop: ro.vendor.product.cpu.abilist32=
/vendor/build.prop: ro.vendor.product.cpu.abilist64=x86_64,arm64-v8a
/vendor/build.prop: ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/vendor/build.prop: # from out/target/product/emu64xa/obj/ETC/android_info_prop_intermediates/android_info.prop
/vendor/odm/etc/build.prop: ro.product.odm.device=emu64xa
/vendor/odm/etc/build.prop: ro.product.odm.model=sdk_gphone64_x86_64
/vendor/odm/etc/build.prop: ro.product.odm.name=sdk_gphone64_x86_64
/vendor/odm/etc/build.prop: ro.odm.product.cpu.abilist=x86_64,arm64-v8a
/vendor/odm/etc/build.prop: ro.odm.product.cpu.abilist32=
/vendor/odm/etc/build.prop: ro.odm.product.cpu.abilist64=x86_64,arm64-v8a
/vendor/odm/etc/build.prop: ro.odm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/vendor/odm_dlkm/etc/build.prop: ro.product.odm_dlkm.device=emu64xa
/vendor/odm_dlkm/etc/build.prop: ro.product.odm_dlkm.model=sdk_gphone64_x86_64
/vendor/odm_dlkm/etc/build.prop: ro.product.odm_dlkm.name=sdk_gphone64_x86_64
/vendor/odm_dlkm/etc/build.prop: ro.odm_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/product/etc/build.prop: ro.product.product.device=emu64xa
/product/etc/build.prop: ro.product.product.model=sdk_gphone64_x86_64
/product/etc/build.prop: ro.product.product.name=sdk_gphone64_x86_64
/product/etc/build.prop: ro.product.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/system_ext/etc/build.prop: ro.product.system_ext.device=emu64xa
/system_ext/etc/build.prop: ro.product.system_ext.model=sdk_gphone64_x86_64
/system_ext/etc/build.prop: ro.product.system_ext.name=sdk_gphone64_x86_64
/system_ext/etc/build.prop: ro.system_ext.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/system_dlkm/etc/build.prop: ro.product.system_dlkm.device=emu64xa
/system_dlkm/etc/build.prop: ro.product.system_dlkm.model=sdk_gphone64_x86_64
/system_dlkm/etc/build.prop: ro.product.system_dlkm.name=sdk_gphone64_x86_64
/system_dlkm/etc/build.prop: ro.system_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
edit FAILED /system/build.prop
edit FAILED /vendor/vendor_dlkm/etc/build.prop
edit FAILED /vendor/build.prop
edit FAILED /vendor/odm/etc/build.prop
edit FAILED /vendor/odm_dlkm/etc/build.prop
edit FAILED /product/etc/build.prop
edit FAILED /system_ext/etc/build.prop
edit FAILED /system_dlkm/etc/build.prop
build.prop files edited: 0
--- identity source re-dump (post-spoof) ---
/system/build.prop: 10:ro.system.product.cpu.abilist=x86_64,arm64-v8a
/system/build.prop: 11:ro.system.product.cpu.abilist32=
/system/build.prop: 12:ro.system.product.cpu.abilist64=x86_64,arm64-v8a
/system/build.prop: 15:ro.system.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/system/build.prop: 24:# from out/target/product/emu64xa/obj/ETC/buildinfo.prop_intermediates/buildinfo.prop
/system/build.prop: 29:ro.build.display.id=sdk_gphone64_x86_64-userdebug 15 AE3A.240806.043 12960925 dev-keys
/system/build.prop: 49:ro.build.flavor=sdk_gphone64_x86_64-userdebug
/system/build.prop: 51:# use ro.product.cpu.abilist instead.
/system/build.prop: 56:ro.build.product=emu64xa
/system/build.prop: 58:ro.build.description=sdk_gphone64_x86_64-userdebug 15 AE3A.240806.043 12960925 dev-keys
/vendor/vendor_dlkm/etc/build.prop: 6:ro.product.vendor_dlkm.device=emu64xa
/vendor/vendor_dlkm/etc/build.prop: 8:ro.product.vendor_dlkm.model=sdk_gphone64_x86_64
/vendor/vendor_dlkm/etc/build.prop: 9:ro.product.vendor_dlkm.name=sdk_gphone64_x86_64
/vendor/vendor_dlkm/etc/build.prop: 12:ro.vendor_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/vendor/build.prop: 6:ro.product.vendor.device=emu64xa
/vendor/build.prop: 8:ro.product.vendor.model=sdk_gphone64_x86_64
/vendor/build.prop: 9:ro.product.vendor.name=sdk_gphone64_x86_64
/vendor/build.prop: 10:ro.vendor.product.cpu.abilist=x86_64,arm64-v8a
/vendor/build.prop: 11:ro.vendor.product.cpu.abilist32=
/vendor/build.prop: 12:ro.vendor.product.cpu.abilist64=x86_64,arm64-v8a
/vendor/build.prop: 15:ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/vendor/build.prop: 24:# from out/target/product/emu64xa/obj/ETC/android_info_prop_intermediates/android_info.prop
/vendor/odm/etc/build.prop: 6:ro.product.odm.device=emu64xa
/vendor/odm/etc/build.prop: 8:ro.product.odm.model=sdk_gphone64_x86_64
/vendor/odm/etc/build.prop: 9:ro.product.odm.name=sdk_gphone64_x86_64
/vendor/odm/etc/build.prop: 10:ro.odm.product.cpu.abilist=x86_64,arm64-v8a
/vendor/odm/etc/build.prop: 11:ro.odm.product.cpu.abilist32=
/vendor/odm/etc/build.prop: 12:ro.odm.product.cpu.abilist64=x86_64,arm64-v8a
/vendor/odm/etc/build.prop: 15:ro.odm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/vendor/odm_dlkm/etc/build.prop: 6:ro.product.odm_dlkm.device=emu64xa
/vendor/odm_dlkm/etc/build.prop: 8:ro.product.odm_dlkm.model=sdk_gphone64_x86_64
/vendor/odm_dlkm/etc/build.prop: 9:ro.product.odm_dlkm.name=sdk_gphone64_x86_64
/vendor/odm_dlkm/etc/build.prop: 12:ro.odm_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/product/etc/build.prop: 6:ro.product.product.device=emu64xa
/product/etc/build.prop: 8:ro.product.product.model=sdk_gphone64_x86_64
/product/etc/build.prop: 9:ro.product.product.name=sdk_gphone64_x86_64
/product/etc/build.prop: 12:ro.product.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/system_ext/etc/build.prop: 6:ro.product.system_ext.device=emu64xa
/system_ext/etc/build.prop: 8:ro.product.system_ext.model=sdk_gphone64_x86_64
/system_ext/etc/build.prop: 9:ro.product.system_ext.name=sdk_gphone64_x86_64
/system_ext/etc/build.prop: 12:ro.system_ext.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/system_dlkm/etc/build.prop: 6:ro.product.system_dlkm.device=emu64xa
/system_dlkm/etc/build.prop: 8:ro.product.system_dlkm.model=sdk_gphone64_x86_64
/system_dlkm/etc/build.prop: 9:ro.product.system_dlkm.name=sdk_gphone64_x86_64
/system_dlkm/etc/build.prop: 12:ro.system_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
--- indicator props (after) ---
[qemu.hw.mainkeys]: [0]
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
[ro.boot.qemu.adb.pubkey]: [QAAAALeEcTD5ZvO7tkVh23RZCx5BWQkhZZEC/1yZbtlQR2H68v37dk+wPTKzD+ul320LoFGihLZCNFoeJjodx4MTYhpFsP60HHqfErOktzulHpZ1YbCeyPVm+1IZohcS7t7fsTI4s71jFw3zrErsbQFC+EstXJdAUyQq8I3eGgGKKShp2L8KP6pvkhINt8zjBGzmcjifi8p9+/8MhO8FX5e3kxRn3p43104AZ4WMikmb51a7vlroRhCJ1eNnDjwtf9fN+ToqxrZOqY078ud82sBGFyXt4VDLB4+917Om075Lomw+bk4LuLpVVpJgQvNU0c3nOBvSfn3jkjgc+miwm59/y+d/8TDmWm1Sahvb39qnjPkZyHUnTo2UDe6nM6wJb018KUBFQkotgm27oJ2vk1Wnaef7nZ9L8PY0cZVsfSWKy16WFETKNTZr22wFC8qefDMUl0aqk8PKtH15puRbS3TLk3X+NmV5ANNNSd6OiA3/9jcIKNs8XDw0lAqzdsN2squMzW4GUHKk1PS3r/SdgMezACzizHHD+U9BL5Nf2tn5KB7Xn9lrYcOzSBtI4H6vzsRt1nW6U2f5+kWW0BQUl2H/NuNA6qyVIuTSTB0qSSzzaqMqbYFNObOq7R7isFgI/Bf6YdOYNvTv0ibxg7WU8apD9jR5dkgspsUjk1Y3yPB05ml7+E8uoAEAAQA= runner@unknown]
[ro.boot.qemu.avd_name]: [game35]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4206592]
[ro.boot.qemu.gltransport.drawFlushInterval]: [800]
[ro.boot.qemu.gltransport.name]: [pipe]
[ro.boot.qemu.hwcodec.avcdec]: [2]
[ro.boot.qemu.hwcodec.hevcdec]: [2]
[ro.boot.qemu.hwcodec.vpxdec]: [2]
[ro.boot.qemu.settings.system.screen_off_timeout]: [2147483647]
[ro.boot.qemu.skin]: [1080x2400]
[ro.boot.qemu.virtiowifi]: [1]
[ro.boot.qemu.vsync]: [60]
[ro.boot.serialno]: [1A2B3C4D5E6F]
[ro.boot.verifiedbootstate]: [green]
[ro.boot.veritymode]: [enforcing]
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.build.id]: [AE3A.240806.043]
[ro.build.tags]: [dev-keys]
[ro.build.type]: [userdebug]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [1]
[ro.hardware]: [ranchu]
[ro.hardware.audio.tinyalsa.host_latency_ms]: [80]
[ro.hardware.audio.tinyalsa.period_count]: [4]
[ro.hardware.audio.tinyalsa.period_size_multiplier]: [2]
[ro.hardware.egl]: [emulation]
[ro.hardware.gralloc]: [ranchu]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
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
[ro.serialno]: [1A2B3C4D5E6F]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.system_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[vendor.qemu.dev.bootcomplete]: [1]
[vendor.qemu.sf.fake_camera]: [none]
[vendor.qemu.timezone]: [Asia/Tehran]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
selinux_enforce=Enforcing uname_m=x86_64
cpuinfo_head: processor	: 0 vendor_id	: AuthenticAMD cpu family	: 6 model		: 6 model name	: Android virtual processor 
cmdline: console=ttynull stack_depot_disable=on cgroup_disable=pressure bootconfig 8250.nr_uarts=1 clocksource=pit no_timer_check console=0 ndns=3 loop.max_part=7 ramoops.mem_address=0xff018000 ramoops.mem_size=0x10000 memmap=0x10000$0xff018000 printk.devkmsg=on bootconfig ndns=3 mac80211_hwsim.radios=0
cpuinfo_hw: 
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
install-create out: Success: created install session [615456993]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{dc7747 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t6} tcp_lines=15
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 03:30:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10210
        ApplicationExitInfo #0:
          timestamp=2026-12-30 17:52:29.970 pid=3971 realUid=10210 packageUid=10210 definingUid=10210 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 17:52:29.964  3971  3993 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 17:52:29.964  3971  3993 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 3971
12-30 17:52:29.964  3971  3993 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a000072347ef70cb005620cca1ceed30eb47b82ee5008275becd126481c01000113000100
12-30 17:52:29.964  3971  3993 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 17:52:29.964  3971  3993 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 17:52:29.964  3971  3993 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 17:52:29.967   545  4021 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 17:52:29.973  3971  3993 I Process : Sending signal. PID: 3971 SIG: 9
12-30 17:52:29.975  1014  3785 W PlatformConfigurator: Update for unknown DeviceConfig package com.google.android.gms.statementservice [CONTEXT service_id=204 ]
12-30 17:52:29.975  1014  3785 W PlatformConfigurator: daaf: No package exists for config package: com.google.android.gms.statementservice
12-30 17:52:29.975  1014  3785 W PlatformConfigurator: 	at com.google.android.gms.platformconfigurator.PhenotypeConfigurationUpdateListener.b(:com.google.android.gms@242335041@24.23.35 (190800-646585959):233)
12-30 17:52:29.975  1014  3785 W PlatformConfigurator: 	at com.google.android.gms.platformconfigurator.PhenotypeConfigurationUpdateListener.a(:com.google.android.gms@242335041@24.23.35 (190800-646585959):29)
12-30 17:52:29.975  1014  3785 W PlatformConfigurator: 	at com.google.android.gms.platformconfigurator.PhenotypeConfigurationUpdateListener.onHandleIntent(:com.google.android.gms@242335041@24.23.35 (190800-646585959):207)
12-30 17:52:29.975  1014  3785 W PlatformConfigurator: 	at com.google.android.chimera.IntentOperation.onHandleIntent(:com.google.android.gms@242335041@24.23.35 (190800-646585959):2)
12-30 17:52:29.975  1014  3785 W PlatformConfigurator: 	at ajom.onHandleIntent(:com.google.android.gms@242335041@24.23.35 (190800-646585959):8)
12-30 17:52:29.975  1014  3785 W PlatformConfigurator: 	at pkf.run(:com.google.android.gms@242335041@24.23.35 (190800-646585959):70)
12-30 17:52:29.975  1014  3785 W PlatformConfigurator: 	at pke.run(:com.google.android.gms@242335041@24.23.35 (190800-646585959):152)
12-30 17:52:29.975  1014  3785 W PlatformConfigurator: 	at emsz.run(:com.google.android.gms@242335041@24.23.35 (190800-646585959):21)
12-30 17:52:29.975  1014  3785 W PlatformConfigurator: 	at java.util.concurrent.ThreadPoolExecutor.runWorker(ThreadPoolExecutor.java:1145)
--- brawlstars log tail (probe) ---
12-30 17:52:35.331   545   566 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/CalendarGooglePrebuilt/CalendarGooglePrebuilt.apk' with 1 weak references
12-30 17:52:35.331   545   566 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/PrebuiltGmail/PrebuiltGmail.apk' with 1 weak references
12-30 17:52:35.332   545   566 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/PrebuiltGmsCore/PrebuiltGmsCore.apk' with 1 weak references
12-30 17:52:35.333   545   566 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /system_ext/app/AccessibilityMenu/AccessibilityMenu.apk' with 1 weak references
12-30 17:52:35.333   545   566 W system_server: ApkAssets: Deleting an ApkAssets object '/product/overlay/AccessibilityMenu__sdk_gphone64_x86_64__auto_generated_rro_product.apk' with 1 weak references
12-30 17:52:35.334   545   566 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/talkback/talkback.apk' with 1 weak references
12-30 17:52:35.334   545   566 W system_server: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/EmulatorTalkBackOverlay/EmulatorTalkBackOverlay.apk' with 1 weak references
12-30 17:52:35.334   545   566 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/LatinIMEGooglePrebuilt/LatinIMEGooglePrebuilt.apk' with 1 weak references
12-30 17:52:35.334   545   566 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /product/app/GoogleTTS/GoogleTTS.apk' with 1 weak references
12-30 17:52:35.335   545   566 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/base.apk' with 1 weak references
12-30 17:52:35.335   545   566 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/split_config.arm64_v8a.apk' with 1 weak references
12-30 17:52:35.335   545   566 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/split_config.en.apk' with 1 weak references
12-30 17:52:35.335   545   566 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/split_config.mdpi.apk' with 1 weak references
12-30 17:52:35.335   545   566 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 17:52:35.739  1014  1021 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /product/priv-app/Velvet/Velvet.apk' with 1 weak references
12-30 17:52:35.923  1505  1983 I A       : (REDACTED) NGA Sync: isNgaSyncEnabled: %s; enableFileGroupPopulator: %s; requiresMddAssets: %s
--- translation/abort lines (probe) ---
12-30 17:52:24.652  1335  1347 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 17:52:25.927  3971  3971 W cell.brawlstars: Entry not found
12-30 17:52:25.937  3971  3971 W cell.brawlstars: Entry not found
12-30 17:52:25.944  3971  3971 W cell.brawlstars: Entry not found
12-30 17:52:25.946  3971  3971 W cell.brawlstars: Entry not found
12-30 17:52:29.344  1505  1760 W earchbox:search: Entry not found
12-30 17:52:29.964  3971  3993 E Report  : Exiting: 
12-30 17:52:30.966   387   387 I RanchuHwc: logCompositionFallbackIfChanged: layer 4 CompositionType fallback from 2 to 1
12-30 17:52:30.966   387   387 I RanchuHwc: logCompositionFallbackIfChanged: layer 3 CompositionType fallback from 2 to 1
12-30 17:52:30.966   387   387 I RanchuHwc: logCompositionFallbackIfChanged: layer 15 CompositionType fallback from 3 to 1
12-30 17:52:34.235  4055  4055 W webview_service: Entry not found
12-30 17:52:34.710  4110  4110 W iew:webview_apk: Entry not found
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~Hnc0lfL56myCt7nsi4Q-lQ==/com.brawldns.app-FPmOvh01H_gLzc4L20EOig==/base.apk=com.brawldns.app
package:/data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        d9b5230 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 7a083cf
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        d9b5230 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter f4ccea9
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        d9b5230 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter a61ac2e
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 17:52:29.964  3971  3993 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 17:52:29.964  3971  3993 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 3971
12-30 17:52:29.964  3971  3993 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a000072347ef70cb005620cca1ceed30eb47b82ee5008275becd126481c01000113000100
12-30 17:52:29.964  3971  3993 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 17:52:29.964  3971  3993 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 17:52:29.964  3971  3993 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 17:52:30.531   545   977 D CoreBackPreview: Window{e86a491 u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 17:52:30.627   545   907 W InputManager-JNI: Input channel object 'e86a491 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 17:52:32.337  1014  1021 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/base.apk' with 1 weak references
12-30 17:52:32.338  1014  1021 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/split_config.arm64_v8a.apk' with 1 weak references
12-30 17:52:32.338  1014  1021 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/split_config.en.apk' with 1 weak references
12-30 17:52:32.338  1014  1021 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/split_config.mdpi.apk' with 1 weak references
12-30 17:52:32.338  1014  1021 W .gms.persistent: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 17:52:35.335   545   566 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/base.apk' with 1 weak references
12-30 17:52:35.335   545   566 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/split_config.arm64_v8a.apk' with 1 weak references
12-30 17:52:35.335   545   566 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/split_config.en.apk' with 1 weak references
12-30 17:52:35.335   545   566 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/split_config.mdpi.apk' with 1 weak references
12-30 17:52:35.335   545   566 W system_server: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 17:52:36.735  3903  3905 I artd    : Dex parent of /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/base.apk is not writable: Permission denied
12-30 17:52:36.735  3903  3905 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~wcvUEWUxLPHhuoGI0CQ8bA==@com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==@base.apk@classes.dex)
12-30 17:52:36.735  3903  3905 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~wcvUEWUxLPHhuoGI0CQ8bA==@com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==@base.apk@classes.dex with executable: 0
12-30 17:52:36.735  3903  3905 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~wcvUEWUxLPHhuoGI0CQ8bA==@com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~wcvUEWUxLPHhuoGI0CQ8bA==@com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==@base.apk@classes.vdex does not exist.
12-30 17:52:36.735  3903  3905 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/oat/x86_64/base.odex)
12-30 17:52:36.735  3903  3905 I artd    : Loading /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/oat/x86_64/base.odex with executable: 0
12-30 17:52:36.737  3903  3905 I artd    : Successfully loaded /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/oat/x86_64/base.odex with executable: 0
12-30 17:52:36.737  3903  3905 I artd    : /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy filtered/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
Success
installerPackageName:     installerPackageName=null
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~xVk6-yyDBANvJz-PCFBI7Q==/com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{dc7747 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t6} tcp_lines=15
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 17:52:37.017
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10211
        ApplicationExitInfo #0:
          timestamp=2026-12-30 17:52:57.124 pid=4430 realUid=10211 packageUid=10211 definingUid=10211 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 17:52:57.122  4430  4446 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 17:52:57.122  4430  4446 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4430
12-30 17:52:57.122  4430  4446 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000723480578cb005620cca1ceed30eb47b82ee5008275beccfc5c81c01000113000100
12-30 17:52:57.122  4430  4446 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 17:52:57.122  4430  4446 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 17:52:57.122  4430  4446 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 17:52:57.124   545  4452 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 17:52:57.125  4430  4446 I Process : Sending signal. PID: 4430 SIG: 9
12-30 17:52:57.139  1319  1712 I SP      : Sync for handwriting_recognition succeeded in 323 ms: no changes
12-30 17:52:57.139  1319  1712 I SP      : GC for 'handwriting_recognition' (10) with ttl of 0 ms took 0 ms (0/0/0)
12-30 17:52:57.148  1319  1830 I HandwritingOnlineSuperpacks: HandwritingOnlineSuperpacks.lambda$syncInternal$1():204 syncInternal(): syncing packs
12-30 17:52:57.148  1319  1821 I HandwritingOnlineSuperpacks: HandwritingOnlineSuperpacks$3.onSyncSuccess():252 syncInternal(): complete {old=[en_us_20230613_compact_fst_zip, pack_mapping_v1_lstm_20231127, qrnn_en_us_reco_20231010_fst_20230613_recospec_zip, scribe_latin_20231123_recospec_zip, scribe_latin_20231123_tflite_zip, transformer_latin_conf_tflite_20231010_zip, transformer_latin_seg_tflite_20231010_zip, transformer_latin_tflite_20231010_zip], new=[en_us_20230613_compact_fst_zip, pack_mapping_v1_lstm_20231127, qrnn_en_us_reco_20231010_fst_20230613_recospec_zip, scribe_latin_20231123_recospec_zip, scribe_latin_20231123_tflite_zip, transformer_latin_conf_tflite_20231010_zip, transformer_latin_seg_tflite_20231010_zip, transformer_latin_tflite_20231010_zip], metadata=false, last batch=true}
12-30 17:52:57.150  1319  1833 E HandwritingSuperpacksUtil: HandwritingSuperpacksUtil.getPackMappingPackName():40 No pack mapping pack found in []
12-30 17:52:57.151  1319  1833 I HandwritingSuperpacks: HandwritingSuperpacks.lambda$reloadCache$0():237 updatePackMappingsCache(): pack mapping pack unavailable [OFFLINE]
12-30 17:52:57.153   545  2397 I ActivityManager: Process com.supercell.brawlstars (pid 4430) has died: fg  TOP 
12-30 17:52:57.154   545  2397 W ActivityTaskManager: ProcessRecord{7eb4ca 4430:com.supercell.brawlstars/u0a211} is removed with pending start ActivityRecord{3a6ee0a u0 com.supercell.brawlstars/.GameApp t8}
12-30 17:52:57.156   785   858 D WindowManagerShell: onFixedRotationStarted: null, state=PipTransitionState(mState=undefined, mInSwipePipToHomeTransition=false)
12-30 17:52:57.156  1334  1334 I TopTaskTracker: onTaskMovedToFront: (moved taskInfo to front) taskId=6, baseIntent=Intent { act=android.intent.action.MAIN cat=[android.intent.category.HOME] flg=0x10000100 cmp=com.google.android.apps.nexuslauncher/.NexusLauncherActivity }
12-30 17:52:57.158   785   858 V WindowManagerShell: Transition requested (#25): android.os.BinderProxy@a04ed1 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=8 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=147102 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@2eb6d36} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 25 }
--- brawlstars log tail (probe) ---
12-30 17:52:56.437  1334  1352 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/split_config.mdpi.apk' with 1 weak references
12-30 17:52:56.437  1334  1352 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~wcvUEWUxLPHhuoGI0CQ8bA==/com.supercell.brawlstars-pydFnYMeex3cLvFtm-aw2A==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 17:52:56.475  1334  1352 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~xVk6-yyDBANvJz-PCFBI7Q==/com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==/base.apk' with 1 weak references
12-30 17:52:56.516  1334  1352 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~xVk6-yyDBANvJz-PCFBI7Q==/com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==/split_config.arm64_v8a.apk' with 1 weak references
12-30 17:52:56.516  1334  1352 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~xVk6-yyDBANvJz-PCFBI7Q==/com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==/split_config.en.apk' with 1 weak references
12-30 17:52:56.516  1334  1352 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~xVk6-yyDBANvJz-PCFBI7Q==/com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==/split_config.mdpi.apk' with 1 weak references
12-30 17:52:56.516  1334  1352 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~xVk6-yyDBANvJz-PCFBI7Q==/com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 17:52:57.122  4430  4446 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4430
12-30 17:52:57.153   545  2397 I ActivityManager: Process com.supercell.brawlstars (pid 4430) has died: fg  TOP 
12-30 17:52:57.154   545  2397 W ActivityTaskManager: ProcessRecord{7eb4ca 4430:com.supercell.brawlstars/u0a211} is removed with pending start ActivityRecord{3a6ee0a u0 com.supercell.brawlstars/.GameApp t8}
12-30 17:52:57.158   785   858 V WindowManagerShell: Transition requested (#25): android.os.BinderProxy@a04ed1 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=8 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=147102 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@2eb6d36} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 25 }
12-30 17:52:57.158   545   575 W InputManager-JNI: Input channel object 'Letterbox_fullWindow_ActivityRecord{3a6ee0a u0 com.supercell.brawlstars/.GameApp t8} (client)' was disposed without first being removed with the input manager!
12-30 17:52:57.165   545   636 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 263161520)
12-30 17:52:57.546   545   574 V WindowManager: Sent Transition (#25) createdAt=12-30 17:52:57.154 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=8 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=147102 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{a8d2978 Task{28b59f3 #8 type=standard A=10211:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 25 }
12-30 17:52:57.546   545   574 V WindowManager:         {WCT{RemoteToken{a8d2978 Task{28b59f3 #8 type=standard A=10211:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=8)/@0x6cd63d5 sb=Rect(0, 0 - 2400, 1080) eb=Rect(0, 0 - 2400, 1080) d=0 taskParent=-1},
12-30 17:52:57.607   545  1036 W InputManager-JNI: Input channel object 'bfb5ad4 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
--- translation/abort lines (probe) ---
12-30 17:52:54.007  4430  4430 W cell.brawlstars: Entry not found
12-30 17:52:54.011  4430  4430 W cell.brawlstars: Entry not found
12-30 17:52:54.013  4430  4430 W cell.brawlstars: Entry not found
12-30 17:52:54.026  4430  4430 W cell.brawlstars: Entry not found
12-30 17:52:57.121  4430  4446 E Report  : Exiting: 
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~Hnc0lfL56myCt7nsi4Q-lQ==/com.brawldns.app-FPmOvh01H_gLzc4L20EOig==/base.apk=com.brawldns.app
package:/data/app/~~xVk6-yyDBANvJz-PCFBI7Q==/com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        3b4987b com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 9bd4ad6
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        3b4987b com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 47c9698
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        3b4987b com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 7e9ef1
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 17:52:57.122  4430  4446 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 17:52:57.122  4430  4446 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4430
12-30 17:52:57.122  4430  4446 E AndroidRuntime: qo.G: !1667148ca41040bc05964448a9a67a0000723480578cb005620cca1ceed30eb47b82ee5008275beccfc5c81c01000113000100
12-30 17:52:57.122  4430  4446 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 17:52:57.122  4430  4446 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 17:52:57.122  4430  4446 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 17:52:56.516  1334  1352 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~xVk6-yyDBANvJz-PCFBI7Q==/com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==/split_config.en.apk' with 1 weak references
12-30 17:52:56.516  1334  1352 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~xVk6-yyDBANvJz-PCFBI7Q==/com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==/split_config.mdpi.apk' with 1 weak references
12-30 17:52:56.516  1334  1352 W s.nexuslauncher: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~xVk6-yyDBANvJz-PCFBI7Q==/com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 17:52:57.122  4430  4446 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4430
12-30 17:52:57.153   545  2397 I ActivityManager: Process com.supercell.brawlstars (pid 4430) has died: fg  TOP 
12-30 17:52:57.154   545  2397 W ActivityTaskManager: ProcessRecord{7eb4ca 4430:com.supercell.brawlstars/u0a211} is removed with pending start ActivityRecord{3a6ee0a u0 com.supercell.brawlstars/.GameApp t8}
12-30 17:52:57.158   785   858 V WindowManagerShell: Transition requested (#25): android.os.BinderProxy@a04ed1 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=8 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=147102 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@2eb6d36} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 25 }
12-30 17:52:57.158   545   575 W InputManager-JNI: Input channel object 'Letterbox_fullWindow_ActivityRecord{3a6ee0a u0 com.supercell.brawlstars/.GameApp t8} (client)' was disposed without first being removed with the input manager!
12-30 17:52:57.165   545   636 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 263161520)
12-30 17:52:57.546   545   574 V WindowManager: Sent Transition (#25) createdAt=12-30 17:52:57.154 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=8 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=147102 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{a8d2978 Task{28b59f3 #8 type=standard A=10211:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 25 }
12-30 17:52:57.546   545   574 V WindowManager:         {WCT{RemoteToken{a8d2978 Task{28b59f3 #8 type=standard A=10211:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=8)/@0x6cd63d5 sb=Rect(0, 0 - 2400, 1080) eb=Rect(0, 0 - 2400, 1080) d=0 taskParent=-1},
12-30 17:52:57.607   545  1036 W InputManager-JNI: Input channel object 'bfb5ad4 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 17:53:03.102  3903  3905 I artd    : Dex parent of /data/app/~~xVk6-yyDBANvJz-PCFBI7Q==/com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==/base.apk is not writable: Permission denied
12-30 17:53:03.102  3903  3905 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~xVk6-yyDBANvJz-PCFBI7Q==@com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==@base.apk@classes.dex)
12-30 17:53:03.102  3903  3905 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~xVk6-yyDBANvJz-PCFBI7Q==@com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==@base.apk@classes.dex with executable: 0
12-30 17:53:03.102  3903  3905 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~xVk6-yyDBANvJz-PCFBI7Q==@com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~xVk6-yyDBANvJz-PCFBI7Q==@com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==@base.apk@classes.vdex does not exist.
12-30 17:53:03.102  3903  3905 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~xVk6-yyDBANvJz-PCFBI7Q==/com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==/oat/x86_64/base.odex)
12-30 17:53:03.102  3903  3905 I artd    : Loading /data/app/~~xVk6-yyDBANvJz-PCFBI7Q==/com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==/oat/x86_64/base.odex with executable: 0
12-30 17:53:03.103  3903  3905 I artd    : Successfully loaded /data/app/~~xVk6-yyDBANvJz-PCFBI7Q==/com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==/oat/x86_64/base.odex with executable: 0
12-30 17:53:03.103  3903  3905 I artd    : /data/app/~~xVk6-yyDBANvJz-PCFBI7Q==/com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy filtered/plain did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack method=session files=4
install-create out: Success: created install session [768607702]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~YjLgMaDbVtDlmFg1rFLoJw==/com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==/lib
probe_tick 5s pid= top=      topResumedActivity=ActivityRecord{dc7747 u0 com.google.android.apps.nexuslauncher/.NexusLauncherActivity t6} tcp_lines=16
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-30 17:53:03.411
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10212
        ApplicationExitInfo #0:
          timestamp=2026-12-30 17:53:22.205 pid=4651 realUid=10212 packageUid=10212 definingUid=10212 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (probe) ---
12-30 17:53:22.204  4651  4674 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 17:53:22.204  4651  4674 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4651
12-30 17:53:22.204  4651  4674 E AndroidRuntime: qo.G: !null
12-30 17:53:22.204  4651  4674 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 17:53:22.204  4651  4674 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 17:53:22.204  4651  4674 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-30 17:53:22.206   545  4678 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-30 17:53:22.207  4651  4674 I Process : Sending signal. PID: 4651 SIG: 9
12-30 17:53:22.212   545  2370 I ActivityManager: Process com.supercell.brawlstars (pid 4651) has died: fg  TOP 
12-30 17:53:22.212   349   349 I Zygote  : Process 4651 exited due to signal 9 (Killed)
12-30 17:53:22.212   545  2370 W ActivityTaskManager: ProcessRecord{ceb33b7 4651:com.supercell.brawlstars/u0a212} is removed with pending start ActivityRecord{343aaeb u0 com.supercell.brawlstars/.GameApp t9}
12-30 17:53:22.214  1334  1334 D VRI[NexusLauncherActivity]: visibilityChanged oldVisibility=false newVisibility=true
12-30 17:53:22.214   785   858 V WindowManagerShell: Transition requested (#29): android.os.BinderProxy@26162f0 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=9 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=165395 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@53c7069} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 29 }
12-30 17:53:22.216  1334  1334 D NexusLauncherModelDelegate: notifySmartspaceEvent: SmartspaceTargetEvent{mSmartspaceTarget=null, mSmartspaceActionId='null', mEventType=6}
12-30 17:53:22.219   785   858 W Looper  : Drained
12-30 17:53:22.220   785   858 D WindowManagerShell: onFixedRotationStarted: null, state=PipTransitionState(mState=undefined, mInSwipePipToHomeTransition=false)
12-30 17:53:22.220   545   575 W InputManager-JNI: Input channel object 'Letterbox_fullWindow_ActivityRecord{343aaeb u0 com.supercell.brawlstars/.GameApp t9} (client)' was disposed without first being removed with the input manager!
12-30 17:53:22.220   545   575 D DisplayManagerService: Drop pending events for gone uid 10212
12-30 17:53:22.223   545   701 D InetDiagMessage: Destroyed 0 sockets, proto=IPPROTO_TCP, family=AF_INET, states=14
--- brawlstars log tail (probe) ---
12-30 17:53:13.345  1557  1577 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~xVk6-yyDBANvJz-PCFBI7Q==/com.supercell.brawlstars-nfOl7gUUq2e_X-s0iOEM9g==/split_googleplay_asset_pack.apk' with 1 weak references
12-30 17:53:13.345  1557  1577 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~YjLgMaDbVtDlmFg1rFLoJw==/com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==/base.apk' with 1 weak references
12-30 17:53:13.345  1557  1577 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~YjLgMaDbVtDlmFg1rFLoJw==/com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==/split_config.arm64_v8a.apk' with 1 weak references
12-30 17:53:13.345  1557  1577 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~YjLgMaDbVtDlmFg1rFLoJw==/com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==/split_config.en.apk' with 1 weak references
12-30 17:53:13.345  1557  1577 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~YjLgMaDbVtDlmFg1rFLoJw==/com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==/split_config.mdpi.apk' with 1 weak references
12-30 17:53:13.624  4651  4651 D nativeloader: Load /data/app/~~YjLgMaDbVtDlmFg1rFLoJw==/com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==/lib/arm64/libsupercell_brawlstars.so using ns clns-7 from class loader (caller=/data/app/~~YjLgMaDbVtDlmFg1rFLoJw==/com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==/base.apk!classes3.dex): ok
12-30 17:53:22.204  4651  4674 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4651
12-30 17:53:22.212   545  2370 I ActivityManager: Process com.supercell.brawlstars (pid 4651) has died: fg  TOP 
12-30 17:53:22.212   545  2370 W ActivityTaskManager: ProcessRecord{ceb33b7 4651:com.supercell.brawlstars/u0a212} is removed with pending start ActivityRecord{343aaeb u0 com.supercell.brawlstars/.GameApp t9}
12-30 17:53:22.214   785   858 V WindowManagerShell: Transition requested (#29): android.os.BinderProxy@26162f0 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=9 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=165395 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@53c7069} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 29 }
12-30 17:53:22.220   545   575 W InputManager-JNI: Input channel object 'Letterbox_fullWindow_ActivityRecord{343aaeb u0 com.supercell.brawlstars/.GameApp t9} (client)' was disposed without first being removed with the input manager!
12-30 17:53:22.229   545   636 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 237276897)
12-30 17:53:22.323   545   574 V WindowManager: Sent Transition (#29) createdAt=12-30 17:53:22.213 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=9 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=165395 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{568396d Task{ea59048 #9 type=standard A=10212:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 29 }
12-30 17:53:22.323   545   574 V WindowManager:         {WCT{RemoteToken{568396d Task{ea59048 #9 type=standard A=10212:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=9)/@0x3975bd8 sb=Rect(0, 0 - 2400, 1080) eb=Rect(0, 0 - 2400, 1080) d=0 taskParent=-1},
12-30 17:53:22.571   545  1808 D CoreBackPreview: Window{d4337f9 u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 17:53:22.572   545  1808 W InputManager-JNI: Input channel object 'd4337f9 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
--- translation/abort lines (probe) ---
12-30 17:53:11.351  1335  1347 W .apps.wellbeing: ApkAssets: Deleting an ApkAssets object '/vendor/overlay/goldfish_overlay_connectivity_google.apk' with 1 weak references
12-30 17:53:12.134  4651  4651 W cell.brawlstars: Entry not found
12-30 17:53:12.137  4651  4651 W cell.brawlstars: Entry not found
12-30 17:53:12.141  4651  4651 W cell.brawlstars: Entry not found
12-30 17:53:22.203  4651  4674 E Report  : Exiting: 
12-30 17:53:22.416   387   387 I RanchuHwc: logCompositionFallbackIfChanged: layer 42 CompositionType fallback from 2 to 1
12-30 17:53:22.416   387   387 I RanchuHwc: logCompositionFallbackIfChanged: layer 41 CompositionType fallback from 2 to 1
12-30 17:53:22.416   387   387 I RanchuHwc: logCompositionFallbackIfChanged: layer 43 CompositionType fallback from 2 to 1
--- tombstones (probe) ---
total 0
--- package splits/installer (probe) ---
package:/data/app/~~Hnc0lfL56myCt7nsi4Q-lQ==/com.brawldns.app-FPmOvh01H_gLzc4L20EOig==/base.apk=com.brawldns.app
package:/data/app/~~YjLgMaDbVtDlmFg1rFLoJw==/com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        a551fe com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter d23a875
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        a551fe com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter dd37d5f
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        a551fe com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 9b983ac
--- external data (probe) ---
--- crash buffer (probe) ---
--------- beginning of crash
12-30 17:53:22.204  4651  4674 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-30 17:53:22.204  4651  4674 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4651
12-30 17:53:22.204  4651  4674 E AndroidRuntime: qo.G: !null
12-30 17:53:22.204  4651  4674 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-30 17:53:22.204  4651  4674 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-30 17:53:22.204  4651  4674 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-30 17:53:13.345  1557  1577 W gle.android.gms: ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~YjLgMaDbVtDlmFg1rFLoJw==/com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==/split_config.mdpi.apk' with 1 weak references
12-30 17:53:13.624  4651  4651 D nativeloader: Load /data/app/~~YjLgMaDbVtDlmFg1rFLoJw==/com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==/lib/arm64/libsupercell_brawlstars.so using ns clns-7 from class loader (caller=/data/app/~~YjLgMaDbVtDlmFg1rFLoJw==/com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==/base.apk!classes3.dex): ok
12-30 17:53:22.204  4651  4674 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4651
12-30 17:53:22.212   545  2370 I ActivityManager: Process com.supercell.brawlstars (pid 4651) has died: fg  TOP 
12-30 17:53:22.212   545  2370 W ActivityTaskManager: ProcessRecord{ceb33b7 4651:com.supercell.brawlstars/u0a212} is removed with pending start ActivityRecord{343aaeb u0 com.supercell.brawlstars/.GameApp t9}
12-30 17:53:22.214   785   858 V WindowManagerShell: Transition requested (#29): android.os.BinderProxy@26162f0 TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=9 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=165395 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{android.window.IWindowContainerToken$Stub$Proxy@53c7069} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 29 }
12-30 17:53:22.220   545   575 W InputManager-JNI: Input channel object 'Letterbox_fullWindow_ActivityRecord{343aaeb u0 com.supercell.brawlstars/.GameApp t9} (client)' was disposed without first being removed with the input manager!
12-30 17:53:22.229   545   636 W UsageStatsService: Unexpected activity event reported! (com.supercell.brawlstars/com.supercell.brawlstars.GameApp event : 23 instanceId : 237276897)
12-30 17:53:22.323   545   574 V WindowManager: Sent Transition (#29) createdAt=12-30 17:53:22.213 via request=TransitionRequestInfo { type = CLOSE, triggerTask = TaskInfo{userId=0 taskId=9 displayId=0 isRunning=false baseIntent=Intent { flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp } baseActivity=null topActivity=null origActivity=null realActivity=ComponentInfo{com.supercell.brawlstars/com.supercell.brawlstars.GameApp} numActivities=0 lastActiveTime=165395 supportsMultiWindow=true resizeMode=2 isResizeable=true minWidth=-1 minHeight=-1 defaultMinSize=220 token=WCT{RemoteToken{568396d Task{ea59048 #9 type=standard A=10212:com.supercell.brawlstars}}} topActivityType=1 pictureInPictureParams=null shouldDockBigOverlays=false launchIntoPipHostTaskId=-1 lastParentTaskIdBeforePip=-1 displayCutoutSafeInsets=Rect(128, 0 - 0, 0) topActivityInfo=null launchCookies=[] positionInParent=Point(0, 0) parentTaskId=-1 isFocused=false isVisible=true isVisibleRequested=true isSleeping=false locusId=null displayAreaFeatureId=1 isTopActivityTransparent=false appCompatTaskInfo=AppCompatTaskInfo { topActivityInSizeCompat=false topActivityEligibleForLetterboxEducation= falseisLetterboxEducationEnabled= false isLetterboxDoubleTapEnabled= false topActivityEligibleForUserAspectRatioButton= false topActivityBoundsLetterboxed= false isFromLetterboxDoubleTap= false topActivityLetterboxVerticalPosition= -1 topActivityLetterboxHorizontalPosition= -1 topActivityLetterboxWidth=-1 topActivityLetterboxHeight=-1 isUserFullscreenOverrideEnabled=false isSystemFullscreenOverrideEnabled=false cameraCompatTaskInfo=CameraCompatTaskInfo { cameraCompatControlState=hidden freeformCameraCompatMode=inactive}}}, pipTask = null, remoteTransition = null, displayChange = null, flags = 0, debugId = 29 }
12-30 17:53:22.323   545   574 V WindowManager:         {WCT{RemoteToken{568396d Task{ea59048 #9 type=standard A=10212:com.supercell.brawlstars}}} m=CLOSE f=NONE leash=Surface(name=Task=9)/@0x3975bd8 sb=Rect(0, 0 - 2400, 1080) eb=Rect(0, 0 - 2400, 1080) d=0 taskParent=-1},
12-30 17:53:22.571   545  1808 D CoreBackPreview: Window{d4337f9 u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-30 17:53:22.572   545  1808 W InputManager-JNI: Input channel object 'd4337f9 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-30 17:53:27.903  3903  3905 I artd    : Dex parent of /data/app/~~YjLgMaDbVtDlmFg1rFLoJw==/com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==/base.apk is not writable: Permission denied
12-30 17:53:27.903  3903  3905 I artd    : GetBestInfo checking odex in dalvik-cache (/data/dalvik-cache/x86_64/data@app@~~YjLgMaDbVtDlmFg1rFLoJw==@com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==@base.apk@classes.dex)
12-30 17:53:27.903  3903  3905 I artd    : Loading /data/dalvik-cache/x86_64/data@app@~~YjLgMaDbVtDlmFg1rFLoJw==@com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==@base.apk@classes.dex with executable: 0
12-30 17:53:27.904  3903  3905 I artd    : OatFileAssistant test for existing oat file /data/dalvik-cache/x86_64/data@app@~~YjLgMaDbVtDlmFg1rFLoJw==@com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==@base.apk@classes.dex: File /data/dalvik-cache/x86_64/data@app@~~YjLgMaDbVtDlmFg1rFLoJw==@com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==@base.apk@classes.vdex does not exist.
12-30 17:53:27.904  3903  3905 I artd    : GetBestInfo checking odex next to the dex file (/data/app/~~YjLgMaDbVtDlmFg1rFLoJw==/com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==/oat/x86_64/base.odex)
12-30 17:53:27.904  3903  3905 I artd    : Loading /data/app/~~YjLgMaDbVtDlmFg1rFLoJw==/com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==/oat/x86_64/base.odex with executable: 0
12-30 17:53:27.905  3903  3905 I artd    : Successfully loaded /data/app/~~YjLgMaDbVtDlmFg1rFLoJw==/com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==/oat/x86_64/base.odex with executable: 0
12-30 17:53:27.905  3903  3905 I artd    : /data/app/~~YjLgMaDbVtDlmFg1rFLoJw==/com.supercell.brawlstars-D2eLpHiK_itd3_6q-RtJrA==/oat/x86_64/base.odex is kOatUpToDate with filter verify
--- logcat crashed pid 2026 (probe) ---
==> strategy nopack/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full method=session files=5
install-create out: Success: created install session [1562123326]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Failure [INSTALL_FAILED_INSUFFICIENT_STORAGE: Failed to override installation location]
strategy full/session install FAILED
==> strategy full/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
adb: failed to finalize session
Failure [INSTALL_FAILED_INSUFFICIENT_STORAGE: Failed to override installation location]
strategy filtered/plain install FAILED
==> game install strategy used: none
primaryCpuAbi after install: 
game version: 
game paths: 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)
game test rc=1

---
## Run 52769466552 (Linux/X64) — 2026-12-30T14:40:08Z — sha e4c74a5
--- v24 manual boot diag ---
ANDROID_HOME=/usr/local/lib/android/sdk ANDROID_SDK_ROOT=/usr/local/lib/android/sdk
Linux runnervmee2he 7.0.0-1024-azure #25-Ubuntu SMP PREEMPT Wed Dec  2 14:21:04 UTC 2026 x86_64 GNU/Linux
SDK_ROOT=/usr/local/lib/android/sdk
MISSING BINARY: emulator
binary ok: avdmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/avdmanager
binary ok: adb=/usr/local/lib/android/sdk/platform-tools/adb
binary ok: sdkmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/sdkmanager
installing google_apis x86_64 API35 image...
Loading package information...                                                  Loading local repository...                                                     [                                       ] 3% Loading local repository...        [                                       ] 3% Fetch remote repository...         [=                                      ] 3% Fetch remote repository...         [=                                      ] 4% Fetch remote repository...         [=                                      ] 5% Fetch remote repository...         [==                                     ] 5% Fetch remote repository...         [==                                     ] 6% Fetch remote repository...         [==                                     ] 7% Fetch remote repository...         [==                                     ] 7% Computing updates...               [===                                    ] 8% Computing updates...               [===                                    ] 10% Computing updates...              [===                                    ] 10% Installing Android Emulator       [===                                    ] 10% Downloading emulator-linux_x64-169[====                                   ] 10% Downloading emulator-linux_x64-169[====                                   ] 11% Downloading emulator-linux_x64-169[====                                   ] 12% Downloading emulator-linux_x64-169[=====                                  ] 13% Downloading emulator-linux_x64-169[=====                                  ] 14% Downloading emulator-linux_x64-169[=====                                  ] 15% Downloading emulator-linux_x64-169[======                                 ] 15% Downloading emulator-linux_x64-169[======                                 ] 16% Downloading emulator-linux_x64-169[======                                 ] 17% Downloading emulator-linux_x64-169[=======                                ] 18% Downloading emulator-linux_x64-169[=======                                ] 19% Downloading emulator-linux_x64-169[=======                                ] 20% Downloading emulator-linux_x64-169[========                               ] 20% Downloading emulator-linux_x64-169[========                               ] 21% Downloading emulator-linux_x64-169[========                               ] 21% Unzipping...                      [========                               ] 21% Unzipping... emulator/            [========                               ] 21% Unzipping... emulator/resources/  [========                               ] 21% Unzipping... emulator/qsn         [========                               ] 21% Unzipping... emulator/emulator    [========                               ] 21% Unzipping... emulator/netsimd     [========                               ] 22% Unzipping... emulator/netsimd     [========                               ] 22% Unzipping... emulator/bin64/      [========                               ] 22% Unzipping... emulator/qemu/       [========                               ] 22% Unzipping... emulator/NOTICE.txt  [========                               ] 22% Unzipping... emulator/crashpad_han[========                               ] 22% Unzipping... emulator/source.prope[========                               ] 22% Unzipping... emulator/nimble_bridg[========                               ] 22% Unzipping... emulator/LICENSE     [========                               ] 22% Unzipping... emulator/lib/        [========                               ] 22% Unzipping... emulator/qemu-img    [========                               ] 22% Unzipping... emulator/include/    [========                               ] 22% Unzipping... emulator/NOTICE.csv  [========                               ] 22% Unzipping... emulator/lib64/      [========                               ] 22% Unzipping... emulator/emulator-che[========                               ] 22% Unzipping... emulator/crashreport [========                               ] 22% Unzipping... emulator/mksdcard    [========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/To[========                               ] 22% Unzipping... emulator/resources/ma[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/sk[========                               ] 22% Unzipping... emulator/resources/de[========                               ] 22% Unzipping... emulator/resources/ma[========                               ] 22% Unzipping... emulator/resources/po[========                               ] 22% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/resources/sk[=========                              ] 23% Unzipping... emulator/resources/ma[=========                              ] 23% Unzipping... emulator/bin64/e2fsck[=========                              ] 23% Unzipping... emulator/bin64/fsck.e[=========                              ] 23% Unzipping... emulator/bin64/tune2f[=========                              ] 23% Unzipping... emulator/bin64/resize[=========                              ] 23% Unzipping... emulator/bin64/mkfs.e[=========                              ] 23% Unzipping... emulator/qemu/linux-x[=========                              ] 24% Unzipping... emulator/qemu/linux-x[=========                              ] 25% Unzipping... emulator/qemu/linux-x[==========                             ] 25% Unzipping... emulator/qemu/linux-x[==========                             ] 26% Unzipping... emulator/qemu/linux-x[==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/rtc_serv[==========                             ] 26% Unzipping... emulator/lib/advanced[==========                             ] 26% Unzipping... emulator/lib/cmake/  [==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/control_[==========                             ] 26% Unzipping... emulator/lib/emulated[==========                             ] 26% Unzipping... emulator/lib/rtc_serv[==========                             ] 26% Unzipping... emulator/lib/emu-orig[==========                             ] 26% Unzipping... emulator/lib/hardware[==========                             ] 26% Unzipping... emulator/lib/pkgconfi[==========                             ] 26% Unzipping... emulator/lib/pc-bios/[==========                             ] 26% Unzipping... emulator/lib/snapshot[==========                             ] 26% Unzipping... emulator/lib/adb_serv[==========                             ] 26% Unzipping... emulator/lib/hostapd.[==========                             ] 26% Unzipping... emulator/lib/grpc_end[==========                             ] 26% Unzipping... emulator/lib/ca-bundl[==========                             ] 26% Unzipping... emulator/lib/ui_contr[==========                             ] 26% Unzipping... emulator/lib/snapshot[==========                             ] 26% Unzipping... emulator/lib/ice_conf[==========                             ] 26% Unzipping... emulator/lib/libflatb[==========                             ] 26% Unzipping... emulator/lib/emulator[==========                             ] 26% Unzipping... emulator/lib/waterfal[==========                             ] 26% Unzipping... emulator/lib/emulated[==========                             ] 26% Unzipping... emulator/lib/cmake/fl[==========                             ] 26% Unzipping... emulator/lib/pkgconfi[==========                             ] 26% Unzipping... emulator/lib/pc-bios/[==========                             ] 26% Unzipping... emulator/include/flat[==========                             ] 26% Unzipping... emulator/lib64/libgli[==========                             ] 26% Unzipping... emulator/lib64/libpro[==========                             ] 26% Unzipping... emulator/lib64/qt/   [==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libgfx[==========                             ] 26% Unzipping... emulator/lib64/gles_l[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/vulkan[==========                             ] 26% Unzipping... emulator/lib64/gles_s[==========                             ] 26% Unzipping... emulator/lib64/libemu[==========                             ] 26% Unzipping... emulator/lib64/libpro[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libtcm[==========                             ] 26% Unzipping... emulator/lib64/libima[==========                             ] 26% Unzipping... emulator/lib64/libc++[==========                             ] 26% Unzipping... emulator/lib64/liband[==========                             ] 26% Unzipping... emulator/lib64/libabs[==========                             ] 26% Unzipping... emulator/lib64/gles_a[==========                             ] 26% Unzipping... emulator/lib64/libsha[==========                             ] 26% Unzipping... emulator/lib64/libc++[==========                             ] 26% Unzipping... emulator/lib64/qt/res[==========                             ] 26% Unzipping... emulator/lib64/qt/lib[==========                             ] 26% Unzipping... emulator/lib64/qt/tra[==========                             ] 26% Unzipping... emulator/lib64/qt/plu[==========                             ] 26% Unzipping... emulator/lib64/qt/res[==========                             ] 27% Unzipping... emulator/lib64/qt/res[==========                             ] 27% Unzipping... emulator/lib64/qt/lib[===========                            ] 28% Unzipping... emulator/lib64/qt/lib[===========                            ] 29% Unzipping... emulator/lib64/qt/lib[===========                            ] 30% Unzipping... emulator/lib64/qt/lib[============                           ] 30% Unzipping... emulator/lib64/qt/lib[============                           ] 30% Unzipping... emulator/lib64/qt/tra[============                           ] 30% Unzipping... emulator/lib64/qt/plu[============                           ] 30% Unzipping... emulator/lib64/gles_l[============                           ] 31% Unzipping... emulator/lib64/gles_l[============                           ] 31% Unzipping... emulator/lib64/vulkan[============                           ] 32% Unzipping... emulator/lib64/vulkan[============                           ] 32% Unzipping... emulator/lib64/gles_s[============                           ] 32% Unzipping... emulator/lib64/gles_a[=============                          ] 33% Unzipping... emulator/lib64/gles_a[=====================                  ] 55% Unzipping... emulator/lib64/gles_a[=====================                  ] 55% Installing Google APIs Intel x86_6[=====================                  ] 55% Downloading x86_64-35_r09.zip... e[======================                 ] 55% Downloading x86_64-35_r09.zip... e[======================                 ] 56% Downloading x86_64-35_r09.zip... e[======================                 ] 57% Downloading x86_64-35_r09.zip... e[=======================                ] 58% Downloading x86_64-35_r09.zip... e[=======================                ] 59% Downloading x86_64-35_r09.zip... e[=======================                ] 60% Downloading x86_64-35_r09.zip... e[========================               ] 60% Downloading x86_64-35_r09.zip... e[========================               ] 61% Downloading x86_64-35_r09.zip... e[========================               ] 62% Downloading x86_64-35_r09.zip... e[=========================              ] 63% Downloading x86_64-35_r09.zip... e[=========================              ] 64% Downloading x86_64-35_r09.zip... e[=========================              ] 65% Downloading x86_64-35_r09.zip... e[==========================             ] 65% Downloading x86_64-35_r09.zip... e[==========================             ] 66% Downloading x86_64-35_r09.zip... e[==========================             ] 66% Unzipping... emulator/lib64/gles_a[==========================             ] 66% Unzipping... x86_64/NOTICE.txt    [==========================             ] 66% Unzipping... x86_64/VerifiedBootPa[==========================             ] 66% Unzipping... x86_64/advancedFeatur[==========================             ] 66% Unzipping... x86_64/build.prop    [==========================             ] 66% Unzipping... x86_64/encryptionkey.[==========================             ] 66% Unzipping... x86_64/kernel-ranchu [==========================             ] 66% Unzipping... x86_64/kernel_cmdline[==========================             ] 66% Unzipping... x86_64/ramdisk.img   [==========================             ] 66% Unzipping... x86_64/source.propert[==========================             ] 66% Unzipping... x86_64/system.img    [==========================             ] 67% Unzipping... x86_64/system.img    [===========================            ] 68% Unzipping... x86_64/system.img    [===========================            ] 69% Unzipping... x86_64/system.img    [===========================            ] 70% Unzipping... x86_64/system.img    [============================           ] 70% Unzipping... x86_64/system.img    [============================           ] 71% Unzipping... x86_64/system.img    [============================           ] 72% Unzipping... x86_64/system.img    [=============================          ] 73% Unzipping... x86_64/system.img    [=============================          ] 74% Unzipping... x86_64/system.img    [=============================          ] 75% Unzipping... x86_64/system.img    [==============================         ] 75% Unzipping... x86_64/system.img    [==============================         ] 76% Unzipping... x86_64/system.img    [==============================         ] 77% Unzipping... x86_64/system.img    [==============================         ] 77% Unzipping... x86_64/vendor.img    [==============================         ] 77% Unzipping... x86_64/data/empty_dat[==============================         ] 77% Unzipping... x86_64/data/local.pro[==============================         ] 77% Unzipping... x86_64/data/misc/Gold[==============================         ] 77% Unzipping... x86_64/data/misc/apns[==============================         ] 77% Unzipping... x86_64/data/misc/emul[==============================         ] 77% Unzipping... x86_64/data/misc/mode[==============================         ] 77% Unzipping... x86_64/data/misc/pixe[==============================         ] 78% Unzipping... x86_64/data/misc/pixe[=======================================] 100% Unzipping... x86_64/data/misc/pix

IMG_DIR=/usr/local/lib/android/sdk/system-images/android-35/google_apis/x86_64
total 3666676
drwxr-xr-x 3 runner runner       4096 Dec 30 14:33 .
drwxr-xr-x 3 runner runner       4096 Dec 30 14:33 ..
-rw-r--r-- 1 runner runner   20115976 Dec 30 14:32 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 14:32 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        758 Dec 30 14:32 advancedFeatures.ini
-rw-r--r-- 1 runner runner       5113 Dec 30 14:32 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 14:33 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 14:32 encryptionkey.img
-rw-r--r-- 1 runner runner   20374528 Dec 30 14:32 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 14:32 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19303 Dec 30 14:33 package.xml
-rw-r--r-- 1 runner runner    2154591 Dec 30 14:32 ramdisk.img
-rw-r--r-- 1 runner runner        357 Dec 30 14:32 source.properties
-rw-r--r-- 1 runner runner 3576692736 Dec 30 14:33 system.img
-rw-r--r-- 1 runner runner  116391936 Dec 30 14:33 vendor.img
ANDROID_AVD_HOME=/home/runner/.android/avd
Loading local repository...                                                     [=========                              ] 25% Loading local repository...       Auto-selecting single ABI x86_64
avdmanager create rc=0
--- avd list ---
Available Android Virtual Devices:
    Name: game35
  Device: pixel_6 (Google)
    Path: /home/runner/.android/avd/game35.avd
  Target: Google APIs (Google Inc.)
          Based on: Android 15.0 ("VanillaIceCream") Tag/ABI: google_apis/x86_64
  Sdcard: 512 MB
total 16
drwxr-xr-x 3 runner runner 4096 Dec 30 14:33 .
drwxr-xr-x 3 runner runner 4096 Dec 30 14:33 ..
drwxr-xr-x 2 runner runner 4096 Dec 30 14:33 game35.avd
-rw-r--r-- 1 runner runner   83 Dec 30 14:33 game35.ini
manual boot completed=1
GAME_TEST_SCRIPT v14 (google_apis userdebug + overlayfs guest spoof + serialno/vbmeta flag overrides) host_date=2026-12-30T14:33:50Z
==> waiting for boot_completed (up to 600s, bounded polling)...
sys.boot_completed=1
libndk_translation_lib: ls: /system/lib/libndk_translation.so: No such file or directory -rw-r--r-- 1 root root 3612288 2025-01-23 20:54 /system/lib64/libndk_translation.so 
==> device: sdk_gphone64_x86_64 Android 15 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so screen=1080x2400
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=13.0
==> spoofing emulator identity via build.prop rewrite + reboot
--- indicator props (before) ---
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
[ro.boot.qemu.adb.pubkey]: [QAAAAKWMXX3ThOCzNjPPrxIr2wN5sJqxo40bbgRflkSaHDgcVCbE+owzFksWNp8cqdFPOdR/Myo++pWcW6PQbnDPMZQFEg4fPguQPZ0o+X2slvVm7AFKyl5TXUIjzeBB5AklnpTH5+KliLJTiVv5eVtoW4RUmW6LnYl384S12PpyqjWHMmNN6Lu+xk6n7YG7zI+w1SC9MylFfgqbmxNfPiWqt4W4bqKZ03i0Hd5naSXQKeztWl3Ie0DbN8ioWm9ZwPc3TyREuoy4gKvxPNS5ZVgDe/aeD/CHEVCc/NPTdg0xoQUr0VCMsFiSfY0HVLgsDuJZgpbihq/hhRXX3kwvtisyStbxggi0J7cKti9oqMzdQdiUkHZHqYf2IJ1N/sl6Qt9Y+T2lxd+QwLFyUTdtSBETrBVQTiHw/xSKwT5eu80k2G5EyfkC9qQljfQx19ITMs3EaEwv6LkG9yAl48OSwyG5Y8CE24GDp6tYMxqiodfKLS7v+LsKIOEvkgx7r6MiGsgnpW4FWdfQYiHXx+Ro9zYPkXEyqLJ+8ZjOf0Ex4vi0Rds2ZeW5HgWHCEDanrwP2psMTzKWkQy+DR6EUG+XPjPhNKnhP/zqqJgDFWnz7Y4+Q0t+6kcNaJUmFqbPj+h2QiaDCPowUANY06URUW/jpXjJQ4KqxUJ9tQRL2lqG5mV6w5spxDvbcwEAAQA= runner@unknown]
[ro.boot.qemu.avd_name]: [game35]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4206592]
[ro.boot.qemu.gltransport.drawFlushInterval]: [800]
[ro.boot.qemu.gltransport.name]: [pipe]
[ro.boot.qemu.hwcodec.avcdec]: [2]
[ro.boot.qemu.hwcodec.hevcdec]: [2]
[ro.boot.qemu.hwcodec.vpxdec]: [2]
[ro.boot.qemu.settings.system.screen_off_timeout]: [2147483647]
[ro.boot.qemu.skin]: [1080x2400]
[ro.boot.qemu.virtiowifi]: [1]
[ro.boot.qemu.vsync]: [60]
[ro.boot.serialno]: [1A2B3C4D5E6F]
[ro.boot.verifiedbootstate]: [orange]
[ro.boot.veritymode]: [enforcing]
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.build.id]: [AE3A.240806.043]
[ro.build.tags]: [dev-keys]
[ro.build.type]: [userdebug]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [1]
[ro.hardware]: [ranchu]
[ro.hardware.egl]: [emulation]
[ro.hardware.gralloc]: [ranchu]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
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
[ro.serialno]: [1A2B3C4D5E6F]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.system_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[vendor.qemu.sf.fake_camera]: [none]
[vendor.qemu.timezone]: [Asia/Tehran]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
selinux_enforce=Enforcing uname_m=x86_64
cpuinfo_head: processor	: 0 vendor_id	: AuthenticAMD cpu family	: 6 model		: 6 model name	: Android virtual processor 
cmdline: 
cpuinfo_hw: 
adb_root_out=restarting adbd as root 
uid_after_adb_root=0 su_probe=su: invalid uid/gid '-c' 
adb_remount_out=Successfully disabled verity virtual bool android::fiemap::ImageManagerBinder::MapImageDevice(const std::string &, const std::chrono::milliseconds &, std::string *) binder returned: Failed to map [libfs_mgr] could not map scratch image Fail
rebooting to activate remount (overlayfs needs it on google_apis)...
boot_completed after 30s
uid_after_root2=0 adb_remount2_out=Successfully disabled verity Remounted /system as RW Remounted /vendor as RW Remounted /product as RW Remounted /system_dlkm as RW Remounted /system_ext as RW Remount succeeded 
adb_remount_try1_out=Successfully disabled verity Remounted /system as RW Remounted /vendor as RW Remounted /product as RW Remounted /system_dlkm as RW Remounted /system_ext as RW Remount succeeded  vbmeta_device_state= boot_vbmeta_state=
prop files: /system/build.prop
/vendor/vendor_dlkm/etc/build.prop
/vendor/build.prop
/vendor/odm/etc/build.prop
/vendor/odm_dlkm/etc/build.prop
/product/etc/build.prop
/system_ext/etc/build.prop
/system_dlkm/etc/build.prop
--- identity source hunt (pre-edit) ---
/system/build.prop: 10:ro.system.product.cpu.abilist=x86_64,arm64-v8a
/system/build.prop: 11:ro.system.product.cpu.abilist32=
/system/build.prop: 12:ro.system.product.cpu.abilist64=x86_64,arm64-v8a
/system/build.prop: 15:ro.system.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/system/build.prop: 24:# from out/target/product/emu64xa/obj/ETC/buildinfo.prop_intermediates/buildinfo.prop
/system/build.prop: 29:ro.build.display.id=sdk_gphone64_x86_64-userdebug 15 AE3A.240806.043 12960925 dev-keys
/system/build.prop: 49:ro.build.flavor=sdk_gphone64_x86_64-userdebug
/system/build.prop: 50:# ro.product.cpu.abi and ro.product.cpu.abi2 are obsolete,
/system/build.prop: 51:# use ro.product.cpu.abilist instead.
/system/build.prop: 52:ro.product.cpu.abi=x86_64
/system/build.prop: 56:ro.build.product=emu64xa
/system/build.prop: 58:ro.build.description=sdk_gphone64_x86_64-userdebug 15 AE3A.240806.043 12960925 dev-keys
/vendor/vendor_dlkm/etc/build.prop: 6:ro.product.vendor_dlkm.device=emu64xa
/vendor/vendor_dlkm/etc/build.prop: 8:ro.product.vendor_dlkm.model=sdk_gphone64_x86_64
/vendor/vendor_dlkm/etc/build.prop: 9:ro.product.vendor_dlkm.name=sdk_gphone64_x86_64
/vendor/vendor_dlkm/etc/build.prop: 12:ro.vendor_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/vendor/build.prop: 6:ro.product.vendor.device=emu64xa
/vendor/build.prop: 8:ro.product.vendor.model=sdk_gphone64_x86_64
/vendor/build.prop: 9:ro.product.vendor.name=sdk_gphone64_x86_64
/vendor/build.prop: 10:ro.vendor.product.cpu.abilist=x86_64,arm64-v8a
/vendor/build.prop: 11:ro.vendor.product.cpu.abilist32=
/vendor/build.prop: 12:ro.vendor.product.cpu.abilist64=x86_64,arm64-v8a
/vendor/build.prop: 15:ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/vendor/build.prop: 24:# from out/target/product/emu64xa/obj/ETC/android_info_prop_intermediates/android_info.prop
/vendor/odm/etc/build.prop: 6:ro.product.odm.device=emu64xa
/vendor/odm/etc/build.prop: 8:ro.product.odm.model=sdk_gphone64_x86_64
/vendor/odm/etc/build.prop: 9:ro.product.odm.name=sdk_gphone64_x86_64
/vendor/odm/etc/build.prop: 10:ro.odm.product.cpu.abilist=x86_64,arm64-v8a
/vendor/odm/etc/build.prop: 11:ro.odm.product.cpu.abilist32=
/vendor/odm/etc/build.prop: 12:ro.odm.product.cpu.abilist64=x86_64,arm64-v8a
/vendor/odm/etc/build.prop: 15:ro.odm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/vendor/odm_dlkm/etc/build.prop: 6:ro.product.odm_dlkm.device=emu64xa
/vendor/odm_dlkm/etc/build.prop: 8:ro.product.odm_dlkm.model=sdk_gphone64_x86_64
/vendor/odm_dlkm/etc/build.prop: 9:ro.product.odm_dlkm.name=sdk_gphone64_x86_64
/vendor/odm_dlkm/etc/build.prop: 12:ro.odm_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/product/etc/build.prop: 6:ro.product.product.device=emu64xa
/product/etc/build.prop: 8:ro.product.product.model=sdk_gphone64_x86_64
/product/etc/build.prop: 9:ro.product.product.name=sdk_gphone64_x86_64
/product/etc/build.prop: 12:ro.product.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/system_ext/etc/build.prop: 6:ro.product.system_ext.device=emu64xa
/system_ext/etc/build.prop: 8:ro.product.system_ext.model=sdk_gphone64_x86_64
/system_ext/etc/build.prop: 9:ro.product.system_ext.name=sdk_gphone64_x86_64
/system_ext/etc/build.prop: 12:ro.system_ext.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/system_dlkm/etc/build.prop: 6:ro.product.system_dlkm.device=emu64xa
/system_dlkm/etc/build.prop: 8:ro.product.system_dlkm.model=sdk_gphone64_x86_64
/system_dlkm/etc/build.prop: 9:ro.product.system_dlkm.name=sdk_gphone64_x86_64
/system_dlkm/etc/build.prop: 12:ro.system_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
--- all .prop files under partition roots (maxdepth 4) ---
/system/build.prop
/vendor/vendor_dlkm/etc/build.prop
/vendor/build.prop
/vendor/odm/etc/build.prop
/vendor/odm_dlkm/etc/build.prop
/product/etc/build.prop
/system_ext/etc/build.prop
/system_dlkm/etc/build.prop
--- grep sdk_gphone across /system/etc /vendor/etc (abilist source?) ---
/product/etc/build.prop:8:ro.product.product.model=sdk_gphone64_x86_64
/product/etc/build.prop:9:ro.product.product.name=sdk_gphone64_x86_64
/product/etc/build.prop:12:ro.product.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
--- mount info for odm/vendor_dlkm ---
/dev/block/dm-1 on /system_dlkm type erofs (ro,seclabel,relatime,user_xattr,acl,cache_strategy=readaround)
overlay on /system_dlkm type overlay (rw,seclabel,noatime,lowerdir=/system_dlkm,upperdir=/mnt/scratch/overlay/system_dlkm/upper,workdir=/mnt/scratch/overlay/system_dlkm/work,redirect_dir=nofollow,uuid=on,userxattr)
/system/build.prop: ro.system.product.cpu.abilist=x86_64,arm64-v8a
/system/build.prop: ro.system.product.cpu.abilist32=
/system/build.prop: ro.system.product.cpu.abilist64=x86_64,arm64-v8a
/system/build.prop: ro.system.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/system/build.prop: # from out/target/product/emu64xa/obj/ETC/buildinfo.prop_intermediates/buildinfo.prop
/system/build.prop: ro.build.display.id=sdk_gphone64_x86_64-userdebug 15 AE3A.240806.043 12960925 dev-keys
/system/build.prop: ro.build.flavor=sdk_gphone64_x86_64-userdebug
/system/build.prop: # ro.product.cpu.abi and ro.product.cpu.abi2 are obsolete,
/system/build.prop: # use ro.product.cpu.abilist instead.
/system/build.prop: ro.product.cpu.abi=x86_64
/system/build.prop: ro.build.product=emu64xa
/system/build.prop: ro.build.description=sdk_gphone64_x86_64-userdebug 15 AE3A.240806.043 12960925 dev-keys
/vendor/vendor_dlkm/etc/build.prop: ro.product.vendor_dlkm.device=emu64xa
/vendor/vendor_dlkm/etc/build.prop: ro.product.vendor_dlkm.model=sdk_gphone64_x86_64
/vendor/vendor_dlkm/etc/build.prop: ro.product.vendor_dlkm.name=sdk_gphone64_x86_64
/vendor/vendor_dlkm/etc/build.prop: ro.vendor_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/vendor/build.prop: ro.product.vendor.device=emu64xa
/vendor/build.prop: ro.product.vendor.model=sdk_gphone64_x86_64
/vendor/build.prop: ro.product.vendor.name=sdk_gphone64_x86_64
/vendor/build.prop: ro.vendor.product.cpu.abilist=x86_64,arm64-v8a
/vendor/build.prop: ro.vendor.product.cpu.abilist32=
/vendor/build.prop: ro.vendor.product.cpu.abilist64=x86_64,arm64-v8a
/vendor/build.prop: ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/vendor/build.prop: # from out/target/product/emu64xa/obj/ETC/android_info_prop_intermediates/android_info.prop
/vendor/odm/etc/build.prop: ro.product.odm.device=emu64xa
/vendor/odm/etc/build.prop: ro.product.odm.model=sdk_gphone64_x86_64
/vendor/odm/etc/build.prop: ro.product.odm.name=sdk_gphone64_x86_64
/vendor/odm/etc/build.prop: ro.odm.product.cpu.abilist=x86_64,arm64-v8a
/vendor/odm/etc/build.prop: ro.odm.product.cpu.abilist32=
/vendor/odm/etc/build.prop: ro.odm.product.cpu.abilist64=x86_64,arm64-v8a
/vendor/odm/etc/build.prop: ro.odm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/vendor/odm_dlkm/etc/build.prop: ro.product.odm_dlkm.device=emu64xa
/vendor/odm_dlkm/etc/build.prop: ro.product.odm_dlkm.model=sdk_gphone64_x86_64
/vendor/odm_dlkm/etc/build.prop: ro.product.odm_dlkm.name=sdk_gphone64_x86_64
/vendor/odm_dlkm/etc/build.prop: ro.odm_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/product/etc/build.prop: ro.product.product.device=emu64xa
/product/etc/build.prop: ro.product.product.model=sdk_gphone64_x86_64
/product/etc/build.prop: ro.product.product.name=sdk_gphone64_x86_64
/product/etc/build.prop: ro.product.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/system_ext/etc/build.prop: ro.product.system_ext.device=emu64xa
/system_ext/etc/build.prop: ro.product.system_ext.model=sdk_gphone64_x86_64
/system_ext/etc/build.prop: ro.product.system_ext.name=sdk_gphone64_x86_64
/system_ext/etc/build.prop: ro.system_ext.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
/system_dlkm/etc/build.prop: ro.product.system_dlkm.device=emu64xa
/system_dlkm/etc/build.prop: ro.product.system_dlkm.model=sdk_gphone64_x86_64
/system_dlkm/etc/build.prop: ro.product.system_dlkm.name=sdk_gphone64_x86_64
/system_dlkm/etc/build.prop: ro.system_dlkm.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
edited /system/build.prop OK
edited /vendor/vendor_dlkm/etc/build.prop OK
edited /vendor/build.prop OK
edited /vendor/odm/etc/build.prop OK
edited /vendor/odm_dlkm/etc/build.prop OK
edited /product/etc/build.prop OK
edited /system_ext/etc/build.prop OK
edited /system_dlkm/etc/build.prop OK
build.prop files edited: 8
rebooting to apply spoofed identity...
boot_completed TIMEOUT after 300s
post-spoof screen=1080x1920
--- identity source re-dump (post-spoof) ---
--- indicator props (after) ---
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
[ro.boot.qemu.adb.pubkey]: [QAAAAKWMXX3ThOCzNjPPrxIr2wN5sJqxo40bbgRflkSaHDgcVCbE+owzFksWNp8cqdFPOdR/Myo++pWcW6PQbnDPMZQFEg4fPguQPZ0o+X2slvVm7AFKyl5TXUIjzeBB5AklnpTH5+KliLJTiVv5eVtoW4RUmW6LnYl384S12PpyqjWHMmNN6Lu+xk6n7YG7zI+w1SC9MylFfgqbmxNfPiWqt4W4bqKZ03i0Hd5naSXQKeztWl3Ie0DbN8ioWm9ZwPc3TyREuoy4gKvxPNS5ZVgDe/aeD/CHEVCc/NPTdg0xoQUr0VCMsFiSfY0HVLgsDuJZgpbihq/hhRXX3kwvtisyStbxggi0J7cKti9oqMzdQdiUkHZHqYf2IJ1N/sl6Qt9Y+T2lxd+QwLFyUTdtSBETrBVQTiHw/xSKwT5eu80k2G5EyfkC9qQljfQx19ITMs3EaEwv6LkG9yAl48OSwyG5Y8CE24GDp6tYMxqiodfKLS7v+LsKIOEvkgx7r6MiGsgnpW4FWdfQYiHXx+Ro9zYPkXEyqLJ+8ZjOf0Ex4vi0Rds2ZeW5HgWHCEDanrwP2psMTzKWkQy+DR6EUG+XPjPhNKnhP/zqqJgDFWnz7Y4+Q0t+6kcNaJUmFqbPj+h2QiaDCPowUANY06URUW/jpXjJQ4KqxUJ9tQRL2lqG5mV6w5spxDvbcwEAAQA= runner@unknown]
[ro.boot.qemu.avd_name]: [game35]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4206592]
[ro.boot.qemu.gltransport.drawFlushInterval]: [800]
[ro.boot.qemu.gltransport.name]: [pipe]
[ro.boot.qemu.hwcodec.avcdec]: [2]
[ro.boot.qemu.hwcodec.hevcdec]: [2]
[ro.boot.qemu.hwcodec.vpxdec]: [2]
[ro.boot.qemu.settings.system.screen_off_timeout]: [2147483647]
[ro.boot.qemu.skin]: [1080x2400]
[ro.boot.qemu.virtiowifi]: [1]
[ro.boot.qemu.vsync]: [60]
[ro.boot.serialno]: [1A2B3C4D5E6F]
[ro.boot.verifiedbootstate]: [orange]
[ro.boot.veritymode]: [enforcing]
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys]
[ro.build.fingerprint]: [google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys]
[ro.build.id]: [AE3A.240806.043]
[ro.build.tags]: [rel-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.egl]: [emulation]
[ro.hardware.gralloc]: [ranchu]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys]
[ro.product.cpu.abi]: [arm64-v8a]
[ro.product.cpu.abilist]: [arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [arm64-v8a]
[ro.product.device]: [oriole_]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [Pixel_6]
[ro.product.name]: [Pixel_6]
[ro.product.system.model]: [Pixel_6]
[ro.product.vendor.model]: [Pixel_6]
[ro.secure]: [1]
[ro.serialno]: [1A2B3C4D5E6F]
[ro.system.build.fingerprint]: [google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys]
[ro.system_dlkm.build.fingerprint]: [google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys]
[ro.system_ext.build.fingerprint]: [google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys]
[ro.vendor.build.fingerprint]: [google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys]
[vendor.qemu.sf.fake_camera]: [none]
[vendor.qemu.timezone]: [Asia/Tehran]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
selinux_enforce=Enforcing uname_m=x86_64
cpuinfo_head: processor	: 0 vendor_id	: AuthenticAMD cpu family	: 6 model		: 6 model name	: Android virtual processor 
cmdline: 
cpuinfo_hw: 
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
install-create out: cmd: Can't find service: package
install-create FAILED (no session id)
strategy filtered/session install FAILED
==> strategy filtered/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
adb: failed to create session
cmd: Can't find service: package
strategy filtered/plain install FAILED
==> strategy filtered/plain did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack method=session files=4
install-create out: cmd: Can't find service: package
install-create FAILED (no session id)
strategy nopack/session install FAILED
==> strategy nopack/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full method=session files=5
install-create out: cmd: Can't find service: package
install-create FAILED (no session id)
strategy full/session install FAILED
==> strategy full/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
adb: failed to create session
cmd: Can't find service: package
strategy filtered/plain install FAILED
==> game install strategy used: none
primaryCpuAbi after install: 
game version: 
game paths: 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)
game test rc=1
