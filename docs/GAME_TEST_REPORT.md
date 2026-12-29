# گزارش تست واقعی بازی (Brawl Stars روی امولاتور)

این فایل توسط CI پر می‌شود: بعد از هر ران تست بازی، بخش جدیدی با نتایج
هر سرور (Shecan / Electro / Cloudflare + خط‌مبنای بدون VPN) به انتها
اضافه و کامیت می‌شود. خلاصه روش در `docs/GAME_EMULATOR_TEST.md` است.

یافته‌های قبلی (قبل از این کانال گزارش):
- بازی رسمی از APKPure با apkeep دانلود می‌شود (arm64: ۲ گیگ، x86_64: ۱.۱ گیگ).
- ایمج `google_apis`‌‏ x86_64 ترجمه ARM ندارد → واریانت x86_64 نصب می‌شود؛
  باندل x86_64 یک اسپلیت arm64 هم دارد که باید حذف شود تا نصب کامل شود.
- روتینگ BrawlDNS فقط IP دی‌ان‌اس است؛ ترافیک بازی از تونل رد نمی‌شود.
- پینگ ICMP در امولاتور پاسخ نمی‌گیرد (حتی بدون VPN) — معیار مقایسه TCP/DNS است.

---
## Run 52544747820 — 2026-12-29T14:59:28Z — sha 5155dcd
==> device: sdk_gphone64_x86_64 Android 13 abi=x86_64 abis=x86_64 native_bridge=0
screen_size=320x640 SCREEN_H=640
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=11.0
emulator storage: /dev/block/dm-34 7.7G 560M 7.0G 8% /storage/emulated/0/Android/obb
==> installing game set from game-apks-arm64 (21 apk files)
com.supercell.brawlstars.apk
config.ar.apk
config.armeabi_v7a.apk
config.de.apk
config.en.apk
config.es.apk
config.fr.apk
config.hi.apk
config.in.apk
config.it.apk
config.ja.apk
config.ko.apk
config.my.apk
config.pt.apk
config.ru.apk
config.th.apk
config.tr.apk
config.tvdpi.apk
config.vi.apk
config.zh.apk
icon.png
install_time_asset_pack.apk
manifest.json
signer com.supercell.brawlstars.apk: 
signer config.ar.apk: 
signer config.armeabi_v7a.apk: 
signer config.de.apk: 
signer config.en.apk: 
signer config.es.apk: 
signer config.fr.apk: 
signer config.hi.apk: 
signer config.in.apk: 
signer config.it.apk: 
signer config.ja.apk: 
signer config.ko.apk: 
signer config.my.apk: 
signer config.pt.apk: 
signer config.ru.apk: 
signer config.th.apk: 
signer config.tr.apk: 
signer config.tvdpi.apk: 
signer config.vi.apk: 
signer config.zh.apk: 
signer install_time_asset_pack.apk: 
install-multiple game-apks-arm64 -> adb: failed to finalize session
Failure [INSTALL_FAILED_NO_MATCHING_ABIS: INSTALL_FAILED_NO_MATCHING_ABIS: Failed to extract native libraries, res=-113]
install-filtered game-apks-arm64 -> adb: failed to finalize session
Failure [INSTALL_FAILED_MISSING_SPLIT: Missing split for com.supercell.brawlstars]
==> installing game set from game-apks-x64 (5 apk files)
com.supercell.brawlstars.apk
config.arm64_v8a.apk
config.en.apk
config.mdpi.apk
googleplay_asset_pack.apk
icon.png
manifest.json
signer com.supercell.brawlstars.apk: 
signer config.arm64_v8a.apk: 
signer config.en.apk: 
signer config.mdpi.apk: 
signer googleplay_asset_pack.apk: 
install-multiple game-apks-x64 -> adb: failed to finalize session
Failure [INSTALL_FAILED_NO_MATCHING_ABIS: INSTALL_FAILED_NO_MATCHING_ABIS: Failed to extract native libraries, res=-113]
install-filtered game-apks-x64 -> Success
==> game install set used: x86_64
game version:     versionName=56.250
game paths: package:/data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==/base.apk package:/data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==/split_config.en.apk package:/data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==/split_config.mdpi.apk package:/data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==/split_googleplay_asset_pack.apk 
found [rid=switchAutoBest] at 160 277 (scan try 5)
autoBest checked=true
tap [rid=switchAutoBest] at 160 277
NET label=baseline host=one.one.one.one resolve+ping_wall=2037ms first_reply=
PING one.one.one.one (1.0.0.1) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline host=supercell.com resolve+ping_wall=2072ms first_reply=
PING supercell.com (3.161.225.109) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline host=id.supercell.com resolve+ping_wall=2059ms first_reply=
PING id.supercell.com (52.222.205.81) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline tcp443_supercell_wall=190ms
screenshot: game-test-artifacts/connect_shecan_screen.png
found [desc_contains=preset_shecan] at 160 567 (scan try 1)
tap [desc_contains=preset_shecan] at 160 567
screenshot: game-test-artifacts/picked_shecan.png
found [rid=buttonToggle] at 160 357 (scan try 1)
tap [rid=buttonToggle] at 160 357
tap [text=OK] at 260 453
==> VPN connected with preset shecan
screenshot: game-test-artifacts/connected_shecan.png
NET label=shecan host=one.one.one.one resolve+ping_wall=2318ms first_reply=
PING one.one.one.one (10.10.34.36) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=shecan host=supercell.com resolve+ping_wall=2022ms first_reply=
PING supercell.com (18.66.122.41) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=shecan host=id.supercell.com resolve+ping_wall=2019ms first_reply=
PING id.supercell.com (99.84.152.68) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=shecan tcp443_supercell_wall=8486ms
screenshot: game-test-artifacts/game_shecan_15s.png
--- exit-info (shecan) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10175
        ApplicationExitInfo #0:
          timestamp=2026-12-29 14:56:51.303 pid=8077 realUid=10175 packageUid=10175 definingUid=10175 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (shecan) ---
12-29 14:56:51.287  8077  8077 E AndroidRuntime: FATAL EXCEPTION: main
12-29 14:56:51.287  8077  8077 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8077
12-29 14:56:51.287  8077  8077 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: library "libsupercell_brawlstars.so" not found
12-29 14:56:51.287  8077  8077 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-29 14:56:51.287  8077  8077 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-29 14:56:51.287  8077  8077 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1661)
12-29 14:56:51.287  8077  8077 E AndroidRuntime: 	at qo.R.b(Unknown Source:270)
12-29 14:56:51.287  8077  8077 E AndroidRuntime: 	at qo.R.c(Unknown Source:3)
12-29 14:56:51.287  8077  8077 E AndroidRuntime: 	at qo.R.b(Unknown Source:24)
12-29 14:56:51.287  8077  8077 E AndroidRuntime: 	at qo.R.a(Unknown Source:6)
12-29 14:56:51.287  8077  8077 E AndroidRuntime: 	at qo.R.<clinit>(Unknown Source:0)
12-29 14:56:51.287  8077  8077 E AndroidRuntime: 	at qo.R.a(Unknown Source:0)
12-29 14:56:51.287  8077  8077 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-29 14:56:51.287  8077  8077 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-29 14:56:51.287  8077  8077 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:273)
12-29 14:56:51.287  8077  8077 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:1039)
12-29 14:56:51.287  8077  8077 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1126)
12-29 14:56:51.287  8077  8077 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1374)
12-29 14:56:51.287  8077  8077 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3090)
--- brawlstars log tail (shecan) ---
12-29 14:56:51.283  8077  8077 W cell.brawlstars: Entry not found
12-29 14:56:51.283  8077  8077 W ziparchive: Unable to open '/data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==/split_googleplay_asset_pack.dm': No such file or directory
12-29 14:56:51.283  8077  8077 W ziparchive: Unable to open '/data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==/split_googleplay_asset_pack.dm': No such file or directory
12-29 14:56:51.284  8077  8077 W cell.brawlstars: Entry not found
12-29 14:56:51.284  8077  8077 D nativeloader: Configuring classloader-namespace for other apk /data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==/base.apk:/data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==/split_config.en.apk:/data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==/split_config.mdpi.apk:/data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==/split_googleplay_asset_pack.apk. target_sdk_version=33, uses_libraries=, library_path=/data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==/lib/x86_64, permitted_path=/data:/mnt/expand:/data/user/0/com.supercell.brawlstars
12-29 14:56:51.287  8077  8077 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8077
12-29 14:56:51.287  8077  8077 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: library "libsupercell_brawlstars.so" not found
12-29 14:56:51.304   513  2200 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 14:56:51.338   513  1814 I ActivityManager: Process com.supercell.brawlstars (pid 8077) has died: fg  TOP 
12-29 14:56:51.354   513   809 D CoreBackPreview: Window{6a27278 u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-29 14:56:51.355   513  1814 W InputManager-JNI: Input channel object '6a27278 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 14:56:51.805   513   535 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{78eeff4 u0 com.supercell.brawlstars/.GameApp} t-1 f}}
--- package abis (shecan) ---
    codePath=/data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==
    primaryCpuAbi=null
    secondaryCpuAbi=null
screenshot: game-test-artifacts/stats_shecan.png
GAME_RESULT preset=shecan game_pid_alive=NO dns_queries_in_tun=2 dns_answers=2 fatal=1 top=    topResumedActivity=ActivityRecord{dc45acb u0 com.brawldns.app/.MainActivity} t9}
found [rid=buttonToggle] at 160 412 (scan try 1)
tap [rid=buttonToggle] at 160 412
screenshot: game-test-artifacts/connect_electro_screen.png
found [desc_contains=preset_electro] at 160 631 (scan try 1)
tap [desc_contains=preset_electro] at 160 631
screenshot: game-test-artifacts/picked_electro.png
found [rid=buttonToggle] at 160 357 (scan try 1)
tap [rid=buttonToggle] at 160 357
==> VPN connected with preset electro
screenshot: game-test-artifacts/connected_electro.png
NET label=electro host=one.one.one.one resolve+ping_wall=2282ms first_reply=
PING one.one.one.one (10.10.34.36) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=electro host=supercell.com resolve+ping_wall=2022ms first_reply=
PING supercell.com (108.157.52.19) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=electro host=id.supercell.com resolve+ping_wall=2021ms first_reply=
PING id.supercell.com (18.244.87.92) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=electro tcp443_supercell_wall=1008ms
screenshot: game-test-artifacts/game_electro_15s.png
--- exit-info (electro) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10175
        ApplicationExitInfo #0:
          timestamp=2026-12-29 14:57:52.037 pid=8547 realUid=10175 packageUid=10175 definingUid=10175 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
        ApplicationExitInfo #1:
          timestamp=2026-12-29 14:56:51.303 pid=8077 realUid=10175 packageUid=10175 definingUid=10175 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (electro) ---
12-29 14:57:51.998  8547  8547 E AndroidRuntime: FATAL EXCEPTION: main
12-29 14:57:51.998  8547  8547 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8547
12-29 14:57:51.998  8547  8547 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: library "libsupercell_brawlstars.so" not found
12-29 14:57:51.998  8547  8547 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-29 14:57:51.998  8547  8547 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-29 14:57:51.998  8547  8547 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1661)
12-29 14:57:51.998  8547  8547 E AndroidRuntime: 	at qo.R.b(Unknown Source:270)
12-29 14:57:51.998  8547  8547 E AndroidRuntime: 	at qo.R.c(Unknown Source:3)
12-29 14:57:51.998  8547  8547 E AndroidRuntime: 	at qo.R.b(Unknown Source:24)
12-29 14:57:51.998  8547  8547 E AndroidRuntime: 	at qo.R.a(Unknown Source:6)
12-29 14:57:51.998  8547  8547 E AndroidRuntime: 	at qo.R.<clinit>(Unknown Source:0)
12-29 14:57:51.998  8547  8547 E AndroidRuntime: 	at qo.R.a(Unknown Source:0)
12-29 14:57:51.998  8547  8547 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-29 14:57:51.998  8547  8547 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-29 14:57:51.998  8547  8547 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:273)
12-29 14:57:51.998  8547  8547 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:1039)
12-29 14:57:51.998  8547  8547 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1126)
12-29 14:57:51.998  8547  8547 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1374)
12-29 14:57:51.998  8547  8547 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3090)
--- brawlstars log tail (electro) ---
12-29 14:57:51.998  8547  8547 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8547
12-29 14:57:51.998  8547  8547 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: library "libsupercell_brawlstars.so" not found
12-29 14:57:52.037   513  1160 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 14:57:52.053   513   533 I ActivityManager: Showing crash dialog for package com.supercell.brawlstars u0
12-29 14:57:52.081   513   533 D CoreBackPreview: Window{ff0c118 u0 Application Error: com.supercell.brawlstars}: Setting back callback OnBackInvokedCallbackInfo{mCallback=android.window.WindowOnBackInvokedDispatcher$OnBackInvokedCallbackWrapper@d129b30, mPriority=0}
12-29 14:57:52.538   513   535 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{ec2f928 u0 com.supercell.brawlstars/.GameApp} t11 f}}
12-29 14:57:52.541   513   535 W ActivityTaskManager: Activity pause timeout for ActivityRecord{ec2f928 u0 com.supercell.brawlstars/.GameApp} t11 f}}
12-29 14:57:52.586   513   536 W InputManager-JNI: Input channel object '25b357d Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 14:58:02.006   513  2201 I ActivityManager: Process com.supercell.brawlstars (pid 8547) has died: cch CRE 
12-29 14:58:02.006   513   533 D CoreBackPreview: Window{ff0c118 u0 Application Error: com.supercell.brawlstars}: Setting back callback null
12-29 14:58:02.008   513  1160 W ActivityManager: Ignoring remove of inactive process: ProcessRecord{dde7641 0:com.supercell.brawlstars/u0a175}
12-29 14:58:02.009   513   533 W InputManager-JNI: Input channel object 'ff0c118 Application Error: com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
--- package abis (electro) ---
    codePath=/data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==
    primaryCpuAbi=null
    secondaryCpuAbi=null
screenshot: game-test-artifacts/stats_electro.png
GAME_RESULT preset=electro game_pid_alive=NO dns_queries_in_tun=0 dns_answers=0 fatal=1 top=    topResumedActivity=ActivityRecord{dc45acb u0 com.brawldns.app/.MainActivity} t9}
found [rid=buttonToggle] at 160 394 (scan try 1)
tap [rid=buttonToggle] at 160 394
screenshot: game-test-artifacts/connect_cloudflare_screen.png
found [desc_contains=preset_cloudflare] at 160 503 (scan try 2)
tap [desc_contains=preset_cloudflare] at 160 503
screenshot: game-test-artifacts/picked_cloudflare.png
found [rid=buttonToggle] at 160 357 (scan try 1)
tap [rid=buttonToggle] at 160 357
==> VPN connected with preset cloudflare
screenshot: game-test-artifacts/connected_cloudflare.png
NET label=cloudflare host=one.one.one.one resolve+ping_wall=2043ms first_reply=
PING one.one.one.one (1.1.1.1) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=cloudflare host=supercell.com resolve+ping_wall=2021ms first_reply=
PING supercell.com (3.161.225.13) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=cloudflare host=id.supercell.com resolve+ping_wall=2020ms first_reply=
PING id.supercell.com (52.222.205.81) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=cloudflare tcp443_supercell_wall=606ms
screenshot: game-test-artifacts/game_cloudflare_15s.png
--- exit-info (cloudflare) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10175
        ApplicationExitInfo #0:
          timestamp=2026-12-29 14:58:55.829 pid=9039 realUid=10175 packageUid=10175 definingUid=10175 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
        ApplicationExitInfo #1:
          timestamp=2026-12-29 14:57:52.037 pid=8547 realUid=10175 packageUid=10175 definingUid=10175 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
        ApplicationExitInfo #2:
          timestamp=2026-12-29 14:56:51.303 pid=8077 realUid=10175 packageUid=10175 definingUid=10175 user=0
          process=com.supercell.brawlstars reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0
          importance=100 pss=0.00 rss=0.00 description=crash state=empty trace=null
--- AndroidRuntime tail (cloudflare) ---
12-29 14:58:55.827  9039  9039 E AndroidRuntime: FATAL EXCEPTION: main
12-29 14:58:55.827  9039  9039 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9039
12-29 14:58:55.827  9039  9039 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: library "libsupercell_brawlstars.so" not found
12-29 14:58:55.827  9039  9039 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-29 14:58:55.827  9039  9039 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-29 14:58:55.827  9039  9039 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1661)
12-29 14:58:55.827  9039  9039 E AndroidRuntime: 	at qo.R.b(Unknown Source:270)
12-29 14:58:55.827  9039  9039 E AndroidRuntime: 	at qo.R.c(Unknown Source:3)
12-29 14:58:55.827  9039  9039 E AndroidRuntime: 	at qo.R.b(Unknown Source:24)
12-29 14:58:55.827  9039  9039 E AndroidRuntime: 	at qo.R.a(Unknown Source:6)
12-29 14:58:55.827  9039  9039 E AndroidRuntime: 	at qo.R.<clinit>(Unknown Source:0)
12-29 14:58:55.827  9039  9039 E AndroidRuntime: 	at qo.R.a(Unknown Source:0)
12-29 14:58:55.827  9039  9039 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-29 14:58:55.827  9039  9039 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-29 14:58:55.827  9039  9039 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:273)
12-29 14:58:55.827  9039  9039 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:1039)
12-29 14:58:55.827  9039  9039 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1126)
12-29 14:58:55.827  9039  9039 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1374)
12-29 14:58:55.827  9039  9039 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3090)
--- brawlstars log tail (cloudflare) ---
12-29 14:58:55.821  9039  9039 W cell.brawlstars: Entry not found
12-29 14:58:55.821  9039  9039 W ziparchive: Unable to open '/data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==/split_googleplay_asset_pack.dm': No such file or directory
12-29 14:58:55.823  9039  9039 W ziparchive: Unable to open '/data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==/split_googleplay_asset_pack.dm': No such file or directory
12-29 14:58:55.824  9039  9039 W cell.brawlstars: Entry not found
12-29 14:58:55.825  9039  9039 D nativeloader: Configuring classloader-namespace for other apk /data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==/base.apk:/data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==/split_config.en.apk:/data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==/split_config.mdpi.apk:/data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==/split_googleplay_asset_pack.apk. target_sdk_version=33, uses_libraries=, library_path=/data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==/lib/x86_64, permitted_path=/data:/mnt/expand:/data/user/0/com.supercell.brawlstars
12-29 14:58:55.827  9039  9039 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9039
12-29 14:58:55.827  9039  9039 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: library "libsupercell_brawlstars.so" not found
12-29 14:58:55.829   513   809 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 14:58:55.862   513   877 I ActivityManager: Process com.supercell.brawlstars (pid 9039) has died: fg  TOP 
12-29 14:58:55.892   513   877 D CoreBackPreview: Window{9e96bd5 u0 Splash Screen com.supercell.brawlstars EXITING}: Setting back callback null
12-29 14:58:55.892   513   809 W InputManager-JNI: Input channel object '9e96bd5 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 14:58:56.330   513   535 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{eff83de u0 com.supercell.brawlstars/.GameApp} t-1 f}}
--- package abis (cloudflare) ---
    codePath=/data/app/~~5fIx7YhvEtMZaRVA5ltRgg==/com.supercell.brawlstars-R59_1QZ5dlORI_-cjCdifw==
    primaryCpuAbi=null
    secondaryCpuAbi=null
screenshot: game-test-artifacts/stats_cloudflare.png
GAME_RESULT preset=cloudflare game_pid_alive=NO dns_queries_in_tun=4 dns_answers=4 fatal=1 top=    topResumedActivity=ActivityRecord{dc45acb u0 com.brawldns.app/.MainActivity} t9}
found [rid=buttonToggle] at 160 357 (scan try 1)
tap [rid=buttonToggle] at 160 357
==> GAME_TEST_RESULT abi_set=x86_64 | preset=shecan game_pid_alive=NO dns_queries_in_tun=2 dns_answers=2 fatal=1 top=    topResumedActivity=ActivityRecord{dc45acb u0 com.brawldns.app/.MainActivity} t9} | preset=electro game_pid_alive=NO dns_queries_in_tun=0 dns_answers=0 fatal=1 top=    topResumedActivity=ActivityRecord{dc45acb u0 com.brawldns.app/.MainActivity} t9} | preset=cloudflare game_pid_alive=NO dns_queries_in_tun=4 dns_answers=4 fatal=1 top=    topResumedActivity=ActivityRecord{dc45acb u0 com.brawldns.app/.MainActivity} t9}
GAME_TEST_FAILED GAME_TEST_RESULT abi_set=x86_64 | preset=shecan game_pid_alive=NO dns_queries_in_tun=2 dns_answers=2 fatal=1 top=    topResumedActivity=ActivityRecord{dc45acb u0 com.brawldns.app/.MainActivity} t9} | preset=electro game_pid_alive=NO dns_queries_in_tun=0 dns_answers=0 fatal=1 top=    topResumedActivity=ActivityRecord{dc45acb u0 com.brawldns.app/.MainActivity} t9} | preset=cloudflare game_pid_alive=NO dns_queries_in_tun=4 dns_answers=4 fatal=1 top=    topResumedActivity=ActivityRecord{dc45acb u0 com.brawldns.app/.MainActivity} t9}

---
## Run 52547281091 — 2026-12-29T15:17:53Z — sha bc61c3f
==> device: sdk_gphone64_x86_64 Android 12 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so
screen_size=320x640 SCREEN_H=640
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=11.0
emulator storage: /dev/block/dm-5 7.7G 246M 7.3G 4% /storage/emulated/0/Android/obb
==> installing game set from game-apks-arm64 (21 apk files)
com.supercell.brawlstars.apk
config.ar.apk
config.armeabi_v7a.apk
config.de.apk
config.en.apk
config.es.apk
config.fr.apk
config.hi.apk
config.in.apk
config.it.apk
config.ja.apk
config.ko.apk
config.my.apk
config.pt.apk
config.ru.apk
config.th.apk
config.tr.apk
config.tvdpi.apk
config.vi.apk
config.zh.apk
icon.png
install_time_asset_pack.apk
manifest.json
signer com.supercell.brawlstars.apk: 
signer config.ar.apk: 
signer config.armeabi_v7a.apk: 
signer config.de.apk: 
signer config.en.apk: 
signer config.es.apk: 
signer config.fr.apk: 
signer config.hi.apk: 
signer config.in.apk: 
signer config.it.apk: 
signer config.ja.apk: 
signer config.ko.apk: 
signer config.my.apk: 
signer config.pt.apk: 
signer config.ru.apk: 
signer config.th.apk: 
signer config.tr.apk: 
signer config.tvdpi.apk: 
signer config.vi.apk: 
signer config.zh.apk: 
signer install_time_asset_pack.apk: 
install-multiple game-apks-arm64 -> adb: failed to finalize session
Failure [INSTALL_FAILED_NO_MATCHING_ABIS: Failed to extract native libraries, res=-113]
install-filtered game-apks-arm64 -> Success
==> game install set used: arm64-v8a
game version:     versionName=70.888
game paths: package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/base.apk package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/split_config.ar.apk package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/split_config.de.apk package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/split_config.en.apk package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/split_config.es.apk package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/split_config.fr.apk package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/split_config.hi.apk package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/split_config.in.apk package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/split_config.it.apk package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/split_config.ja.apk package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/split_config.ko.apk package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/split_config.my.apk package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/split_config.pt.apk package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/split_config.ru.apk package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/split_config.th.apk package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/split_config.tr.apk package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/split_config.tvdpi.apk package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/split_config.vi.apk package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/split_config.zh.apk package:/data/app/~~2ODV1iQ6oOXkFq8cCuaKnw==/com.supercell.brawlstars--bq7XjEzC3vhBWCMbcHY8A==/split_install_time_asset_pack.apk 
NOT_FOUND [rid=switchAutoBest] after top-down scan
autoBest switch not found in scan (continuing)
NET label=baseline host=one.one.one.one resolve+ping_wall=2030ms first_reply=
PING one.one.one.one (1.1.1.1) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline host=supercell.com resolve+ping_wall=2079ms first_reply=
PING supercell.com (3.170.185.64) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline host=id.supercell.com resolve+ping_wall=2127ms first_reply=
PING id.supercell.com (13.249.141.98) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline tcp443_supercell_wall=606ms trial=1
NET label=baseline tcp443_supercell_wall=8507ms trial=2
NET label=baseline tcp443_supercell_wall=540ms trial=3
screenshot: game-test-artifacts/connect_shecan_screen.png
NOT_FOUND [desc_contains=preset_shecan] after top-down scan
GAME_TEST_FAILED preset card preset_shecan not found

---
## Run 52550759994 — 2026-12-29T15:50:26Z — sha 70dccbb
==> device: sdk_gphone64_x86_64 Android 12 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so
screen_size=320x640 SCREEN_H=640
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=11.0
emulator storage: /dev/block/dm-5 7.7G 262M 7.3G 4% /storage/emulated/0/Android/obb
==> installing game set from game-apks-arm64 (21 apk files)
com.supercell.brawlstars.apk
config.ar.apk
config.armeabi_v7a.apk
config.de.apk
config.en.apk
config.es.apk
config.fr.apk
config.hi.apk
config.in.apk
config.it.apk
config.ja.apk
config.ko.apk
config.my.apk
config.pt.apk
config.ru.apk
config.th.apk
config.tr.apk
config.tvdpi.apk
config.vi.apk
config.zh.apk
icon.png
install_time_asset_pack.apk
manifest.json
signer com.supercell.brawlstars.apk: 
signer config.ar.apk: 
signer config.armeabi_v7a.apk: 
signer config.de.apk: 
signer config.en.apk: 
signer config.es.apk: 
signer config.fr.apk: 
signer config.hi.apk: 
signer config.in.apk: 
signer config.it.apk: 
signer config.ja.apk: 
signer config.ko.apk: 
signer config.my.apk: 
signer config.pt.apk: 
signer config.ru.apk: 
signer config.th.apk: 
signer config.tr.apk: 
signer config.tvdpi.apk: 
signer config.vi.apk: 
signer config.zh.apk: 
signer install_time_asset_pack.apk: 
install-multiple game-apks-arm64 -> adb: failed to finalize session
Failure [INSTALL_FAILED_NO_MATCHING_ABIS: Failed to extract native libraries, res=-113]
install-filtered game-apks-arm64 -> Success
==> game install set used: arm64-v8a
game version:     versionName=70.888
game paths: package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/base.apk package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/split_config.ar.apk package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/split_config.de.apk package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/split_config.en.apk package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/split_config.es.apk package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/split_config.fr.apk package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/split_config.hi.apk package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/split_config.in.apk package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/split_config.it.apk package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/split_config.ja.apk package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/split_config.ko.apk package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/split_config.my.apk package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/split_config.pt.apk package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/split_config.ru.apk package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/split_config.th.apk package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/split_config.tr.apk package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/split_config.tvdpi.apk package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/split_config.vi.apk package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/split_config.zh.apk package:/data/app/~~svUUJWE7eUcuMXiSxXsM2Q==/com.supercell.brawlstars-QbEwqRld9XCJSNutOfnF6A==/split_install_time_asset_pack.apk 
NOT_FOUND [rid=switchAutoBest] after top-down scan
autoBest switch not found in scan (continuing)
NET label=baseline host=one.one.one.one resolve+ping_wall=2028ms first_reply=
PING one.one.one.one (1.0.0.1) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline host=supercell.com resolve+ping_wall=2064ms first_reply=
PING supercell.com (3.170.185.64) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline host=id.supercell.com resolve+ping_wall=2060ms first_reply=
PING id.supercell.com (13.249.141.97) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline tcp443_supercell_wall=6081ms trial=1
NET label=baseline tcp443_supercell_wall=6242ms trial=2
NET label=baseline tcp443_supercell_wall=8320ms trial=3
screenshot: game-test-artifacts/connect_shecan_screen.png
NOT_FOUND [desc_contains=preset_shecan] after top-down scan
GAME_TEST_FAILED preset card preset_shecan not found

---
## Run 52556809703 — 2026-12-29T16:12:56Z — sha 17e53cc
==> device: sdk_gphone64_x86_64 Android 12 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so
screen_size=320x640 SCREEN_H=640
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=11.0
emulator storage: /dev/block/dm-5 7.7G 260M 7.3G 4% /storage/emulated/0/Android/obb
==> installing game set from game-apks-arm64 (21 apk files)
com.supercell.brawlstars.apk
config.ar.apk
config.armeabi_v7a.apk
config.de.apk
config.en.apk
config.es.apk
config.fr.apk
config.hi.apk
config.in.apk
config.it.apk
config.ja.apk
config.ko.apk
config.my.apk
config.pt.apk
config.ru.apk
config.th.apk
config.tr.apk
config.tvdpi.apk
config.vi.apk
config.zh.apk
icon.png
install_time_asset_pack.apk
manifest.json
signer com.supercell.brawlstars.apk: 
signer config.ar.apk: 
signer config.armeabi_v7a.apk: 
signer config.de.apk: 
signer config.en.apk: 
signer config.es.apk: 
signer config.fr.apk: 
signer config.hi.apk: 
signer config.in.apk: 
signer config.it.apk: 
signer config.ja.apk: 
signer config.ko.apk: 
signer config.my.apk: 
signer config.pt.apk: 
signer config.ru.apk: 
signer config.th.apk: 
signer config.tr.apk: 
signer config.tvdpi.apk: 
signer config.vi.apk: 
signer config.zh.apk: 
signer install_time_asset_pack.apk: 
install-multiple game-apks-arm64 -> adb: failed to finalize session
Failure [INSTALL_FAILED_NO_MATCHING_ABIS: Failed to extract native libraries, res=-113]
install-filtered game-apks-arm64 -> Success
==> game install set used: arm64-v8a
game version:     versionName=70.888
game paths: package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/base.apk package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/split_config.ar.apk package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/split_config.de.apk package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/split_config.en.apk package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/split_config.es.apk package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/split_config.fr.apk package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/split_config.hi.apk package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/split_config.in.apk package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/split_config.it.apk package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/split_config.ja.apk package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/split_config.ko.apk package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/split_config.my.apk package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/split_config.pt.apk package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/split_config.ru.apk package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/split_config.th.apk package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/split_config.tr.apk package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/split_config.tvdpi.apk package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/split_config.vi.apk package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/split_config.zh.apk package:/data/app/~~oaUr0e0GICdcm0gfumiqXQ==/com.supercell.brawlstars-lBbR06GAfZzLe1WrVBIpfA==/split_install_time_asset_pack.apk 
open_app visible=yes pidof=6226
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
NOT_FOUND [rid=switchAutoBest] after top-down scan
--- scan failure diagnostics [rid=switchAutoBest] ---
last dump file head:

pidof app: 6226
recent brawldns/fatal log lines:
12-29 16:03:36.616  1846  2012 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:03:36.616  1846  2012 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:03:36.908  1846  2045 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:03:36.909  1846  2045 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:03:36.909  1846  2045 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:03:36.909  1846  2045 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:03:37.081  1846  2030 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:03:37.082  1846  2030 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:03:37.083  1846  2030 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:03:37.083  1846  2030 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:03:37.206  1846  2012 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:03:37.206  1846  2012 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:03:37.206  1846  2012 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:03:37.207  1846  2012 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:03:37.447  5594  6879 W NetworkScheduler: java.lang.IllegalArgumentException: Only the following extra parameter types are supported: Integer, Long, Double, String, Boolean, and nested Bundles with the same restrictions.
12-29 16:03:52.410  7306  7402 E AssistantConnector: java.lang.IllegalStateException: Failed to query to AGSA.
12-29 16:03:52.769  1846  2092 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:04:20.831  1846  2092 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:05:01.911  1846  2093 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:05:27.951  1846  2093 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
autoBest switch not found in scan (continuing)
NET label=baseline host=one.one.one.one resolve+ping_wall=2034ms first_reply=
PING one.one.one.one (1.0.0.1) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline host=supercell.com resolve+ping_wall=2033ms first_reply=
PING supercell.com (3.170.3.38) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline host=id.supercell.com resolve+ping_wall=2051ms first_reply=
PING id.supercell.com (13.226.238.95) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline tcp443_supercell_wall=8962ms trial=1
NET label=baseline tcp443_supercell_wall=7689ms trial=2
NET label=baseline tcp443_supercell_wall=538ms trial=3
open_app visible=yes pidof=6226
screenshot: game-test-artifacts/connect_shecan_screen.png
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
ERROR: could not get idle state.
NOT_FOUND [desc_contains=preset_shecan] after top-down scan
--- scan failure diagnostics [desc_contains=preset_shecan] ---
last dump file head:

pidof app: 6226
recent brawldns/fatal log lines:
12-29 16:08:00.132  5594  6145 W GLSUser : [AppCertManager] Exception while requesting key: 
12-29 16:08:00.132  5594  6145 W GLSUser : java.io.IOException: Invalid device key response.
12-29 16:08:02.246   549  8004 I PackageDexOptimizer: Running dexopt (dexoptNeeded=1) on: /data/app/~~9v2cXjCzmkqDfvm0v4P3yQ==/com.brawldns.app-3dYjSwPbxt8QtRmx_Sq2ug==/base.apk pkg=com.brawldns.app isa=x86_64 dexoptFlags=boot_complete,debuggable,public,enable_hidden_api_checks targetFilter=extract oatDir=/data/app/~~9v2cXjCzmkqDfvm0v4P3yQ==/com.brawldns.app-3dYjSwPbxt8QtRmx_Sq2ug==/oat classLoaderContext=PCL[]{}
12-29 16:08:02.247   483   653 V installd: DexInv: --- BEGIN '/data/app/~~9v2cXjCzmkqDfvm0v4P3yQ==/com.brawldns.app-3dYjSwPbxt8QtRmx_Sq2ug==/base.apk' ---
12-29 16:08:02.247   483   653 V installd: Running /apex/com.android.art/bin/dex2oat64 in=base.apk out=/data/app/~~9v2cXjCzmkqDfvm0v4P3yQ==/com.brawldns.app-3dYjSwPbxt8QtRmx_Sq2ug==/oat/x86_64/base.odex
12-29 16:08:02.259  8041  8041 W dex2oat64: /apex/com.android.art/bin/dex2oat64 --zip-fd=8 --zip-location=base.apk --oat-fd=9 --oat-location=/data/app/~~9v2cXjCzmkqDfvm0v4P3yQ==/com.brawldns.app-3dYjSwPbxt8QtRmx_Sq2ug==/oat/x86_64/base.odex --input-vdex-fd=-1 --output-vdex-fd=10 --swap-fd=11 --classpath-dir=/data/app/~~9v2cXjCzmkqDfvm0v4P3yQ==/com.brawldns.app-3dYjSwPbxt8QtRmx_Sq2ug== --class-loader-context=PCL[]{} --compact-dex-level=none --instruction-set=x86_64 --instruction-set-features=default --instruction-set-variant=x86_64 --compiler-filter=extract --compilation-reason=post-boot --max-image-block-size=524288 --resolve-startup-const-strings=true --debuggable --generate-mini-debug-info --runtime-arg -Xtarget-sdk-version:34 --runtime-arg -Xhidden-api-policy:enabled --runtime-arg -Xms64m --runtime-arg -Xmx512m
12-29 16:08:02.259  8041  8041 I dex2oat64: /apex/com.android.art/bin/dex2oat64 --input-vdex-fd=-1 --output-vdex-fd=10 --classpath-dir=/data/app/~~9v2cXjCzmkqDfvm0v4P3yQ==/com.brawldns.app-3dYjSwPbxt8QtRmx_Sq2ug== --class-loader-context=PCL[]{} --compact-dex-level=none --compiler-filter=extract --compilation-reason=post-boot --max-image-block-size=524288 --resolve-startup-const-strings=true --debuggable --generate-mini-debug-info
12-29 16:08:02.389   483   653 V installd: DexInv: --- END '/data/app/~~9v2cXjCzmkqDfvm0v4P3yQ==/com.brawldns.app-3dYjSwPbxt8QtRmx_Sq2ug==/base.apk' (success) ---
12-29 16:08:03.083   549  8004 I BackgroundDexOptService: Pinning optimized code {android, com.brawldns.app}
12-29 16:08:16.283  7911  7946 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:08:42.332  7911  7944 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:09:10.393  7911  7946 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:09:38.437  7911  7944 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:10:04.490  7911  7946 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:10:32.539  7911  7944 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:11:00.585  7911  7944 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:11:26.624  7911  7946 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:11:54.675  7911  7944 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:12:22.753  7911  7944 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
12-29 16:12:48.772  7911  7944 W CorpusConfigHelper: android.util.MalformedJsonException: Use JsonReader.setLenient(true) to accept malformed JSON at line 123 column 2
GAME_TEST_FAILED preset card preset_shecan not found

---
## Run 52561194318 — 2026-12-29T16:26:16Z — sha 1cb1dbf
==> device: sdk_gphone64_x86_64 Android 12 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so
screen_size=320x640 SCREEN_H=640
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=11.0
emulator storage: /dev/block/dm-5 7.7G 264M 7.3G 4% /storage/emulated/0/Android/obb
==> installing game set from game-apks-arm64 (21 apk files)
com.supercell.brawlstars.apk
config.ar.apk
config.armeabi_v7a.apk
config.de.apk
config.en.apk
config.es.apk
config.fr.apk
config.hi.apk
config.in.apk
config.it.apk
config.ja.apk
config.ko.apk
config.my.apk
config.pt.apk
config.ru.apk
config.th.apk
config.tr.apk
config.tvdpi.apk
config.vi.apk
config.zh.apk
icon.png
install_time_asset_pack.apk
manifest.json
signer com.supercell.brawlstars.apk: 
signer config.ar.apk: 
signer config.armeabi_v7a.apk: 
signer config.de.apk: 
signer config.en.apk: 
signer config.es.apk: 
signer config.fr.apk: 
signer config.hi.apk: 
signer config.in.apk: 
signer config.it.apk: 
signer config.ja.apk: 
signer config.ko.apk: 
signer config.my.apk: 
signer config.pt.apk: 
signer config.ru.apk: 
signer config.th.apk: 
signer config.tr.apk: 
signer config.tvdpi.apk: 
signer config.vi.apk: 
signer config.zh.apk: 
signer install_time_asset_pack.apk: 
install-multiple game-apks-arm64 -> adb: failed to finalize session
Failure [INSTALL_FAILED_NO_MATCHING_ABIS: Failed to extract native libraries, res=-113]
install-filtered game-apks-arm64 -> Success
==> game install set used: arm64-v8a
game version:     versionName=70.888
game paths: package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/base.apk package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/split_config.ar.apk package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/split_config.de.apk package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/split_config.en.apk package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/split_config.es.apk package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/split_config.fr.apk package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/split_config.hi.apk package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/split_config.in.apk package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/split_config.it.apk package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/split_config.ja.apk package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/split_config.ko.apk package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/split_config.my.apk package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/split_config.pt.apk package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/split_config.ru.apk package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/split_config.th.apk package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/split_config.tr.apk package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/split_config.tvdpi.apk package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/split_config.vi.apk package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/split_config.zh.apk package:/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==/split_install_time_asset_pack.apk 
preset control: GameTestActivity (debug-only); auto-best/failover disabled per connect
NET label=baseline host=one.one.one.one resolve+ping_wall=2071ms first_reply=
PING one.one.one.one (1.0.0.1) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline host=supercell.com resolve+ping_wall=2073ms first_reply=
PING supercell.com (13.249.52.95) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline host=id.supercell.com resolve+ping_wall=2122ms first_reply=
PING id.supercell.com (13.249.52.38) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline tcp443_supercell_wall=7888ms trial=1
NET label=baseline tcp443_supercell_wall=7040ms trial=2
NET label=baseline tcp443_supercell_wall=558ms trial=3
screenshot: game-test-artifacts/connect_shecan_screen.png
consent OK tapped at 259,454
==> VPN connected with preset shecan
screenshot: game-test-artifacts/connected_shecan.png
NET label=shecan host=one.one.one.one resolve+ping_wall=2225ms first_reply=
PING one.one.one.one (10.10.34.36) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=shecan host=supercell.com resolve+ping_wall=2035ms first_reply=
PING supercell.com (18.66.122.32) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=shecan host=id.supercell.com resolve+ping_wall=2035ms first_reply=
PING id.supercell.com (65.9.9.77) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=shecan tcp443_supercell_wall=10270ms trial=1
NET label=shecan tcp443_supercell_wall=5776ms trial=2
NET label=shecan tcp443_supercell_wall=5622ms trial=3
screenshot: game-test-artifacts/game_shecan_15s.png
--- exit-info (shecan) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10146
        ApplicationExitInfo #0:
          timestamp=2026-12-29 16:24:29.732
          pid=7193
          realUid=10146
          packageUid=10146
          definingUid=10146
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=0.00
          rss=0.00
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (shecan) ---
12-29 16:24:29.730  7193  7193 E AndroidRuntime: FATAL EXCEPTION: main
12-29 16:24:29.730  7193  7193 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7193
12-29 16:24:29.730  7193  7193 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: library "libsupercell_brawlstars.so" not found
12-29 16:24:29.730  7193  7193 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-29 16:24:29.730  7193  7193 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-29 16:24:29.730  7193  7193 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1656)
12-29 16:24:29.730  7193  7193 E AndroidRuntime: 	at tlb.A.a(Unknown Source:2)
12-29 16:24:29.730  7193  7193 E AndroidRuntime: 	at tlb.A.b(Unknown Source:3)
12-29 16:24:29.730  7193  7193 E AndroidRuntime: 	at tlb.A.a(Unknown Source:29)
12-29 16:24:29.730  7193  7193 E AndroidRuntime: 	at tlb.A.d(Unknown Source:10)
12-29 16:24:29.730  7193  7193 E AndroidRuntime: 	at tlb.A.<clinit>(Unknown Source:2)
12-29 16:24:29.730  7193  7193 E AndroidRuntime: 	at tlb.A.d(Unknown Source:0)
12-29 16:24:29.730  7193  7193 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-29 16:24:29.730  7193  7193 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-29 16:24:29.730  7193  7193 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:262)
12-29 16:24:29.730  7193  7193 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:975)
12-29 16:24:29.730  7193  7193 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1062)
12-29 16:24:29.730  7193  7193 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1310)
12-29 16:24:29.730  7193  7193 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3012)
--- brawlstars log tail (shecan) ---
12-29 16:24:29.588   551  1979 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 16:24:29.613   831   893 D StartingSurfaceDrawer: addSplashScreen com.supercell.brawlstars theme=7f120256 task=14 suggestType=3
12-29 16:24:29.648   551   610 I ActivityManager: Start proc 7193:com.supercell.brawlstars/u0a146 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 16:24:29.730  7193  7193 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7193
12-29 16:24:29.730  7193  7193 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: library "libsupercell_brawlstars.so" not found
12-29 16:24:29.737   551   593 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:24:29.782   551  2496 I ActivityManager: Process com.supercell.brawlstars (pid 7193) has died: fg  TOP 
12-29 16:24:29.785   551  2496 W InputManager-JNI: Input channel object 'd382fc2 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:24:30.239   551   601 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{ba3425b u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- package abis (shecan) ---
    codePath=/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==
    primaryCpuAbi=null
    secondaryCpuAbi=null
open_app visible=yes pidof=7012
screenshot: game-test-artifacts/stats_shecan.png
GAME_RESULT preset=shecan game_pid_alive=NO first_alive_at= dns_queries_in_tun=4 dns_answers=3 fatal=1 top=
screenshot: game-test-artifacts/connect_electro_screen.png
==> VPN connected with preset electro
screenshot: game-test-artifacts/connected_electro.png
NET label=electro host=one.one.one.one resolve+ping_wall=2220ms first_reply=
PING one.one.one.one (10.10.34.36) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=electro host=supercell.com resolve+ping_wall=2039ms first_reply=
PING supercell.com (108.157.52.16) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=electro host=id.supercell.com resolve+ping_wall=2039ms first_reply=
PING id.supercell.com (65.9.9.87) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=electro tcp443_supercell_wall=989ms trial=1
NET label=electro tcp443_supercell_wall=680ms trial=2
NET label=electro tcp443_supercell_wall=10314ms trial=3
screenshot: game-test-artifacts/game_electro_15s.png
--- exit-info (electro) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10146
        ApplicationExitInfo #0:
          timestamp=2026-12-29 16:25:09.054
          pid=7444
          realUid=10146
          packageUid=10146
          definingUid=10146
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=0.00
          rss=0.00
          description=crash
          state=empty
          trace=null
        ApplicationExitInfo #1:
          timestamp=2026-12-29 16:24:29.732
          pid=7193
          realUid=10146
          packageUid=10146
          definingUid=10146
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
--- AndroidRuntime tail (electro) ---
12-29 16:25:09.046  7444  7444 E AndroidRuntime: FATAL EXCEPTION: main
12-29 16:25:09.046  7444  7444 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7444
12-29 16:25:09.046  7444  7444 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: library "libsupercell_brawlstars.so" not found
12-29 16:25:09.046  7444  7444 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-29 16:25:09.046  7444  7444 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-29 16:25:09.046  7444  7444 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1656)
12-29 16:25:09.046  7444  7444 E AndroidRuntime: 	at tlb.A.a(Unknown Source:2)
12-29 16:25:09.046  7444  7444 E AndroidRuntime: 	at tlb.A.b(Unknown Source:3)
12-29 16:25:09.046  7444  7444 E AndroidRuntime: 	at tlb.A.a(Unknown Source:29)
12-29 16:25:09.046  7444  7444 E AndroidRuntime: 	at tlb.A.d(Unknown Source:10)
12-29 16:25:09.046  7444  7444 E AndroidRuntime: 	at tlb.A.<clinit>(Unknown Source:2)
12-29 16:25:09.046  7444  7444 E AndroidRuntime: 	at tlb.A.d(Unknown Source:0)
12-29 16:25:09.046  7444  7444 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-29 16:25:09.046  7444  7444 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-29 16:25:09.046  7444  7444 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:262)
12-29 16:25:09.046  7444  7444 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:975)
12-29 16:25:09.046  7444  7444 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1062)
12-29 16:25:09.046  7444  7444 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1310)
12-29 16:25:09.046  7444  7444 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3012)
--- brawlstars log tail (electro) ---
12-29 16:25:08.927   831   893 D StartingSurfaceDrawer: addSplashScreen com.supercell.brawlstars theme=7f120256 task=16 suggestType=3
12-29 16:25:08.942   551   610 I ActivityManager: Start proc 7444:com.supercell.brawlstars/u0a146 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 16:25:09.046  7444  7444 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7444
12-29 16:25:09.046  7444  7444 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: library "libsupercell_brawlstars.so" not found
12-29 16:25:09.059   551   594 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:25:09.559   551   601 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{2d8b2c4 u0 com.supercell.brawlstars/.GameApp t16 f}}
12-29 16:25:09.568   551   601 W ActivityTaskManager: Activity pause timeout for ActivityRecord{2d8b2c4 u0 com.supercell.brawlstars/.GameApp t16 f}}
12-29 16:25:09.621   551  2498 W InputManager-JNI: Input channel object '7367c73 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:25:19.345   551  1962 I ActivityManager: Process com.supercell.brawlstars (pid 7444) has died: cch CRE 
12-29 16:25:19.347   551   594 W WindowManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:25:19.349   551   594 W ActivityManager: Ignoring remove of inactive process: ProcessRecord{45405ad 0:com.supercell.brawlstars/u0a146}
12-29 16:25:19.351   551   599 W InputManager-JNI: Input channel object 'ddaff1c Application Error: com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
--- package abis (electro) ---
    codePath=/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==
    primaryCpuAbi=null
    secondaryCpuAbi=null
open_app visible=yes pidof=7012
screenshot: game-test-artifacts/stats_electro.png
GAME_RESULT preset=electro game_pid_alive=NO first_alive_at= dns_queries_in_tun=0 dns_answers=0 fatal=1 top=
screenshot: game-test-artifacts/connect_cloudflare_screen.png
==> VPN connected with preset cloudflare
screenshot: game-test-artifacts/connected_cloudflare.png
NET label=cloudflare host=one.one.one.one resolve+ping_wall=2050ms first_reply=
PING one.one.one.one (1.0.0.1) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=cloudflare host=supercell.com resolve+ping_wall=2038ms first_reply=
PING supercell.com (13.249.52.95) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=cloudflare host=id.supercell.com resolve+ping_wall=2039ms first_reply=
PING id.supercell.com (13.249.52.36) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=cloudflare tcp443_supercell_wall=9858ms trial=1
NET label=cloudflare tcp443_supercell_wall=569ms trial=2
NET label=cloudflare tcp443_supercell_wall=9641ms trial=3
screenshot: game-test-artifacts/game_cloudflare_15s.png
--- exit-info (cloudflare) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10146
        ApplicationExitInfo #0:
          timestamp=2026-12-29 16:25:55.160
          pid=7685
          realUid=10146
          packageUid=10146
          definingUid=10146
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=0.00
          rss=0.00
          description=crash
          state=empty
          trace=null
        ApplicationExitInfo #1:
          timestamp=2026-12-29 16:25:09.054
          pid=7444
          realUid=10146
          packageUid=10146
          definingUid=10146
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
--- AndroidRuntime tail (cloudflare) ---
12-29 16:25:55.154  7685  7685 E AndroidRuntime: FATAL EXCEPTION: main
12-29 16:25:55.154  7685  7685 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7685
12-29 16:25:55.154  7685  7685 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: library "libsupercell_brawlstars.so" not found
12-29 16:25:55.154  7685  7685 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-29 16:25:55.154  7685  7685 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-29 16:25:55.154  7685  7685 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1656)
12-29 16:25:55.154  7685  7685 E AndroidRuntime: 	at tlb.A.a(Unknown Source:2)
12-29 16:25:55.154  7685  7685 E AndroidRuntime: 	at tlb.A.b(Unknown Source:3)
12-29 16:25:55.154  7685  7685 E AndroidRuntime: 	at tlb.A.a(Unknown Source:29)
12-29 16:25:55.154  7685  7685 E AndroidRuntime: 	at tlb.A.d(Unknown Source:10)
12-29 16:25:55.154  7685  7685 E AndroidRuntime: 	at tlb.A.<clinit>(Unknown Source:2)
12-29 16:25:55.154  7685  7685 E AndroidRuntime: 	at tlb.A.d(Unknown Source:0)
12-29 16:25:55.154  7685  7685 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-29 16:25:55.154  7685  7685 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-29 16:25:55.154  7685  7685 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:262)
12-29 16:25:55.154  7685  7685 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:975)
12-29 16:25:55.154  7685  7685 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1062)
12-29 16:25:55.154  7685  7685 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1310)
12-29 16:25:55.154  7685  7685 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3012)
--- brawlstars log tail (cloudflare) ---
12-29 16:25:54.974   551   916 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 16:25:54.995   831   893 D StartingSurfaceDrawer: addSplashScreen com.supercell.brawlstars theme=7f120256 task=17 suggestType=3
12-29 16:25:55.015   551   610 I ActivityManager: Start proc 7685:com.supercell.brawlstars/u0a146 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 16:25:55.154  7685  7685 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7685
12-29 16:25:55.154  7685  7685 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: library "libsupercell_brawlstars.so" not found
12-29 16:25:55.160   551   594 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:25:55.198   551  2496 I ActivityManager: Process com.supercell.brawlstars (pid 7685) has died: fg  TOP 
12-29 16:25:55.217   551  2496 W InputManager-JNI: Input channel object '484221c Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:25:55.661   551   601 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{a87c469 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- package abis (cloudflare) ---
    codePath=/data/app/~~x2CrG4YCiwk_Hsrhs7jmiA==/com.supercell.brawlstars-x7Z9aDx2xXBNwBfjOZF3rw==
    primaryCpuAbi=null
    secondaryCpuAbi=null
open_app visible=yes pidof=7012
screenshot: game-test-artifacts/stats_cloudflare.png
GAME_RESULT preset=cloudflare game_pid_alive=NO first_alive_at= dns_queries_in_tun=0 dns_answers=0 fatal=1 top=
==> GAME_TEST_RESULT abi_set=arm64-v8a | preset=shecan game_pid_alive=NO first_alive_at= dns_queries_in_tun=4 dns_answers=3 fatal=1 top= | preset=electro game_pid_alive=NO first_alive_at= dns_queries_in_tun=0 dns_answers=0 fatal=1 top= | preset=cloudflare game_pid_alive=NO first_alive_at= dns_queries_in_tun=0 dns_answers=0 fatal=1 top=
GAME_TEST_FAILED GAME_TEST_RESULT abi_set=arm64-v8a | preset=shecan game_pid_alive=NO first_alive_at= dns_queries_in_tun=4 dns_answers=3 fatal=1 top= | preset=electro game_pid_alive=NO first_alive_at= dns_queries_in_tun=0 dns_answers=0 fatal=1 top= | preset=cloudflare game_pid_alive=NO first_alive_at= dns_queries_in_tun=0 dns_answers=0 fatal=1 top=

---
## Run 52563686099 — 2026-12-29T16:41:13Z — sha 58cabf2
==> device: sdk_gphone64_x86_64 Android 12 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so
screen_size=320x640 SCREEN_H=640
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=11.0
emulator storage: /dev/block/dm-5 7.7G 266M 7.3G 4% /storage/emulated/0/Android/obb
LIBS dir=game-apks-arm64 file=config.armeabi_v7a.apk arm64=0 arm32=15 x64=0 x86=0 sample=lib/armeabi-v7a/libsupercell_brawlstars.so
LIBS dir=game-apks-uni file=config.armeabi_v7a.apk arm64=0 arm32=15 x64=0 x86=0 sample=lib/armeabi-v7a/libsupercell_brawlstars.so
LIBS dir=game-apks-x64 file=config.arm64_v8a.apk arm64=13 arm32=0 x64=0 x86=0 sample=lib/arm64-v8a/libsupercell_brawlstars.so
==> zip scan: game-apks-x64 contains lib/arm64-v8a/*.so — installing that set
==> installing game set from game-apks-x64 (5 apk files)
com.supercell.brawlstars.apk
config.arm64_v8a.apk
config.en.apk
config.mdpi.apk
googleplay_asset_pack.apk
icon.png
manifest.json
signer com.supercell.brawlstars.apk: 
signer config.arm64_v8a.apk: 
signer config.en.apk: 
signer config.mdpi.apk: 
signer googleplay_asset_pack.apk: 
install-multiple game-apks-x64 -> Success
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
==> game install set used: arm64-v8a:game-apks-x64
game version:     versionName=56.250
game paths: package:/data/app/~~OUlWCOHIhPbhUBC_XTRC2g==/com.supercell.brawlstars-Cl5hdCXserwGT5Rd-sBcYg==/base.apk package:/data/app/~~OUlWCOHIhPbhUBC_XTRC2g==/com.supercell.brawlstars-Cl5hdCXserwGT5Rd-sBcYg==/split_config.arm64_v8a.apk package:/data/app/~~OUlWCOHIhPbhUBC_XTRC2g==/com.supercell.brawlstars-Cl5hdCXserwGT5Rd-sBcYg==/split_config.en.apk package:/data/app/~~OUlWCOHIhPbhUBC_XTRC2g==/com.supercell.brawlstars-Cl5hdCXserwGT5Rd-sBcYg==/split_config.mdpi.apk package:/data/app/~~OUlWCOHIhPbhUBC_XTRC2g==/com.supercell.brawlstars-Cl5hdCXserwGT5Rd-sBcYg==/split_googleplay_asset_pack.apk 
preset control: GameTestActivity (debug-only); auto-best/failover disabled per connect
NET label=baseline host=one.one.one.one resolve+ping_wall=2058ms first_reply=
PING one.one.one.one (1.1.1.1) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline host=supercell.com resolve+ping_wall=2094ms first_reply=
PING supercell.com (13.225.196.23) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline host=id.supercell.com resolve+ping_wall=2146ms first_reply=
PING id.supercell.com (18.239.6.95) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline tcp443_supercell_wall=8516ms trial=1
NET label=baseline tcp443_supercell_wall=9695ms trial=2
NET label=baseline tcp443_supercell_wall=534ms trial=3
screenshot: game-test-artifacts/connect_shecan_screen.png
consent OK tapped at 259,454
==> VPN connected with preset shecan
screenshot: game-test-artifacts/connected_shecan.png
NET label=shecan host=one.one.one.one resolve+ping_wall=2214ms first_reply=
PING one.one.one.one (10.10.34.36) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=shecan host=supercell.com resolve+ping_wall=2025ms first_reply=
PING supercell.com (108.157.52.41) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=shecan host=id.supercell.com resolve+ping_wall=2025ms first_reply=
PING id.supercell.com (99.84.152.75) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=shecan tcp443_supercell_wall=1019ms trial=1
NET label=shecan tcp443_supercell_wall=304ms trial=2
NET label=shecan tcp443_supercell_wall=9586ms trial=3
screenshot: game-test-artifacts/game_shecan_15s.png
--- exit-info (shecan) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10146
        ApplicationExitInfo #0:
          timestamp=2026-12-29 16:37:56.343
          pid=6389
          realUid=10146
          packageUid=10146
          definingUid=10146
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=32MB
          rss=113MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (shecan) ---
12-29 16:37:56.341  6389  6407 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 16:37:56.341  6389  6407 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6389
12-29 16:37:56.341  6389  6407 E AndroidRuntime: qo.G: !null
12-29 16:37:56.341  6389  6407 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 16:37:56.341  6389  6407 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 16:37:56.341  6389  6407 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 16:37:56.343   552  6545 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 16:37:56.344   552  2005 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:37:56.345   362  6156 D goldfish-address-space: claimShared: Ask to claim region [0x3fe49a000 0x3fe51a000]
12-29 16:37:56.351   552   600 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 16:37:56.351  6389  6407 I Process : Sending signal. PID: 6389 SIG: 9
12-29 16:37:56.352   552   600 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 16:37:56.361   552   884 I ActivityManager: Process com.supercell.brawlstars (pid 6389) has died: fg  TOP 
12-29 16:37:56.362   552   604 I libprocessgroup: Successfully killed process cgroup uid 10146 pid 6389 in 0ms
12-29 16:37:56.363   552   884 W InputManager-JNI: Input channel object '6a4beba Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:37:56.364   825   885 D StartingSurfaceDrawer: Task start finish, remove starting surface for task 14
12-29 16:37:56.364   825   885 V StartingSurfaceDrawer: Removing splash screen window for task: 14
12-29 16:37:56.368   552   884 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=14 attached=false
12-29 16:37:56.368   552   884 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=14 attached=false
--- brawlstars log tail (shecan) ---
12-29 16:37:46.044   552  2004 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 16:37:46.050   825   885 D StartingSurfaceDrawer: addSplashScreen com.supercell.brawlstars theme=1030007 task=14 suggestType=3
12-29 16:37:46.065   552   601 I ActivityManager: Start proc 6389:com.supercell.brawlstars/u0a146 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 16:37:46.525  6409  6409 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 6409 (cell.brawlstars), pid 6409 (cell.brawlstars)
12-29 16:37:46.762  6413  6413 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 16:37:46.762  6413  6413 F DEBUG   : pid: 6409, tid: 6409, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 16:37:56.341  6389  6407 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6389
12-29 16:37:56.344   552  2005 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:37:56.361   552   884 I ActivityManager: Process com.supercell.brawlstars (pid 6389) has died: fg  TOP 
12-29 16:37:56.363   552   884 W InputManager-JNI: Input channel object '6a4beba Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:37:56.846   552   591 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{9af5ae u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- package abis (shecan) ---
    codePath=/data/app/~~OUlWCOHIhPbhUBC_XTRC2g==/com.supercell.brawlstars-Cl5hdCXserwGT5Rd-sBcYg==
    primaryCpuAbi=arm64-v8a
    secondaryCpuAbi=null
open_app visible=yes pidof=6067
screenshot: game-test-artifacts/stats_shecan.png
GAME_RESULT preset=shecan game_pid_alive=NO first_alive_at= dns_queries_in_tun=4 dns_answers=4 fatal=1 top=
screenshot: game-test-artifacts/connect_electro_screen.png
==> VPN connected with preset electro
screenshot: game-test-artifacts/connected_electro.png
NET label=electro host=one.one.one.one resolve+ping_wall=2218ms first_reply=
PING one.one.one.one (10.10.34.36) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=electro host=supercell.com resolve+ping_wall=2024ms first_reply=
PING supercell.com (108.157.52.19) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=electro host=id.supercell.com resolve+ping_wall=2024ms first_reply=
PING id.supercell.com (65.9.9.77) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=electro tcp443_supercell_wall=956ms trial=1
NET label=electro tcp443_supercell_wall=9096ms trial=2
NET label=electro tcp443_supercell_wall=10315ms trial=3
screenshot: game-test-artifacts/game_electro_15s.png
screenshot: game-test-artifacts/game_electro_30s.png
screenshot: game-test-artifacts/game_electro_45s.png
screenshot: game-test-artifacts/game_electro_60s.png
screenshot: game-test-artifacts/game_electro_75s.png
--- exit-info (electro) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10146
        ApplicationExitInfo #0:
          timestamp=2026-12-29 16:38:53.879
          pid=6817
          realUid=10146
          packageUid=10146
          definingUid=10146
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=32MB
          rss=113MB
          description=crash
          state=empty
          trace=null
        ApplicationExitInfo #1:
          timestamp=2026-12-29 16:37:56.343
          pid=6389
          realUid=10146
          packageUid=10146
          definingUid=10146
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
--- AndroidRuntime tail (electro) ---
12-29 16:38:53.878  6817  6834 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 16:38:53.878  6817  6834 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6817
12-29 16:38:53.878  6817  6834 E AndroidRuntime: qo.G: !null
12-29 16:38:53.878  6817  6834 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 16:38:53.878  6817  6834 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 16:38:53.878  6817  6834 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 16:38:53.879   552  1895 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:38:53.879   552  6851 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 16:38:53.880   362  6156 D goldfish-address-space: claimShared: Ask to claim region [0x3ffa97000 0x3ffb17000]
12-29 16:38:53.893   552   600 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 16:38:53.893   552   600 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 16:38:53.896   552   589 D CompatibilityChangeReporter: Compat change id reported: 171228096; UID 1000; state: ENABLED
12-29 16:38:53.902   437   437 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 16:38:53.905   552   607 E libprocessgroup: AddTidToCgroup failed to write '6856'; fd=79: Invalid argument
12-29 16:38:53.907   552   607 E libprocessgroup: Failed to add task into cgroup
12-29 16:38:53.909   552   589 D CompatibilityChangeReporter: Compat change id reported: 168419799; UID 1000; state: DISABLED
12-29 16:38:53.913   552   592 D CompatibilityChangeReporter: Compat change id reported: 158002302; UID 1000; state: ENABLED
12-29 16:38:53.914   437   443 E HWComposer: getSupportedContentTypes: getSupportedContentTypes failed for display 4619827259835644672: Unsupported (8)
12-29 16:38:53.915   362  6156 D goldfish-address-space: claimShared: Ask to claim region [0x3ffb17000 0x3ffbc1000]
--- brawlstars log tail (electro) ---
12-29 16:38:43.627   552  1527 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 16:38:43.633   825   885 D StartingSurfaceDrawer: addSplashScreen com.supercell.brawlstars theme=1030007 task=16 suggestType=3
12-29 16:38:43.649   552   601 I ActivityManager: Start proc 6817:com.supercell.brawlstars/u0a146 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 16:38:44.209  6837  6837 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 6837 (cell.brawlstars), pid 6837 (cell.brawlstars)
12-29 16:38:44.314  6840  6840 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 16:38:44.314  6840  6840 F DEBUG   : pid: 6837, tid: 6837, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 16:38:53.878  6817  6834 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6817
12-29 16:38:53.879   552  1895 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:38:54.379   552   591 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{3f04efa u0 com.supercell.brawlstars/.GameApp t16 f}}
12-29 16:38:54.383   552   591 W ActivityTaskManager: Activity pause timeout for ActivityRecord{3f04efa u0 com.supercell.brawlstars/.GameApp t16 f}}
12-29 16:38:54.400   552   586 W InputManager-JNI: Input channel object 'f22df08 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:39:04.521   552   591 W ActivityTaskManager: Activity destroy timeout for ActivityRecord{3f04efa u0 com.supercell.brawlstars/.GameApp t16 f}}
--- package abis (electro) ---
    codePath=/data/app/~~OUlWCOHIhPbhUBC_XTRC2g==/com.supercell.brawlstars-Cl5hdCXserwGT5Rd-sBcYg==
    primaryCpuAbi=arm64-v8a
    secondaryCpuAbi=null
open_app visible=yes pidof=6067
screenshot: game-test-artifacts/stats_electro.png
GAME_RESULT preset=electro game_pid_alive=YES first_alive_at=15s dns_queries_in_tun=4 dns_answers=3 fatal=1 top=
screenshot: game-test-artifacts/connect_cloudflare_screen.png
==> VPN connected with preset cloudflare
screenshot: game-test-artifacts/connected_cloudflare.png
NET label=cloudflare host=one.one.one.one resolve+ping_wall=2037ms first_reply=
PING one.one.one.one (1.1.1.1) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=cloudflare host=supercell.com resolve+ping_wall=2026ms first_reply=
PING supercell.com (3.170.3.6) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=cloudflare host=id.supercell.com resolve+ping_wall=2026ms first_reply=
PING id.supercell.com (18.239.6.51) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=cloudflare tcp443_supercell_wall=6379ms trial=1
NET label=cloudflare tcp443_supercell_wall=8022ms trial=2
NET label=cloudflare tcp443_supercell_wall=8499ms trial=3
screenshot: game-test-artifacts/game_cloudflare_15s.png
--- exit-info (cloudflare) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10146
        ApplicationExitInfo #0:
          timestamp=2026-12-29 16:40:53.185
          pid=7141
          realUid=10146
          packageUid=10146
          definingUid=10146
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=32MB
          rss=113MB
          description=crash
          state=empty
          trace=null
        ApplicationExitInfo #1:
          timestamp=2026-12-29 16:40:11.188
          pid=6817
          realUid=10146
          packageUid=10146
          definingUid=10146
          user=0
          process=com.supercell.brawlstars
          reason=10 (USER REQUESTED)
--- AndroidRuntime tail (cloudflare) ---
12-29 16:40:53.184  7141  7162 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 16:40:53.184  7141  7162 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7141
12-29 16:40:53.184  7141  7162 E AndroidRuntime: qo.G: !null
12-29 16:40:53.184  7141  7162 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 16:40:53.184  7141  7162 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 16:40:53.184  7141  7162 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 16:40:53.185   552  2002 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:40:53.185   552  7190 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 16:40:53.187   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3ffea5000 0x3fff25000]
12-29 16:40:53.193   552   600 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 16:40:53.193   552   600 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 16:40:53.195  7141  7162 I Process : Sending signal. PID: 7141 SIG: 9
12-29 16:40:53.202   552  2356 I ActivityManager: Process com.supercell.brawlstars (pid 7141) has died: fg  TOP 
12-29 16:40:53.204   552   604 I libprocessgroup: Successfully killed process cgroup uid 10146 pid 7141 in 1ms
12-29 16:40:53.205   552  2356 W InputManager-JNI: Input channel object '175c8fd Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:40:53.205   825   885 D StartingSurfaceDrawer: Task start finish, remove starting surface for task 17
12-29 16:40:53.205   825   885 V StartingSurfaceDrawer: Removing splash screen window for task: 17
12-29 16:40:53.209   552  2356 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=17 attached=false
12-29 16:40:53.209   552  2356 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=17 attached=false
--- brawlstars log tail (cloudflare) ---
12-29 16:40:43.016   552  2002 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 16:40:43.022   825   885 D StartingSurfaceDrawer: addSplashScreen com.supercell.brawlstars theme=1030007 task=17 suggestType=3
12-29 16:40:43.034   552   601 I ActivityManager: Start proc 7141:com.supercell.brawlstars/u0a146 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 16:40:43.375  7164  7164 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 7164 (cell.brawlstars), pid 7164 (cell.brawlstars)
12-29 16:40:43.492  7167  7167 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 16:40:43.492  7167  7167 F DEBUG   : pid: 7164, tid: 7164, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 16:40:53.184  7141  7162 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7141
12-29 16:40:53.185   552  2002 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:40:53.202   552  2356 I ActivityManager: Process com.supercell.brawlstars (pid 7141) has died: fg  TOP 
12-29 16:40:53.205   552  2356 W InputManager-JNI: Input channel object '175c8fd Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:40:53.686   552   591 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{ffe4d66 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- package abis (cloudflare) ---
    codePath=/data/app/~~OUlWCOHIhPbhUBC_XTRC2g==/com.supercell.brawlstars-Cl5hdCXserwGT5Rd-sBcYg==
    primaryCpuAbi=arm64-v8a
    secondaryCpuAbi=null
open_app visible=yes pidof=6067
screenshot: game-test-artifacts/stats_cloudflare.png
GAME_RESULT preset=cloudflare game_pid_alive=NO first_alive_at= dns_queries_in_tun=2 dns_answers=2 fatal=1 top=
==> GAME_TEST_RESULT abi_set=arm64-v8a:game-apks-x64 | preset=shecan game_pid_alive=NO first_alive_at= dns_queries_in_tun=4 dns_answers=4 fatal=1 top= | preset=electro game_pid_alive=YES first_alive_at=15s dns_queries_in_tun=4 dns_answers=3 fatal=1 top= | preset=cloudflare game_pid_alive=NO first_alive_at= dns_queries_in_tun=2 dns_answers=2 fatal=1 top=

---
## Run 52566449600 — 2026-12-29T16:59:00Z — sha bdf6ef2
==> device: sdk_gphone64_x86_64 Android 12 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so
screen_size=320x640 SCREEN_H=640
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=11.0
emulator storage: /dev/block/dm-5 7.7G 247M 7.3G 4% /storage/emulated/0/Android/obb
LIBS dir=game-apks-arm64 file=config.armeabi_v7a.apk arm64=0 arm32=15 x64=0 x86=0 sample=lib/armeabi-v7a/libsupercell_brawlstars.so
ASSETPACK file=install_time_asset_pack.apk entries=36434 first=['AndroidManifest.xml', 'assets/badge/default.edges', 'assets/badge/default_diffuse.png', 'assets/badge/default_diffuse_back.png', 'assets/badge/default_diffuse_edge.png', 'assets/badge/default_glossiness.png', 'assets/badge/default_glossiness_back.png', 'assets/badge/default_glossiness_edge.png', 'assets/badge/default_normal.png', 'assets/badge/default_normal_back.png', 'assets/badge/default_normal_edge.png', 'assets/badge/default_specular.png']
LIBS dir=game-apks-uni file=config.armeabi_v7a.apk arm64=0 arm32=15 x64=0 x86=0 sample=lib/armeabi-v7a/libsupercell_brawlstars.so
ASSETPACK file=install_time_asset_pack.apk entries=36434 first=['AndroidManifest.xml', 'assets/badge/default.edges', 'assets/badge/default_diffuse.png', 'assets/badge/default_diffuse_back.png', 'assets/badge/default_diffuse_edge.png', 'assets/badge/default_glossiness.png', 'assets/badge/default_glossiness_back.png', 'assets/badge/default_glossiness_edge.png', 'assets/badge/default_normal.png', 'assets/badge/default_normal_back.png', 'assets/badge/default_normal_edge.png', 'assets/badge/default_specular.png']
LIBS dir=game-apks-x64 file=config.arm64_v8a.apk arm64=13 arm32=0 x64=0 x86=0 sample=lib/arm64-v8a/libsupercell_brawlstars.so
ASSETPACK file=googleplay_asset_pack.apk entries=3903 first=['AndroidManifest.xml', 'assets/music/brawl_candy_level_ingame_01.ogg', 'assets/music/brawl_cursed_pirate_menu_01.ogg', 'assets/music/brawl_dinobeach_ingame_01.ogg', 'assets/music/brawl_goal_02.ogg', 'assets/music/brawl_other_goal_01.ogg', 'assets/music/brawl_other_point_01.ogg', 'assets/music/brawl_panic_time_01.ogg', 'assets/music/brawl_score_point_01.ogg', 'assets/music/brawl_stars_menu_01.ogg', 'assets/music/brawl_xmas_flag_lose_01.ogg', 'assets/music/brawl_xmas_flag_win_01.ogg']
==> zip scan: game-apks-x64 contains lib/arm64-v8a/*.so — installing that set
==> installing game set from game-apks-x64 (5 apk files)
com.supercell.brawlstars.apk
config.arm64_v8a.apk
config.en.apk
config.mdpi.apk
googleplay_asset_pack.apk
icon.png
manifest.json
signer com.supercell.brawlstars.apk: 
signer config.arm64_v8a.apk: 
signer config.en.apk: 
signer config.mdpi.apk: 
signer googleplay_asset_pack.apk: 
install-multiple game-apks-x64 -> Success
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
==> game install set used: arm64-v8a:game-apks-x64
game version:     versionName=56.250
game paths: package:/data/app/~~QZK-ewDbAFHVUDL1RreX9Q==/com.supercell.brawlstars-uiSCxZWkymIOEuzNfRIWOQ==/base.apk package:/data/app/~~QZK-ewDbAFHVUDL1RreX9Q==/com.supercell.brawlstars-uiSCxZWkymIOEuzNfRIWOQ==/split_config.arm64_v8a.apk package:/data/app/~~QZK-ewDbAFHVUDL1RreX9Q==/com.supercell.brawlstars-uiSCxZWkymIOEuzNfRIWOQ==/split_config.en.apk package:/data/app/~~QZK-ewDbAFHVUDL1RreX9Q==/com.supercell.brawlstars-uiSCxZWkymIOEuzNfRIWOQ==/split_config.mdpi.apk package:/data/app/~~QZK-ewDbAFHVUDL1RreX9Q==/com.supercell.brawlstars-uiSCxZWkymIOEuzNfRIWOQ==/split_googleplay_asset_pack.apk 
preset control: GameTestActivity (debug-only); auto-best/failover disabled per connect
NET label=baseline host=one.one.one.one resolve+ping_wall=2067ms first_reply=
PING one.one.one.one (1.1.1.1) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline host=supercell.com resolve+ping_wall=2122ms first_reply=
PING supercell.com (3.170.185.39) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline host=id.supercell.com resolve+ping_wall=2136ms first_reply=
PING id.supercell.com (13.249.141.2) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline tcp443_supercell_wall=8469ms trial=1
NET label=baseline tcp443_supercell_wall=8048ms trial=2
NET label=baseline tcp443_supercell_wall=533ms trial=3
screenshot: game-test-artifacts/game_baseline_15s.png
--- exit-info (baseline) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10146
        ApplicationExitInfo #0:
          timestamp=2026-12-29 16:51:16.588
          pid=6250
          realUid=10146
          packageUid=10146
          definingUid=10146
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=32MB
          rss=107MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (baseline) ---
12-29 16:51:16.586  6250  6268 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 16:51:16.586  6250  6268 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6250
12-29 16:51:16.586  6250  6268 E AndroidRuntime: qo.G: !null
12-29 16:51:16.586  6250  6268 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 16:51:16.586  6250  6268 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 16:51:16.586  6250  6268 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 16:51:16.588   557  6294 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 16:51:16.590   557  1759 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:51:16.592   435   671 D PermissionCache: checking android.permission.READ_FRAME_BUFFER for uid=1000 => granted (136 us)
12-29 16:51:16.593   362   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fdb58000 0x3fdbd8000]
12-29 16:51:16.648   557   606 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 16:51:16.648   557   606 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 16:51:16.648  6250  6268 I Process : Sending signal. PID: 6250 SIG: 9
12-29 16:51:16.649   557  6295 D HostConnection: createUnique: call
12-29 16:51:16.650   557  6295 D HostConnection: HostConnection::get() New Host Connection established 0x74eb3a559790, tid 6295
12-29 16:51:16.652   557  6295 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 16:51:16.653   557  6295 W OpenGLRenderer: Failed to initialize 101010-2 format, error = EGL_SUCCESS
12-29 16:51:16.654   557  6295 D EGL_emulation: eglCreateContext: 0x74eb3a58ff10: maj 3 min 0 rcv 3
12-29 16:51:16.655   557  6295 D EGL_emulation: eglMakeCurrent: 0x74eb3a58ff10: ver 3 0 (tinfo 0x74ed4ec03100) (first time)
--- brawlstars log tail (baseline) ---
12-29 16:51:06.280   557  2162 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 16:51:06.288   819   887 D StartingSurfaceDrawer: addSplashScreen com.supercell.brawlstars theme=1030007 task=13 suggestType=3
12-29 16:51:06.323   557   607 I ActivityManager: Start proc 6250:com.supercell.brawlstars/u0a146 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 16:51:06.722  6270  6270 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 6270 (cell.brawlstars), pid 6270 (cell.brawlstars)
12-29 16:51:06.990  6273  6273 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 16:51:06.990  6273  6273 F DEBUG   : pid: 6270, tid: 6270, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 16:51:16.586  6250  6268 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6250
12-29 16:51:16.590   557  1759 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:51:16.658   557  2615 I ActivityManager: Process com.supercell.brawlstars (pid 6250) has died: fg  TOP 
12-29 16:51:16.661   557  2615 W InputManager-JNI: Input channel object '1130224 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:51:17.091   557   598 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{4b9b151 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- package abis (baseline) ---
    codePath=/data/app/~~QZK-ewDbAFHVUDL1RreX9Q==/com.supercell.brawlstars-uiSCxZWkymIOEuzNfRIWOQ==
    primaryCpuAbi=arm64-v8a
    secondaryCpuAbi=null
open_app visible=yes pidof=6521
screenshot: game-test-artifacts/stats_baseline.png
GAME_RESULT preset=baseline game_pid_alive=NO first_alive_at= dns_queries_in_tun=0 dns_answers=0 fatal=1 top=
screenshot: game-test-artifacts/connect_shecan_screen.png
consent OK tapped at 259,454
==> WARNING: VPN service not seen after connect attempt for shecan
screenshot: game-test-artifacts/connected_shecan.png
NET label=shecan host=one.one.one.one resolve+ping_wall=2027ms first_reply=
PING one.one.one.one (1.1.1.1) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=shecan host=supercell.com resolve+ping_wall=2095ms first_reply=
PING supercell.com (3.170.185.125) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=shecan host=id.supercell.com resolve+ping_wall=2043ms first_reply=
PING id.supercell.com (13.249.141.2) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=shecan tcp443_supercell_wall=8181ms trial=1
NET label=shecan tcp443_supercell_wall=543ms trial=2
NET label=shecan tcp443_supercell_wall=7162ms trial=3
screenshot: game-test-artifacts/game_shecan_15s.png
screenshot: game-test-artifacts/game_shecan_30s.png
screenshot: game-test-artifacts/game_shecan_45s.png
screenshot: game-test-artifacts/game_shecan_60s.png
screenshot: game-test-artifacts/game_shecan_75s.png
screenshot: game-test-artifacts/game_shecan_90s.png
screenshot: game-test-artifacts/game_shecan_105s.png
screenshot: game-test-artifacts/game_shecan_120s.png
screenshot: game-test-artifacts/game_shecan_135s.png
screenshot: game-test-artifacts/game_shecan_150s.png
screenshot: game-test-artifacts/game_shecan_165s.png
screenshot: game-test-artifacts/game_shecan_180s.png
screenshot: game-test-artifacts/game_shecan_195s.png
screenshot: game-test-artifacts/game_shecan_210s.png
screenshot: game-test-artifacts/game_shecan_225s.png
screenshot: game-test-artifacts/game_shecan_240s.png
--- exit-info (shecan) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10146
        ApplicationExitInfo #0:
          timestamp=2026-12-29 16:52:23.636
          pid=6909
          realUid=10146
          packageUid=10146
          definingUid=10146
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=0.00
          rss=0.00
          description=crash
          state=empty
          trace=null
        ApplicationExitInfo #1:
          timestamp=2026-12-29 16:51:16.588
          pid=6250
          realUid=10146
          packageUid=10146
          definingUid=10146
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
--- AndroidRuntime tail (shecan) ---
12-29 16:52:23.634  6909  6926 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 16:52:23.634  6909  6926 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6909
12-29 16:52:23.634  6909  6926 E AndroidRuntime: qo.G: !null
12-29 16:52:23.634  6909  6926 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 16:52:23.634  6909  6926 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 16:52:23.634  6909  6926 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 16:52:23.636   557  6947 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 16:52:23.636   557  1702 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:52:23.637   362   415 D goldfish-address-space: claimShared: Ask to claim region [0x3ffbf4000 0x3ffc74000]
12-29 16:52:23.649   557   606 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 16:52:23.649   557   606 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 16:52:23.651   557   596 D CompatibilityChangeReporter: Compat change id reported: 171228096; UID 1000; state: ENABLED
12-29 16:52:23.662   435   435 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 16:52:23.665   557   599 D CompatibilityChangeReporter: Compat change id reported: 158002302; UID 1000; state: ENABLED
12-29 16:52:23.666   435   671 E HWComposer: getSupportedContentTypes: getSupportedContentTypes failed for display 4619827259835644672: Unsupported (8)
12-29 16:52:23.667   362   415 D goldfish-address-space: claimShared: Ask to claim region [0x3ffc74000 0x3ffd1e000]
12-29 16:52:23.668   362   415 D goldfish-address-space: claimShared: Ask to claim region [0x3ffd1e000 0x3ffdc8000]
12-29 16:52:23.670   362   415 D goldfish-address-space: claimShared: Ask to claim region [0x3ffdc8000 0x3ffe72000]
12-29 16:52:23.914   557   596 W Looper  : Slow dispatch took 252ms android.ui h=android.view.Choreographer$FrameHandler c=android.view.Choreographer$FrameDisplayEventReceiver@78e879a m=0
--- brawlstars log tail (shecan) ---
12-29 16:52:13.393   557  2137 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 16:52:13.399   819   887 D StartingSurfaceDrawer: addSplashScreen com.supercell.brawlstars theme=1030007 task=15 suggestType=3
12-29 16:52:13.413   557   607 I ActivityManager: Start proc 6909:com.supercell.brawlstars/u0a146 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 16:52:13.806  6928  6928 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 6928 (cell.brawlstars), pid 6928 (cell.brawlstars)
12-29 16:52:13.890  6931  6931 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 16:52:13.890  6931  6931 F DEBUG   : pid: 6928, tid: 6928, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 16:52:23.634  6909  6926 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6909
12-29 16:52:23.636   557  1702 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:52:24.136   557   598 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{251a1a u0 com.supercell.brawlstars/.GameApp t15 f}}
12-29 16:52:24.139   557   598 W ActivityTaskManager: Activity pause timeout for ActivityRecord{251a1a u0 com.supercell.brawlstars/.GameApp t15 f}}
12-29 16:52:24.151   557  1759 W InputManager-JNI: Input channel object 'd3b6f28 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:52:34.232   557   598 W ActivityTaskManager: Activity destroy timeout for ActivityRecord{251a1a u0 com.supercell.brawlstars/.GameApp t15 f}}
--- package abis (shecan) ---
    codePath=/data/app/~~QZK-ewDbAFHVUDL1RreX9Q==/com.supercell.brawlstars-uiSCxZWkymIOEuzNfRIWOQ==
    primaryCpuAbi=arm64-v8a
    secondaryCpuAbi=null
open_app visible=yes pidof=6521
screenshot: game-test-artifacts/stats_shecan.png
GAME_RESULT preset=shecan game_pid_alive=YES first_alive_at=15s dns_queries_in_tun=0 dns_answers=0 fatal=1 top=
screenshot: game-test-artifacts/connect_electro_screen.png
consent OK tapped at 259,454
==> VPN connected with preset electro
screenshot: game-test-artifacts/connected_electro.png
NET label=electro host=one.one.one.one resolve+ping_wall=2234ms first_reply=
PING one.one.one.one (10.10.34.36) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=electro host=supercell.com resolve+ping_wall=2026ms first_reply=
PING supercell.com (108.157.52.71) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=electro host=id.supercell.com resolve+ping_wall=2022ms first_reply=
PING id.supercell.com (99.84.152.42) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=electro tcp443_supercell_wall=886ms trial=1
NET label=electro tcp443_supercell_wall=6948ms trial=2
NET label=electro tcp443_supercell_wall=1014ms trial=3
screenshot: game-test-artifacts/game_electro_15s.png
--- exit-info (electro) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10146
        ApplicationExitInfo #0:
          timestamp=2026-12-29 16:56:54.359
          pid=7435
          realUid=10146
          packageUid=10146
          definingUid=10146
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=32MB
          rss=97MB
          description=crash
          state=empty
          trace=null
        ApplicationExitInfo #1:
          timestamp=2026-12-29 16:56:27.425
          pid=6909
          realUid=10146
          packageUid=10146
          definingUid=10146
          user=0
          process=com.supercell.brawlstars
          reason=10 (USER REQUESTED)
--- AndroidRuntime tail (electro) ---
12-29 16:56:54.358  7435  7461 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 16:56:54.358  7435  7461 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7435
12-29 16:56:54.358  7435  7461 E AndroidRuntime: qo.G: !null
12-29 16:56:54.358  7435  7461 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 16:56:54.358  7435  7461 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 16:56:54.358  7435  7461 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 16:56:54.359   557  7512 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 16:56:54.359   557  2856 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:56:54.360   362   412 D goldfish-address-space: claimShared: Ask to claim region [0x3ffa13000 0x3ffa93000]
12-29 16:56:54.364   557   606 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 16:56:54.365  7435  7461 I Process : Sending signal. PID: 7435 SIG: 9
12-29 16:56:54.365   557   606 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 16:56:54.376   557  2162 I ActivityManager: Process com.supercell.brawlstars (pid 7435) has died: fg  TOP 
12-29 16:56:54.376   557   608 I libprocessgroup: Successfully killed process cgroup uid 10146 pid 7435 in 0ms
12-29 16:56:54.379   557  2162 W InputManager-JNI: Input channel object 'e95ec8d Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:56:54.379   819   887 D StartingSurfaceDrawer: Task start finish, remove starting surface for task 16
12-29 16:56:54.379   819   887 V StartingSurfaceDrawer: Removing splash screen window for task: 16
12-29 16:56:54.382   346   346 I Zygote  : Process 7435 exited due to signal 9 (Killed)
12-29 16:56:54.384   557  2162 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=16 attached=false
--- brawlstars log tail (electro) ---
12-29 16:56:44.186   557  2856 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 16:56:44.193   819   887 D StartingSurfaceDrawer: addSplashScreen com.supercell.brawlstars theme=1030007 task=16 suggestType=3
12-29 16:56:44.223   557   607 I ActivityManager: Start proc 7435:com.supercell.brawlstars/u0a146 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 16:56:44.476  7464  7464 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 7464 (cell.brawlstars), pid 7464 (cell.brawlstars)
12-29 16:56:44.570  7467  7467 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 16:56:44.570  7467  7467 F DEBUG   : pid: 7464, tid: 7464, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 16:56:54.358  7435  7461 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7435
12-29 16:56:54.359   557  2856 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:56:54.376   557  2162 I ActivityManager: Process com.supercell.brawlstars (pid 7435) has died: fg  TOP 
12-29 16:56:54.379   557  2162 W InputManager-JNI: Input channel object 'e95ec8d Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:56:54.860   557   598 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{1c37edb u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- package abis (electro) ---
    codePath=/data/app/~~QZK-ewDbAFHVUDL1RreX9Q==/com.supercell.brawlstars-uiSCxZWkymIOEuzNfRIWOQ==
    primaryCpuAbi=arm64-v8a
    secondaryCpuAbi=null
open_app visible=yes pidof=6521
screenshot: game-test-artifacts/stats_electro.png
GAME_RESULT preset=electro game_pid_alive=NO first_alive_at= dns_queries_in_tun=2 dns_answers=2 fatal=1 top=
screenshot: game-test-artifacts/connect_cloudflare_screen.png
consent OK tapped at 259,454
==> VPN connected with preset cloudflare
screenshot: game-test-artifacts/connected_cloudflare.png
NET label=cloudflare host=one.one.one.one resolve+ping_wall=2060ms first_reply=
PING one.one.one.one (1.1.1.1) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=cloudflare host=supercell.com resolve+ping_wall=2021ms first_reply=
PING supercell.com (3.170.185.59) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=cloudflare host=id.supercell.com resolve+ping_wall=2021ms first_reply=
PING id.supercell.com (3.160.5.9) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=cloudflare tcp443_supercell_wall=560ms trial=1
NET label=cloudflare tcp443_supercell_wall=9017ms trial=2
NET label=cloudflare tcp443_supercell_wall=536ms trial=3
screenshot: game-test-artifacts/game_cloudflare_15s.png
screenshot: game-test-artifacts/game_cloudflare_30s.png
screenshot: game-test-artifacts/game_cloudflare_45s.png
screenshot: game-test-artifacts/game_cloudflare_60s.png
screenshot: game-test-artifacts/game_cloudflare_75s.png
--- exit-info (cloudflare) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1970-01-01 00:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10146
        ApplicationExitInfo #0:
          timestamp=2026-12-29 16:57:38.965
          pid=7723
          realUid=10146
          packageUid=10146
          definingUid=10146
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=32MB
          rss=97MB
          description=crash
          state=empty
          trace=null
        ApplicationExitInfo #1:
          timestamp=2026-12-29 16:56:54.359
          pid=7435
          realUid=10146
          packageUid=10146
          definingUid=10146
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
--- AndroidRuntime tail (cloudflare) ---
12-29 16:57:38.964  7723  7741 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 16:57:38.964  7723  7741 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7723
12-29 16:57:38.964  7723  7741 E AndroidRuntime: qo.G: !null
12-29 16:57:38.964  7723  7741 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 16:57:38.964  7723  7741 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 16:57:38.964  7723  7741 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 16:57:38.966   557  7758 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 16:57:38.966   557  2615 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:57:38.967   362   412 D goldfish-address-space: claimShared: Ask to claim region [0x3ffcf4000 0x3ffd74000]
12-29 16:57:38.984   557   606 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 16:57:38.984   557   606 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 16:57:39.001   362   412 D goldfish-address-space: claimShared: Ask to claim region [0x3ffa93000 0x3ffb3d000]
12-29 16:57:39.002   362   412 D goldfish-address-space: claimShared: Ask to claim region [0x3ffb3d000 0x3ffbe7000]
12-29 16:57:39.003   362   412 D goldfish-address-space: claimShared: Ask to claim region [0x3ff6ec000 0x3ff796000]
12-29 16:57:39.354   557   596 W Looper  : Slow dispatch took 358ms android.ui h=android.view.Choreographer$FrameHandler c=android.view.Choreographer$FrameDisplayEventReceiver@78e879a m=0
12-29 16:57:39.354   557   596 W Looper  : Slow delivery took 358ms android.ui h=android.view.ViewRootImpl$ViewRootHandler c=null m=31
12-29 16:57:39.403   557   596 W Looper  : Drained
12-29 16:57:39.467   557   598 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{bbec512 u0 com.supercell.brawlstars/.GameApp t17 f}}
12-29 16:57:39.482   557   598 W ActivityTaskManager: Activity pause timeout for ActivityRecord{bbec512 u0 com.supercell.brawlstars/.GameApp t17 f}}
--- brawlstars log tail (cloudflare) ---
12-29 16:57:28.769   557  2615 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 16:57:28.775   819   887 D StartingSurfaceDrawer: addSplashScreen com.supercell.brawlstars theme=1030007 task=17 suggestType=3
12-29 16:57:28.804   557   607 I ActivityManager: Start proc 7723:com.supercell.brawlstars/u0a146 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 16:57:29.149  7743  7743 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 7743 (cell.brawlstars), pid 7743 (cell.brawlstars)
12-29 16:57:29.242  7746  7746 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 16:57:29.242  7746  7746 F DEBUG   : pid: 7743, tid: 7743, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 16:57:38.964  7723  7741 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7723
12-29 16:57:38.966   557  2615 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:57:39.467   557   598 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{bbec512 u0 com.supercell.brawlstars/.GameApp t17 f}}
12-29 16:57:39.482   557   598 W ActivityTaskManager: Activity pause timeout for ActivityRecord{bbec512 u0 com.supercell.brawlstars/.GameApp t17 f}}
12-29 16:57:39.499   557  2643 W InputManager-JNI: Input channel object '768b599 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:57:49.544   557   598 W ActivityTaskManager: Activity destroy timeout for ActivityRecord{bbec512 u0 com.supercell.brawlstars/.GameApp t17 f}}
--- package abis (cloudflare) ---
    codePath=/data/app/~~QZK-ewDbAFHVUDL1RreX9Q==/com.supercell.brawlstars-uiSCxZWkymIOEuzNfRIWOQ==
    primaryCpuAbi=arm64-v8a
    secondaryCpuAbi=null
open_app visible=yes pidof=6521
screenshot: game-test-artifacts/stats_cloudflare.png
GAME_RESULT preset=cloudflare game_pid_alive=YES first_alive_at=15s dns_queries_in_tun=0 dns_answers=0 fatal=1 top=
==> GAME_TEST_RESULT abi_set=arm64-v8a:game-apks-x64 | preset=baseline game_pid_alive=NO first_alive_at= dns_queries_in_tun=0 dns_answers=0 fatal=1 top= | preset=shecan game_pid_alive=YES first_alive_at=15s dns_queries_in_tun=0 dns_answers=0 fatal=1 top= | preset=electro game_pid_alive=NO first_alive_at= dns_queries_in_tun=2 dns_answers=2 fatal=1 top= | preset=cloudflare game_pid_alive=YES first_alive_at=15s dns_queries_in_tun=0 dns_answers=0 fatal=1 top=

---
## Run 52569689166 — 2026-12-29T17:21:00Z — sha 35ce70d
==> device: sdk_gphone64_x86_64 Android 12 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so
screen_size=320x640 SCREEN_H=640
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=11.0
emulator storage: /dev/block/dm-5 7.7G 303M 7.3G 4% /storage/emulated/0/Android/obb
LIBS dir=game-apks-arm64 file=config.armeabi_v7a.apk arm64=0 arm32=15 x64=0 x86=0 sample=lib/armeabi-v7a/libsupercell_brawlstars.so
ASSETPACK file=install_time_asset_pack.apk entries=36434 first=['AndroidManifest.xml', 'assets/badge/default.edges', 'assets/badge/default_diffuse.png', 'assets/badge/default_diffuse_back.png', 'assets/badge/default_diffuse_edge.png', 'assets/badge/default_glossiness.png', 'assets/badge/default_glossiness_back.png', 'assets/badge/default_glossiness_edge.png', 'assets/badge/default_normal.png', 'assets/badge/default_normal_back.png', 'assets/badge/default_normal_edge.png', 'assets/badge/default_specular.png']
LIBS dir=game-apks-uni file=config.armeabi_v7a.apk arm64=0 arm32=15 x64=0 x86=0 sample=lib/armeabi-v7a/libsupercell_brawlstars.so
ASSETPACK file=install_time_asset_pack.apk entries=36434 first=['AndroidManifest.xml', 'assets/badge/default.edges', 'assets/badge/default_diffuse.png', 'assets/badge/default_diffuse_back.png', 'assets/badge/default_diffuse_edge.png', 'assets/badge/default_glossiness.png', 'assets/badge/default_glossiness_back.png', 'assets/badge/default_glossiness_edge.png', 'assets/badge/default_normal.png', 'assets/badge/default_normal_back.png', 'assets/badge/default_normal_edge.png', 'assets/badge/default_specular.png']
LIBS dir=game-apks-x64 file=config.arm64_v8a.apk arm64=13 arm32=0 x64=0 x86=0 sample=lib/arm64-v8a/libsupercell_brawlstars.so
ASSETPACK file=googleplay_asset_pack.apk entries=3903 first=['AndroidManifest.xml', 'assets/music/brawl_candy_level_ingame_01.ogg', 'assets/music/brawl_cursed_pirate_menu_01.ogg', 'assets/music/brawl_dinobeach_ingame_01.ogg', 'assets/music/brawl_goal_02.ogg', 'assets/music/brawl_other_goal_01.ogg', 'assets/music/brawl_other_point_01.ogg', 'assets/music/brawl_panic_time_01.ogg', 'assets/music/brawl_score_point_01.ogg', 'assets/music/brawl_stars_menu_01.ogg', 'assets/music/brawl_xmas_flag_lose_01.ogg', 'assets/music/brawl_xmas_flag_win_01.ogg']
==> zip scan: game-apks-x64 contains lib/arm64-v8a/*.so — installing that set
==> installing game set from game-apks-x64 (5 apk files)
com.supercell.brawlstars.apk
config.arm64_v8a.apk
config.en.apk
config.mdpi.apk
googleplay_asset_pack.apk
icon.png
manifest.json
signer com.supercell.brawlstars.apk: 
signer config.arm64_v8a.apk: 
signer config.en.apk: 
signer config.mdpi.apk: 
signer googleplay_asset_pack.apk: 
install-multiple game-apks-x64 -> Success
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
==> game install set used: arm64-v8a:game-apks-x64
game version:     versionName=56.250
game paths: package:/data/app/~~F2YHctnCTuyLV8KZwXgWPA==/com.supercell.brawlstars-xAUo5KfiXNzdRM9Rmo04-Q==/base.apk package:/data/app/~~F2YHctnCTuyLV8KZwXgWPA==/com.supercell.brawlstars-xAUo5KfiXNzdRM9Rmo04-Q==/split_config.arm64_v8a.apk package:/data/app/~~F2YHctnCTuyLV8KZwXgWPA==/com.supercell.brawlstars-xAUo5KfiXNzdRM9Rmo04-Q==/split_config.en.apk package:/data/app/~~F2YHctnCTuyLV8KZwXgWPA==/com.supercell.brawlstars-xAUo5KfiXNzdRM9Rmo04-Q==/split_config.mdpi.apk package:/data/app/~~F2YHctnCTuyLV8KZwXgWPA==/com.supercell.brawlstars-xAUo5KfiXNzdRM9Rmo04-Q==/split_googleplay_asset_pack.apk 
preset control: GameTestActivity (debug-only); auto-best/failover disabled per connect
NET label=baseline host=one.one.one.one resolve+ping_wall=2125ms first_reply=
PING one.one.one.one (1.1.1.1) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline host=supercell.com resolve+ping_wall=2113ms first_reply=
PING supercell.com (3.170.185.125) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline host=id.supercell.com resolve+ping_wall=2128ms first_reply=
PING id.supercell.com (13.249.141.98) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=baseline tcp443_supercell_wall=295ms trial=1
NET label=baseline tcp443_supercell_wall=7217ms trial=2
NET label=baseline tcp443_supercell_wall=101ms trial=3
screenshot: game-test-artifacts/game_baseline_15s.png
--- exit-info (baseline) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1969-12-31 18:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10148
        ApplicationExitInfo #0:
          timestamp=2026-12-29 11:13:02.236
          pid=6528
          realUid=10148
          packageUid=10148
          definingUid=10148
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=0.00
          rss=0.00
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (baseline) ---
12-29 11:13:02.231  6528  6552 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 11:13:02.231  6528  6552 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6528
12-29 11:13:02.231  6528  6552 E AndroidRuntime: qo.G: !null
12-29 11:13:02.231  6528  6552 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 11:13:02.231  6528  6552 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 11:13:02.231  6528  6552 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 11:13:02.235   525  6629 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 11:13:02.242   525   903 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 11:13:02.246   411   437 D PermissionCache: checking android.permission.READ_FRAME_BUFFER for uid=1000 => granted (295 us)
12-29 11:13:02.248   363   407 D goldfish-address-space: claimShared: Ask to claim region [0x3fdce8000 0x3fdd68000]
12-29 11:13:02.336   525   571 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 11:13:02.336   525   571 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 11:13:02.336  6528  6552 I Process : Sending signal. PID: 6528 SIG: 9
12-29 11:13:02.338   525  6630 D HostConnection: createUnique: call
12-29 11:13:02.338   525  6630 D HostConnection: HostConnection::get() New Host Connection established 0x732cfc0a6d90, tid 6630
12-29 11:13:02.345   525   558 I ActivityManager: Process com.supercell.brawlstars (pid 6528) has died: fg  TOP 
12-29 11:13:02.349   525   558 W InputManager-JNI: Input channel object '4d6888d Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 11:13:02.350   525   573 I libprocessgroup: Successfully killed process cgroup uid 10148 pid 6528 in 4ms
12-29 11:13:02.350   525  6630 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
--- brawlstars log tail (baseline) ---
12-29 11:12:51.182   525   903 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 11:12:51.335   525   572 I ActivityManager: Start proc 6528:com.supercell.brawlstars/u0a148 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 11:12:52.872  6557  6557 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 6557 (cell.brawlstars), pid 6557 (cell.brawlstars)
12-29 11:12:53.400  6560  6560 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 11:12:53.400  6560  6560 F DEBUG   : pid: 6557, tid: 6557, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 11:13:02.231  6528  6552 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6528
12-29 11:13:02.242   525   903 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 11:13:02.345   525   558 I ActivityManager: Process com.supercell.brawlstars (pid 6528) has died: fg  TOP 
12-29 11:13:02.349   525   558 W InputManager-JNI: Input channel object '4d6888d Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 11:13:02.746   525   563 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{75058b6 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- package abis (baseline) ---
    codePath=/data/app/~~F2YHctnCTuyLV8KZwXgWPA==/com.supercell.brawlstars-xAUo5KfiXNzdRM9Rmo04-Q==
    primaryCpuAbi=arm64-v8a
    secondaryCpuAbi=null
open_app visible=yes pidof=6789
screenshot: game-test-artifacts/stats_baseline.png
GAME_RESULT preset=baseline game_pid_alive=NO survived_clean=NO first_alive_at= dns_queries_in_tun=0 dns_answers=0 fatal=1 top=
screenshot: game-test-artifacts/connect_shecan_screen.png
consent OK tapped at 259,454
==> WARNING: VPN service not seen after connect attempt for shecan
screenshot: game-test-artifacts/connected_shecan.png
NET label=shecan host=one.one.one.one resolve+ping_wall=2039ms first_reply=
PING one.one.one.one (1.1.1.1) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=shecan host=supercell.com resolve+ping_wall=2065ms first_reply=
PING supercell.com (3.170.185.39) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=shecan host=id.supercell.com resolve+ping_wall=2115ms first_reply=
PING id.supercell.com (13.249.141.97) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=shecan tcp443_supercell_wall=553ms trial=1
NET label=shecan tcp443_supercell_wall=8800ms trial=2
NET label=shecan tcp443_supercell_wall=556ms trial=3
screenshot: game-test-artifacts/game_shecan_15s.png
screenshot: game-test-artifacts/game_shecan_30s.png
screenshot: game-test-artifacts/game_shecan_45s.png
screenshot: game-test-artifacts/game_shecan_60s.png
screenshot: game-test-artifacts/game_shecan_75s.png
screenshot: game-test-artifacts/game_shecan_90s.png
screenshot: game-test-artifacts/game_shecan_105s.png
screenshot: game-test-artifacts/game_shecan_120s.png
screenshot: game-test-artifacts/game_shecan_135s.png
screenshot: game-test-artifacts/game_shecan_150s.png
screenshot: game-test-artifacts/game_shecan_165s.png
screenshot: game-test-artifacts/game_shecan_180s.png
screenshot: game-test-artifacts/game_shecan_195s.png
screenshot: game-test-artifacts/game_shecan_210s.png
screenshot: game-test-artifacts/game_shecan_225s.png
screenshot: game-test-artifacts/game_shecan_240s.png
--- exit-info (shecan) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1969-12-31 18:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10148
        ApplicationExitInfo #0:
          timestamp=2026-12-29 11:14:05.166
          pid=7162
          realUid=10148
          packageUid=10148
          definingUid=10148
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=30MB
          rss=93MB
          description=crash
          state=empty
          trace=null
        ApplicationExitInfo #1:
          timestamp=2026-12-29 11:13:02.236
          pid=6528
          realUid=10148
          packageUid=10148
          definingUid=10148
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
--- AndroidRuntime tail (shecan) ---
12-29 11:14:05.163  7162  7179 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 11:14:05.163  7162  7179 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7162
12-29 11:14:05.163  7162  7179 E AndroidRuntime: qo.G: !null
12-29 11:14:05.163  7162  7179 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 11:14:05.163  7162  7179 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 11:14:05.163  7162  7179 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 11:14:05.167   525  7217 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 11:14:05.167   525   557 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 11:14:05.168   363   407 D goldfish-address-space: claimShared: Ask to claim region [0x3fff14000 0x3fff94000]
12-29 11:14:05.192   411   411 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 11:14:05.192   525   571 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 11:14:05.192   525   571 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 11:14:05.202   525   561 D CompatibilityChangeReporter: Compat change id reported: 171228096; UID 1000; state: ENABLED
12-29 11:14:05.230   525   564 D CompatibilityChangeReporter: Compat change id reported: 158002302; UID 1000; state: ENABLED
12-29 11:14:05.231   411   589 E HWComposer: getSupportedContentTypes: getSupportedContentTypes failed for display 4619827259835644672: Unsupported (8)
12-29 11:14:05.232   363   407 D goldfish-address-space: claimShared: Ask to claim region [0x3ff469000 0x3ff513000]
12-29 11:14:05.233   363   407 D goldfish-address-space: claimShared: Ask to claim region [0x3ff513000 0x3ff5bd000]
12-29 11:14:05.233   363   407 D goldfish-address-space: claimShared: Ask to claim region [0x3ff5bd000 0x3ff667000]
12-29 11:14:05.522   525   561 W Looper  : Slow dispatch took 296ms android.ui h=android.view.Choreographer$FrameHandler c=android.view.Choreographer$FrameDisplayEventReceiver@408f7a0 m=0
--- brawlstars log tail (shecan) ---
12-29 11:13:54.498   525   935 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 11:13:54.567   525   572 I ActivityManager: Start proc 7162:com.supercell.brawlstars/u0a148 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 11:13:55.597  7196  7196 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 7196 (cell.brawlstars), pid 7196 (cell.brawlstars)
12-29 11:13:55.700  7204  7204 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 11:13:55.700  7204  7204 F DEBUG   : pid: 7196, tid: 7196, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 11:14:05.163  7162  7179 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7162
12-29 11:14:05.167   525   557 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 11:14:05.668   525   563 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{55807af u0 com.supercell.brawlstars/.GameApp t15 f}}
12-29 11:14:05.674   525   563 W ActivityTaskManager: Activity pause timeout for ActivityRecord{55807af u0 com.supercell.brawlstars/.GameApp t15 f}}
12-29 11:14:05.700   525   836 W InputManager-JNI: Input channel object '4548345 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 11:14:15.807   525   563 W ActivityTaskManager: Activity destroy timeout for ActivityRecord{55807af u0 com.supercell.brawlstars/.GameApp t15 f}}
--- package abis (shecan) ---
    codePath=/data/app/~~F2YHctnCTuyLV8KZwXgWPA==/com.supercell.brawlstars-xAUo5KfiXNzdRM9Rmo04-Q==
    primaryCpuAbi=arm64-v8a
    secondaryCpuAbi=null
open_app visible=yes pidof=6789
screenshot: game-test-artifacts/stats_shecan.png
GAME_RESULT preset=shecan game_pid_alive=YES survived_clean=NO first_alive_at=15s dns_queries_in_tun=0 dns_answers=0 fatal=1 top=
screenshot: game-test-artifacts/connect_electro_screen.png
consent OK tapped at 259,454
==> VPN connected with preset electro
screenshot: game-test-artifacts/connected_electro.png
NET label=electro host=one.one.one.one resolve+ping_wall=2244ms first_reply=
PING one.one.one.one (10.10.34.36) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=electro host=supercell.com resolve+ping_wall=2033ms first_reply=
PING supercell.com (108.157.52.71) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=electro host=id.supercell.com resolve+ping_wall=2037ms first_reply=
PING id.supercell.com (65.9.9.77) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=electro tcp443_supercell_wall=8998ms trial=1
NET label=electro tcp443_supercell_wall=699ms trial=2
NET label=electro tcp443_supercell_wall=8577ms trial=3
screenshot: game-test-artifacts/game_electro_15s.png
--- exit-info (electro) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1969-12-31 18:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10148
        ApplicationExitInfo #0:
          timestamp=2026-12-29 11:18:47.736
          pid=10356
          realUid=10148
          packageUid=10148
          definingUid=10148
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=29MB
          rss=92MB
          description=crash
          state=empty
          trace=null
        ApplicationExitInfo #1:
          timestamp=2026-12-29 11:18:10.843
          pid=7162
          realUid=10148
          packageUid=10148
          definingUid=10148
          user=0
          process=com.supercell.brawlstars
          reason=10 (USER REQUESTED)
--- AndroidRuntime tail (electro) ---
12-29 11:18:47.735 10356 10375 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 11:18:47.735 10356 10375 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10356
12-29 11:18:47.735 10356 10375 E AndroidRuntime: qo.G: !null
12-29 11:18:47.735 10356 10375 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 11:18:47.735 10356 10375 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 11:18:47.735 10356 10375 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 11:18:47.736   525 10388 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 11:18:47.736   525  2449 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 11:18:47.737   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3ffe1f000 0x3ffe9f000]
12-29 11:18:47.751 10356 10375 I Process : Sending signal. PID: 10356 SIG: 9
12-29 11:18:47.751   525   571 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 11:18:47.762   525  2449 I ActivityManager: Process com.supercell.brawlstars (pid 10356) has died: fg  TOP 
12-29 11:18:47.762   525   573 I libprocessgroup: Successfully killed process cgroup uid 10148 pid 10356 in 0ms
12-29 11:18:47.764   525  2449 W InputManager-JNI: Input channel object 'd32653f Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 11:18:47.766   341   341 I Zygote  : Process 10356 exited due to signal 9 (Killed)
12-29 11:18:47.770   525  2449 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=16 attached=false
12-29 11:18:47.770   525  2449 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=16 attached=false
12-29 11:18:47.776  9794 10391 I DropBoxUtil: (REDACTED) Reading dropbox entry with tag %s and timestamp %d
12-29 11:18:47.777   525   932 W InputManager-JNI: Input channel object '804cf4 com.android.vpndialogs/com.android.vpndialogs.ConfirmDialog (client)' was disposed without first being removed with the input manager!
--- brawlstars log tail (electro) ---
12-29 11:18:37.274   525  2449 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 11:18:37.307   525   572 I ActivityManager: Start proc 10356:com.supercell.brawlstars/u0a148 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 11:18:38.151 10377 10377 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 10377 (cell.brawlstars), pid 10377 (cell.brawlstars)
12-29 11:18:38.240 10381 10381 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 11:18:38.240 10381 10381 F DEBUG   : pid: 10377, tid: 10377, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 11:18:47.735 10356 10375 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10356
12-29 11:18:47.736   525  2449 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 11:18:47.762   525  2449 I ActivityManager: Process com.supercell.brawlstars (pid 10356) has died: fg  TOP 
12-29 11:18:47.764   525  2449 W InputManager-JNI: Input channel object 'd32653f Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 11:18:48.237   525   563 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{7e54212 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- package abis (electro) ---
    codePath=/data/app/~~F2YHctnCTuyLV8KZwXgWPA==/com.supercell.brawlstars-xAUo5KfiXNzdRM9Rmo04-Q==
    primaryCpuAbi=arm64-v8a
    secondaryCpuAbi=null
open_app visible=yes pidof=6789
screenshot: game-test-artifacts/stats_electro.png
GAME_RESULT preset=electro game_pid_alive=NO survived_clean=NO first_alive_at= dns_queries_in_tun=0 dns_answers=0 fatal=1 top=
screenshot: game-test-artifacts/connect_cloudflare_screen.png
consent OK tapped at 259,454
==> VPN connected with preset cloudflare
screenshot: game-test-artifacts/connected_cloudflare.png
NET label=cloudflare host=one.one.one.one resolve+ping_wall=2062ms first_reply=
PING one.one.one.one (1.0.0.1) 56(84) bytes of data.

--- one.one.one.one ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=cloudflare host=supercell.com resolve+ping_wall=2036ms first_reply=
PING supercell.com (3.170.185.125) 56(84) bytes of data.

--- supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=cloudflare host=id.supercell.com resolve+ping_wall=2034ms first_reply=
PING id.supercell.com (13.249.141.2) 56(84) bytes of data.

--- id.supercell.com ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
NET label=cloudflare tcp443_supercell_wall=576ms trial=1
NET label=cloudflare tcp443_supercell_wall=8698ms trial=2
NET label=cloudflare tcp443_supercell_wall=6037ms trial=3
screenshot: game-test-artifacts/game_cloudflare_15s.png
screenshot: game-test-artifacts/game_cloudflare_30s.png
screenshot: game-test-artifacts/game_cloudflare_45s.png
screenshot: game-test-artifacts/game_cloudflare_60s.png
screenshot: game-test-artifacts/game_cloudflare_75s.png
--- exit-info (cloudflare) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1969-12-31 18:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10148
        ApplicationExitInfo #0:
          timestamp=2026-12-29 11:19:38.454
          pid=10633
          realUid=10148
          packageUid=10148
          definingUid=10148
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=29MB
          rss=93MB
          description=crash
          state=empty
          trace=null
        ApplicationExitInfo #1:
          timestamp=2026-12-29 11:18:47.736
          pid=10356
          realUid=10148
          packageUid=10148
          definingUid=10148
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
--- AndroidRuntime tail (cloudflare) ---
12-29 11:19:38.453 10633 10653 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 11:19:38.453 10633 10653 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10633
12-29 11:19:38.453 10633 10653 E AndroidRuntime: qo.G: !null
12-29 11:19:38.453 10633 10653 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 11:19:38.453 10633 10653 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 11:19:38.453 10633 10653 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 11:19:38.454   525 10664 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 11:19:38.454   525  2449 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 11:19:38.455   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3ff82d000 0x3ff8ad000]
12-29 11:19:38.464   525   571 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 11:19:38.484  9794 10667 I DropBoxUtil: (REDACTED) Reading dropbox entry with tag %s and timestamp %d
12-29 11:19:38.485   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3feec6000 0x3fef70000]
12-29 11:19:38.488   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3fef70000 0x3ff01a000]
12-29 11:19:38.490   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3ff01a000 0x3ff0c4000]
12-29 11:19:38.762   525   561 W Looper  : Slow dispatch took 280ms android.ui h=android.view.Choreographer$FrameHandler c=android.view.Choreographer$FrameDisplayEventReceiver@408f7a0 m=0
12-29 11:19:38.763   525   561 W Looper  : Slow delivery took 281ms android.ui h=android.view.ViewRootImpl$ViewRootHandler c=null m=31
12-29 11:19:38.781   525   561 W Looper  : Drained
12-29 11:19:38.955   525   563 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{8f49a5c u0 com.supercell.brawlstars/.GameApp t17 f}}
12-29 11:19:38.959   525   563 W ActivityTaskManager: Activity pause timeout for ActivityRecord{8f49a5c u0 com.supercell.brawlstars/.GameApp t17 f}}
--- brawlstars log tail (cloudflare) ---
12-29 11:19:27.887   525  2449 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 11:19:27.971   525   572 I ActivityManager: Start proc 10633:com.supercell.brawlstars/u0a148 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 11:19:28.864 10655 10655 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 10655 (cell.brawlstars), pid 10655 (cell.brawlstars)
12-29 11:19:28.957 10658 10658 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 11:19:28.957 10658 10658 F DEBUG   : pid: 10655, tid: 10655, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 11:19:38.453 10633 10653 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10633
12-29 11:19:38.454   525  2449 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 11:19:38.955   525   563 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{8f49a5c u0 com.supercell.brawlstars/.GameApp t17 f}}
12-29 11:19:38.959   525   563 W ActivityTaskManager: Activity pause timeout for ActivityRecord{8f49a5c u0 com.supercell.brawlstars/.GameApp t17 f}}
12-29 11:19:38.977   525  1132 W InputManager-JNI: Input channel object 'b42be3a Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 11:19:49.045   525   563 W ActivityTaskManager: Activity destroy timeout for ActivityRecord{8f49a5c u0 com.supercell.brawlstars/.GameApp t17 f}}
--- package abis (cloudflare) ---
    codePath=/data/app/~~F2YHctnCTuyLV8KZwXgWPA==/com.supercell.brawlstars-xAUo5KfiXNzdRM9Rmo04-Q==
    primaryCpuAbi=arm64-v8a
    secondaryCpuAbi=null
open_app visible=yes pidof=6789
screenshot: game-test-artifacts/stats_cloudflare.png
GAME_RESULT preset=cloudflare game_pid_alive=YES survived_clean=NO first_alive_at=15s dns_queries_in_tun=4 dns_answers=3 fatal=1 top=
==> GAME_TEST_RESULT abi_set=arm64-v8a:game-apks-x64 | preset=baseline game_pid_alive=NO survived_clean=NO first_alive_at= dns_queries_in_tun=0 dns_answers=0 fatal=1 top= | preset=shecan game_pid_alive=YES survived_clean=NO first_alive_at=15s dns_queries_in_tun=0 dns_answers=0 fatal=1 top= | preset=electro game_pid_alive=NO survived_clean=NO first_alive_at= dns_queries_in_tun=0 dns_answers=0 fatal=1 top= | preset=cloudflare game_pid_alive=YES survived_clean=NO first_alive_at=15s dns_queries_in_tun=4 dns_answers=3 fatal=1 top=

---
## Run 52613898466 (Linux/X64) — 2026-12-29T21:18:38Z — sha 1bcebac
==> device: sdk_gphone64_x86_64 Android 12 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so screen=1080x1920
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=12.0
==> spoofing emulator-indicator props
setprop ro.kernel.qemu -> now=1 err=Failed to set property 'ro.kernel.qemu' to '0'.
setprop qemu.hw.mainkeys -> now= err=Failed to set property 'qemu.hw.mainkeys' to '0'.
setprop vendor.qemu.sf.fake_camera -> now=back err=Failed to set property 'vendor.qemu.sf.fake_camera' to '0'.
setprop ro.build.fingerprint -> now=google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys err=Failed to set property 'ro.build.fingerprint' to 'google/pixel_6/pixel_6:12/SQ3A.220705.003.A1/9052599:user/release-keys'.
setprop ro.bootimage.build.fingerprint -> now=google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/dev-keys err=Failed to set property 'ro.bootimage.build.fingerprint' to 'google/pixel_6/pixel_6:12/SQ3A.220705.003.A1/9052599:user/release-keys'.
setprop ro.build.id -> now=SE1A.211212.001.B1 err=Failed to set property 'ro.build.id' to 'SQ3A.220705.003.A1'.
setprop ro.build.tags -> now=release-keys err=Failed to set property 'ro.build.tags' to 'release-keys'.
setprop ro.build.type -> now=user err=Failed to set property 'ro.build.type' to 'user'.
setprop ro.debuggable -> now=0 err=Failed to set property 'ro.debuggable' to '0'.
setprop ro.secure -> now=1 err=Failed to set property 'ro.secure' to '1'.
fingerprint now: google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys
selinux: Enforcing (note: apex/enforce prop ro.boot.selinux=ignore visible=)
LIBS dir=game-apks-arm64 file=config.armeabi_v7a.apk arm64=0 arm32=15 x64=0 x86=0 sample=lib/armeabi-v7a/libsupercell_brawlstars.so
LIBS dir=game-apks-uni file=config.armeabi_v7a.apk arm64=0 arm32=15 x64=0 x86=0 sample=lib/armeabi-v7a/libsupercell_brawlstars.so
LIBS dir=game-apks-x64 file=config.arm64_v8a.apk arm64=13 arm32=0 x64=0 x86=0 sample=lib/arm64-v8a/libsupercell_brawlstars.so
==> zip scan chosen bundle dir: game-apks-x64
signer com.supercell.brawlstars.apk: 
signer config.arm64_v8a.apk: 
signer config.en.apk: 
signer config.mdpi.apk: 
signer googleplay_asset_pack.apk: 
==> strategy dir=game-apks-x64 mode=nopack installer=0 files=4
Success
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1969-12-31 18:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10148
        ApplicationExitInfo #0:
          timestamp=2026-12-29 15:16:13.029
          pid=6051
          realUid=10148
          packageUid=10148
          definingUid=10148
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=0.00
          rss=0.00
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 15:16:13.015  6051  6080 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:16:13.015  6051  6080 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6051
12-29 15:16:13.015  6051  6080 E AndroidRuntime: qo.G: !null
12-29 15:16:13.015  6051  6080 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:16:13.015  6051  6080 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:16:13.015  6051  6080 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:16:13.021   782   782 D InterruptionStateProvider: No bubble up: not allowed to bubble: 0|com.google.android.setupwizard|9|null|10092
12-29 15:16:13.021   782   782 D InterruptionStateProvider: No bubble up: not allowed to bubble: -1|android|19|null|1000
12-29 15:16:13.021   782   782 D InterruptionStateProvider: No bubble up: not allowed to bubble: 0|com.android.vending|951340667|null|10102
12-29 15:16:13.021   782   782 D InterruptionStateProvider: No bubble up: not allowed to bubble: 0|com.android.systemui|1397773634|public:252,80|10136
12-29 15:16:13.027   527  6299 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 15:16:13.028   527   572 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 15:16:13.028   527   572 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 15:16:13.031   782   856 D EGL_emulation: app_time_stats: avg=1722.28ms min=12.42ms max=6686.69ms count=4
12-29 15:16:13.032   527   906 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:16:13.034   430   629 D PermissionCache: checking android.permission.READ_FRAME_BUFFER for uid=1000 => granted (92 us)
12-29 15:16:13.035   357   399 D goldfish-address-space: claimShared: Ask to claim region [0x3f5acb000 0x3f5fdb000]
12-29 15:16:13.111  6051  6080 I Process : Sending signal. PID: 6051 SIG: 9
12-29 15:16:13.124   527  6300 D HostConnection: createUnique: call
--- brawlstars log tail (probe) ---
12-29 15:16:02.283   527   573 I ActivityManager: Start proc 6051:com.supercell.brawlstars/u0a148 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 15:16:04.001  6093  6093 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 6093 (cell.brawlstars), pid 6093 (cell.brawlstars)
12-29 15:16:04.522  6098  6098 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 15:16:04.522  6098  6098 F DEBUG   : pid: 6093, tid: 6093, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 15:16:06.597   527  1573 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.packageinstaller/com.android.packageinstaller.PackageInstalledReceiver
12-29 15:16:06.598   527   572 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.android.vending/com.google.android.finsky.packagemanager.impl.PackageMonitorReceiverImpl$RegisteredReceiver
12-29 15:16:06.598   527   572 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.gms/.games.chimera.GamesSystemBroadcastReceiverProxy
12-29 15:16:06.598   527   572 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.gms/.gass.chimera.PackageChangeBroadcastReceiver
12-29 15:16:06.598   527   572 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 15:16:06.598   527   572 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.googlequicksearchbox/com.google.android.apps.gsa.googlequicksearchbox.GelStubAppWatcher
12-29 15:16:13.015  6051  6080 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6051
12-29 15:16:13.032   527   906 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:16:13.132   527  1116 I ActivityManager: Process com.supercell.brawlstars (pid 6051) has died: fg  TOP 
12-29 15:16:13.146   527  1116 W InputManager-JNI: Input channel object '2a47ad1 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:16:13.534   527   564 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{e47783f u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 15:16:17.540   527   593 I PackageManager: Integrity check passed for file:///data/app/vmdl1016575505.tmp
--- logcat crashed pid 6051 (probe) ---
--------- beginning of main
12-29 15:16:02.221  6051  6051 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 15:16:02.310  6051  6051 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 15:16:02.969  6051  6051 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 15:16:02.978  6051  6051 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10148; state: ENABLED
12-29 15:16:03.009  6051  6051 W cell.brawlstar: Entry not found
12-29 15:16:03.009  6051  6051 W cell.brawlstar: Entry not found
12-29 15:16:03.009  6051  6051 W cell.brawlstar: Entry not found
12-29 15:16:13.014  6051  6080 E Report  : Exiting: 
12-29 15:16:13.014  6051  6080 E Report  : qo.G: !null
12-29 15:16:13.014  6051  6080 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 15:16:13.014  6051  6080 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 15:16:13.014  6051  6080 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 15:16:13.015  6051  6080 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:16:13.015  6051  6080 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6051
12-29 15:16:13.015  6051  6080 E AndroidRuntime: qo.G: !null
12-29 15:16:13.015  6051  6080 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:16:13.015  6051  6080 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:16:13.015  6051  6080 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:16:13.111  6051  6080 I Process : Sending signal. PID: 6051 SIG: 9
==> strategy nopack/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack installer=1 files=4
Success
Unknown command: set-installer-packagename
installer now: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 15:16:19.358
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10149
        ApplicationExitInfo #0:
          timestamp=2026-12-29 15:16:37.343
          pid=6917
          realUid=10149
          packageUid=10149
          definingUid=10149
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=29MB
          rss=93MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 15:16:37.342  6917  6936 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:16:37.342  6917  6936 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6917
12-29 15:16:37.342  6917  6936 E AndroidRuntime: qo.G: !null
12-29 15:16:37.342  6917  6936 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:16:37.342  6917  6936 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:16:37.342  6917  6936 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:16:37.343   527   704 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:16:37.344   527  7615 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 15:16:37.344   357   402 D goldfish-address-space: claimShared: Ask to claim region [0x3f6fad000 0x3f74bd000]
12-29 15:16:37.355   527   572 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 15:16:37.355   527   572 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 15:16:37.356  6917  6936 I Process : Sending signal. PID: 6917 SIG: 9
12-29 15:16:37.356   527  6300 D HostConnection: createUnique: call
12-29 15:16:37.357   527  6300 D HostConnection: HostConnection::get() New Host Connection established 0x743aa5d53550, tid 6300
12-29 15:16:37.362   527  6300 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 15:16:37.372   527  6300 W OpenGLRenderer: Failed to initialize 101010-2 format, error = EGL_SUCCESS
12-29 15:16:37.373   527  6300 D EGL_emulation: eglCreateContext: 0x743aa5d524d0: maj 3 min 0 rcv 3
12-29 15:16:37.374   527  6300 D EGL_emulation: eglMakeCurrent: 0x743aa5d524d0: ver 3 0 (tinfo 0x743cb3027100) (first time)
12-29 15:16:37.380   430   430 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
--- brawlstars log tail (probe) ---
12-29 15:16:26.383   527   704 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 15:16:26.471   527   573 I ActivityManager: Start proc 6917:com.supercell.brawlstars/u0a149 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 15:16:27.972  6944  6944 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 6944 (cell.brawlstars), pid 6944 (cell.brawlstars)
12-29 15:16:28.113  6948  6948 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 15:16:28.113  6948  6948 F DEBUG   : pid: 6944, tid: 6944, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 15:16:28.450  6970  7034 I IntentFilterIntentOp: Verifying IntentFilter. verificationId:5 scheme:"https" hosts:"link.brawlstars.com brawlstars.onelink.me link-staging.brawlstars.com" package:"com.supercell.brawlstars". [CONTEXT service_id=244 ]
12-29 15:16:30.972  6542  6860 I Finsky  : [144] rz.run(11): Initialized AssetModuleDownloader.
12-29 15:16:37.342  6917  6936 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6917
12-29 15:16:37.343   527   704 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:16:37.394   527  1113 I ActivityManager: Process com.supercell.brawlstars (pid 6917) has died: fg  TOP 
12-29 15:16:37.395   527  1113 W InputManager-JNI: Input channel object 'c88518e Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:16:37.845   527   564 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{de850d5 u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 15:16:39.104   527   593 I PackageManager: Integrity check passed for file:///data/app/vmdl2095930635.tmp
--- logcat crashed pid 6917 (probe) ---
--------- beginning of main
12-29 15:16:26.478  6917  6917 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 15:16:26.575  6917  6917 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 15:16:27.246  6917  6917 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 15:16:27.284  6917  6917 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10149; state: ENABLED
12-29 15:16:27.334  6917  6917 W cell.brawlstar: Entry not found
12-29 15:16:27.334  6917  6917 W cell.brawlstar: Entry not found
12-29 15:16:27.334  6917  6917 W cell.brawlstar: Entry not found
12-29 15:16:37.341  6917  6936 E Report  : Exiting: 
12-29 15:16:37.341  6917  6936 E Report  : qo.G: !null
12-29 15:16:37.341  6917  6936 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 15:16:37.341  6917  6936 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 15:16:37.341  6917  6936 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 15:16:37.342  6917  6936 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:16:37.342  6917  6936 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6917
12-29 15:16:37.342  6917  6936 E AndroidRuntime: qo.G: !null
12-29 15:16:37.342  6917  6936 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:16:37.342  6917  6936 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:16:37.342  6917  6936 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:16:37.356  6917  6936 I Process : Sending signal. PID: 6917 SIG: 9
==> strategy nopack/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
Success
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 15:16:46.608
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10150
        ApplicationExitInfo #0:
          timestamp=2026-12-29 15:17:10.588
          pid=8786
          realUid=10150
          packageUid=10150
          definingUid=10150
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=29MB
          rss=91MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 15:17:10.585  8786  8806 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:17:10.585  8786  8806 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8786
12-29 15:17:10.585  8786  8806 E AndroidRuntime: qo.G: !null
12-29 15:17:10.585  8786  8806 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:17:10.585  8786  8806 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:17:10.585  8786  8806 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:17:10.587  8901  8901 I dex2oat64: dex2oat took 37.342ms (33.359ms cpu) (threads: 4) arena alloc=0B (0B) java alloc=450KB (461536B) native alloc=960KB (983744B) free=1062KB (1087728B)
12-29 15:17:10.588   527  8907 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 15:17:10.588   527   572 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 15:17:10.589   527  2286 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:17:10.592   468   468 V installd: DexInv: --- END '/data/app/~~FEZaAkDMg6vLVRLa_atrbg==/com.google.android.gms-1k83zXEWYEbrj3E6WcAlVg==/split_GoogleCertificates_installtime.apk' (success) ---
12-29 15:17:10.593   527   593 I PackageDexOptimizer: Running dexopt (dexoptNeeded=1) on: /data/app/~~FEZaAkDMg6vLVRLa_atrbg==/com.google.android.gms-1k83zXEWYEbrj3E6WcAlVg==/split_MapsDynamite_installtime.apk pkg=com.google.android.gms isa=x86_64 dexoptFlags=boot_complete,profile_guided,public,enable_hidden_api_checks targetFilter=speed-profile oatDir=/data/app/~~FEZaAkDMg6vLVRLa_atrbg==/com.google.android.gms-1k83zXEWYEbrj3E6WcAlVg==/oat classLoaderContext=DLC[];PCL[base.apk]{PCL[/system/framework/org.apache.http.legacy.jar]#PCL[/system/framework/com.android.location.provider.jar]#PCL[/system/framework/com.android.media.remotedisplay.jar]#PCL[/system_ext/framework/androidx.window.sidecar.jar]}
12-29 15:17:10.593   468   468 V installd: DexInv: --- BEGIN '/data/app/~~FEZaAkDMg6vLVRLa_atrbg==/com.google.android.gms-1k83zXEWYEbrj3E6WcAlVg==/split_MapsDynamite_installtime.apk' ---
12-29 15:17:10.594   468   468 V installd: Running /apex/com.android.art/bin/dex2oat64 in=split_MapsDynamite_installtime.apk out=/data/app/~~FEZaAkDMg6vLVRLa_atrbg==/com.google.android.gms-1k83zXEWYEbrj3E6WcAlVg==/oat/x86_64/split_MapsDynamite_installtime.odex
12-29 15:17:10.595   357   450 D goldfish-address-space: claimShared: Ask to claim region [0x3f6f76000 0x3f7486000]
12-29 15:17:10.609  8908  8908 W dex2oat64: Unexpected CPU variant for X86 using defaults: x86_64
12-29 15:17:10.609  8908  8908 W dex2oat64: Mismatch between dex2oat instruction set features to use (ISA: X86_64 Feature string: -ssse3,-sse4.1,-sse4.2,-avx,-avx2,-popcnt) and those from CPP defines (ISA: X86_64 Feature string: ssse3,sse4.1,sse4.2,-avx,-avx2,popcnt) for the command line:
12-29 15:17:10.609  8908  8908 W dex2oat64: /apex/com.android.art/bin/dex2oat64 --zip-fd=7 --zip-location=split_MapsDynamite_installtime.apk --oat-fd=8 --oat-location=/data/app/~~FEZaAkDMg6vLVRLa_atrbg==/com.google.android.gms-1k83zXEWYEbrj3E6WcAlVg==/oat/x86_64/split_MapsDynamite_installtime.odex --input-vdex-fd=-1 --output-vdex-fd=9 --dm-fd=12 --profile-file-fd=11 --swap-fd=10 --classpath-dir=/data/app/~~FEZaAkDMg6vLVRLa_atrbg==/com.google.android.gms-1k83zXEWYEbrj3E6WcAlVg== --class-loader-context=DLC[];PCL[base.apk]{PCL[/system/framework/org.apache.http.legacy.jar]#PCL[/system/framework/com.android.location.provider.jar]#PCL[/system/framework/com.android.media.remotedisplay.jar]#PCL[/system_ext/framework/androidx.window.sidecar.jar]} --compact-dex-level=none --instruction-set=x86_64 --instruction-set-features=default --instruction-set-variant=x86_64 --compiler-filter=speed-profile --compilation-reason=install-dm --max-image-block-size=524288 --resolve-startup-const-strings=true --generate-mini-debug-info --runtime-arg -Xtarget-sdk-version:37 --runtime-arg -Xhidden-api-policy:enabled --runtime-arg -Xms64m --runtime-arg -Xmx512m
12-29 15:17:10.610  8908  8908 I dex2oat64: /apex/com.android.art/bin/dex2oat64 --input-vdex-fd=-1 --output-vdex-fd=9 --dm-fd=12 --profile-file-fd=11 --classpath-dir=/data/app/~~FEZaAkDMg6vLVRLa_atrbg==/com.google.android.gms-1k83zXEWYEbrj3E6WcAlVg== --class-loader-context=DLC[];PCL[base.apk]{PCL[/system/framework/org.apache.http.legacy.jar]#PCL[/system/framework/com.android.location.provider.jar]#PCL[/system/framework/com.android.media.remotedisplay.jar]#PCL[/system_ext/framework/androidx.window.sidecar.jar]} --compact-dex-level=none --compiler-filter=speed-profile --compilation-reason=install-dm --max-image-block-size=524288 --resolve-startup-const-strings=true --generate-mini-debug-info
--- brawlstars log tail (probe) ---
12-29 15:16:59.756   527  2286 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 15:16:59.810   527   573 I ActivityManager: Start proc 8786:com.supercell.brawlstars/u0a150 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 15:16:59.880  7845  7845 I Finsky  : [2] Received an install/uninstall event for package com.supercell.brawlstars
12-29 15:17:00.625   527  2185 I WindowManager: finishDrawing of orientation change: Window{98eee54 u0 Splash Screen com.supercell.brawlstars} 102ms
12-29 15:17:00.651   527   565 I WindowManager: Screen frozen for +556ms due to Window{98eee54 u0 Splash Screen com.supercell.brawlstars}
12-29 15:17:01.184  8836  8836 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 8836 (cell.brawlstars), pid 8836 (cell.brawlstars)
12-29 15:17:01.484  8843  8843 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 15:17:01.484  8843  8843 F DEBUG   : pid: 8836, tid: 8836, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 15:17:04.543   527   593 I PackageManager: Integrity check passed for file:///data/app/vmdl2069958972.tmp
12-29 15:17:10.585  8786  8806 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8786
12-29 15:17:10.589   527  2286 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:17:10.636   527  2286 I ActivityManager: Process com.supercell.brawlstars (pid 8786) has died: fg  TOP 
12-29 15:17:10.642   527  2286 W InputManager-JNI: Input channel object '98eee54 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:17:11.219   527   564 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{67e0f8e u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 15:17:11.421  7845  7935 I Finsky  : [93] Asset module broadcast after update successful for package com.google.android.gms.
12-29 15:17:12.878  8937  9104 W ConfigFileUtils: Failed to read asset ChimeraModuleSetList.pb: java.io.FileNotFoundException: ChimeraModuleSetList.pb
--- logcat crashed pid 8786 (probe) ---
--------- beginning of main
12-29 15:16:59.779  8786  8786 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 15:16:59.881  8786  8786 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 15:17:00.450  8786  8786 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 15:17:00.540  8786  8786 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10150; state: ENABLED
12-29 15:17:00.577  8786  8786 W cell.brawlstar: Entry not found
12-29 15:17:00.577  8786  8786 W cell.brawlstar: Entry not found
12-29 15:17:00.577  8786  8786 W cell.brawlstar: Entry not found
12-29 15:17:00.578  8786  8786 W cell.brawlstar: Entry not found
12-29 15:17:10.583  8786  8806 E Report  : Exiting: 
12-29 15:17:10.583  8786  8806 E Report  : qo.G: !null
12-29 15:17:10.583  8786  8806 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 15:17:10.583  8786  8806 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 15:17:10.583  8786  8806 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 15:17:10.585  8786  8806 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:17:10.585  8786  8806 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8786
12-29 15:17:10.585  8786  8806 E AndroidRuntime: qo.G: !null
12-29 15:17:10.585  8786  8806 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:17:10.585  8786  8806 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:17:10.585  8786  8806 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:17:10.622  8786  8806 I Process : Sending signal. PID: 8786 SIG: 9
==> strategy filtered/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=1 files=5
Success
Unknown command: set-installer-packagename
installer now: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 15:17:17.039
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10151
        ApplicationExitInfo #0:
          timestamp=2026-12-29 15:17:39.563
          pid=10134
          realUid=10151
          packageUid=10151
          definingUid=10151
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=0.00
          rss=0.00
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 15:17:39.562 10134 10151 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:17:39.562 10134 10151 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10134
12-29 15:17:39.562 10134 10151 E AndroidRuntime: qo.G: !null
12-29 15:17:39.562 10134 10151 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:17:39.562 10134 10151 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:17:39.562 10134 10151 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:17:39.563   527 10227 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 15:17:39.564   527  2286 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:17:39.565   357   450 D goldfish-address-space: claimShared: Ask to claim region [0x3f70f7000 0x3f7607000]
12-29 15:17:39.574   527   572 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 15:17:39.574 10134 10151 I Process : Sending signal. PID: 10134 SIG: 9
12-29 15:17:39.578   527  6300 D HostConnection: createUnique: call
12-29 15:17:39.583   527  6300 D HostConnection: HostConnection::get() New Host Connection established 0x743aa5ce3b90, tid 6300
12-29 15:17:39.592   527  3778 I ActivityManager: Process com.supercell.brawlstars (pid 10134) has died: fg  TOP 
12-29 15:17:39.593   527   574 I libprocessgroup: Successfully killed process cgroup uid 10151 pid 10134 in 0ms
12-29 15:17:39.594   527  3778 W InputManager-JNI: Input channel object 'fc4f3c2 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:17:39.598   527  6300 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 15:17:39.605   341   341 I Zygote  : Process 10134 exited due to signal 9 (Killed)
12-29 15:17:39.606  8937 10228 I DropBoxUtil: (REDACTED) Reading dropbox entry with tag %s and timestamp %d
--- brawlstars log tail (probe) ---
12-29 15:17:28.733   527  2385 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 15:17:28.753   527   573 I ActivityManager: Start proc 10134:com.supercell.brawlstars/u0a151 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 15:17:30.121 10155 10155 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 10155 (cell.brawlstars), pid 10155 (cell.brawlstars)
12-29 15:17:30.255 10160 10160 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 15:17:30.255 10160 10160 F DEBUG   : pid: 10155, tid: 10155, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 15:17:33.242  9100  9751 I Finsky  : [110] Initialized AssetModuleDownloader.
12-29 15:17:39.562 10134 10151 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10134
12-29 15:17:39.564   527  2286 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:17:39.592   527  3778 I ActivityManager: Process com.supercell.brawlstars (pid 10134) has died: fg  TOP 
12-29 15:17:39.594   527  3778 W InputManager-JNI: Input channel object 'fc4f3c2 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:17:40.065   527   564 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{1889667 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- logcat crashed pid 10134 (probe) ---
--------- beginning of main
12-29 15:17:28.788 10134 10134 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 15:17:28.845 10134 10134 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 15:17:29.484 10134 10134 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 15:17:29.534 10134 10134 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10151; state: ENABLED
12-29 15:17:29.555 10134 10134 W cell.brawlstar: Entry not found
12-29 15:17:29.555 10134 10134 W cell.brawlstar: Entry not found
12-29 15:17:29.555 10134 10134 W cell.brawlstar: Entry not found
12-29 15:17:29.555 10134 10134 W cell.brawlstar: Entry not found
12-29 15:17:39.562 10134 10151 E Report  : Exiting: 
12-29 15:17:39.562 10134 10151 E Report  : qo.G: !null
12-29 15:17:39.562 10134 10151 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 15:17:39.562 10134 10151 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 15:17:39.562 10134 10151 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 15:17:39.562 10134 10151 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:17:39.562 10134 10151 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10134
12-29 15:17:39.562 10134 10151 E AndroidRuntime: qo.G: !null
12-29 15:17:39.562 10134 10151 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:17:39.562 10134 10151 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:17:39.562 10134 10151 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:17:39.574 10134 10151 I Process : Sending signal. PID: 10134 SIG: 9
==> strategy filtered/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full installer=1 files=5
Success
Unknown command: set-installer-packagename
installer now: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 15:17:45.110
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10152
        ApplicationExitInfo #0:
          timestamp=2026-12-29 15:18:05.841
          pid=10434
          realUid=10152
          packageUid=10152
          definingUid=10152
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=0.00
          rss=0.00
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 15:18:05.840 10434 10452 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:18:05.840 10434 10452 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10434
12-29 15:18:05.840 10434 10452 E AndroidRuntime: qo.G: !null
12-29 15:18:05.840 10434 10452 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:18:05.840 10434 10452 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:18:05.840 10434 10452 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:18:05.841   527 10461 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 15:18:05.841   527  2385 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:18:05.843   357   450 D goldfish-address-space: claimShared: Ask to claim region [0x3f78fb000 0x3f7e0b000]
12-29 15:18:05.857 10434 10452 I Process : Sending signal. PID: 10434 SIG: 9
12-29 15:18:05.858   527   572 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 15:18:05.867   527  2117 I ActivityManager: Process com.supercell.brawlstars (pid 10434) has died: fg  TOP 
12-29 15:18:05.867   527   574 I libprocessgroup: Successfully killed process cgroup uid 10152 pid 10434 in 0ms
12-29 15:18:05.872   527  2117 W InputManager-JNI: Input channel object '13b0acd Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:18:05.873   341   341 I Zygote  : Process 10434 exited due to signal 9 (Killed)
12-29 15:18:05.890   527  2117 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=17 attached=false
12-29 15:18:05.890   527  2117 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=17 attached=false
12-29 15:18:05.899   357   450 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 15:18:05.902  8937 10464 I DropBoxUtil: (REDACTED) Reading dropbox entry with tag %s and timestamp %d
--- brawlstars log tail (probe) ---
12-29 15:17:55.069   527  2385 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 15:17:55.096   527   573 I ActivityManager: Start proc 10434:com.supercell.brawlstars/u0a152 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 15:17:56.265 10454 10454 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 10454 (cell.brawlstars), pid 10454 (cell.brawlstars)
12-29 15:17:56.356 10457 10457 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 15:17:56.356 10457 10457 F DEBUG   : pid: 10454, tid: 10454, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 15:18:05.840 10434 10452 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10434
12-29 15:18:05.841   527  2385 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:18:05.867   527  2117 I ActivityManager: Process com.supercell.brawlstars (pid 10434) has died: fg  TOP 
12-29 15:18:05.872   527  2117 W InputManager-JNI: Input channel object '13b0acd Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:18:06.342   527   564 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{ad39f1b u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- logcat crashed pid 10434 (probe) ---
--------- beginning of main
12-29 15:17:55.122 10434 10434 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 15:17:55.228 10434 10434 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 15:17:55.766 10434 10434 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 15:17:55.782 10434 10434 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10152; state: ENABLED
12-29 15:17:55.819 10434 10434 W cell.brawlstar: Entry not found
12-29 15:17:55.820 10434 10434 W cell.brawlstar: Entry not found
12-29 15:17:55.820 10434 10434 W cell.brawlstar: Entry not found
12-29 15:17:55.820 10434 10434 W cell.brawlstar: Entry not found
12-29 15:18:05.840 10434 10452 E Report  : Exiting: 
12-29 15:18:05.840 10434 10452 E Report  : qo.G: !null
12-29 15:18:05.840 10434 10452 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 15:18:05.840 10434 10452 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 15:18:05.840 10434 10452 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 15:18:05.840 10434 10452 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:18:05.840 10434 10452 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10434
12-29 15:18:05.840 10434 10452 E AndroidRuntime: qo.G: !null
12-29 15:18:05.840 10434 10452 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:18:05.840 10434 10452 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:18:05.840 10434 10452 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:18:05.857 10434 10452 I Process : Sending signal. PID: 10434 SIG: 9
==> strategy full/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
Success
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 15:18:11.374
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10153
        ApplicationExitInfo #0:
          timestamp=2026-12-29 15:18:31.177
          pid=10618
          realUid=10153
          packageUid=10153
          definingUid=10153
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=29MB
          rss=90MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 15:18:31.176 10618 10636 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:18:31.176 10618 10636 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10618
12-29 15:18:31.176 10618 10636 E AndroidRuntime: qo.G: !null
12-29 15:18:31.176 10618 10636 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:18:31.176 10618 10636 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:18:31.176 10618 10636 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:18:31.178   527 10663 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 15:18:31.178   527  1113 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:18:31.179   357   402 D goldfish-address-space: claimShared: Ask to claim region [0x3f6092000 0x3f65a2000]
12-29 15:18:31.189 10618 10636 I Process : Sending signal. PID: 10618 SIG: 9
12-29 15:18:31.190   527   572 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 15:18:31.198   527  1571 I ActivityManager: Process com.supercell.brawlstars (pid 10618) has died: fg  TOP 
12-29 15:18:31.198   527   574 I libprocessgroup: Successfully killed process cgroup uid 10153 pid 10618 in 0ms
12-29 15:18:31.203   341   341 I Zygote  : Process 10618 exited due to signal 9 (Killed)
12-29 15:18:31.208   527  1571 W InputManager-JNI: Input channel object '9037ec7 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:18:31.219   527  1571 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=18 attached=false
12-29 15:18:31.219   527  1571 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=18 attached=false
12-29 15:18:31.224  8937 10664 I DropBoxUtil: (REDACTED) Reading dropbox entry with tag %s and timestamp %d
12-29 15:18:31.229   357   402 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
--- brawlstars log tail (probe) ---
12-29 15:18:20.367  9100  9100 I Finsky  : [2] Received an install/uninstall event for package com.supercell.brawlstars
12-29 15:18:20.370   527  3487 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 15:18:20.441   527   573 I ActivityManager: Start proc 10618:com.supercell.brawlstars/u0a153 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 15:18:21.735 10638 10638 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 10638 (cell.brawlstars), pid 10638 (cell.brawlstars)
12-29 15:18:21.833 10641 10641 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 15:18:21.833 10641 10641 F DEBUG   : pid: 10638, tid: 10638, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 15:18:31.176 10618 10636 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10618
12-29 15:18:31.178   527  1113 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:18:31.198   527  1571 I ActivityManager: Process com.supercell.brawlstars (pid 10618) has died: fg  TOP 
12-29 15:18:31.208   527  1571 W InputManager-JNI: Input channel object '9037ec7 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:18:31.681   527   564 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{5c05565 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- logcat crashed pid 10618 (probe) ---
--------- beginning of main
12-29 15:18:20.427 10618 10618 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 15:18:20.480 10618 10618 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 15:18:21.106 10618 10618 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 15:18:21.124 10618 10618 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10153; state: ENABLED
12-29 15:18:21.165 10618 10618 W cell.brawlstar: Entry not found
12-29 15:18:21.165 10618 10618 W cell.brawlstar: Entry not found
12-29 15:18:21.165 10618 10618 W cell.brawlstar: Entry not found
12-29 15:18:21.165 10618 10618 W cell.brawlstar: Entry not found
12-29 15:18:31.176 10618 10636 E Report  : Exiting: 
12-29 15:18:31.176 10618 10636 E Report  : qo.G: !null
12-29 15:18:31.176 10618 10636 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 15:18:31.176 10618 10636 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 15:18:31.176 10618 10636 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 15:18:31.176 10618 10636 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:18:31.176 10618 10636 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10618
12-29 15:18:31.176 10618 10636 E AndroidRuntime: qo.G: !null
12-29 15:18:31.176 10618 10636 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:18:31.176 10618 10636 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:18:31.176 10618 10636 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:18:31.189 10618 10636 I Process : Sending signal. PID: 10618 SIG: 9
==> game install strategy used: none
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
game version:     versionName=56.250
game paths: package:/data/app/~~j0McwPEX6xxjLfoyOZdaEQ==/com.supercell.brawlstars-nBIS-H01a3T5JztGiAroFw==/base.apk package:/data/app/~~j0McwPEX6xxjLfoyOZdaEQ==/com.supercell.brawlstars-nBIS-H01a3T5JztGiAroFw==/split_config.arm64_v8a.apk package:/data/app/~~j0McwPEX6xxjLfoyOZdaEQ==/com.supercell.brawlstars-nBIS-H01a3T5JztGiAroFw==/split_config.en.apk package:/data/app/~~j0McwPEX6xxjLfoyOZdaEQ==/com.supercell.brawlstars-nBIS-H01a3T5JztGiAroFw==/split_config.mdpi.apk package:/data/app/~~j0McwPEX6xxjLfoyOZdaEQ==/com.supercell.brawlstars-nBIS-H01a3T5JztGiAroFw==/split_googleplay_asset_pack.apk 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)
