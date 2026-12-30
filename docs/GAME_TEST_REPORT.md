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

---
## Run 52617440909 (Linux/X64) — 2026-12-29T21:40:40Z — sha 2facac5
GAME_TEST_SCRIPT v4 (build.prop identity spoof + real pm set-installer + translation/abort evidence) host_date=2026-12-29T21:37:02Z
==> device: sdk_gphone64_x86_64 Android 12 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so screen=1080x1920
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=12.0
==> spoofing emulator identity via build.prop rewrite + reboot
--- indicator props (before) ---
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4202496]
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
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.build.id]: [SE1A.211212.001.B1]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.audio.primary]: [goldfish]
[ro.hardware.egl]: [emulation]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emulator64_x86_64_arm64]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
selinux_enforce=Enforcing uname_m=x86_64
cpuinfo_head: processor	: 0 vendor_id	: GenuineIntel cpu family	: 6 model		: 6 model name	: Android virtual processor 
adb root check uid=2000 remount_out=/system/bin/sh: remount: inaccessible or not found 
sed: /system/build.prop: Permission denied
edited /system/build.prop
build.prop files edited: 1
rebooting to apply spoofed identity...
boot_completed after 10s
post-reboot screen=1080x1920
--- indicator props (after) ---
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4202496]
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
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.build.id]: [SE1A.211212.001.B1]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.audio.primary]: [goldfish]
[ro.hardware.egl]: [emulation]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emulator64_x86_64_arm64]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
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
==> strategy dir=game-apks-x64 mode=filtered installer=1 files=5
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1969-12-31 19:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10148
        ApplicationExitInfo #0:
          timestamp=2026-12-29 16:38:10.924
          pid=4541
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
--- AndroidRuntime tail (probe) ---
12-29 16:38:10.904  4541  4619 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 16:38:10.904  4541  4619 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4541
12-29 16:38:10.904  4541  4619 E AndroidRuntime: qo.G: !null
12-29 16:38:10.904  4541  4619 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 16:38:10.904  4541  4619 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 16:38:10.904  4541  4619 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 16:38:10.918  1236  2018 E PhenotypeModule: PhenotypeModule.handlePhenotypeConfigurationUpdates():252 Get empty configurations.
12-29 16:38:10.922   531  5558 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 16:38:10.925   531  2044 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:38:10.934   418   617 D PermissionCache: checking android.permission.READ_FRAME_BUFFER for uid=1000 => granted (458 us)
12-29 16:38:10.936   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3f9fa4000 0x3fa4b4000]
12-29 16:38:10.960  1096  1694 I atxs    : Scheduling Phenotype for a PhenotypeSyncImmediately(12, com.google.android.finsky.instantapps) one off with window [1, 2] in seconds [CONTEXT service_id=51 ]
12-29 16:38:10.963  1236  2018 I PhenotypeModule: PhenotypeModule.lambda$fetchAndUpdate$1():220 fetchAndUpdate() : Success, hasFlags=true, flagCount=763, lastFetchStatus=December 29, 4:38 PM {reason=2, isFullFetch=false, success=true, isEmpty=true, isDelta=false, fetchedFlagsCount=0, deletedFlagsCount=0, updatedFlagsCount=0, totalTime=41}
12-29 16:38:11.051  2069  2456 D Volley  : [73] dnp.a: HTTP response for request=<[ ] https://play-fe.googleapis.com/fdfe/earlyUpdate 0x4be64f9b NORMAL 8> [lifetime=8064], [size=528], [rc=200], [retryCount=1]
12-29 16:38:11.077  4541  4619 I Process : Sending signal. PID: 4541 SIG: 9
12-29 16:38:11.078   418   418 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 16:38:11.085  1096  1694 E atwd    : Phenotype API error. Event # cngu@12bde5cd, EventCode: 5 [CONTEXT service_id=51 ]
12-29 16:38:11.085  1096  1694 E atwd    : atvi: 29501: Stale snapshot (change count changed - expected 2  but was 1)
12-29 16:38:11.085  1096  1694 E atwd    : 	at atwg.b(:com.google.android.gms@212423056@21.24.23 (190800-396046673):14)
--- brawlstars log tail (probe) ---
12-29 16:38:02.981  2069  2212 D GetConfigurationSnapsho: .dev,com.honeywell.oemconfig.qa,com.huawei.mdm.dpc,com.isafemobile.ismconfig,com.iwaylink.oemconfig,com.jlt.oemconfig,com.keyence.autoid.oemconfig.release,com.keyence.autoid.oemconfigs,com.lenovo.oemconfig.dev,com.lenovo.oemconfig.rel,com.lge.oemconfig,com.meferi.oemconfig,com.microsoft.intune,com.microsoft.oemconfig,com.microsoft.surface.config,com.microsoft.surface.oemconfig,com.microsoft.surface.oemconfig.cnry,com.mobiiot.managedconfigurations,com.mobiiot.oem.managedconfigurations,com.motorola.oemconfig.demo,com.motorola.oemconfig.rel,com.motorolasolutions.lexoemconfig,com.oemconfig.janam,com.panasonic.mobile.demo_oemconfig,com.panasonic.mobile.oemconfig,com.panasonic.mobile.oemconfig.internal,com.pointmobile.emkitagent,com.rhinomobility.config,com.rhinomobility.oemc,com.rhinomobility.oemconfig,com.samsung.android.knox.kpu.beta,com.samsung.android.knox.kpu.demo,com.samsung.android.knox.kpu.poc,com.seuic.seuicoemconfig,com.sonim.oemappconfig,com.spectralink.barcode.service,com.spectralink.buttons,com.spectralink.slnkdevicesettings,com.spectralink.slnkdevicesettingstest,com.spectralink.slnklogger,com.spectralink.slnkvqo,com.st_oct.oemconfigtest,com.unitech.oemconfig,com.unitech.oemconfig.betatest,com.urovo.oemconfig,com.urovo.oemconfigs,com.xiaomi.oemconfig,com.zebra.enrollmentmgr,com.zebra.oemconfig.beta1,com.zebra.oemconfig.common,com.zebra.oemconfig.common.beta,com.zebra.oemconfig.release,com.zebra.oemconfig.workaround,device.apps.emkitagent,ezhu.oemconfig.test,jp.co.sharp.android.shoemconfig,jp.co.sharp.android.shoemconfig2,jp.kyocera.corp.manager,jp.kyocera.enterprisedeviceconfig,net.ezkit.oemconfig,net.m3mobile.app.oemconfig,com.google.android.apps.pixel.configurator', 4, 0), Flag(AppRestrictions__disable_setting_app_restrictions_via_dpm, true, 2, 0), Flag(AppsHomeFeed__enable_ahc_preinflation, false, 2, 0), Flag(AppsModularMdp__enable_primary_style_cta_button, false, 2, 0), Flag(ArtProfiles__art_upload_installed_app_info, true, 2, 0), Flag(ArtProfiles__art_upload_optimizing_profiles_max_daily_size_bytes, 2097152, 1, 0), Flag(ArtProfiles__art_upload_optimizing_profiles_max_profile_size_bytes, 1048576, 1, 0), Flag(ArtProfiles__art_upload_optimizing_profiles_sample_threshold, 100, 1, 0), Flag(ArtProfiles__art_upload_optimizing_profiles_snapshot_timeout_seconds, 3, 1, 0), Flag(ArtProfiles__enable_art_upload_app_must_have_code, true, 2, 0), Flag(ArtistRadioStation__enable_artist_radio_station, true, 2, 0), Flag(AssetModules__asset_module_destructive_autoupdates, false, 2, 0), Flag(AssetModules__asset_module_destructive_autoupdates_min_priority, 2, 1, 0), Flag(AssetModules__asset_module_destructive_autoupdates_package_controller, '', 4, 0), Flag(AssetModules__asset_module_download_importance_threshold, 100, 1, 0), Flag(AssetModules__asset_module_fast_follow_size_check_buffer_mb, -300, 1, 0), Flag(AssetModules__asset_module_foreground_extraction_service_timeout_ms, 600000, 1, 0), Flag(AssetModules__asset_module_garbage_collection_timeout_ms, 604800000, 1, 0), Flag(AssetModules__asset_module_package_controller, '-', 4, 0), Flag(AssetModules__asset_module_patching_enabled, true, 2, 0), Flag(AssetModules__asset_module_phonesky_keep_alive_timeout_ms, 10000, 1, 0), Flag(AssetModules__asset_module_rate_limit_ms, 1000, 1, 0), Flag(AssetModules__asset_module_rate_limit_threshold, 60, 1, 0), Flag(AssetModules__asset_module_rate_limit_window_ms, 60000, 1, 0), Flag(AssetModules__asset_module_skip_fast_follow_on_mobile_data, true, 2, 0), Flag(AssetModules__asset_module_upfront_size_check_buffer_mb, 100, 1, 0), Flag(AssetModules__asset_only_updates_client, true, 2, 0), Flag(AssetModules__extraction_service_anr_bugfix, true, 2, 0), Flag(AssetModules__fix_session_restoring_for_app_data_clear, true, 2, 0), Flag(AssetModules__killswitch_asset_module_size_preprocessor, false, 2, 0), Flag(AssetModules__old_extraction_logic_version_controller, 'CgMAlFU', 5, 0), Flag(AssetModules__play_core_size_check_buffer_bugfix, true, 2, 0), Flag(AssetModules__resend_re
12-29 16:38:02.981  2069  2212 D GetConfigurationSnapsho: source_manager_callbacks_when_recycling_session, true, 2, 0), Flag(AssetModules__respect_phonesky_download_preferences_persistent, true, 2, 0), Flag(AssetModules__stop_bundle_information_killswitch, false, 2, 0), Flag(AssetModules__use_extractor_stream, true, 2, 0), Flag(AuthenticationReady__enable_enforce_strong_biometric_auth, false, 2, 0), Flag(AutoUpdateCodegen__app_freshness_hygiene_min_latency, 'CLAJ', 5, 0), Flag(AutoUpdateCodegen__apply_autoupdate_db_optimization, true, 2, 0), Flag(AutoUpdateCodegen__cancel_queued_auto_installs_when_disable_auto_update, true, 2, 0), Flag(AutoUpdateCodegen__collect_update_failure_history, true, 2, 0), Flag(AutoUpdateCodegen__dark_launch_server_policy_logging_delay_ms, 10000, 1, 0), Flag(AutoUpdateCodegen__disable_auto_update_foreground_check, true, 2, 0), Flag(AutoUpdateCodegen__disable_auto_update_hygiene_job, false, 2, 0), Flag(AutoUpdateCodegen__disable_auto_update_mainline_rollback_check, false, 2, 0), Flag(AutoUpdateCodegen__enable_app_update_metrics_v2, true, 2, 0), Flag(AutoUpdateCodegen__enable_auto_update_ar, true, 2, 0), Flag(AutoUpdateCodegen__enable_auto_update_event_policy_logging, true, 2, 0), Flag(AutoUpdateCodegen__enable_auto_update_ranking_score, true, 2, 0), Flag(AutoUpdateCodegen__enable_bg_thread_on_autoupdate_items_generation, false, 2, 0), Flag(AutoUpdateCodegen__enable_cancel_pending_shared_libraries, true, 2, 0), Flag(AutoUpdateCodegen__enable_combined_item_store_get_item_call, true, 2, 0), Flag(AutoUpdateCodegen__enable_custom_param_for_auto_update_volley_cache, true, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_call_autoupdate_before_bulkdetails, true, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_gmscore_server_policy, false, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_mainline_server_policy, false, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_phone_basic_server_policy, false, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_rollout_policy_comparison, false, 2, 0), Flag(AutoUpdateCodegen__enable_gmscore_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_historical_discovered_and_update_time_collection, true, 2, 0), Flag(AutoUpdateCodegen__enable_install_event_policy_logging, true, 2, 0), Flag(AutoUpdateCodegen__enable_isotope_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_mainline_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_phenotype_rapid_auto_update_listing, true, 2, 0), Flag(AutoUpdateCodegen__enable_phone_basic_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_phone_kiosk_mode_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_unauth_bug_fix, true, 2, 0), Flag(AutoUpdateCodegen__enable_update_check_time_track, true, 2, 0), Flag(AutoUpdateCodegen__enable_update_checker_dfe_notification, true, 2, 0), Flag(AutoUpdateCodegen__gmscore_canary_charging_relax_threshold_ms, 0, 1, 0), Flag(AutoUpdateCodegen__gmscore_canary_idle_relax_threshold_ms, 7200000, 1, 0), Flag(AutoUpdateCodegen__gmscore_canary_idle_relaxation_threshold_ms, 0, 1, 0), Flag(AutoUpdateCodegen__gmscore_canary_wifi_charger_relaxation_threshold_ms, 0, 1, 0), Flag(AutoUpdateCodegen__gmscore_canary_wifi_relax_threshold_ms, 7200000, 1, 0), Flag(AutoUpdateCodegen__gmscore_charging_relax_threshold_ms, 259200000, 1, 0), Flag(AutoUpdateCodegen__gmscore_idle_relax_threshold_ms, 345600000, 1, 0), Flag(AutoUpdateCodegen__gmscore_wifi_relax_threshold_ms, 172800000, 1, 0), Flag(AutoUpdateCodegen__historical_days_list_for_staleness_detail, 'CgIBBw', 5, 0), Flag(AutoUpdateCodegen__killswitch_cancel_pending_install, true, 2, 0), Flag(AutoUpdateCodegen__killswitch_include_freshness_data_for_fresh_apps, false, 2, 0), Flag(AutoUpdateCodegen__killswitch_mainline_rollout_policy_on_autoupdate, false, 2, 0), Flag(AutoUpdateCodegen__log_null_item, false, 2, 0), Flag(AutoUpdateCodegen__log_skipped_auto_update_allowed_packages, '', 5, 0), Flag(AutoUpdateCodegen__mainline_spl_packages, 'CiFjb20uZ29vZ2xlLmFuZHJvaWQubW9kdWxlbWV0YWRhdGEKHmNvbS5nb29nbGUubWFpbmxpbmUu
12-29 16:38:02.981  2069  2212 D GetConfigurationSnapsho: sim_state_listeners_event_job_logic, true, 2, 0), Flag(EventTasks__enable_sim_state_changed_event, true, 2, 0), Flag(EventTasks__event_job_on_event_future_timeout, 'CJYB', 5, 0), Flag(Everglades__card_actions_longpress_log, true, 2, 0), Flag(Everglades__enable_everglades, true, 2, 0), Flag(ExperimentFramework__enable_device_config_upload_for_all_unauth, false, 2, 0), Flag(ExposureNotificationClient__ms_delay_for_fallback_apps, 1500, 1, 0), Flag(ExposureNotificationClient__version_regex, '(1[7-9].*)|([2-9].+)', 4, 0), Flag(FEMigration__enable_fe_base_url, true, 2, 0), Flag(Family__enable_books_sharing, true, 2, 0), Flag(Family__enable_family_apps_sharing, true, 2, 0), Flag(Family__enable_family_onboarding, true, 2, 0), Flag(Family__enable_movies_sharing, true, 2, 0), Flag(Family__enable_user_settings_hidden_apps_retriever, false, 2, 0), Flag(FastAppReinstallIpd__enable_fast_app_reinstall_my_apps, false, 2, 0), Flag(FetchBillingUiInstructions__enable_fetch_billing_ui_instructions, true, 2, 0), Flag(FifeImage__ttl_in_days, 15, 1, 0), Flag(FileByFile__required_fbf_compression_levels, 'CgIGCQ', 5, 0), Flag(FilledStyleButtonRipple__enable_filled_style_button_ripple_fix, true, 2, 0), Flag(FinskyLog__enable_extra_finsky_logging_start_up, false, 2, 0), Flag(FirstPartyOnPbl__enable_first_party_on_pbl, true, 2, 0), Flag(FirstPartyOnPbl__first_party_on_pbl_enabled_package, '', 4, 0), Flag(FixLoggingContextForking__authenticated_activity_default_lc_fork, false, 2, 0), Flag(FixMyAppsExtraBulkDetailsCalls__is_enabled, true, 2, 0), Flag(FixMyAppsV2StopAll__is_enabled, true, 2, 0), Flag(FixSearchSuggestionBackButtonLogging__search_suggestions_back_button_logging, true, 2, 0), Flag(FixedBottomSheet__enable_reflow_button_set_background_for_animation, true, 2, 0), Flag(FloatingHighlightsRow__disable_fhr_auto_scrolling, false, 2, 0), Flag(ForeverExperiments__enable_hiding_download_count_in_details_title, true, 2, 0), Flag(FoundersPackPreorder__enable_claim_founders_pack_notification, false, 2, 0), Flag(FoundersPackPreorder__enable_founders_pack_preorder, false, 2, 0), Flag(FoundersPackPreorder__founders_pack_notification_data, '', 5, 0), Flag(FoundersPackPreorder__show_original_price, false, 2, 0), Flag(FreeAcquire__enable_bottom_sheet_aia_quick_install, true, 2, 0), Flag(FreeAcquire__enable_bottom_sheet_apps_permissions, true, 2, 0), Flag(FreeAcquire__enable_bottom_sheet_sweeper, false, 2, 0), Flag(FreeAcquire__enable_decouple_free_from_activity_for_alley_oop, true, 2, 0), Flag(FreeAcquire__enable_dependency_install_ui_jank, true, 2, 0), Flag(FreeAcquire__enable_pre_app_logging_fix, true, 2, 0), Flag(FreeAcquire__enable_prompt_for_fop, true, 2, 0), Flag(FreeAcquire__whitelisted_packages_to_skip_prompt_for_fop, 'Chtnb3YubWljaGlnYW4uTWlDb3ZpZEV4cG9zdXIKHGVkdS51dy5jb21tb25jaXJjbGUucmVzZWFyY2gKF2tyLmdvLmtkY2EuY292aWQxOS5nYWVuCgxtbi5jb3ZpZC5hcHA', 5, 0), Flag(FullStackIntegrity__is_enabled, false, 2, 0), Flag(GameSdkDeviceInfo__enable_collection, false, 2, 0), Flag(GameplayVideos__enable_hype_panel, false, 2, 0), Flag(GameplayVideos__enabled_package_name, '', 4, 0), Flag(GatewayEarlyDiversion__client_diverted_server_features, '', 5, 0), Flag(GmscoreCompliance__activities_to_block_on_uncertified_devices, 'CgxNYWluQWN0aXZpdHkKHU1hcmtldERlZXBMaW5rSGFuZGxlckFjdGl2aXR5ChlMaWdodFB1cmNoYXNlRmxvd0FjdGl2aXR5ChxGYW1pbHlNZW1iZXJTZXR0aW5nc0FjdGl2aXR5Ch9JbnN0YW50QXBwc0luc3RhbGxFbnRyeUFjdGl2aXR5ChZJbmxpbmVBcHBEZXRhaWxzRGlhbG9nChtVbmF1dGhlbnRpY2F0ZWRNYWluQWN0aXZpdHk', 5, 0), Flag(GmscoreCompliance__query_gms_on_app_start, true, 2, 0), Flag(GmscoreRecovery__phonesky_recover_gmscore_target_versions, '', 4, 0), Flag(GooglePlayProtect__enable_blocking_executor_for_install_verification, true, 2, 0), Flag(GooglePlayProtect__enable_client_warnings_autoscan, true, 2, 0), Flag(GooglePlayProtect__enable_default_on_play_protect_consent_model, true, 2, 0), Flag(GooglePlayProtect__enable_gpp_disable_banned, true, 2, 0), Flag(GooglePlayProtect__enable_gpp_installer_warnings_o_plus, false, 2
12-29 16:38:02.981  2069  2212 D GetConfigurationSnapsho: , 'CgEB', 5, 0), Flag(InstantCart__enable_in_store_prefetch_phonesky_backend, 'CgVCT09LUwoIUExBWVBBU1M', 5, 0), Flag(InstantCart__enable_new_cache_key_in_acquire_cache, true, 2, 0), Flag(InstantCart__enable_prefetch_for_yt_product_dummy, false, 2, 0), Flag(IntegrityService__add_caller_package_name_to_dg_extras, true, 2, 0), Flag(IntegrityService__app_access_risk_other_apps_capturing_signals, 'CgUEQxMPFQ', 5, 0), Flag(IntegrityService__app_access_risk_other_apps_controlling_signals, 'CgEI', 5, 0), Flag(IntegrityService__app_access_risk_play_or_system_apps_capturing_signals, 'CgUDBRIOFA', 5, 0), Flag(IntegrityService__app_access_risk_play_or_system_apps_controlling_signals, 'CgEH', 5, 0), Flag(IntegrityService__disable_package_controller, true, 2, 0), Flag(IntegrityService__droidguard_flow_name, 'pia_attest', 4, 0), Flag(IntegrityService__integrity_pgs_call_timeout_seconds, 300, 1, 0), Flag(IntegrityService__is_enabled, true, 2, 0), Flag(IntegrityService__nonce_max_length_bytes, 500, 1, 0), Flag(IntegrityService__nonce_min_length_bytes, 16, 1, 0), Flag(IntegrityService__other_apps_overlay_signals, 'CgEE', 5, 0), Flag(IntegrityService__package_controller, '+com.dynamic.integrity,com.dynamic.integrity.unity,com.dynamic.integrity.nativeapi,com.android.vending,com.gameinsight.gobandroid,com.googlenct.sample.nativegamepad,com.paytmmoney,com.truecaller,com.truecaller.debug,net.wooga.junes_journey_hidden_object_mystery_game', 4, 0), Flag(IntegrityService__play_or_system_apps_overlay_signals, 'CgED', 5, 0), Flag(IntegrityService__remediable_error_codes_exclusion_list, '', 5, 0), Flag(InternalSharing__enable_fix_account_selection_for_installed_internally_shared_apps, true, 2, 0), Flag(InternalSharing__enable_internal_sharing_link_in_resolved_link, true, 2, 0), Flag(InternalSharing__lowest_supported_sdk_version, 16, 1, 0), Flag(InternalSharing__show_warning_module_in_details_page, false, 2, 0), Flag(Ipc__enable_grpc_instant_app_upgrade_to_install, true, 2, 0), Flag(KidSeekingSearch__enable_escape_hatch, false, 2, 0), Flag(KidsAlleyOop__enable_app_available_if_owned, false, 2, 0), Flag(KidsAlleyOop__enable_description_module_details, true, 2, 0), Flag(KidsAlleyOop__enable_flag_item, false, 2, 0), Flag(KidsAlleyOop__enable_secondary_action_menu, true, 2, 0), Flag(KidsAlleyOop__unblockable_packages_whitelist, 'CiFjb20uZ29vZ2xlLmFuZHJvaWQuYXBwcy5raWRzLmhvbWUKJ2NvbS5nb29nbGUuYW5kcm9pZC5nb29nbGVxdWlja3NlYXJjaGJveA', 5, 0), Flag(KidsInfoPage__enable_header_extra_wide_image, false, 2, 0), Flag(KillSwitches__killswitch_clear_fragment_transaction_fade, true, 2, 0), Flag(KoreanAgeVerification__enable_skip_client_document_maturity_check_for_bottom_sheet, true, 2, 0), Flag(LandscapeBuyFlow__enable_launching_instrument_manager_in_full_screen_for_all_flows, false, 2, 0), Flag(LandscapeBuyFlow__enable_launching_instrument_manager_in_full_screen_for_fopless_user, false, 2, 0), Flag(LandscapeBuyFlow__enable_launching_instrument_manager_in_full_screen_for_in_app_purchase, false, 2, 0), Flag(LandscapeBuyFlow__landscape_buy_flow_test_codes, 'CgKtWA', 5, 0), Flag(LanguageSwitcher__enable_ulp_data_fetch, false, 2, 0), Flag(LanguageSwitcher__ulp_testing_override, '', 5, 0), Flag(LargeDownloadWarning__large_download_size_threshold_bytes, 157312000, 1, 0), Flag(LatencySequencerRedesign__custom_dimens_enabled_features, 'CgMEBQY', 5, 0), Flag(LatencySequencerRedesign__disable_use_first_event_page_sub_type_killswitch, false, 2, 0), Flag(LatencySequencerRedesign__disable_use_first_event_page_type_killswitch, false, 2, 0), Flag(LazyPreInflation__enable_check_scroll_idle_state, false, 2, 0), Flag(LazyPreInflation__enable_inflation_on_async_ads_cluster_ready, true, 2, 0), Flag(LazyPreInflation__enable_lazy_pre_inflation_globally, false, 2, 0), Flag(LazyPreInflation__enable_limit_view_type, true, 2, 0), Flag(LazyPreInflation__enable_modulo_preinflation, true, 2, 0), Flag(LazyPreInflation__enabled_clusters, 'CgYBAgMEBQY', 5, 0), Flag(LazyPreInflation__first_data_change_delay_ms, 300,
12-29 16:38:05.414  1275  1288 W MediaProvider: 	at com.android.providers.media.MediaProvider.openTypedAssetFileCommon(MediaProvider.java:7134)
12-29 16:38:05.414  1275  1288 W MediaProvider: 	at com.android.providers.media.MediaProvider.openTypedAssetFile(MediaProvider.java:7115)
12-29 16:38:05.414  1275  1288 W MediaProvider: 	at android.content.ContentProvider$Transport.openTypedAssetFile(ContentProvider.java:548)
12-29 16:38:07.184  1393  2233 W SingleHostAsyncVerifier: cvjt: DEADLINE_EXCEEDED: deadline exceeded after 7.983704494s. [buffered_nanos=7837798869, remote_addr=digitalassetlinks.googleapis.com/172.217.116.4:443]
12-29 16:38:07.185  1393  3263 W SingleHostAsyncVerifier: cvjt: DEADLINE_EXCEEDED: deadline exceeded after 7.981890765s. [buffered_nanos=7835740180, remote_addr=digitalassetlinks.googleapis.com/172.217.116.4:443]
12-29 16:38:07.246  1393  2231 W SingleHostAsyncVerifier: cvjt: DEADLINE_EXCEEDED: deadline exceeded after 7.987412429s. [buffered_nanos=7837678638, remote_addr=digitalassetlinks.googleapis.com/172.217.116.4:443]
12-29 16:38:09.041  2069  3740 I Finsky  : [140] ggg.a(2): Running asset module service cleaner
12-29 16:38:10.904  4541  4619 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4541
12-29 16:38:10.925   531  2044 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:38:11.140   531   810 I ActivityManager: Process com.supercell.brawlstars (pid 4541) has died: fg  TOP 
12-29 16:38:11.153   531   810 W InputManager-JNI: Input channel object '26f8f52 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:38:11.438   531   549 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{2be4925 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 16:38:11.288   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fc000000 0x3fc7e9000]
12-29 16:38:11.444   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fb3f1000 0x3fbbda000]
12-29 16:38:11.540   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fcfd2000 0x3fd7bb000]
12-29 16:38:11.733   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 16:38:11.742   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fc000000 0x3fc7e9000]
12-29 16:38:11.756   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fc7e9000 0x3fcfd2000]
12-29 16:38:11.809   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 16:38:11.818   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fb3f1000 0x3fbbda000]
12-29 16:38:11.890   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3f97bb000 0x3f9fa4000]
12-29 16:38:11.918   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe93000 0x3fbf18000]
12-29 16:38:11.991   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf8f000 0x3fbf96000]
12-29 16:38:12.011   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf96000 0x3fbf9d000]
12-29 16:38:12.014   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fbdee000 0x3fbdf5000]
12-29 16:38:12.018   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fbdf5000 0x3fbdfc000]
12-29 16:38:12.033   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3facee000 0x3fad73000]
12-29 16:38:12.113   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fbbda000 0x3fbc5f000]
12-29 16:38:12.138   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3facee000 0x3fad73000]
12-29 16:38:12.244   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc7b000 0x3fbcbe000]
12-29 16:38:12.260   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fbcbe000 0x3fbd01000]
12-29 16:38:12.338   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd01000 0x3fbd86000]
12-29 16:38:12.461   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe93000 0x3fbed6000]
12-29 16:38:16.166   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fcfd2000 0x3fd7bb000]
12-29 16:38:16.252  5821  5825 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 16:38:16.252  5821  5825 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 4541 (probe) ---
--------- beginning of main
12-29 16:37:59.984  4541  4541 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 16:38:00.044  4541  4541 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 16:38:00.858  4541  4541 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 16:38:00.868  4541  4541 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10148; state: ENABLED
12-29 16:38:00.892  4541  4541 W cell.brawlstar: Entry not found
12-29 16:38:00.892  4541  4541 W cell.brawlstar: Entry not found
12-29 16:38:00.892  4541  4541 W cell.brawlstar: Entry not found
12-29 16:38:00.893  4541  4541 W cell.brawlstar: Entry not found
12-29 16:38:10.904  4541  4619 E Report  : Exiting: 
12-29 16:38:10.904  4541  4619 E Report  : qo.G: !null
12-29 16:38:10.904  4541  4619 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 16:38:10.904  4541  4619 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 16:38:10.904  4541  4619 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 16:38:10.904  4541  4619 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 16:38:10.904  4541  4619 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 4541
12-29 16:38:10.904  4541  4619 E AndroidRuntime: qo.G: !null
12-29 16:38:10.904  4541  4619 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 16:38:10.904  4541  4619 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 16:38:10.904  4541  4619 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 16:38:11.077  4541  4619 I Process : Sending signal. PID: 4541 SIG: 9
==> strategy filtered/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 16:38:17.303
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10149
        ApplicationExitInfo #0:
          timestamp=2026-12-29 16:38:45.523
          pid=6431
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
12-29 16:38:45.521  6431  6454 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 16:38:45.521  6431  6454 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6431
12-29 16:38:45.521  6431  6454 E AndroidRuntime: qo.G: !null
12-29 16:38:45.521  6431  6454 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 16:38:45.521  6431  6454 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 16:38:45.521  6431  6454 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 16:38:45.524   531  6604 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 16:38:45.524   531  2047 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:38:45.529   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3f97bb000 0x3f9ccb000]
12-29 16:38:45.549   531   557 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 16:38:45.549   531   557 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 16:38:45.551  6431  6454 I Process : Sending signal. PID: 6431 SIG: 9
12-29 16:38:45.579   531  5562 D HostConnection: createUnique: call
12-29 16:38:45.580   418   418 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 16:38:45.580   531  5562 D HostConnection: HostConnection::get() New Host Connection established 0x7577cb6b4c90, tid 5562
12-29 16:38:45.589   531  5562 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 16:38:45.597   531  2044 I ActivityManager: Process com.supercell.brawlstars (pid 6431) has died: fg  TOP 
12-29 16:38:45.598   531   559 I libprocessgroup: Successfully killed process cgroup uid 10149 pid 6431 in 0ms
12-29 16:38:45.599   531  2044 W InputManager-JNI: Input channel object 'b6c0f9c Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
--- brawlstars log tail (probe) ---
12-29 16:38:49.849  6677  6717 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__default_rate_limit_threshold
12-29 16:38:49.849  6677  6717 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__device_verification_hygiene_job_force_run
12-29 16:38:49.849  6677  6717 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__droidguard_flow_name
12-29 16:38:49.849  6677  6717 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__enable_additional_logs
12-29 16:38:49.849  6677  6717 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__enable_hygiene_job
12-29 16:38:49.849  6677  6717 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__express_mode_hygiene_job_cloud_project
12-29 16:38:49.850  6677  6717 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__higher_rate_limit_packages
12-29 16:38:49.850  6677  6717 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__higher_rate_limit_threshold
12-29 16:38:49.850  6677  6717 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__lower_rate_limit_packages
12-29 16:38:49.850  6677  6717 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__lower_rate_limit_threshold
12-29 16:38:49.850  6677  6717 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__nonce_max_length_bytes
12-29 16:38:49.850  6677  6717 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__nonce_min_length_bytes
12-29 16:38:49.850  6677  6717 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__rate_limit_window_ms
12-29 16:38:49.850  6677  6717 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__remediable_error_codes_exclusion_list
12-29 16:38:49.860  6677  6717 D HeterodyneSyncer: updateFlag: com.google.android.finsky.stable, 83521960, 0, , DownloadService__asset_module_service_group_by_session
12-29 16:38:49.878  6677  6717 D HeterodyneSyncer: updateFlag: com.google.android.finsky.stable, 83521960, 3, , GameDetailsPage__enable_premium_game_orientation_assets
--- translation/abort lines (probe) ---
12-29 16:38:45.888   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3facee000 0x3fad73000]
12-29 16:38:45.930   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfb2000 0x3fbfb9000]
12-29 16:38:45.954   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fcfd2000 0x3fd7bb000]
12-29 16:38:45.998   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 16:38:46.036   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fcfd2000 0x3fd7bb000]
12-29 16:38:46.093   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 16:38:46.183   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 16:38:46.186   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78d000 0x3fef76000]
12-29 16:38:46.196   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfb9000 0x3fbfc0000]
12-29 16:38:46.248   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfc0000 0x3fbfc7000]
12-29 16:38:46.251   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3f9ccb000 0x3fa4b4000]
12-29 16:38:46.253   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfc7000 0x3fbfce000]
12-29 16:38:46.333   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fb3f1000 0x3fb476000]
12-29 16:38:46.362   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe93000 0x3fbed6000]
12-29 16:38:46.381   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fb476000 0x3fb4b9000]
12-29 16:38:46.477   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fbed6000 0x3fbf5b000]
12-29 16:38:46.530   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fb4b9000 0x3fb4fc000]
12-29 16:38:47.784  6677  6677 W android.vendin: Entry not found
12-29 16:38:48.109  6810  6810 W ding:backgroun: Entry not found
12-29 16:38:48.251  6869  6869 W t_app_installe: Entry not found
12-29 16:38:50.293  7184  7184 W ng:quick_launc: Entry not found
12-29 16:38:50.720   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fb4fc000 0x3fbce5000]
12-29 16:38:50.769  7228  7229 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 16:38:50.769  7228  7229 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 6431 (probe) ---
--------- beginning of main
12-29 16:38:34.177  6431  6431 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 16:38:34.279  6431  6431 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 16:38:35.348  6431  6431 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 16:38:35.399  6431  6431 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10149; state: ENABLED
12-29 16:38:35.417  6431  6431 W cell.brawlstar: Entry not found
12-29 16:38:35.482  6431  6431 W cell.brawlstar: Entry not found
12-29 16:38:35.482  6431  6431 W cell.brawlstar: Entry not found
12-29 16:38:35.483  6431  6431 W cell.brawlstar: Entry not found
12-29 16:38:45.517  6431  6454 E Report  : Exiting: 
12-29 16:38:45.517  6431  6454 E Report  : qo.G: !null
12-29 16:38:45.517  6431  6454 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 16:38:45.517  6431  6454 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 16:38:45.517  6431  6454 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 16:38:45.521  6431  6454 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 16:38:45.521  6431  6454 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6431
12-29 16:38:45.521  6431  6454 E AndroidRuntime: qo.G: !null
12-29 16:38:45.521  6431  6454 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 16:38:45.521  6431  6454 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 16:38:45.521  6431  6454 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 16:38:45.551  6431  6454 I Process : Sending signal. PID: 6431 SIG: 9
==> strategy filtered/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack installer=1 files=4
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 16:38:52.064
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10150
        ApplicationExitInfo #0:
          timestamp=2026-12-29 16:39:10.771
          pid=7528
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
          rss=93MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 16:39:10.770  7528  7559 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 16:39:10.770  7528  7559 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7528
12-29 16:39:10.770  7528  7559 E AndroidRuntime: qo.G: !null
12-29 16:39:10.770  7528  7559 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 16:39:10.770  7528  7559 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 16:39:10.770  7528  7559 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 16:39:10.771   531  7688 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 16:39:10.772   531  1594 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:39:10.773   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3f9ccb000 0x3fa1db000]
12-29 16:39:10.798   531   557 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 16:39:10.798   531   557 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 16:39:10.801  7528  7559 I Process : Sending signal. PID: 7528 SIG: 9
12-29 16:39:10.802   531  5562 D HostConnection: createUnique: call
12-29 16:39:10.811   418   418 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 16:39:10.815   531  5562 D HostConnection: HostConnection::get() New Host Connection established 0x7577cb6b39d0, tid 5562
12-29 16:39:10.828   531  5562 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 16:39:10.829   531  5562 W OpenGLRenderer: Failed to initialize 101010-2 format, error = EGL_SUCCESS
12-29 16:39:10.830   531  5562 D EGL_emulation: eglCreateContext: 0x7577cb6b1690: maj 3 min 0 rcv 3
12-29 16:39:10.831   531  5562 D EGL_emulation: eglMakeCurrent: 0x7577cb6b1690: ver 3 0 (tinfo 0x7579e0c18080) (first time)
--- brawlstars log tail (probe) ---
12-29 16:39:01.402  7564  7564 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 16:39:01.402  7564  7564 F DEBUG   : pid: 7561, tid: 7561, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 16:39:03.370  1498  1755 I A       : SmartDictation: isNgaSyncEnabled: false; enableFileGroupPopulator: false; requiresMddAssets: false
12-29 16:39:03.434  1498  1755 I A       : SmartDictation: isNgaSyncEnabled: false; enableFileGroupPopulator: false; requiresMddAssets: false
12-29 16:39:03.940  1498  1728 I A       : SmartDictation: isNgaSyncEnabled: false; enableFileGroupPopulator: false; requiresMddAssets: false
12-29 16:39:03.952  1498  1755 I A       : SmartDictation: isNgaSyncEnabled: false; enableFileGroupPopulator: false; requiresMddAssets: false
12-29 16:39:04.246   531   578 I PackageManager: Integrity check passed for file:///data/app/vmdl160245677.tmp
12-29 16:39:10.770  7528  7559 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7528
12-29 16:39:10.772   531  1594 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:39:10.868   531  2044 I ActivityManager: Process com.supercell.brawlstars (pid 7528) has died: fg  TOP 
12-29 16:39:10.871   531  2044 W InputManager-JNI: Input channel object '1a06d4f Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:39:11.273   531   549 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{96f05b0 u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 16:39:15.655  7706  7822 I PlayCore: UID: [10103]  PID: [7706] StandardIntegrity : warmUpIntegrityToken(815409574534)
12-29 16:39:15.658  7706  7965 I PlayCore: UID: [10103]  PID: [7706] StandardIntegrity : Initiate binding to the service.
12-29 16:39:15.662  7706  7706 I PlayCore: UID: [10103]  PID: [7706] StandardIntegrity : ServiceConnectionImpl.onServiceConnected(ComponentInfo{com.android.vending/com.google.android.finsky.expressintegrityservice.ExpressIntegrityService})
12-29 16:39:15.666  7706  7965 I PlayCore: UID: [10103]  PID: [7706] StandardIntegrity : linkToDeath
--- translation/abort lines (probe) ---
12-29 16:39:11.461   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfea000 0x3fbff1000]
12-29 16:39:11.526   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fbff1000 0x3fbff8000]
12-29 16:39:11.542   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fbff8000 0x3fbfff000]
12-29 16:39:11.569   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fbcd6000 0x3fbd5b000]
12-29 16:39:11.597   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe93000 0x3fbed6000]
12-29 16:39:11.612   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fbed6000 0x3fbf19000]
12-29 16:39:11.658   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf19000 0x3fbf9e000]
12-29 16:39:11.737   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fbcd6000 0x3fbd5b000]
12-29 16:39:11.784   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd5b000 0x3fbd9e000]
12-29 16:39:13.295  7706  7706 W android.vendin: Entry not found
12-29 16:39:13.295  7706  7706 W android.vendin: Entry not found
12-29 16:39:13.295  7706  7706 W android.vendin: Entry not found
12-29 16:39:13.295  7706  7706 W android.vendin: Entry not found
12-29 16:39:13.580  7799  7799 W ding:backgroun: Entry not found
12-29 16:39:13.581  7799  7799 W ding:backgroun: Entry not found
12-29 16:39:13.581  7799  7799 W ding:backgroun: Entry not found
12-29 16:39:13.581  7799  7799 W ding:backgroun: Entry not found
12-29 16:39:15.503  7910  7910 W ng:quick_launc: Entry not found
12-29 16:39:15.503  7910  7910 W ng:quick_launc: Entry not found
12-29 16:39:15.503  7910  7910 W ng:quick_launc: Entry not found
12-29 16:39:15.503  7910  7910 W ng:quick_launc: Entry not found
12-29 16:39:15.886   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fef76000 0x3ff75f000]
12-29 16:39:15.910  7979  7986 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 16:39:15.910  7979  7986 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 7528 (probe) ---
--------- beginning of main
12-29 16:38:59.996  7528  7528 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 16:39:00.123  7528  7528 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 16:39:00.638  7528  7528 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 16:39:00.729  7528  7528 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10150; state: ENABLED
12-29 16:39:00.759  7528  7528 W cell.brawlstar: Entry not found
12-29 16:39:00.759  7528  7528 W cell.brawlstar: Entry not found
12-29 16:39:00.760  7528  7528 W cell.brawlstar: Entry not found
12-29 16:39:10.769  7528  7559 E Report  : Exiting: 
12-29 16:39:10.769  7528  7559 E Report  : qo.G: !null
12-29 16:39:10.769  7528  7559 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 16:39:10.769  7528  7559 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 16:39:10.769  7528  7559 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 16:39:10.770  7528  7559 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 16:39:10.770  7528  7559 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7528
12-29 16:39:10.770  7528  7559 E AndroidRuntime: qo.G: !null
12-29 16:39:10.770  7528  7559 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 16:39:10.770  7528  7559 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 16:39:10.770  7528  7559 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 16:39:10.801  7528  7559 I Process : Sending signal. PID: 7528 SIG: 9
==> strategy nopack/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack installer=0 files=4
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 16:39:16.958
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10151
        ApplicationExitInfo #0:
          timestamp=2026-12-29 16:39:36.530
          pid=8413
          realUid=10151
          packageUid=10151
          definingUid=10151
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
12-29 16:39:36.528  8413  8430 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 16:39:36.528  8413  8430 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8413
12-29 16:39:36.528  8413  8430 E AndroidRuntime: qo.G: !null
12-29 16:39:36.528  8413  8430 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 16:39:36.528  8413  8430 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 16:39:36.528  8413  8430 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 16:39:36.530   531  8500 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 16:39:36.530   531  2036 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:39:36.532   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3f97bb000 0x3f9ccb000]
12-29 16:39:36.550   531   557 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 16:39:36.550  8413  8430 I Process : Sending signal. PID: 8413 SIG: 9
12-29 16:39:36.561   418   418 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 16:39:36.596   332   332 I Zygote  : Process 8413 exited due to signal 9 (Killed)
12-29 16:39:36.596   531  1594 I ActivityManager: Process com.supercell.brawlstars (pid 8413) has died: fg  TOP 
12-29 16:39:36.597   531   559 I libprocessgroup: Successfully killed process cgroup uid 10151 pid 8413 in 0ms
12-29 16:39:36.598   531  1594 W InputManager-JNI: Input channel object '9b5f470 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:39:36.602   531   637 W system_server: Unknown chunk type '200'.
12-29 16:39:36.603   531   637 W system_server: Unknown chunk type '200'.
12-29 16:39:36.604   531   637 W system_server: Unknown chunk type '200'.
--- brawlstars log tail (probe) ---
12-29 16:39:25.695   531   880 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 16:39:25.730   531   558 I ActivityManager: Start proc 8413:com.supercell.brawlstars/u0a151 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 16:39:27.167  8432  8432 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 8432 (cell.brawlstars), pid 8432 (cell.brawlstars)
12-29 16:39:27.278  8435  8435 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 16:39:27.278  8435  8435 F DEBUG   : pid: 8432, tid: 8432, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 16:39:30.966   531   578 I PackageManager: Integrity check passed for file:///data/app/vmdl159173656.tmp
12-29 16:39:36.528  8413  8430 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8413
12-29 16:39:36.530   531  2036 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:39:36.596   531  1594 I ActivityManager: Process com.supercell.brawlstars (pid 8413) has died: fg  TOP 
12-29 16:39:36.598   531  1594 W InputManager-JNI: Input channel object '9b5f470 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:39:37.033   531   549 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{bc36017 u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 16:39:39.005  7706  7783 I Finsky  : [75] Asset module broadcast after update successful for package com.google.android.gms.
12-29 16:39:39.478  8657  8803 W ConfigFileUtils: Failed to read asset ChimeraModuleSetList.pb: java.io.FileNotFoundException: ChimeraModuleSetList.pb
--- translation/abort lines (probe) ---
12-29 16:39:36.773   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfb3000 0x3fbfba000]
12-29 16:39:36.813   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fc000000 0x3fc7e9000]
12-29 16:39:36.890   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fc7e9000 0x3fcfd2000]
12-29 16:39:36.892   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfba000 0x3fbfc1000]
12-29 16:39:36.926   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfc1000 0x3fbfc8000]
12-29 16:39:36.968   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fb468000 0x3fbc51000]
12-29 16:39:37.042   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfc8000 0x3fbfcf000]
12-29 16:39:37.124   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3facee000 0x3fad73000]
12-29 16:39:37.177   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fb341000 0x3fb384000]
12-29 16:39:37.237   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fbcc8000 0x3fbd0b000]
12-29 16:39:37.246   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fad73000 0x3fadf8000]
12-29 16:39:37.360   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd0b000 0x3fbd4e000]
12-29 16:39:37.822  8501  8543 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 16:39:37.822  8501  8543 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
12-29 16:39:37.891   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3f9ccb000 0x3fa4b4000]
12-29 16:39:37.908   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fcfd2000 0x3fd7bb000]
12-29 16:39:37.909   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 16:39:40.068  8949  8949 W android.vendin: Entry not found
12-29 16:39:40.068  8949  8949 W android.vendin: Entry not found
12-29 16:39:40.068  8949  8949 W android.vendin: Entry not found
12-29 16:39:40.069  8949  8949 W android.vendin: Entry not found
12-29 16:39:41.678   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3f9ccb000 0x3fa4b4000]
12-29 16:39:41.739  9242  9248 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 16:39:41.740  9242  9248 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 8413 (probe) ---
--------- beginning of main
12-29 16:39:25.741  8413  8413 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 16:39:25.781  8413  8413 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 16:39:26.451  8413  8413 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 16:39:26.465  8413  8413 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10151; state: ENABLED
12-29 16:39:26.519  8413  8413 W cell.brawlstar: Entry not found
12-29 16:39:26.522  8413  8413 W cell.brawlstar: Entry not found
12-29 16:39:26.523  8413  8413 W cell.brawlstar: Entry not found
12-29 16:39:36.528  8413  8430 E Report  : Exiting: 
12-29 16:39:36.528  8413  8430 E Report  : qo.G: !null
12-29 16:39:36.528  8413  8430 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 16:39:36.528  8413  8430 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 16:39:36.528  8413  8430 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 16:39:36.528  8413  8430 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 16:39:36.528  8413  8430 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8413
12-29 16:39:36.528  8413  8430 E AndroidRuntime: qo.G: !null
12-29 16:39:36.528  8413  8430 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 16:39:36.528  8413  8430 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 16:39:36.528  8413  8430 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 16:39:36.550  8413  8430 I Process : Sending signal. PID: 8413 SIG: 9
==> strategy nopack/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full installer=1 files=5
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 16:39:43.019
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10152
        ApplicationExitInfo #0:
          timestamp=2026-12-29 16:40:05.766
          pid=9814
          realUid=10152
          packageUid=10152
          definingUid=10152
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
12-29 16:40:05.764  9814  9831 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 16:40:05.764  9814  9831 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9814
12-29 16:40:05.764  9814  9831 E AndroidRuntime: qo.G: !null
12-29 16:40:05.764  9814  9831 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 16:40:05.764  9814  9831 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 16:40:05.764  9814  9831 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 16:40:05.766   531  9847 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 16:40:05.766   531  1054 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:40:05.767   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3f9fa4000 0x3fa4b4000]
12-29 16:40:05.790  9814  9831 I Process : Sending signal. PID: 9814 SIG: 9
12-29 16:40:05.791   531  5562 D HostConnection: createUnique: call
12-29 16:40:05.792   531  5562 D HostConnection: HostConnection::get() New Host Connection established 0x7577cb6a3050, tid 5562
12-29 16:40:05.799   531  1734 I ActivityManager: Process com.supercell.brawlstars (pid 9814) has died: fg  TOP 
12-29 16:40:05.799   531   559 I libprocessgroup: Successfully killed process cgroup uid 10152 pid 9814 in 0ms
12-29 16:40:05.800   531  1734 W InputManager-JNI: Input channel object 'fd6d339 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:40:05.814   531  5562 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 16:40:05.815   418   418 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 16:40:05.815   332   332 I Zygote  : Process 9814 exited due to signal 9 (Killed)
12-29 16:40:05.823   531  5562 W OpenGLRenderer: Failed to initialize 101010-2 format, error = EGL_SUCCESS
--- brawlstars log tail (probe) ---
12-29 16:39:54.994   531  1054 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 16:39:55.031   531   558 I ActivityManager: Start proc 9814:com.supercell.brawlstars/u0a152 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 16:39:56.325  9833  9833 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 9833 (cell.brawlstars), pid 9833 (cell.brawlstars)
12-29 16:39:56.412  9836  9836 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 16:39:56.412  9836  9836 F DEBUG   : pid: 9833, tid: 9833, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 16:40:00.193  8949  9446 I Finsky  : [108] Initialized AssetModuleDownloader.
12-29 16:40:05.764  9814  9831 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9814
12-29 16:40:05.766   531  1054 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:40:05.799   531  1734 I ActivityManager: Process com.supercell.brawlstars (pid 9814) has died: fg  TOP 
12-29 16:40:05.800   531  1734 W InputManager-JNI: Input channel object 'fd6d339 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:40:06.273   531   549 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{16e703d u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 16:40:05.882   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3f97bb000 0x3f9fa4000]
12-29 16:40:05.968   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3facee000 0x3fad73000]
12-29 16:40:06.047   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfeb000 0x3fbff2000]
12-29 16:40:06.068   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fc000000 0x3fc7e9000]
12-29 16:40:06.137   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fc000000 0x3fc7e9000]
12-29 16:40:06.148   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fbff2000 0x3fbff9000]
12-29 16:40:06.222   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fb3f1000 0x3fbbda000]
12-29 16:40:06.257   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fbff9000 0x3fc000000]
12-29 16:40:06.289   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf7a000 0x3fbf81000]
12-29 16:40:06.323   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fc7e9000 0x3fcfd2000]
12-29 16:40:06.334   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fad73000 0x3fadf8000]
12-29 16:40:06.360   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fbcd6000 0x3fbd19000]
12-29 16:40:06.361  8605  9851 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 16:40:06.361  8605  9851 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
12-29 16:40:06.383   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3f97bb000 0x3f9fa4000]
12-29 16:40:06.418   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe8c000 0x3fbecf000]
12-29 16:40:06.422   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fcfd2000 0x3fd7bb000]
12-29 16:40:06.425   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 16:40:06.463   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd19000 0x3fbd9e000]
12-29 16:40:06.509   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fad73000 0x3fadf8000]
12-29 16:40:06.523   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd9e000 0x3fbde1000]
12-29 16:40:10.826   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 16:40:10.854  9864  9865 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 16:40:10.855  9864  9865 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 9814 (probe) ---
--------- beginning of main
12-29 16:39:55.049  9814  9814 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 16:39:55.121  9814  9814 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 16:39:55.674  9814  9814 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 16:39:55.709  9814  9814 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10152; state: ENABLED
12-29 16:39:55.743  9814  9814 W cell.brawlstar: Entry not found
12-29 16:39:55.747  9814  9814 W cell.brawlstar: Entry not found
12-29 16:39:55.747  9814  9814 W cell.brawlstar: Entry not found
12-29 16:39:55.747  9814  9814 W cell.brawlstar: Entry not found
12-29 16:40:05.764  9814  9831 E Report  : Exiting: 
12-29 16:40:05.764  9814  9831 E Report  : qo.G: !null
12-29 16:40:05.764  9814  9831 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 16:40:05.764  9814  9831 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 16:40:05.764  9814  9831 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 16:40:05.764  9814  9831 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 16:40:05.764  9814  9831 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9814
12-29 16:40:05.764  9814  9831 E AndroidRuntime: qo.G: !null
12-29 16:40:05.764  9814  9831 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 16:40:05.764  9814  9831 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 16:40:05.764  9814  9831 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 16:40:05.790  9814  9831 I Process : Sending signal. PID: 9814 SIG: 9
==> strategy full/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 16:40:11.451
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10153
        ApplicationExitInfo #0:
          timestamp=2026-12-29 16:40:33.295
          pid=9999
          realUid=10153
          packageUid=10153
          definingUid=10153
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
12-29 16:40:33.293  9999 10016 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 16:40:33.293  9999 10016 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9999
12-29 16:40:33.293  9999 10016 E AndroidRuntime: qo.G: !null
12-29 16:40:33.293  9999 10016 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 16:40:33.293  9999 10016 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 16:40:33.293  9999 10016 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 16:40:33.295   531 10025 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 16:40:33.295   531  2048 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:40:33.296   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fb3f1000 0x3fb901000]
12-29 16:40:33.317  9999 10016 I Process : Sending signal. PID: 9999 SIG: 9
12-29 16:40:33.338   418   418 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 16:40:33.342  8657 10028 I DropBoxUtil: (REDACTED) Reading dropbox entry with tag %s and timestamp %d
12-29 16:40:33.366   531  1354 I ActivityManager: Process com.supercell.brawlstars (pid 9999) has died: fg  TOP 
12-29 16:40:33.367   531   559 I libprocessgroup: Successfully killed process cgroup uid 10153 pid 9999 in 0ms
12-29 16:40:33.367   531  1354 W InputManager-JNI: Input channel object '50977b6 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:40:33.371   332   332 I Zygote  : Process 9999 exited due to signal 9 (Killed)
12-29 16:40:33.373   531  1354 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=15 attached=false
12-29 16:40:33.373   531  1354 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=15 attached=false
12-29 16:40:33.382   531  2048 W ActivityManager: Unable to start service Intent { act=android.service.smartspace.SmartspaceService cmp=com.google.android.as/com.google.android.apps.miphone.aiai.app.AiAiSmartspaceService } U=0: not found
--- brawlstars log tail (probe) ---
12-29 16:40:22.353   531  2029 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 16:40:22.462   531   558 I ActivityManager: Start proc 9999:com.supercell.brawlstars/u0a153 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 16:40:23.865 10018 10018 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 10018 (cell.brawlstars), pid 10018 (cell.brawlstars)
12-29 16:40:23.965 10021 10021 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 16:40:23.965 10021 10021 F DEBUG   : pid: 10018, tid: 10018, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 16:40:33.293  9999 10016 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9999
12-29 16:40:33.295   531  2048 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 16:40:33.366   531  1354 I ActivityManager: Process com.supercell.brawlstars (pid 9999) has died: fg  TOP 
12-29 16:40:33.367   531  1354 W InputManager-JNI: Input channel object '50977b6 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 16:40:33.797   531   549 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{bf7d4bf u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 16:40:33.408   349  5566 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 16:40:33.411   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78d000 0x3fef76000]
12-29 16:40:33.426   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 16:40:33.457   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fc000000 0x3fc7e9000]
12-29 16:40:33.501   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fcfd2000 0x3fd7bb000]
12-29 16:40:33.545   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd4d000 0x3fbdd2000]
12-29 16:40:33.555   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf9d000 0x3fbfa4000]
12-29 16:40:33.558   349   399 D goldfish-address-space: claimShared: Ask to claim region [0x3fc000000 0x3fc7e9000]
12-29 16:40:33.560   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 16:40:33.606   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78d000 0x3fef76000]
12-29 16:40:33.618   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fef76000 0x3ff75f000]
12-29 16:40:33.625   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3ff75f000 0x3fff48000]
12-29 16:40:33.642   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fc000000 0x3fc7e9000]
12-29 16:40:33.700   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfa4000 0x3fbfab000]
12-29 16:40:33.737   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfab000 0x3fbfb2000]
12-29 16:40:33.741   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfb2000 0x3fbfb9000]
12-29 16:40:33.762   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fb901000 0x3fb986000]
12-29 16:40:33.808   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe8c000 0x3fbecf000]
12-29 16:40:33.883   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc5f000 0x3fbca2000]
12-29 16:40:34.090   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fbecf000 0x3fbf54000]
12-29 16:40:34.163   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3fbca2000 0x3fbce5000]
12-29 16:40:38.301   349   349 D goldfish-address-space: claimShared: Ask to claim region [0x3f97bb000 0x3f9fa4000]
12-29 16:40:38.325 10039 10040 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 16:40:38.325 10039 10040 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 9999 (probe) ---
--------- beginning of main
12-29 16:40:22.481  9999  9999 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 16:40:22.616  9999  9999 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 16:40:23.157  9999  9999 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 16:40:23.214  9999  9999 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10153; state: ENABLED
12-29 16:40:23.286  9999  9999 W cell.brawlstar: Entry not found
12-29 16:40:23.287  9999  9999 W cell.brawlstar: Entry not found
12-29 16:40:23.287  9999  9999 W cell.brawlstar: Entry not found
12-29 16:40:23.287  9999  9999 W cell.brawlstar: Entry not found
12-29 16:40:33.293  9999 10016 E Report  : Exiting: 
12-29 16:40:33.293  9999 10016 E Report  : qo.G: !null
12-29 16:40:33.293  9999 10016 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 16:40:33.293  9999 10016 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 16:40:33.293  9999 10016 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 16:40:33.293  9999 10016 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 16:40:33.293  9999 10016 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9999
12-29 16:40:33.293  9999 10016 E AndroidRuntime: qo.G: !null
12-29 16:40:33.293  9999 10016 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 16:40:33.293  9999 10016 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 16:40:33.293  9999 10016 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 16:40:33.317  9999 10016 I Process : Sending signal. PID: 9999 SIG: 9
==> game install strategy used: none
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
game version:     versionName=56.250
game paths: package:/data/app/~~iiNscA4cTdrbJedVDTf_sA==/com.supercell.brawlstars-PzSsjPtxXfI9AN3UbYj4ag==/base.apk package:/data/app/~~iiNscA4cTdrbJedVDTf_sA==/com.supercell.brawlstars-PzSsjPtxXfI9AN3UbYj4ag==/split_config.arm64_v8a.apk package:/data/app/~~iiNscA4cTdrbJedVDTf_sA==/com.supercell.brawlstars-PzSsjPtxXfI9AN3UbYj4ag==/split_config.en.apk package:/data/app/~~iiNscA4cTdrbJedVDTf_sA==/com.supercell.brawlstars-PzSsjPtxXfI9AN3UbYj4ag==/split_config.mdpi.apk package:/data/app/~~iiNscA4cTdrbJedVDTf_sA==/com.supercell.brawlstars-PzSsjPtxXfI9AN3UbYj4ag==/split_googleplay_asset_pack.apk 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)

---
## Run 52626796450 (Linux/X64) — 2026-12-29T22:38:27Z — sha e9cbb2c
GAME_TEST_SCRIPT v5 (manual ARM launch support; root/su/remount diagnostics; sed success tracking) host_date=2026-12-29T22:34:24Z
==> waiting for boot_completed (up to 600s)...
sys.boot_completed=1
==> device: sdk_gphone64_x86_64 Android 12 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so screen=1080x1920
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=12.0
==> spoofing emulator identity via build.prop rewrite + reboot
--- indicator props (before) ---
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4202496]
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
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.build.id]: [SE1A.211212.001.B1]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.audio.primary]: [goldfish]
[ro.hardware.egl]: [emulation]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emulator64_x86_64_arm64]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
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
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4202496]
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
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.build.id]: [SE1A.211212.001.B1]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.audio.primary]: [goldfish]
[ro.hardware.egl]: [emulation]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emulator64_x86_64_arm64]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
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
==> strategy dir=game-apks-x64 mode=filtered installer=1 files=5
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1969-12-31 16:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10148
        ApplicationExitInfo #0:
          timestamp=2026-12-29 14:35:37.042
          pid=6353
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
--- AndroidRuntime tail (probe) ---
12-29 14:35:37.034  6353  6385 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 14:35:37.034  6353  6385 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6353
12-29 14:35:37.034  6353  6385 E AndroidRuntime: qo.G: !null
12-29 14:35:37.034  6353  6385 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 14:35:37.034  6353  6385 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 14:35:37.034  6353  6385 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 14:35:37.040   524  6626 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 14:35:37.041   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 14:35:37.041   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 14:35:37.045   524   821 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 14:35:37.046   405   755 D PermissionCache: checking android.permission.READ_FRAME_BUFFER for uid=1000 => granted (245 us)
12-29 14:35:37.049   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3fb6f1000 0x3fbc01000]
12-29 14:35:37.208   524  1699 D CompatibilityChangeReporter: Compat change id reported: 168419799; UID 10098; state: DISABLED
12-29 14:35:37.210  6353  6385 I Process : Sending signal. PID: 6353 SIG: 9
12-29 14:35:37.220   524  2215 I ActivityManager: Process com.supercell.brawlstars (pid 6353) has died: fg  TOP 
12-29 14:35:37.221   524   572 I libprocessgroup: Successfully killed process cgroup uid 10148 pid 6353 in 0ms
12-29 14:35:37.221   524  2215 W InputManager-JNI: Input channel object 'e30dbf6 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 14:35:37.226   342   342 I Zygote  : Process 6353 exited due to signal 9 (Killed)
12-29 14:35:37.239   524  2215 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=13 attached=false
--- brawlstars log tail (probe) ---
12-29 14:35:42.303  6638  6677 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__default_rate_limit_threshold
12-29 14:35:42.303  6638  6677 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__device_verification_hygiene_job_force_run
12-29 14:35:42.303  6638  6677 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__droidguard_flow_name
12-29 14:35:42.303  6638  6677 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__enable_additional_logs
12-29 14:35:42.303  6638  6677 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__enable_hygiene_job
12-29 14:35:42.303  6638  6677 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__express_mode_hygiene_job_cloud_project
12-29 14:35:42.304  6638  6677 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__higher_rate_limit_packages
12-29 14:35:42.304  6638  6677 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__higher_rate_limit_threshold
12-29 14:35:42.304  6638  6677 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__lower_rate_limit_packages
12-29 14:35:42.304  6638  6677 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__lower_rate_limit_threshold
12-29 14:35:42.304  6638  6677 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__nonce_max_length_bytes
12-29 14:35:42.304  6638  6677 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__nonce_min_length_bytes
12-29 14:35:42.304  6638  6677 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__rate_limit_window_ms
12-29 14:35:42.304  6638  6677 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__remediable_error_codes_exclusion_list
12-29 14:35:42.327  6638  6677 D HeterodyneSyncer: updateFlag: com.google.android.finsky.stable, 83521960, 0, , DownloadService__asset_module_service_group_by_session
12-29 14:35:42.364  6638  6677 D HeterodyneSyncer: updateFlag: com.google.android.finsky.stable, 83521960, 3, , GameDetailsPage__enable_premium_game_orientation_assets
--- translation/abort lines (probe) ---
12-29 14:35:37.379   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3f9f3b000 0x3fa724000]
12-29 14:35:37.392   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3f8d47000 0x3f9530000]
12-29 14:35:37.466   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7b9000 0x3fdfa2000]
12-29 14:35:37.515   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3faef2000 0x3fb6db000]
12-29 14:35:37.525   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc01000 0x3fbc86000]
12-29 14:35:37.575   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7b9000 0x3fdfa2000]
12-29 14:35:37.588   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3faee0000 0x3faee7000]
12-29 14:35:37.717   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa2000 0x3fe78b000]
12-29 14:35:37.852   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f855e000 0x3f8d47000]
12-29 14:35:37.865   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3faee9000 0x3faef0000]
12-29 14:35:37.881   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfea000 0x3fbff1000]
12-29 14:35:37.885   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbff1000 0x3fbff8000]
12-29 14:35:37.956   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc86000 0x3fbd0b000]
12-29 14:35:37.982   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd0b000 0x3fbd4e000]
12-29 14:35:37.986   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd4e000 0x3fbd91000]
12-29 14:35:38.024   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc86000 0x3fbd0b000]
12-29 14:35:38.050   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd91000 0x3fbe16000]
12-29 14:35:38.211   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf65000 0x3fbfa8000]
12-29 14:35:38.403  6638  6638 W android.vendin: Entry not found
12-29 14:35:39.102  6742  6742 W ding:backgroun: Entry not found
12-29 14:35:39.199  6784  6784 W t_app_installe: Entry not found
12-29 14:35:42.040   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f9530000 0x3f9d19000]
12-29 14:35:42.188  6899  6909 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 14:35:42.188  6899  6909 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3ffffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 6353 (probe) ---
--------- beginning of main
12-29 14:35:25.672  6353  6353 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 14:35:25.842  6353  6353 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 14:35:26.747  6353  6353 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 14:35:26.856  6353  6353 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10148; state: ENABLED
12-29 14:35:26.992  6353  6353 W cell.brawlstar: Entry not found
12-29 14:35:26.993  6353  6353 W cell.brawlstar: Entry not found
12-29 14:35:26.993  6353  6353 W cell.brawlstar: Entry not found
12-29 14:35:27.011  6353  6353 W cell.brawlstar: Entry not found
12-29 14:35:37.034  6353  6385 E Report  : Exiting: 
12-29 14:35:37.034  6353  6385 E Report  : qo.G: !null
12-29 14:35:37.034  6353  6385 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 14:35:37.034  6353  6385 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 14:35:37.034  6353  6385 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 14:35:37.034  6353  6385 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 14:35:37.034  6353  6385 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6353
12-29 14:35:37.034  6353  6385 E AndroidRuntime: qo.G: !null
12-29 14:35:37.034  6353  6385 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 14:35:37.034  6353  6385 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 14:35:37.034  6353  6385 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 14:35:37.210  6353  6385 I Process : Sending signal. PID: 6353 SIG: 9
==> strategy filtered/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 14:35:43.505
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10149
        ApplicationExitInfo #0:
          timestamp=2026-12-29 14:36:16.717
          pid=7651
          realUid=10149
          packageUid=10149
          definingUid=10149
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
12-29 14:36:16.716  7651  7673 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 14:36:16.716  7651  7673 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7651
12-29 14:36:16.716  7651  7673 E AndroidRuntime: qo.G: !null
12-29 14:36:16.716  7651  7673 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 14:36:16.716  7651  7673 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 14:36:16.716  7651  7673 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 14:36:16.717   524  7894 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 14:36:16.718   524  1704 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 14:36:16.720   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fb752000 0x3fbc62000]
12-29 14:36:16.730   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 14:36:16.730   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 14:36:16.731  7651  7673 I Process : Sending signal. PID: 7651 SIG: 9
12-29 14:36:16.736   524  1257 D HostConnection: createUnique: call
12-29 14:36:16.737   524  1257 D HostConnection: HostConnection::get() New Host Connection established 0x73e5a888cc10, tid 1257
12-29 14:36:16.740   524  2211 I ActivityManager: Process com.supercell.brawlstars (pid 7651) has died: fg  TOP 
12-29 14:36:16.741   524   572 I libprocessgroup: Successfully killed process cgroup uid 10149 pid 7651 in 0ms
12-29 14:36:16.741   524  1257 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 14:36:16.743   524  2211 W InputManager-JNI: Input channel object 'd84dacf Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 14:36:16.757   524  2211 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=14 attached=false
--- brawlstars log tail (probe) ---
12-29 14:36:16.740   524  2211 I ActivityManager: Process com.supercell.brawlstars (pid 7651) has died: fg  TOP 
12-29 14:36:16.743   524  2211 W InputManager-JNI: Input channel object 'd84dacf Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 14:36:17.222   524   562 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{15e0a73 u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 14:36:18.851  7698  7886 I PlayCore: UID: [10099]  PID: [7698] StandardIntegrity : warmUpIntegrityToken(815409574534)
12-29 14:36:18.854  7698  7969 I PlayCore: UID: [10099]  PID: [7698] StandardIntegrity : Initiate binding to the service.
12-29 14:36:18.859  7698  7698 I PlayCore: UID: [10099]  PID: [7698] StandardIntegrity : ServiceConnectionImpl.onServiceConnected(ComponentInfo{com.android.vending/com.google.android.finsky.expressintegrityservice.ExpressIntegrityService})
12-29 14:36:18.860  7698  7969 I PlayCore: UID: [10099]  PID: [7698] StandardIntegrity : linkToDeath
12-29 14:36:19.624  7698  7791 I Finsky  : [86] Running asset module service cleaner
12-29 14:36:20.916  7698  7764 I PlayCore: UID: [10099]  PID: [7698] OnWarmUpIntegrityTokenCallback : onWarmUpExpressIntegrityToken
12-29 14:36:20.917  7698  7740 I PlayCore: UID: [10099]  PID: [7698] StandardIntegrity : requestExpressIntegrityToken(-4256988262372535054)
12-29 14:36:20.917  7698  7969 I PlayCore: UID: [10099]  PID: [7698] StandardIntegrity : Unbind from service.
12-29 14:36:20.920  7698  7969 I PlayCore: UID: [10099]  PID: [7698] StandardIntegrity : Initiate binding to the service.
12-29 14:36:20.922  7698  7698 I PlayCore: UID: [10099]  PID: [7698] StandardIntegrity : ServiceConnectionImpl.onServiceConnected(ComponentInfo{com.android.vending/com.google.android.finsky.expressintegrityservice.ExpressIntegrityService})
12-29 14:36:20.923  7698  7969 I PlayCore: UID: [10099]  PID: [7698] StandardIntegrity : linkToDeath
12-29 14:36:20.927  7698  7969 I PlayCore: UID: [10099]  PID: [7698] StandardIntegrity : Unbind from service.
12-29 14:36:20.927  7698  7742 I PlayCore: UID: [10099]  PID: [7698] OnRequestIntegrityTokenCallback : onRequestExpressIntegrityToken
--- translation/abort lines (probe) ---
12-29 14:36:16.993   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc62000 0x3fbce7000]
12-29 14:36:17.009   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3faee0000 0x3faee7000]
12-29 14:36:17.104   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f9d19000 0x3fa502000]
12-29 14:36:17.216   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f8d47000 0x3f9530000]
12-29 14:36:17.248   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f8d47000 0x3f9530000]
12-29 14:36:17.259   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3faee9000 0x3faef0000]
12-29 14:36:17.283   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfda000 0x3fbfe1000]
12-29 14:36:17.286   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7b9000 0x3fdfa2000]
12-29 14:36:17.288   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfe1000 0x3fbfe8000]
12-29 14:36:17.300   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3faef2000 0x3fb6db000]
12-29 14:36:17.421   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbce7000 0x3fbd6c000]
12-29 14:36:17.474   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbce7000 0x3fbd6c000]
12-29 14:36:17.539   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd6c000 0x3fbdf1000]
12-29 14:36:17.633   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbdf1000 0x3fbe34000]
12-29 14:36:17.703   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe34000 0x3fbe77000]
12-29 14:36:17.731   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe77000 0x3fbefc000]
12-29 14:36:17.862   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbefc000 0x3fbf3f000]
12-29 14:36:18.690  7908  7908 W ng:quick_launc: Entry not found
12-29 14:36:18.690  7908  7908 W ng:quick_launc: Entry not found
12-29 14:36:18.690  7908  7908 W ng:quick_launc: Entry not found
12-29 14:36:18.690  7908  7908 W ng:quick_launc: Entry not found
12-29 14:36:21.772   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3f9530000 0x3f9d19000]
12-29 14:36:21.838  8094  8095 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 14:36:21.838  8094  8095 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3ffffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 7651 (probe) ---
--------- beginning of main
12-29 14:36:05.674  7651  7651 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 14:36:05.801  7651  7651 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 14:36:06.525  7651  7651 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 14:36:06.551  7651  7651 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10149; state: ENABLED
12-29 14:36:06.686  7651  7651 W cell.brawlstar: Entry not found
12-29 14:36:06.686  7651  7651 W cell.brawlstar: Entry not found
12-29 14:36:06.686  7651  7651 W cell.brawlstar: Entry not found
12-29 14:36:06.687  7651  7651 W cell.brawlstar: Entry not found
12-29 14:36:16.715  7651  7673 E Report  : Exiting: 
12-29 14:36:16.715  7651  7673 E Report  : qo.G: !null
12-29 14:36:16.715  7651  7673 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 14:36:16.715  7651  7673 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 14:36:16.715  7651  7673 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 14:36:16.716  7651  7673 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 14:36:16.716  7651  7673 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7651
12-29 14:36:16.716  7651  7673 E AndroidRuntime: qo.G: !null
12-29 14:36:16.716  7651  7673 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 14:36:16.716  7651  7673 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 14:36:16.716  7651  7673 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 14:36:16.731  7651  7673 I Process : Sending signal. PID: 7651 SIG: 9
==> strategy filtered/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack installer=1 files=4
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 14:36:23.155
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10150
        ApplicationExitInfo #0:
          timestamp=2026-12-29 14:36:46.531
          pid=8497
          realUid=10150
          packageUid=10150
          definingUid=10150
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
12-29 14:36:46.524  8497  8516 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 14:36:46.524  8497  8516 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8497
12-29 14:36:46.524  8497  8516 E AndroidRuntime: qo.G: !null
12-29 14:36:46.524  8497  8516 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 14:36:46.524  8497  8516 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 14:36:46.524  8497  8516 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 14:36:46.531   524  2217 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 14:36:46.532   524  8558 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 14:36:46.533   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3f855e000 0x3f8a6e000]
12-29 14:36:46.558  8497  8516 I Process : Sending signal. PID: 8497 SIG: 9
12-29 14:36:46.609   524  2217 I ActivityManager: Process com.supercell.brawlstars (pid 8497) has died: fg  TOP 
12-29 14:36:46.616   342   342 I Zygote  : Process 8497 exited due to signal 9 (Killed)
12-29 14:36:46.624   524   705 W system_server: Unknown chunk type '200'.
12-29 14:36:46.625   524   705 W system_server: Unknown chunk type '200'.
12-29 14:36:46.625   524   705 W system_server: Unknown chunk type '200'.
12-29 14:36:46.635   524  2217 W InputManager-JNI: Input channel object 'd810266 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 14:36:46.655   524  2217 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=15 attached=false
12-29 14:36:46.655   524  2217 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=15 attached=false
12-29 14:36:46.655   524   572 I libprocessgroup: Successfully killed process cgroup uid 10150 pid 8497 in 45ms
--- brawlstars log tail (probe) ---
12-29 14:36:35.161   524  2217 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 14:36:35.204   524   571 I ActivityManager: Start proc 8497:com.supercell.brawlstars/u0a150 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 14:36:37.081  8519  8519 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 8519 (cell.brawlstars), pid 8519 (cell.brawlstars)
12-29 14:36:37.241  8522  8522 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 14:36:37.241  8522  8522 F DEBUG   : pid: 8519, tid: 8519, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 14:36:43.220   524   591 I PackageManager: Integrity check passed for file:///data/app/vmdl1522273831.tmp
12-29 14:36:46.524  8497  8516 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8497
12-29 14:36:46.531   524  2217 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 14:36:46.609   524  2217 I ActivityManager: Process com.supercell.brawlstars (pid 8497) has died: fg  TOP 
12-29 14:36:46.635   524  2217 W InputManager-JNI: Input channel object 'd810266 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 14:36:47.032   524   562 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{3ee8f8e u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 14:36:46.748   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3f8a6e000 0x3f9257000]
12-29 14:36:46.911   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd6c000 0x3fbdf1000]
12-29 14:36:46.971   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfbd000 0x3fbfc4000]
12-29 14:36:47.005   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f9257000 0x3f9a40000]
12-29 14:36:47.087   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f9257000 0x3f9a40000]
12-29 14:36:47.148   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f9a40000 0x3fa229000]
12-29 14:36:47.166   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7b9000 0x3fdfa2000]
12-29 14:36:47.365   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfc4000 0x3fbfcb000]
12-29 14:36:47.393   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfcb000 0x3fbfd2000]
12-29 14:36:47.414   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfd2000 0x3fbfd9000]
12-29 14:36:47.430   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbdf1000 0x3fbe76000]
12-29 14:36:47.521   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe76000 0x3fbeb9000]
12-29 14:36:47.546   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3faef2000 0x3faf35000]
12-29 14:36:47.555   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbdf1000 0x3fbe76000]
12-29 14:36:47.572   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3faf35000 0x3fafba000]
12-29 14:36:47.688   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf46000 0x3fbf89000]
12-29 14:36:48.639  8559  8626 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 14:36:48.640  8559  8626 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3ffffe000 size 0x2000
12-29 14:36:48.677   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f8a6e000 0x3f9257000]
12-29 14:36:48.688   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fafba000 0x3fb7a3000]
12-29 14:36:48.692   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa2000 0x3fe78b000]
12-29 14:36:51.805   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f8a6e000 0x3f9257000]
12-29 14:36:51.859  9285  9310 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 14:36:51.859  9285  9310 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3ffffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 8497 (probe) ---
--------- beginning of main
12-29 14:36:35.236  8497  8497 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 14:36:35.394  8497  8497 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 14:36:36.437  8497  8497 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 14:36:36.450  8497  8497 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10150; state: ENABLED
12-29 14:36:36.500  8497  8497 W cell.brawlstar: Entry not found
12-29 14:36:36.504  8497  8497 W cell.brawlstar: Entry not found
12-29 14:36:36.505  8497  8497 W cell.brawlstar: Entry not found
12-29 14:36:46.524  8497  8516 E Report  : Exiting: 
12-29 14:36:46.524  8497  8516 E Report  : qo.G: !null
12-29 14:36:46.524  8497  8516 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 14:36:46.524  8497  8516 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 14:36:46.524  8497  8516 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 14:36:46.524  8497  8516 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 14:36:46.524  8497  8516 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8497
12-29 14:36:46.524  8497  8516 E AndroidRuntime: qo.G: !null
12-29 14:36:46.524  8497  8516 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 14:36:46.524  8497  8516 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 14:36:46.524  8497  8516 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 14:36:46.558  8497  8516 I Process : Sending signal. PID: 8497 SIG: 9
==> strategy nopack/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack installer=0 files=4
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 14:36:57.856
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10151
        ApplicationExitInfo #0:
          timestamp=2026-12-29 14:37:20.870
          pid=12252
          realUid=10151
          packageUid=10151
          definingUid=10151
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
12-29 14:37:20.869 12252 12280 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 14:37:20.869 12252 12280 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 12252
12-29 14:37:20.869 12252 12280 E AndroidRuntime: qo.G: !null
12-29 14:37:20.869 12252 12280 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 14:37:20.869 12252 12280 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 14:37:20.869 12252 12280 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 14:37:20.870   524  1085 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 14:37:20.872   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f855e000 0x3f8a6e000]
12-29 14:37:20.873   524 12460 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 14:37:20.889 11304 11554 I HeterodyneSyncer: (REDACTED) Sync completed. fetchReason: %s, fetchPackageName: %s, syncErrorType: %s, individual sync errors: %s.
12-29 14:37:20.891 12252 12280 I Process : Sending signal. PID: 12252 SIG: 9
12-29 14:37:20.897   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 14:37:20.900   524  1257 D HostConnection: createUnique: call
12-29 14:37:20.908   524  1257 D HostConnection: HostConnection::get() New Host Connection established 0x73e5a8897110, tid 1257
12-29 14:37:20.909   524   570 D CompatibilityChangeReporter: Compat change id reported: 168419799; UID 10096; state: DISABLED
12-29 14:37:20.913   524   834 I ActivityManager: Process com.supercell.brawlstars (pid 12252) has died: fg  TOP 
12-29 14:37:20.914 11304 11554 I HeterodyneSyncer: (REDACTED) Finished notifying packages after sync. syncLatency: %d
12-29 14:37:20.916   524   834 W InputManager-JNI: Input channel object '103600e Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 14:37:20.916   342   342 I Zygote  : Process 12252 exited due to signal 9 (Killed)
--- brawlstars log tail (probe) ---
12-29 14:37:09.765   524   834 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 14:37:09.851   524   571 I ActivityManager: Start proc 12252:com.supercell.brawlstars/u0a151 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 14:37:11.123 11696 12284 I Finsky  : [132] Initialized AssetModuleDownloader.
12-29 14:37:11.324 12287 12287 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 12287 (cell.brawlstars), pid 12287 (cell.brawlstars)
12-29 14:37:11.440 12290 12290 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 14:37:11.440 12290 12290 F DEBUG   : pid: 12287, tid: 12287, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 14:37:20.869 12252 12280 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 12252
12-29 14:37:20.870   524  1085 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 14:37:20.913   524   834 I ActivityManager: Process com.supercell.brawlstars (pid 12252) has died: fg  TOP 
12-29 14:37:20.916   524   834 W InputManager-JNI: Input channel object '103600e Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 14:37:21.372   524   562 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{a0c760d u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 14:37:20.997   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f8a6e000 0x3f9257000]
12-29 14:37:21.176   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fb891000 0x3fb916000]
12-29 14:37:21.184   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f9257000 0x3f9a40000]
12-29 14:37:21.225   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfe7000 0x3fbfee000]
12-29 14:37:21.281   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f9257000 0x3f9a40000]
12-29 14:37:21.493   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f9a40000 0x3fa229000]
12-29 14:37:21.531   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fafba000 0x3fb7a3000]
12-29 14:37:21.546   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfee000 0x3fbff5000]
12-29 14:37:21.582 11265 12464 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 14:37:21.583 11265 12464 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3ffffe000 size 0x2000
12-29 14:37:21.633   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbff5000 0x3fbffc000]
12-29 14:37:21.662   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3f8a6e000 0x3f9257000]
12-29 14:37:21.717   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbefb000 0x3fbf02000]
12-29 14:37:21.730   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7b9000 0x3fdfa2000]
12-29 14:37:21.739   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa2000 0x3fe78b000]
12-29 14:37:21.886   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf02000 0x3fbf87000]
12-29 14:37:21.956   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3faef2000 0x3faf35000]
12-29 14:37:22.601   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fb98d000 0x3fb9d0000]
12-29 14:37:22.641   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3faf35000 0x3fafba000]
12-29 14:37:22.704   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf02000 0x3fbf87000]
12-29 14:37:22.785   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fb9d0000 0x3fba13000]
12-29 14:37:25.973   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78b000 0x3fef74000]
12-29 14:37:26.007 12495 12496 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 14:37:26.007 12495 12496 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3ffffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 12252 (probe) ---
--------- beginning of main
12-29 14:37:09.977 12252 12252 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 14:37:10.111 12252 12252 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 14:37:10.808 12252 12252 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 14:37:10.832 12252 12252 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10151; state: ENABLED
12-29 14:37:10.855 12252 12252 W cell.brawlstar: Entry not found
12-29 14:37:10.855 12252 12252 W cell.brawlstar: Entry not found
12-29 14:37:10.855 12252 12252 W cell.brawlstar: Entry not found
12-29 14:37:20.869 12252 12280 E Report  : Exiting: 
12-29 14:37:20.869 12252 12280 E Report  : qo.G: !null
12-29 14:37:20.869 12252 12280 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 14:37:20.869 12252 12280 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 14:37:20.869 12252 12280 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 14:37:20.869 12252 12280 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 14:37:20.869 12252 12280 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 12252
12-29 14:37:20.869 12252 12280 E AndroidRuntime: qo.G: !null
12-29 14:37:20.869 12252 12280 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 14:37:20.869 12252 12280 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 14:37:20.869 12252 12280 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 14:37:20.891 12252 12280 I Process : Sending signal. PID: 12252 SIG: 9
==> strategy nopack/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full installer=1 files=5
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 14:37:26.732
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10152
        ApplicationExitInfo #0:
          timestamp=2026-12-29 14:37:50.685
          pid=12818
          realUid=10152
          packageUid=10152
          definingUid=10152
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
12-29 14:37:50.684 12818 12836 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 14:37:50.684 12818 12836 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 12818
12-29 14:37:50.684 12818 12836 E AndroidRuntime: qo.G: !null
12-29 14:37:50.684 12818 12836 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 14:37:50.684 12818 12836 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 14:37:50.684 12818 12836 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 14:37:50.685   524 12881 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 14:37:50.685   524  2215 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 14:37:50.687   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3faef2000 0x3fb402000]
12-29 14:37:50.696 11265 11435 I A       : #fetchAndUpdateConfigurationInternal
12-29 14:37:50.700   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 14:37:50.701 12818 12836 I Process : Sending signal. PID: 12818 SIG: 9
12-29 14:37:50.711   524   775 I ActivityManager: Process com.supercell.brawlstars (pid 12818) has died: fg  TOP 
12-29 14:37:50.712   524   572 I libprocessgroup: Successfully killed process cgroup uid 10152 pid 12818 in 0ms
12-29 14:37:50.714   524   775 W InputManager-JNI: Input channel object '124236a Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 14:37:50.723   342   342 I Zygote  : Process 12818 exited due to signal 9 (Killed)
12-29 14:37:50.742   524   775 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=17 attached=false
12-29 14:37:50.742   524   775 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=17 attached=false
12-29 14:37:50.752 11304 12882 I DropBoxUtil: (REDACTED) Reading dropbox entry with tag %s and timestamp %d
--- brawlstars log tail (probe) ---
12-29 14:37:39.402   524   775 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 14:37:39.495   524   571 I ActivityManager: Start proc 12818:com.supercell.brawlstars/u0a152 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 14:37:41.335 12838 12838 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 12838 (cell.brawlstars), pid 12838 (cell.brawlstars)
12-29 14:37:41.429 12841 12841 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 14:37:41.429 12841 12841 F DEBUG   : pid: 12838, tid: 12838, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 14:37:50.684 12818 12836 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 12818
12-29 14:37:50.685   524  2215 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 14:37:50.711   524   775 I ActivityManager: Process com.supercell.brawlstars (pid 12818) has died: fg  TOP 
12-29 14:37:50.714   524   775 W InputManager-JNI: Input channel object '124236a Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 14:37:51.187   524   562 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{f9507e3 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 14:37:50.789   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78b000 0x3fef74000]
12-29 14:37:50.809   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f9257000 0x3f9a40000]
12-29 14:37:50.818   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f9a40000 0x3fa229000]
12-29 14:37:50.857   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa2000 0x3fe78b000]
12-29 14:37:50.896   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f9a40000 0x3fa229000]
12-29 14:37:50.907   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc0b000 0x3fbc90000]
12-29 14:37:50.959   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78b000 0x3fef74000]
12-29 14:37:50.962   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf95000 0x3fbf9c000]
12-29 14:37:50.976   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f8a6e000 0x3f9257000]
12-29 14:37:50.994   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78b000 0x3fef74000]
12-29 14:37:51.068   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf9c000 0x3fbfa3000]
12-29 14:37:51.082   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f9257000 0x3f9a40000]
12-29 14:37:51.087   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfa3000 0x3fbfaa000]
12-29 14:37:51.128   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfaa000 0x3fbfb1000]
12-29 14:37:51.148   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fef74000 0x3ff75d000]
12-29 14:37:51.212   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc90000 0x3fbd15000]
12-29 14:37:51.250   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf02000 0x3fbf45000]
12-29 14:37:51.294   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd15000 0x3fbd58000]
12-29 14:37:51.370   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc90000 0x3fbd15000]
12-29 14:37:51.394   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd58000 0x3fbddd000]
12-29 14:37:51.434   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbddd000 0x3fbe20000]
12-29 14:37:55.697   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fb402000 0x3fbbeb000]
12-29 14:37:55.721 12892 12893 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 14:37:55.721 12892 12893 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3ffffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 12818 (probe) ---
--------- beginning of main
12-29 14:37:39.474 12818 12818 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 14:37:39.593 12818 12818 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 14:37:40.563 12818 12818 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 14:37:40.597 12818 12818 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10152; state: ENABLED
12-29 14:37:40.674 12818 12818 W cell.brawlstar: Entry not found
12-29 14:37:40.675 12818 12818 W cell.brawlstar: Entry not found
12-29 14:37:40.675 12818 12818 W cell.brawlstar: Entry not found
12-29 14:37:40.676 12818 12818 W cell.brawlstar: Entry not found
12-29 14:37:50.684 12818 12836 E Report  : Exiting: 
12-29 14:37:50.684 12818 12836 E Report  : qo.G: !null
12-29 14:37:50.684 12818 12836 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 14:37:50.684 12818 12836 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 14:37:50.684 12818 12836 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 14:37:50.684 12818 12836 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 14:37:50.684 12818 12836 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 12818
12-29 14:37:50.684 12818 12836 E AndroidRuntime: qo.G: !null
12-29 14:37:50.684 12818 12836 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 14:37:50.684 12818 12836 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 14:37:50.684 12818 12836 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 14:37:50.701 12818 12836 I Process : Sending signal. PID: 12818 SIG: 9
==> strategy full/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 14:37:56.417
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10153
        ApplicationExitInfo #0:
          timestamp=2026-12-29 14:38:19.035
          pid=13048
          realUid=10153
          packageUid=10153
          definingUid=10153
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=30MB
          rss=91MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 14:38:19.034 13048 13065 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 14:38:19.034 13048 13065 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 13048
12-29 14:38:19.034 13048 13065 E AndroidRuntime: qo.G: !null
12-29 14:38:19.034 13048 13065 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 14:38:19.034 13048 13065 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 14:38:19.034 13048 13065 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 14:38:19.035  7796  7807 W System  : A resource failed to call close. 
12-29 14:38:19.035  7796  7807 W SQLiteConnectionPool: A SQLiteConnection object for database '/data/user/0/com.android.vending/databases/resource_data.db' was leaked!  Please fix your application to end transactions in progress properly and to close the database when it is no longer needed.
12-29 14:38:19.035  7796  7807 W System  : A resource failed to call close. 
12-29 14:38:19.035  7796  7807 W System  : A resource failed to call close. 
12-29 14:38:19.035  7796  7807 W SQLiteConnectionPool: A SQLiteConnection object for database '/data/user/0/com.android.vending/databases/installer_data_v2.db' was leaked!  Please fix your application to end transactions in progress properly and to close the database when it is no longer needed.
12-29 14:38:19.035  7796  7807 W System  : A resource failed to call close. 
12-29 14:38:19.036   524 13077 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 14:38:19.036   524   913 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 14:38:19.037   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fa2a0000 0x3fa7b0000]
12-29 14:38:19.047   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 14:38:19.048 13048 13065 I Process : Sending signal. PID: 13048 SIG: 9
12-29 14:38:19.056   524  1631 I ActivityManager: Process com.supercell.brawlstars (pid 13048) has died: fg  TOP 
12-29 14:38:19.056   524   572 I libprocessgroup: Successfully killed process cgroup uid 10153 pid 13048 in 0ms
--- brawlstars log tail (probe) ---
12-29 14:38:08.194   524   821 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 14:38:08.232   524   571 I ActivityManager: Start proc 13048:com.supercell.brawlstars/u0a153 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 14:38:09.545 13067 13067 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 13067 (cell.brawlstars), pid 13067 (cell.brawlstars)
12-29 14:38:09.858 13071 13071 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 14:38:09.858 13071 13071 F DEBUG   : pid: 13067, tid: 13067, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 14:38:19.034 13048 13065 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 13048
12-29 14:38:19.036   524   913 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 14:38:19.056   524  1631 I ActivityManager: Process com.supercell.brawlstars (pid 13048) has died: fg  TOP 
12-29 14:38:19.067   524  1631 W InputManager-JNI: Input channel object 'b614a5c Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 14:38:19.537   524   562 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{2ad9dd7 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 14:38:19.127   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa2000 0x3fe78b000]
12-29 14:38:19.214   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbea5000 0x3fbf2a000]
12-29 14:38:19.220   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f8a6e000 0x3f9257000]
12-29 14:38:19.220   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f9257000 0x3f9a40000]
12-29 14:38:19.243   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfbf000 0x3fbfc6000]
12-29 14:38:19.320   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f9a40000 0x3fa229000]
12-29 14:38:19.338   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa2000 0x3fe78b000]
12-29 14:38:19.376   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f9a40000 0x3fa229000]
12-29 14:38:19.409   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfc6000 0x3fbfcd000]
12-29 14:38:19.448   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa2000 0x3fe78b000]
12-29 14:38:19.477   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfcd000 0x3fbfd4000]
12-29 14:38:19.531   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78b000 0x3fef74000]
12-29 14:38:19.576   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfd4000 0x3fbfdb000]
12-29 14:38:19.586   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3fb402000 0x3fbbeb000]
12-29 14:38:19.623   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7b9000 0x3fdfa2000]
12-29 14:38:19.656   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc62000 0x3fbce7000]
12-29 14:38:19.761   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf2a000 0x3fbf6d000]
12-29 14:38:19.776   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbce7000 0x3fbd2a000]
12-29 14:38:19.784   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc62000 0x3fbce7000]
12-29 14:38:19.789   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd2a000 0x3fbdaf000]
12-29 14:38:19.838   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3fbdaf000 0x3fbdf2000]
12-29 14:38:24.071   355   412 D goldfish-address-space: claimShared: Ask to claim region [0x3f8a6e000 0x3f9257000]
12-29 14:38:24.096 13090 13091 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 14:38:24.096 13090 13091 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3ffffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 13048 (probe) ---
--------- beginning of main
12-29 14:38:08.242 13048 13048 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 14:38:08.331 13048 13048 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 14:38:08.959 13048 13048 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 14:38:08.976 13048 13048 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10153; state: ENABLED
12-29 14:38:09.027 13048 13048 W cell.brawlstar: Entry not found
12-29 14:38:09.028 13048 13048 W cell.brawlstar: Entry not found
12-29 14:38:09.028 13048 13048 W cell.brawlstar: Entry not found
12-29 14:38:09.029 13048 13048 W cell.brawlstar: Entry not found
12-29 14:38:19.034 13048 13065 E Report  : Exiting: 
12-29 14:38:19.034 13048 13065 E Report  : qo.G: !null
12-29 14:38:19.034 13048 13065 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 14:38:19.034 13048 13065 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 14:38:19.034 13048 13065 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 14:38:19.034 13048 13065 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 14:38:19.034 13048 13065 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 13048
12-29 14:38:19.034 13048 13065 E AndroidRuntime: qo.G: !null
12-29 14:38:19.034 13048 13065 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 14:38:19.034 13048 13065 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 14:38:19.034 13048 13065 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 14:38:19.048 13048 13065 I Process : Sending signal. PID: 13048 SIG: 9
==> game install strategy used: none
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
game version:     versionName=56.250
game paths: package:/data/app/~~L8xc0SYlmLmFe7jpXPSurQ==/com.supercell.brawlstars-cWee_AFU8w9Usqufupei9A==/base.apk package:/data/app/~~L8xc0SYlmLmFe7jpXPSurQ==/com.supercell.brawlstars-cWee_AFU8w9Usqufupei9A==/split_config.arm64_v8a.apk package:/data/app/~~L8xc0SYlmLmFe7jpXPSurQ==/com.supercell.brawlstars-cWee_AFU8w9Usqufupei9A==/split_config.en.apk package:/data/app/~~L8xc0SYlmLmFe7jpXPSurQ==/com.supercell.brawlstars-cWee_AFU8w9Usqufupei9A==/split_config.mdpi.apk package:/data/app/~~L8xc0SYlmLmFe7jpXPSurQ==/com.supercell.brawlstars-cWee_AFU8w9Usqufupei9A==/split_googleplay_asset_pack.apk 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)

---
## Run 52638563935 (Linux/X64) — 2026-12-29T23:50:42Z — sha 94c58b2
GAME_TEST_SCRIPT v6 (bounded adb/boot waits only - no unbounded wait-for-device) host_date=2026-12-29T23:47:45Z
==> waiting for boot_completed (up to 600s, bounded polling)...
sys.boot_completed=1
==> device: sdk_gphone64_x86_64 Android 12 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so screen=1080x1920
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=12.0
==> spoofing emulator identity via build.prop rewrite + reboot
--- indicator props (before) ---
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4202496]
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
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.build.id]: [SE1A.211212.001.B1]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.audio.primary]: [goldfish]
[ro.hardware.egl]: [emulation]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emulator64_x86_64_arm64]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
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
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4202496]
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
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.build.id]: [SE1A.211212.001.B1]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.audio.primary]: [goldfish]
[ro.hardware.egl]: [emulation]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emulator64_x86_64_arm64]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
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
==> strategy dir=game-apks-x64 mode=filtered installer=1 files=5
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1969-12-31 16:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10148
        ApplicationExitInfo #0:
          timestamp=2026-12-29 15:48:34.301
          pid=6294
          realUid=10148
          packageUid=10148
          definingUid=10148
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=28MB
          rss=109MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 15:48:34.298  6294  6313 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:48:34.298  6294  6313 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6294
12-29 15:48:34.298  6294  6313 E AndroidRuntime: qo.G: !null
12-29 15:48:34.298  6294  6313 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:48:34.298  6294  6313 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:48:34.298  6294  6313 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:48:34.300   524  6498 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 15:48:34.301   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 15:48:34.301   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 15:48:34.302   524  2318 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:48:34.306   403   434 D PermissionCache: checking android.permission.READ_FRAME_BUFFER for uid=1000 => granted (120 us)
12-29 15:48:34.307   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3fb359000 0x3fb869000]
12-29 15:48:34.389  6294  6313 I Process : Sending signal. PID: 6294 SIG: 9
12-29 15:48:34.398   403   403 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 15:48:34.400   524  6500 D HostConnection: createUnique: call
12-29 15:48:34.407   524  6500 D HostConnection: HostConnection::get() New Host Connection established 0x770756458350, tid 6500
12-29 15:48:34.417   524  1116 I ActivityManager: Process com.supercell.brawlstars (pid 6294) has died: fg  TOP 
12-29 15:48:34.417   524  6500 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 15:48:34.418   524   572 I libprocessgroup: Successfully killed process cgroup uid 10148 pid 6294 in 0ms
--- brawlstars log tail (probe) ---
12-29 15:48:23.306   524  1928 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 15:48:23.433   524   571 I ActivityManager: Start proc 6294:com.supercell.brawlstars/u0a148 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 15:48:24.905  6315  6315 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 6315 (cell.brawlstars), pid 6315 (cell.brawlstars)
12-29 15:48:25.176  6319  6319 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 15:48:25.176  6319  6319 F DEBUG   : pid: 6315, tid: 6315, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 15:48:34.298  6294  6313 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6294
12-29 15:48:34.302   524  2318 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:48:34.417   524  1116 I ActivityManager: Process com.supercell.brawlstars (pid 6294) has died: fg  TOP 
12-29 15:48:34.420   524  1116 W InputManager-JNI: Input channel object '7ccd80b Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:48:34.803   524   562 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{8cc1f64 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 15:48:34.561   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 15:48:34.606   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f988e000 0x3fa077000]
12-29 15:48:34.617   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3fa860000 0x3fb049000]
12-29 15:48:34.630   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 15:48:34.703   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fa860000 0x3fb049000]
12-29 15:48:34.747   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3fb25d000 0x3fb2e2000]
12-29 15:48:34.797   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 15:48:34.800   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fb869000 0x3fb870000]
12-29 15:48:34.854   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f90a5000 0x3f988e000]
12-29 15:48:34.865   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 15:48:34.951   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fb870000 0x3fb877000]
12-29 15:48:34.959   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78d000 0x3fef76000]
12-29 15:48:34.973   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fef76000 0x3ff75f000]
12-29 15:48:34.981   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fb877000 0x3fb87e000]
12-29 15:48:35.042   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fb87e000 0x3fb885000]
12-29 15:48:35.089   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fb885000 0x3fb90a000]
12-29 15:48:35.108   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f900a000 0x3f904d000]
12-29 15:48:35.112   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fb90a000 0x3fb94d000]
12-29 15:48:35.148   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fb049000 0x3fb0ce000]
12-29 15:48:35.249   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fb885000 0x3fb90a000]
12-29 15:48:35.309   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fb94d000 0x3fb990000]
12-29 15:48:39.303   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f988e000 0x3fa077000]
12-29 15:48:39.372  6525  6526 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 15:48:39.372  6525  6526 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 6294 (probe) ---
--------- beginning of main
12-29 15:48:23.447  6294  6294 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 15:48:23.507  6294  6294 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 15:48:24.089  6294  6294 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 15:48:24.175  6294  6294 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10148; state: ENABLED
12-29 15:48:24.290  6294  6294 W cell.brawlstar: Entry not found
12-29 15:48:24.291  6294  6294 W cell.brawlstar: Entry not found
12-29 15:48:24.291  6294  6294 W cell.brawlstar: Entry not found
12-29 15:48:24.292  6294  6294 W cell.brawlstar: Entry not found
12-29 15:48:34.297  6294  6313 E Report  : Exiting: 
12-29 15:48:34.297  6294  6313 E Report  : qo.G: !null
12-29 15:48:34.297  6294  6313 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 15:48:34.297  6294  6313 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 15:48:34.297  6294  6313 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 15:48:34.298  6294  6313 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:48:34.298  6294  6313 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6294
12-29 15:48:34.298  6294  6313 E AndroidRuntime: qo.G: !null
12-29 15:48:34.298  6294  6313 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:48:34.298  6294  6313 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:48:34.298  6294  6313 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:48:34.389  6294  6313 I Process : Sending signal. PID: 6294 SIG: 9
==> strategy filtered/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 15:48:40.049
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10149
        ApplicationExitInfo #0:
          timestamp=2026-12-29 15:49:00.313
          pid=6757
          realUid=10149
          packageUid=10149
          definingUid=10149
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
12-29 15:49:00.312  6757  6782 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:49:00.312  6757  6782 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6757
12-29 15:49:00.312  6757  6782 E AndroidRuntime: qo.G: !null
12-29 15:49:00.312  6757  6782 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:49:00.312  6757  6782 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:49:00.312  6757  6782 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:49:00.313   524  7382 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 15:49:00.313   524  2060 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:49:00.314   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f8ac2000 0x3f8fd2000]
12-29 15:49:00.346   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 15:49:00.346   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 15:49:00.346  6757  6782 I Process : Sending signal. PID: 6757 SIG: 9
12-29 15:49:00.347   403   403 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 15:49:00.378   524  1104 D CompatibilityChangeReporter: Compat change id reported: 168419799; UID 10097; state: DISABLED
12-29 15:49:00.387   524  1114 I ActivityManager: Process com.supercell.brawlstars (pid 6757) has died: fg  TOP 
12-29 15:49:00.387   524   572 I libprocessgroup: Successfully killed process cgroup uid 10149 pid 6757 in 0ms
12-29 15:49:00.389   524  1114 W InputManager-JNI: Input channel object '98fa8e Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:49:00.393   524  1114 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=14 attached=false
12-29 15:49:00.393   524  1114 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=14 attached=false
--- brawlstars log tail (probe) ---
12-29 15:48:49.627   524  1104 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 15:48:49.644   524   571 I ActivityManager: Start proc 6757:com.supercell.brawlstars/u0a149 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 15:48:50.983  6809  6809 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 6809 (cell.brawlstars), pid 6809 (cell.brawlstars)
12-29 15:48:51.149  6836  6836 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 15:48:51.149  6836  6836 F DEBUG   : pid: 6809, tid: 6809, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 15:49:00.312  6757  6782 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6757
12-29 15:49:00.313   524  2060 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:49:00.387   524  1114 I ActivityManager: Process com.supercell.brawlstars (pid 6757) has died: fg  TOP 
12-29 15:49:00.389   524  1114 W InputManager-JNI: Input channel object '98fa8e Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:49:00.816   524   562 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{c5f4ab6 u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 15:49:04.117  1768  2126 I A       : SmartDictation: isNgaSyncEnabled: false; enableFileGroupPopulator: false; requiresMddAssets: false
12-29 15:49:04.157  1768  2127 I A       : SmartDictation: isNgaSyncEnabled: false; enableFileGroupPopulator: false; requiresMddAssets: false
12-29 15:49:04.203  1768  2126 I A       : SmartDictation: isNgaSyncEnabled: false; enableFileGroupPopulator: false; requiresMddAssets: false
--- translation/abort lines (probe) ---
12-29 15:49:00.452   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3fa860000 0x3fb049000]
12-29 15:49:00.454   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 15:49:00.455   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 15:49:00.498   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f988e000 0x3fa077000]
12-29 15:49:00.600   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 15:49:00.645   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbb1f000 0x3fbba4000]
12-29 15:49:00.652   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f90a5000 0x3f988e000]
12-29 15:49:00.664   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc1b000 0x3fbc22000]
12-29 15:49:00.695   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 15:49:00.831   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 15:49:00.923   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc22000 0x3fbc29000]
12-29 15:49:00.926   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78d000 0x3fef76000]
12-29 15:49:00.973   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fa077000 0x3fa860000]
12-29 15:49:01.036   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc29000 0x3fbc30000]
12-29 15:49:01.066   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc30000 0x3fbc37000]
12-29 15:49:01.098   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc37000 0x3fbcbc000]
12-29 15:49:01.123   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbcbc000 0x3fbcff000]
12-29 15:49:01.132   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbcff000 0x3fbd42000]
12-29 15:49:01.195   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc37000 0x3fbcbc000]
12-29 15:49:01.280   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd42000 0x3fbdc7000]
12-29 15:49:01.382   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbdc7000 0x3fbe0a000]
12-29 15:49:05.424   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f988e000 0x3fa077000]
12-29 15:49:05.458  7519  7520 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 15:49:05.458  7519  7520 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 6757 (probe) ---
--------- beginning of main
12-29 15:48:49.649  6757  6757 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 15:48:49.699  6757  6757 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 15:48:50.258  6757  6757 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 15:48:50.280  6757  6757 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10149; state: ENABLED
12-29 15:48:50.295  6757  6757 W cell.brawlstar: Entry not found
12-29 15:48:50.295  6757  6757 W cell.brawlstar: Entry not found
12-29 15:48:50.295  6757  6757 W cell.brawlstar: Entry not found
12-29 15:48:50.301  6757  6757 W cell.brawlstar: Entry not found
12-29 15:49:00.312  6757  6782 E Report  : Exiting: 
12-29 15:49:00.312  6757  6782 E Report  : qo.G: !null
12-29 15:49:00.312  6757  6782 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 15:49:00.312  6757  6782 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 15:49:00.312  6757  6782 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 15:49:00.312  6757  6782 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:49:00.312  6757  6782 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6757
12-29 15:49:00.312  6757  6782 E AndroidRuntime: qo.G: !null
12-29 15:49:00.312  6757  6782 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:49:00.312  6757  6782 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:49:00.312  6757  6782 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:49:00.346  6757  6782 I Process : Sending signal. PID: 6757 SIG: 9
==> strategy filtered/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack installer=1 files=4
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 15:49:06.074
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10150
        ApplicationExitInfo #0:
          timestamp=2026-12-29 15:49:21.728
          pid=7645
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
          rss=109MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 15:49:21.727  7645  7663 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:49:21.727  7645  7663 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7645
12-29 15:49:21.727  7645  7663 E AndroidRuntime: qo.G: !null
12-29 15:49:21.727  7645  7663 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:49:21.727  7645  7663 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:49:21.727  7645  7663 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:49:21.728   524  7673 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 15:49:21.728   524  2689 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:49:21.730   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fa860000 0x3fad70000]
12-29 15:49:21.753   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 15:49:21.753  7645  7663 I Process : Sending signal. PID: 7645 SIG: 9
12-29 15:49:21.754   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 15:49:21.764   403   403 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 15:49:21.764   524  2689 I ActivityManager: Process com.supercell.brawlstars (pid 7645) has died: fg  TOP 
12-29 15:49:21.766   524  2689 W InputManager-JNI: Input channel object 'cbb6ffe Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:49:21.776   339   339 I Zygote  : Process 7645 exited due to signal 9 (Killed)
12-29 15:49:21.778   524  2689 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=15 attached=false
12-29 15:49:21.779   524  2689 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=15 attached=false
12-29 15:49:21.787   524  2066 W WindowManager: Failed looking up window session=Session{a91d63e 783:u0a10136} callers=com.android.server.wm.WindowManagerService.windowForClientLocked:5592 com.android.server.wm.WindowManagerService.relayoutWindow:2223 com.android.server.wm.Session.relayout:235 
--- brawlstars log tail (probe) ---
12-29 15:49:10.857   524  1117 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 15:49:10.914   524   571 I ActivityManager: Start proc 7645:com.supercell.brawlstars/u0a150 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 15:49:12.129  7665  7665 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 7665 (cell.brawlstars), pid 7665 (cell.brawlstars)
12-29 15:49:12.209  7668  7668 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 15:49:12.209  7668  7668 F DEBUG   : pid: 7665, tid: 7665, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 15:49:21.727  7645  7663 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7645
12-29 15:49:21.728   524  2689 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:49:21.764   524  2689 I ActivityManager: Process com.supercell.brawlstars (pid 7645) has died: fg  TOP 
12-29 15:49:21.766   524  2689 W InputManager-JNI: Input channel object 'cbb6ffe Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:49:22.229   524   562 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{9c30a03 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 15:49:21.812   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 15:49:21.829   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 15:49:21.834   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f90a5000 0x3f988e000]
12-29 15:49:21.851   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f988e000 0x3fa077000]
12-29 15:49:21.880   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 15:49:21.934   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f988e000 0x3fa077000]
12-29 15:49:21.978   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc37000 0x3fbcbc000]
12-29 15:49:22.042   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf99000 0x3fbfa0000]
12-29 15:49:22.067   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fad70000 0x3fb559000]
12-29 15:49:22.112   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 15:49:22.156   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3fad70000 0x3fb559000]
12-29 15:49:22.255   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78d000 0x3fef76000]
12-29 15:49:22.256   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfa0000 0x3fbfa7000]
12-29 15:49:22.326   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f90a5000 0x3f988e000]
12-29 15:49:22.329   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfa7000 0x3fbfae000]
12-29 15:49:22.384   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfae000 0x3fbfb5000]
12-29 15:49:22.397   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbcbc000 0x3fbd41000]
12-29 15:49:22.434   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbdc7000 0x3fbe0a000]
12-29 15:49:22.439   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfb5000 0x3fbff8000]
12-29 15:49:22.485   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbeab000 0x3fbeee000]
12-29 15:49:22.547   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbeee000 0x3fbf73000]
12-29 15:49:26.789   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fa077000 0x3fa860000]
12-29 15:49:26.811  7692  7693 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 15:49:26.811  7692  7693 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 7645 (probe) ---
--------- beginning of main
12-29 15:49:10.964  7645  7645 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 15:49:11.224  7645  7645 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 15:49:11.682  7645  7645 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 15:49:11.706  7645  7645 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10150; state: ENABLED
12-29 15:49:11.722  7645  7645 W cell.brawlstar: Entry not found
12-29 15:49:11.722  7645  7645 W cell.brawlstar: Entry not found
12-29 15:49:11.722  7645  7645 W cell.brawlstar: Entry not found
12-29 15:49:21.727  7645  7663 E Report  : Exiting: 
12-29 15:49:21.727  7645  7663 E Report  : qo.G: !null
12-29 15:49:21.727  7645  7663 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 15:49:21.727  7645  7663 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 15:49:21.727  7645  7663 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 15:49:21.727  7645  7663 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:49:21.727  7645  7663 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7645
12-29 15:49:21.727  7645  7663 E AndroidRuntime: qo.G: !null
12-29 15:49:21.727  7645  7663 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:49:21.727  7645  7663 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:49:21.727  7645  7663 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:49:21.753  7645  7663 I Process : Sending signal. PID: 7645 SIG: 9
==> strategy nopack/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack installer=0 files=4
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 15:49:27.393
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10151
        ApplicationExitInfo #0:
          timestamp=2026-12-29 15:49:42.823
          pid=7813
          realUid=10151
          packageUid=10151
          definingUid=10151
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=30MB
          rss=109MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 15:49:42.822  7813  7832 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:49:42.822  7813  7832 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7813
12-29 15:49:42.822  7813  7832 E AndroidRuntime: qo.G: !null
12-29 15:49:42.822  7813  7832 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:49:42.822  7813  7832 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:49:42.822  7813  7832 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:49:42.824   524  7843 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 15:49:42.824   524  1104 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:49:42.825   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f52e2000 0x3f57f2000]
12-29 15:49:42.833  7813  7832 I Process : Sending signal. PID: 7813 SIG: 9
12-29 15:49:42.834   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 15:49:42.834   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 15:49:42.845   524  2066 I ActivityManager: Process com.supercell.brawlstars (pid 7813) has died: fg  TOP 
12-29 15:49:42.845   524   572 I libprocessgroup: Successfully killed process cgroup uid 10151 pid 7813 in 0ms
12-29 15:49:42.847   524  2066 W InputManager-JNI: Input channel object '5d7f2b0 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:49:42.852   339   339 I Zygote  : Process 7813 exited due to signal 9 (Killed)
12-29 15:49:42.856   524  2066 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=16 attached=false
12-29 15:49:42.856   524  2066 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=16 attached=false
12-29 15:49:42.863   403   403 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
--- brawlstars log tail (probe) ---
12-29 15:49:32.143   524  1928 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 15:49:32.178   524   571 I ActivityManager: Start proc 7813:com.supercell.brawlstars/u0a151 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 15:49:33.173  7834  7834 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 7834 (cell.brawlstars), pid 7834 (cell.brawlstars)
12-29 15:49:33.288  7837  7837 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 15:49:33.288  7837  7837 F DEBUG   : pid: 7834, tid: 7834, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 15:49:42.822  7813  7832 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7813
12-29 15:49:42.824   524  1104 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:49:42.845   524  2066 I ActivityManager: Process com.supercell.brawlstars (pid 7813) has died: fg  TOP 
12-29 15:49:42.847   524  2066 W InputManager-JNI: Input channel object '5d7f2b0 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:49:43.324   524   562 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{b52fb57 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 15:49:42.899   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 15:49:42.901   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f57f2000 0x3f5fdb000]
12-29 15:49:42.935   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f67c4000 0x3f6fad000]
12-29 15:49:42.970   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 15:49:42.976   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f51e6000 0x3f526b000]
12-29 15:49:42.981   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f6fad000 0x3f6fb4000]
12-29 15:49:43.020   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f67c4000 0x3f6fad000]
12-29 15:49:43.051   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 15:49:43.112   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f6fb4000 0x3f779d000]
12-29 15:49:43.152   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 15:49:43.194   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f779d000 0x3f7f86000]
12-29 15:49:43.195   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f86000 0x3f7f8d000]
12-29 15:49:43.199   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f8d000 0x3f7f94000]
12-29 15:49:43.242   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f57f2000 0x3f5fdb000]
12-29 15:49:43.244   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f94000 0x3f7f9b000]
12-29 15:49:43.320   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fdb000 0x3f6060000]
12-29 15:49:43.357   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f9b000 0x3f7fde000]
12-29 15:49:43.361   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f6060000 0x3f60a3000]
12-29 15:49:43.390   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f5057000]
12-29 15:49:43.437   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fdb000 0x3f6060000]
12-29 15:49:43.467   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f60a3000 0x3f60e6000]
12-29 15:49:47.862   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 15:49:47.879  7859  7860 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 15:49:47.880  7859  7860 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 7813 (probe) ---
--------- beginning of main
12-29 15:49:32.233  7813  7813 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 15:49:32.317  7813  7813 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 15:49:32.760  7813  7813 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 15:49:32.771  7813  7813 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10151; state: ENABLED
12-29 15:49:32.785  7813  7813 W cell.brawlstar: Entry not found
12-29 15:49:32.786  7813  7813 W cell.brawlstar: Entry not found
12-29 15:49:32.786  7813  7813 W cell.brawlstar: Entry not found
12-29 15:49:42.822  7813  7832 E Report  : Exiting: 
12-29 15:49:42.822  7813  7832 E Report  : qo.G: !null
12-29 15:49:42.822  7813  7832 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 15:49:42.822  7813  7832 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 15:49:42.822  7813  7832 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 15:49:42.822  7813  7832 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:49:42.822  7813  7832 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7813
12-29 15:49:42.822  7813  7832 E AndroidRuntime: qo.G: !null
12-29 15:49:42.822  7813  7832 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:49:42.822  7813  7832 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:49:42.822  7813  7832 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:49:42.833  7813  7832 I Process : Sending signal. PID: 7813 SIG: 9
==> strategy nopack/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full installer=1 files=5
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 15:49:48.428
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10152
        ApplicationExitInfo #0:
          timestamp=2026-12-29 15:50:09.736
          pid=8017
          realUid=10152
          packageUid=10152
          definingUid=10152
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=31MB
          rss=109MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 15:50:09.735  8017  8035 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:50:09.735  8017  8035 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8017
12-29 15:50:09.735  8017  8035 E AndroidRuntime: qo.G: !null
12-29 15:50:09.735  8017  8035 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:50:09.735  8017  8035 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:50:09.735  8017  8035 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:50:09.736   524  8104 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 15:50:09.736   524  1114 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:50:09.739   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f7a1a000 0x3f7f2a000]
12-29 15:50:09.750   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 15:50:09.750   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 15:50:09.751  8017  8035 I Process : Sending signal. PID: 8017 SIG: 9
12-29 15:50:09.752   524  1114 D CompatibilityChangeReporter: Compat change id reported: 168419799; UID 10097; state: DISABLED
12-29 15:50:09.760   524   704 I ActivityManager: Process com.supercell.brawlstars (pid 8017) has died: fg  TOP 
12-29 15:50:09.760   524   572 I libprocessgroup: Successfully killed process cgroup uid 10152 pid 8017 in 0ms
12-29 15:50:09.765   339   339 I Zygote  : Process 8017 exited due to signal 9 (Killed)
12-29 15:50:09.766   403   403 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 15:50:09.767   524   704 W InputManager-JNI: Input channel object '8ac03c2 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:50:09.794   524   704 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=17 attached=false
--- brawlstars log tail (probe) ---
12-29 15:49:58.744   524   704 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 15:49:58.768   524   571 I ActivityManager: Start proc 8017:com.supercell.brawlstars/u0a152 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 15:50:00.199  8037  8037 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 8037 (cell.brawlstars), pid 8037 (cell.brawlstars)
12-29 15:50:00.489  8041  8041 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 15:50:00.489  8041  8041 F DEBUG   : pid: 8037, tid: 8037, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 15:50:09.735  8017  8035 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8017
12-29 15:50:09.736   524  1114 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:50:09.760   524   704 I ActivityManager: Process com.supercell.brawlstars (pid 8017) has died: fg  TOP 
12-29 15:50:09.767   524   704 W InputManager-JNI: Input channel object '8ac03c2 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:50:10.240   524   562 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{72ab16a u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 15:50:09.840   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fdb000 0x3f67c4000]
12-29 15:50:09.841   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 15:50:09.850   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 15:50:09.898   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 15:50:09.914   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f7995000 0x3f7a1a000]
12-29 15:50:09.944   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fdb000 0x3f67c4000]
12-29 15:50:09.983   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f9b000 0x3f7fa2000]
12-29 15:50:10.012   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 15:50:10.037   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f6fb4000 0x3f779d000]
12-29 15:50:10.116   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f6fb4000 0x3f779d000]
12-29 15:50:10.120   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fa2000 0x3f7fa9000]
12-29 15:50:10.148   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fa9000 0x3f7fb0000]
12-29 15:50:10.157   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f57f2000 0x3f5fdb000]
12-29 15:50:10.159   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fb0000 0x3f7fb7000]
12-29 15:50:10.169   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fad70000 0x3fb559000]
12-29 15:50:10.240   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f67c4000 0x3f6849000]
12-29 15:50:10.272   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f2a000 0x3f7f6d000]
12-29 15:50:10.324   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f78a7000 0x3f78ea000]
12-29 15:50:10.369   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f779d000 0x3f7822000]
12-29 15:50:10.512   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f67c4000 0x3f6849000]
12-29 15:50:10.597   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f78ea000 0x3f792d000]
12-29 15:50:14.735   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 15:50:14.761  8120  8121 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 15:50:14.761  8120  8121 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 8017 (probe) ---
--------- beginning of main
12-29 15:49:58.805  8017  8017 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 15:49:58.921  8017  8017 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 15:49:59.594  8017  8017 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 15:49:59.638  8017  8017 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10152; state: ENABLED
12-29 15:49:59.711  8017  8017 W cell.brawlstar: Entry not found
12-29 15:49:59.717  8017  8017 W cell.brawlstar: Entry not found
12-29 15:49:59.717  8017  8017 W cell.brawlstar: Entry not found
12-29 15:49:59.718  8017  8017 W cell.brawlstar: Entry not found
12-29 15:50:09.735  8017  8035 E Report  : Exiting: 
12-29 15:50:09.735  8017  8035 E Report  : qo.G: !null
12-29 15:50:09.735  8017  8035 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 15:50:09.735  8017  8035 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 15:50:09.735  8017  8035 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 15:50:09.735  8017  8035 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:50:09.735  8017  8035 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8017
12-29 15:50:09.735  8017  8035 E AndroidRuntime: qo.G: !null
12-29 15:50:09.735  8017  8035 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:50:09.735  8017  8035 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:50:09.735  8017  8035 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:50:09.751  8017  8035 I Process : Sending signal. PID: 8017 SIG: 9
==> strategy full/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 15:50:15.339
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10153
        ApplicationExitInfo #0:
          timestamp=2026-12-29 15:50:35.392
          pid=8264
          realUid=10153
          packageUid=10153
          definingUid=10153
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=31MB
          rss=109MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 15:50:35.391  8264  8281 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:50:35.391  8264  8281 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8264
12-29 15:50:35.391  8264  8281 E AndroidRuntime: qo.G: !null
12-29 15:50:35.391  8264  8281 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:50:35.391  8264  8281 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:50:35.391  8264  8281 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:50:35.393   524  8290 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 15:50:35.393   524   940 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:50:35.394   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f6945000 0x3f6e55000]
12-29 15:50:35.403  8264  8281 I Process : Sending signal. PID: 8264 SIG: 9
12-29 15:50:35.403   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 15:50:35.403   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 15:50:35.423   524  1103 I ActivityManager: Process com.supercell.brawlstars (pid 8264) has died: fg  TOP 
12-29 15:50:35.426   339   339 I Zygote  : Process 8264 exited due to signal 9 (Killed)
12-29 15:50:35.429   524  1103 W InputManager-JNI: Input channel object '956db8e Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:50:35.430   403   403 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 15:50:35.432   524   572 I libprocessgroup: Successfully killed process cgroup uid 10153 pid 8264 in 0ms
12-29 15:50:35.439   524  1103 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=18 attached=false
12-29 15:50:35.439   524  1103 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=18 attached=false
--- brawlstars log tail (probe) ---
12-29 15:50:24.695   524  1878 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 15:50:24.832   524   571 I ActivityManager: Start proc 8264:com.supercell.brawlstars/u0a153 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 15:50:25.925  8283  8283 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 8283 (cell.brawlstars), pid 8283 (cell.brawlstars)
12-29 15:50:25.996  8286  8286 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 15:50:25.996  8286  8286 F DEBUG   : pid: 8283, tid: 8283, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 15:50:35.391  8264  8281 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8264
12-29 15:50:35.393   524   940 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 15:50:35.423   524  1103 I ActivityManager: Process com.supercell.brawlstars (pid 8264) has died: fg  TOP 
12-29 15:50:35.429   524  1103 W InputManager-JNI: Input channel object '956db8e Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 15:50:35.893   524   562 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{d260bb6 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 15:50:35.477   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fb559000 0x3fbd42000]
12-29 15:50:35.495   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 15:50:35.525   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f57f2000 0x3f5fdb000]
12-29 15:50:35.637   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fdb000 0x3f67c4000]
12-29 15:50:35.706   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fad70000 0x3fb559000]
12-29 15:50:35.744   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3fad70000 0x3fb559000]
12-29 15:50:35.757   355   355 D goldfish-address-space: claimShared: Ask to claim region [0x3f68c0000 0x3f6945000]
12-29 15:50:35.793   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fd3000 0x3f7fda000]
12-29 15:50:35.797   355   416 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fdb000 0x3f67c4000]
12-29 15:50:35.804   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f6e55000 0x3f763e000]
12-29 15:50:35.872   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 15:50:35.887   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fb559000 0x3fbd42000]
12-29 15:50:35.969   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fda000 0x3f7fe1000]
12-29 15:50:35.971   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fe1000 0x3f7fe8000]
12-29 15:50:35.974   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fe8000 0x3f7fef000]
12-29 15:50:36.022   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f763e000 0x3f76c3000]
12-29 15:50:36.040   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f78a7000 0x3f78ea000]
12-29 15:50:36.043   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f2a000 0x3f7f6d000]
12-29 15:50:36.074   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f78ea000 0x3f796f000]
12-29 15:50:36.110   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f796f000 0x3f79f4000]
12-29 15:50:36.148   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f763e000 0x3f7681000]
12-29 15:50:40.408   355   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 15:50:40.426  8307  8308 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 15:50:40.426  8307  8308 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 8264 (probe) ---
--------- beginning of main
12-29 15:50:24.846  8264  8264 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 15:50:24.881  8264  8264 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 15:50:25.302  8264  8264 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 15:50:25.319  8264  8264 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10153; state: ENABLED
12-29 15:50:25.378  8264  8264 W cell.brawlstar: Entry not found
12-29 15:50:25.378  8264  8264 W cell.brawlstar: Entry not found
12-29 15:50:25.378  8264  8264 W cell.brawlstar: Entry not found
12-29 15:50:25.381  8264  8264 W cell.brawlstar: Entry not found
12-29 15:50:35.391  8264  8281 E Report  : Exiting: 
12-29 15:50:35.391  8264  8281 E Report  : qo.G: !null
12-29 15:50:35.391  8264  8281 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 15:50:35.391  8264  8281 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 15:50:35.391  8264  8281 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 15:50:35.391  8264  8281 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 15:50:35.391  8264  8281 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8264
12-29 15:50:35.391  8264  8281 E AndroidRuntime: qo.G: !null
12-29 15:50:35.391  8264  8281 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 15:50:35.391  8264  8281 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 15:50:35.391  8264  8281 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 15:50:35.403  8264  8281 I Process : Sending signal. PID: 8264 SIG: 9
==> game install strategy used: none
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
game version:     versionName=56.250
game paths: package:/data/app/~~oZlzC2c8L-gvgaTi8QhcEQ==/com.supercell.brawlstars-DHa-y7uAG3ViRMUyIUrBdQ==/base.apk package:/data/app/~~oZlzC2c8L-gvgaTi8QhcEQ==/com.supercell.brawlstars-DHa-y7uAG3ViRMUyIUrBdQ==/split_config.arm64_v8a.apk package:/data/app/~~oZlzC2c8L-gvgaTi8QhcEQ==/com.supercell.brawlstars-DHa-y7uAG3ViRMUyIUrBdQ==/split_config.en.apk package:/data/app/~~oZlzC2c8L-gvgaTi8QhcEQ==/com.supercell.brawlstars-DHa-y7uAG3ViRMUyIUrBdQ==/split_config.mdpi.apk package:/data/app/~~oZlzC2c8L-gvgaTi8QhcEQ==/com.supercell.brawlstars-DHa-y7uAG3ViRMUyIUrBdQ==/split_googleplay_asset_pack.apk 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)

---
## Run 52648489172 (Linux/X64) — 2026-12-30T00:57:18Z — sha e3d1b34
GAME_TEST_SCRIPT v6 (bounded adb/boot waits only - no unbounded wait-for-device) host_date=2026-12-30T00:53:34Z
==> waiting for boot_completed (up to 600s, bounded polling)...
sys.boot_completed=1
==> device: sdk_gphone64_x86_64 Android 12 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so screen=1080x1920
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=12.0
==> spoofing emulator identity via build.prop rewrite + reboot
--- indicator props (before) ---
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4202496]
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
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.build.id]: [SE1A.211212.001.B1]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.audio.primary]: [goldfish]
[ro.hardware.egl]: [emulation]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emulator64_x86_64_arm64]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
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
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4202496]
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
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.build.id]: [SE1A.211212.001.B1]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.audio.primary]: [goldfish]
[ro.hardware.egl]: [emulation]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emulator64_x86_64_arm64]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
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
==> strategy dir=game-apks-x64 mode=filtered installer=1 files=5
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1969-12-31 19:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10148
        ApplicationExitInfo #0:
          timestamp=2026-12-29 19:54:42.433
          pid=6494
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
12-29 19:54:42.414  6494  6514 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 19:54:42.414  6494  6514 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6494
12-29 19:54:42.414  6494  6514 E AndroidRuntime: qo.G: !null
12-29 19:54:42.414  6494  6514 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 19:54:42.414  6494  6514 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 19:54:42.414  6494  6514 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 19:54:42.426   523  6772 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 19:54:42.427   523   569 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 19:54:42.427   523   569 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 19:54:42.437  5207  5235 E MDD     : DownloadProgressMonitor: Can't find file group for uri: android://com.google.android.apps.messaging/files/datadownload/shared/public/datadownloadfile_1798592064619
12-29 19:54:42.439  1201  6455 I GmsDebugLogger: [56] VisionOcr.optional_212423100800_2.apk
12-29 19:54:42.441   523  3411 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 19:54:42.442  5207  5415 D asog    : Starting download: https://c.tenor.com/U8wFzjort9cAAAAk/tenor.gif
12-29 19:54:42.442  5207  5415 V asog    : Is http uri, downloading (uri: https://c.tenor.com/U8wFzjort9cAAAAk/tenor.gif)
12-29 19:54:42.442  5207  6188 E MDD     : DownloadProgressMonitor: Can't find file group for uri: android://com.google.android.apps.messaging/files/datadownload/shared/public/datadownloadfile_1798592064620
12-29 19:54:42.442  5207  5235 D asog    : Starting download: https://c.tenor.com/OIjqbqHaYfwAAAAk/tenor.gif
12-29 19:54:42.442  5207  5235 V asog    : Is http uri, downloading (uri: https://c.tenor.com/OIjqbqHaYfwAAAAk/tenor.gif)
12-29 19:54:42.449   428   434 D PermissionCache: checking android.permission.READ_FRAME_BUFFER for uid=1000 => granted (150 us)
12-29 19:54:42.451  5207  5415 E MDD     : DownloadProgressMonitor: Can't find file group for uri: android://com.google.android.apps.messaging/files/datadownload/shared/public/datadownloadfile_1798592064621
--- brawlstars log tail (probe) ---
12-29 19:54:33.841   523   569 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.gms/.games.chimera.GamesSystemBroadcastReceiverProxy
12-29 19:54:33.841   523   569 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.gms/.gass.chimera.PackageChangeBroadcastReceiver
12-29 19:54:33.841   523   569 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 19:54:33.841   523   569 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.googlequicksearchbox/com.google.android.apps.gsa.googlequicksearchbox.GelStubAppWatcher
12-29 19:54:34.127  6523  6523 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 19:54:34.127  6523  6523 F DEBUG   : pid: 6520, tid: 6520, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 19:54:36.307  2411  2411 I Finsky  : [2] fic.c(21): APK integrity will be verified using [SHA-256] method
12-29 19:54:37.123  2411  2411 I Finsky  : [2] fic.c(21): APK integrity will be verified using [SHA-256] method
12-29 19:54:37.504   523   590 I PackageManager: Integrity check passed for file:///data/app/vmdl558668079.tmp
12-29 19:54:39.025  2411  6149 I Finsky  : [216] ggp.a(10): Cancelled 0 ongoing asset module downloads for package com.google.android.apps.restore due to a concurrent app update.
12-29 19:54:39.129  2411  6149 I Finsky  : [216] ggp.a(14): Asset module broadcast after update successful for package com.google.android.apps.restore. 0 sessions broadcast.
12-29 19:54:42.414  6494  6514 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6494
12-29 19:54:42.441   523  3411 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 19:54:42.650   523  1634 I ActivityManager: Process com.supercell.brawlstars (pid 6494) has died: fg  TOP 
12-29 19:54:42.669   523  1634 W InputManager-JNI: Input channel object '84bbb50 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 19:54:42.945   523   561 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{3bf55aa u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 19:54:42.790   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3ff4d4000 0x3ffcbd000]
12-29 19:54:42.795   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3faf70000 0x3fb759000]
12-29 19:54:42.868   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3fb97b000 0x3fba00000]
12-29 19:54:42.902   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fb0000 0x3f9799000]
12-29 19:54:42.908   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fa7000 0x3f8fae000]
12-29 19:54:42.965   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f9f82000 0x3fa76b000]
12-29 19:54:43.021   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3ff4d4000 0x3ffcbd000]
12-29 19:54:43.082   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3ff4d4000 0x3ffcbd000]
12-29 19:54:43.122   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3fa787000 0x3faf70000]
12-29 19:54:43.198   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf87000 0x3fbf8e000]
12-29 19:54:43.235   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f9f82000 0x3fa76b000]
12-29 19:54:43.278   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf8e000 0x3fbf95000]
12-29 19:54:43.287   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f9799000 0x3f9f82000]
12-29 19:54:43.296   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7b9000 0x3fdfa2000]
12-29 19:54:43.313   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf95000 0x3fbf9c000]
12-29 19:54:43.363   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fb0000 0x3f9035000]
12-29 19:54:43.378   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf9c000 0x3fbfdf000]
12-29 19:54:43.395   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3faf70000 0x3fafb3000]
12-29 19:54:43.540   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3fba00000 0x3fba43000]
12-29 19:54:43.549   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3fb88d000 0x3fb912000]
12-29 19:54:43.605   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3fafb3000 0x3fb038000]
12-29 19:54:47.512   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fb0000 0x3f9799000]
12-29 19:54:47.613  6980  6982 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 19:54:47.613  6980  6982 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3ffffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 6494 (probe) ---
--------- beginning of main
12-29 19:54:31.127  6494  6494 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 19:54:31.328  6494  6494 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 19:54:32.343  6494  6494 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 19:54:32.361  6494  6494 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10148; state: ENABLED
12-29 19:54:32.404  6494  6494 W cell.brawlstar: Entry not found
12-29 19:54:32.405  6494  6494 W cell.brawlstar: Entry not found
12-29 19:54:32.405  6494  6494 W cell.brawlstar: Entry not found
12-29 19:54:32.405  6494  6494 W cell.brawlstar: Entry not found
12-29 19:54:42.414  6494  6514 E Report  : Exiting: 
12-29 19:54:42.414  6494  6514 E Report  : qo.G: !null
12-29 19:54:42.414  6494  6514 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 19:54:42.414  6494  6514 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 19:54:42.414  6494  6514 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 19:54:42.414  6494  6514 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 19:54:42.414  6494  6514 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6494
12-29 19:54:42.414  6494  6514 E AndroidRuntime: qo.G: !null
12-29 19:54:42.414  6494  6514 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 19:54:42.414  6494  6514 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 19:54:42.414  6494  6514 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 19:54:42.640  6494  6514 I Process : Sending signal. PID: 6494 SIG: 9
==> strategy filtered/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 19:54:48.453
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10149
        ApplicationExitInfo #0:
          timestamp=2026-12-29 19:55:11.259
          pid=7203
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
12-29 19:55:11.258  7203  7221 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 19:55:11.258  7203  7221 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7203
12-29 19:55:11.258  7203  7221 E AndroidRuntime: qo.G: !null
12-29 19:55:11.258  7203  7221 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 19:55:11.258  7203  7221 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 19:55:11.258  7203  7221 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 19:55:11.259   523  7335 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 19:55:11.259   523  2325 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 19:55:11.262   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3fa787000 0x3fac97000]
12-29 19:55:11.278   523   569 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 19:55:11.278   523   569 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 19:55:11.281  7203  7221 I Process : Sending signal. PID: 7203 SIG: 9
12-29 19:55:11.298   523  3411 I ActivityManager: Process com.supercell.brawlstars (pid 7203) has died: fg  TOP 
12-29 19:55:11.298   523   571 I libprocessgroup: Successfully killed process cgroup uid 10149 pid 7203 in 0ms
12-29 19:55:11.303   523  3411 W InputManager-JNI: Input channel object '82eaaef Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 19:55:11.311   340   340 I Zygote  : Process 7203 exited due to signal 9 (Killed)
12-29 19:55:11.313   523  3411 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=14 attached=false
12-29 19:55:11.313   523  3411 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=14 attached=false
12-29 19:55:11.326  1546  1546 I GsaVoiceInteractionSrv: Handling ACTION_START_HOTWORD
--- brawlstars log tail (probe) ---
12-29 19:55:00.239   523  3411 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 19:55:00.277   523   570 I ActivityManager: Start proc 7203:com.supercell.brawlstars/u0a149 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 19:55:01.743  7223  7223 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 7223 (cell.brawlstars), pid 7223 (cell.brawlstars)
12-29 19:55:02.072  7227  7227 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 19:55:02.072  7227  7227 F DEBUG   : pid: 7223, tid: 7223, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 19:55:05.331  1796  2123 I A       : SmartDictation: isNgaSyncEnabled: false; enableFileGroupPopulator: false; requiresMddAssets: false
12-29 19:55:05.614  1796  2123 I A       : SmartDictation: isNgaSyncEnabled: false; enableFileGroupPopulator: false; requiresMddAssets: false
12-29 19:55:06.110  1796  2123 I A       : SmartDictation: isNgaSyncEnabled: false; enableFileGroupPopulator: false; requiresMddAssets: false
12-29 19:55:06.172  1796  2123 I A       : SmartDictation: isNgaSyncEnabled: false; enableFileGroupPopulator: false; requiresMddAssets: false
12-29 19:55:11.258  7203  7221 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7203
12-29 19:55:11.259   523  2325 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 19:55:11.298   523  3411 I ActivityManager: Process com.supercell.brawlstars (pid 7203) has died: fg  TOP 
12-29 19:55:11.303   523  3411 W InputManager-JNI: Input channel object '82eaaef Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 19:55:11.760   523   561 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{fea70d0 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 19:55:11.413   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78b000 0x3fef74000]
12-29 19:55:11.432   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7b9000 0x3fdfa2000]
12-29 19:55:11.454   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78b000 0x3fef74000]
12-29 19:55:11.462   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3f90ac000 0x3f9131000]
12-29 19:55:11.478   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3f991a000 0x3fa103000]
12-29 19:55:11.586   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf9c000 0x3fbfa3000]
12-29 19:55:11.619   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3ff4d4000 0x3ffcbd000]
12-29 19:55:11.719   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3f9131000 0x3f991a000]
12-29 19:55:11.769   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa2000 0x3fe78b000]
12-29 19:55:11.770   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfa3000 0x3fbfaa000]
12-29 19:55:11.804   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3f9131000 0x3f991a000]
12-29 19:55:11.807   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfaa000 0x3fbfb1000]
12-29 19:55:11.846   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78b000 0x3fef74000]
12-29 19:55:11.851   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfb1000 0x3fbfb8000]
12-29 19:55:11.874   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3fb038000 0x3fb821000]
12-29 19:55:11.923   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3fb821000 0x3fb8a6000]
12-29 19:55:11.977   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3fb989000 0x3fb9cc000]
12-29 19:55:12.026   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3fb9cc000 0x3fba0f000]
12-29 19:55:12.098   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3fb821000 0x3fb8a6000]
12-29 19:55:12.156   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3fb8a6000 0x3fb92b000]
12-29 19:55:12.283   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3fba0f000 0x3fba52000]
12-29 19:55:16.306   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3f991a000 0x3fa103000]
12-29 19:55:16.342  7365  7366 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 19:55:16.342  7365  7366 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3ffffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 7203 (probe) ---
--------- beginning of main
12-29 19:55:00.292  7203  7203 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 19:55:00.334  7203  7203 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 19:55:01.164  7203  7203 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 19:55:01.184  7203  7203 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10149; state: ENABLED
12-29 19:55:01.229  7203  7203 W cell.brawlstar: Entry not found
12-29 19:55:01.229  7203  7203 W cell.brawlstar: Entry not found
12-29 19:55:01.229  7203  7203 W cell.brawlstar: Entry not found
12-29 19:55:01.230  7203  7203 W cell.brawlstar: Entry not found
12-29 19:55:11.257  7203  7221 E Report  : Exiting: 
12-29 19:55:11.257  7203  7221 E Report  : qo.G: !null
12-29 19:55:11.257  7203  7221 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 19:55:11.257  7203  7221 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 19:55:11.257  7203  7221 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 19:55:11.258  7203  7221 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 19:55:11.258  7203  7221 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7203
12-29 19:55:11.258  7203  7221 E AndroidRuntime: qo.G: !null
12-29 19:55:11.258  7203  7221 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 19:55:11.258  7203  7221 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 19:55:11.258  7203  7221 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 19:55:11.281  7203  7221 I Process : Sending signal. PID: 7203 SIG: 9
==> strategy filtered/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack installer=1 files=4
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 19:55:17.053
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10150
        ApplicationExitInfo #0:
          timestamp=2026-12-29 19:55:33.903
          pid=7533
          realUid=10150
          packageUid=10150
          definingUid=10150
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
12-29 19:55:33.900  7533  7552 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 19:55:33.900  7533  7552 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7533
12-29 19:55:33.900  7533  7552 E AndroidRuntime: qo.G: !null
12-29 19:55:33.900  7533  7552 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 19:55:33.900  7533  7552 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 19:55:33.900  7533  7552 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 19:55:33.903   523  7903 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 19:55:33.903   523   556 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 19:55:33.905   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3f52f6000 0x3f5806000]
12-29 19:55:33.917   523   569 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 19:55:33.917   523   569 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 19:55:33.918  7533  7552 I Process : Sending signal. PID: 7533 SIG: 9
12-29 19:55:33.934   428   428 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 19:55:33.944   523  1884 I ActivityManager: Process com.supercell.brawlstars (pid 7533) has died: fg  TOP 
12-29 19:55:33.945   523   571 I libprocessgroup: Successfully killed process cgroup uid 10150 pid 7533 in 0ms
12-29 19:55:33.949   523  1884 W InputManager-JNI: Input channel object 'd6f89f7 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 19:55:33.960   340   340 I Zygote  : Process 7533 exited due to signal 9 (Killed)
12-29 19:55:33.966   523  1884 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=15 attached=false
12-29 19:55:33.966   523  1884 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=15 attached=false
--- brawlstars log tail (probe) ---
12-29 19:55:30.774  7594  7627 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__higher_rate_limit_packages
12-29 19:55:30.774  7594  7627 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__higher_rate_limit_threshold
12-29 19:55:30.774  7594  7627 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__lower_rate_limit_packages
12-29 19:55:30.774  7594  7627 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__lower_rate_limit_threshold
12-29 19:55:30.774  7594  7627 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__nonce_max_length_bytes
12-29 19:55:30.774  7594  7627 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__nonce_min_length_bytes
12-29 19:55:30.774  7594  7627 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__rate_limit_window_ms
12-29 19:55:30.774  7594  7627 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__remediable_error_codes_exclusion_list
12-29 19:55:30.784  7594  7627 D HeterodyneSyncer: updateFlag: com.google.android.finsky.stable, 83521960, 0, , DownloadService__asset_module_service_group_by_session
12-29 19:55:30.810  7594  7627 D HeterodyneSyncer: updateFlag: com.google.android.finsky.stable, 83521960, 3, , GameDetailsPage__enable_premium_game_orientation_assets
12-29 19:55:33.900  7533  7552 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7533
12-29 19:55:33.903   523   556 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 19:55:33.944   523  1884 I ActivityManager: Process com.supercell.brawlstars (pid 7533) has died: fg  TOP 
12-29 19:55:33.949   523  1884 W InputManager-JNI: Input channel object 'd6f89f7 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 19:55:34.411   523   561 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{dfe59ff u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 19:55:38.967  7594  8025 I Finsky  : [149] rz.run(11): Initialized AssetModuleDownloader.
--- translation/abort lines (probe) ---
12-29 19:55:34.028   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f77aa000 0x3f7f93000]
12-29 19:55:34.031   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f3ffe000 0x3f47e7000]
12-29 19:55:34.047   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e7000 0x3f4fd0000]
12-29 19:55:34.064   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fef000 0x3f67d8000]
12-29 19:55:34.087   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f3ffe000 0x3f47e7000]
12-29 19:55:34.160   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fef000 0x3f67d8000]
12-29 19:55:34.227   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3f51e4000 0x3f5269000]
12-29 19:55:34.274   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f5806000 0x3f5fef000]
12-29 19:55:34.322   362   409 D goldfish-address-space: claimShared: Ask to claim region [0x3f6fc1000 0x3f77aa000]
12-29 19:55:34.326   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f77aa000 0x3f77b1000]
12-29 19:55:34.375   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f5806000 0x3f5fef000]
12-29 19:55:34.449   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f77b1000 0x3f7f9a000]
12-29 19:55:34.503   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e7000 0x3f4fd0000]
12-29 19:55:34.512   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f9a000 0x3f7fa1000]
12-29 19:55:34.526   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fa1000 0x3f7fa8000]
12-29 19:55:34.607   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fa8000 0x3f7faf000]
12-29 19:55:34.666   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f67d8000 0x3f685d000]
12-29 19:55:34.671   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f7faf000 0x3f7ff2000]
12-29 19:55:34.676   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f685d000 0x3f68a0000]
12-29 19:55:34.817   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f68a0000 0x3f68e3000]
12-29 19:55:34.837   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd0000 0x3f5055000]
12-29 19:55:39.252   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f3ffe000 0x3f47e7000]
12-29 19:55:39.291  8030  8033 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 19:55:39.291  8030  8033 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3ffffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 7533 (probe) ---
--------- beginning of main
12-29 19:55:23.177  7533  7533 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 19:55:23.235  7533  7533 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 19:55:23.858  7533  7533 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 19:55:23.868  7533  7533 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10150; state: ENABLED
12-29 19:55:23.894  7533  7533 W cell.brawlstar: Entry not found
12-29 19:55:23.895  7533  7533 W cell.brawlstar: Entry not found
12-29 19:55:23.895  7533  7533 W cell.brawlstar: Entry not found
12-29 19:55:33.899  7533  7552 E Report  : Exiting: 
12-29 19:55:33.899  7533  7552 E Report  : qo.G: !null
12-29 19:55:33.899  7533  7552 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 19:55:33.899  7533  7552 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 19:55:33.899  7533  7552 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 19:55:33.900  7533  7552 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 19:55:33.900  7533  7552 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7533
12-29 19:55:33.900  7533  7552 E AndroidRuntime: qo.G: !null
12-29 19:55:33.900  7533  7552 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 19:55:33.900  7533  7552 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 19:55:33.900  7533  7552 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 19:55:33.918  7533  7552 I Process : Sending signal. PID: 7533 SIG: 9
==> strategy nopack/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack installer=0 files=4
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 19:55:40.905
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10151
        ApplicationExitInfo #0:
          timestamp=2026-12-29 19:55:58.565
          pid=8260
          realUid=10151
          packageUid=10151
          definingUid=10151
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
12-29 19:55:58.564  8260  8278 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 19:55:58.564  8260  8278 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8260
12-29 19:55:58.564  8260  8278 E AndroidRuntime: qo.G: !null
12-29 19:55:58.564  8260  8278 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 19:55:58.564  8260  8278 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 19:55:58.564  8260  8278 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 19:55:58.565   523  8525 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 19:55:58.565   523  3411 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 19:55:58.566   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f7a59000 0x3f7f69000]
12-29 19:55:58.576   523   569 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 19:55:58.576   523   569 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 19:55:58.576  8260  8278 I Process : Sending signal. PID: 8260 SIG: 9
12-29 19:55:58.595   523  3411 I ActivityManager: Process com.supercell.brawlstars (pid 8260) has died: fg  TOP 
12-29 19:55:58.595   523   571 I libprocessgroup: Successfully killed process cgroup uid 10151 pid 8260 in 0ms
12-29 19:55:58.602   340   340 I Zygote  : Process 8260 exited due to signal 9 (Killed)
12-29 19:55:58.603   428   428 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 19:55:58.607   523  3411 W InputManager-JNI: Input channel object '6cb80a6 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 19:55:58.611  8332  8375 I Finsky  : [46] SysUA: Disable SystemUpdateActivity, because no login account
12-29 19:55:58.612  8332  8378 I Finsky  : [48] Enqueuing libraries load for 0
--- brawlstars log tail (probe) ---
12-29 19:55:58.607   523  3411 W InputManager-JNI: Input channel object '6cb80a6 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 19:55:59.066   523   561 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{929ecef u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 19:56:00.824  8332  8462 I PlayCore: UID: [10100]  PID: [8332] StandardIntegrity : warmUpIntegrityToken(815409574534)
12-29 19:56:00.829  8332  8597 I PlayCore: UID: [10100]  PID: [8332] StandardIntegrity : Initiate binding to the service.
12-29 19:56:00.833  8332  8332 I PlayCore: UID: [10100]  PID: [8332] StandardIntegrity : ServiceConnectionImpl.onServiceConnected(ComponentInfo{com.android.vending/com.google.android.finsky.expressintegrityservice.ExpressIntegrityService})
12-29 19:56:00.833  8332  8597 I PlayCore: UID: [10100]  PID: [8332] StandardIntegrity : linkToDeath
12-29 19:56:01.713  8332  8434 I Finsky  : [90] Running asset module service cleaner
12-29 19:56:02.648  8332  8404 I PlayCore: UID: [10100]  PID: [8332] OnWarmUpIntegrityTokenCallback : onWarmUpExpressIntegrityToken
12-29 19:56:02.648  8332  8374 I PlayCore: UID: [10100]  PID: [8332] StandardIntegrity : requestExpressIntegrityToken(8202400329062533659)
12-29 19:56:02.649  8332  8597 I PlayCore: UID: [10100]  PID: [8332] StandardIntegrity : Unbind from service.
12-29 19:56:02.649  8332  8597 I PlayCore: UID: [10100]  PID: [8332] StandardIntegrity : Initiate binding to the service.
12-29 19:56:02.653  8332  8332 I PlayCore: UID: [10100]  PID: [8332] StandardIntegrity : ServiceConnectionImpl.onServiceConnected(ComponentInfo{com.android.vending/com.google.android.finsky.expressintegrityservice.ExpressIntegrityService})
12-29 19:56:02.654  8332  8597 I PlayCore: UID: [10100]  PID: [8332] StandardIntegrity : linkToDeath
12-29 19:56:02.656  8332  8374 I PlayCore: UID: [10100]  PID: [8332] OnRequestIntegrityTokenCallback : onRequestExpressIntegrityToken
12-29 19:56:02.658  8332  8597 I PlayCore: UID: [10100]  PID: [8332] StandardIntegrity : Unbind from service.
12-29 19:56:03.464  8332  8401 I Finsky  : [58] Running play integrity cleaner.
--- translation/abort lines (probe) ---
12-29 19:55:58.770   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f62b2000 0x3f6a9b000]
12-29 19:55:58.795   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f3ffe000 0x3f47e7000]
12-29 19:55:58.797   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e7000 0x3f4fd0000]
12-29 19:55:58.810   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f3ffe000 0x3f47e7000]
12-29 19:55:58.815   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3fa787000 0x3faf70000]
12-29 19:55:58.904   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f52e0000 0x3f5ac9000]
12-29 19:55:58.917   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f79d4000 0x3f7a59000]
12-29 19:55:58.950   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f69000 0x3f7f70000]
12-29 19:55:59.055   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f5ac9000 0x3f62b2000]
12-29 19:55:59.070   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f70000 0x3f7f77000]
12-29 19:55:59.144   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f77000 0x3f7f7e000]
12-29 19:55:59.170   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f7e000 0x3f7f85000]
12-29 19:55:59.229   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f62b2000 0x3f6337000]
12-29 19:55:59.247   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f85000 0x3f7fc8000]
12-29 19:55:59.253   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f6337000 0x3f637a000]
12-29 19:55:59.365   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f78e6000 0x3f7929000]
12-29 19:55:59.454   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f77c7000 0x3f784c000]
12-29 19:56:00.688  8545  8545 W ng:quick_launc: Entry not found
12-29 19:56:00.689  8545  8545 W ng:quick_launc: Entry not found
12-29 19:56:00.689  8545  8545 W ng:quick_launc: Entry not found
12-29 19:56:00.689  8545  8545 W ng:quick_launc: Entry not found
12-29 19:56:03.790   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f637a000 0x3f6b63000]
12-29 19:56:03.820  8755  8757 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 19:56:03.820  8755  8757 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3ffffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 8260 (probe) ---
--------- beginning of main
12-29 19:55:47.713  8260  8260 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 19:55:47.765  8260  8260 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 19:55:48.530  8260  8260 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 19:55:48.539  8260  8260 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10151; state: ENABLED
12-29 19:55:48.558  8260  8260 W cell.brawlstar: Entry not found
12-29 19:55:48.558  8260  8260 W cell.brawlstar: Entry not found
12-29 19:55:48.558  8260  8260 W cell.brawlstar: Entry not found
12-29 19:55:58.563  8260  8278 E Report  : Exiting: 
12-29 19:55:58.563  8260  8278 E Report  : qo.G: !null
12-29 19:55:58.563  8260  8278 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 19:55:58.563  8260  8278 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 19:55:58.563  8260  8278 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 19:55:58.564  8260  8278 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 19:55:58.564  8260  8278 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8260
12-29 19:55:58.564  8260  8278 E AndroidRuntime: qo.G: !null
12-29 19:55:58.564  8260  8278 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 19:55:58.564  8260  8278 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 19:55:58.564  8260  8278 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 19:55:58.576  8260  8278 I Process : Sending signal. PID: 8260 SIG: 9
==> strategy nopack/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full installer=1 files=5
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 19:56:05.448
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10152
        ApplicationExitInfo #0:
          timestamp=2026-12-29 19:56:34.722
          pid=9144
          realUid=10152
          packageUid=10152
          definingUid=10152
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
12-29 19:56:34.720  9144  9161 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 19:56:34.720  9144  9161 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9144
12-29 19:56:34.720  9144  9161 E AndroidRuntime: qo.G: !null
12-29 19:56:34.720  9144  9161 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 19:56:34.720  9144  9161 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 19:56:34.720  9144  9161 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 19:56:34.723   523  3412 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 19:56:34.723   523  9301 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 19:56:34.729   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7a25000 0x3f7f35000]
12-29 19:56:34.736  8436  8608 I Finsky:background: [94] DS: DS: onRemove(request_id=22, files_to_download=[MapsDynamite_installtime(size:980306)], context[group_id=com.google.android.gms:eXiWB6GyS7yAJwDOwpRqDw], display_data[invisible=true, title=Play support libraries update], network_restrictions=ANY_NETWORK status=succeeded, bytes_downloaded=980306, total_bytes=980306, retry[count=0, next_retry=n/a])
12-29 19:56:34.737  9245  9245 I Safeboot: Checking safeboot...
12-29 19:56:34.747  9245  9245 I GmsApplication: Staging modules and/or updating config
12-29 19:56:34.748   783  9113 W Role    : Cannot get ApplicationInfo for default holder: com.google.android.as
12-29 19:56:34.749  9144  9161 I Process : Sending signal. PID: 9144 SIG: 9
12-29 19:56:34.751  9245  9245 W ChimeraCfgMgr: Stored Chimera config has different version (current=35, stored=19), ignoring
12-29 19:56:34.751  9245  9245 W ChimeraCfgMgr: Failed to read module config: com.google.android.chimera.config.InvalidConfigException: unexpected config format
12-29 19:56:34.751  9245  9245 I GmsApplication: Updating config
12-29 19:56:34.758   523  6774 D HostConnection: createUnique: call
12-29 19:56:34.761   523  6774 D HostConnection: HostConnection::get() New Host Connection established 0x7fa9892af6d0, tid 6774
--- brawlstars log tail (probe) ---
12-29 19:56:23.842   523  3099 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 19:56:23.876   523   570 I ActivityManager: Start proc 9144:com.supercell.brawlstars/u0a152 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 19:56:25.280  9163  9163 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 9163 (cell.brawlstars), pid 9163 (cell.brawlstars)
12-29 19:56:25.413  9166  9166 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 19:56:25.413  9166  9166 F DEBUG   : pid: 9163, tid: 9163, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 19:56:26.473   523   590 I PackageManager: Integrity check passed for file:///data/app/vmdl2115380746.tmp
12-29 19:56:34.485  8332  8434 I Finsky  : [90] Asset module broadcast after update successful for package com.google.android.gms.
12-29 19:56:34.720  9144  9161 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9144
12-29 19:56:34.723   523  3412 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 19:56:34.784   523  3412 I ActivityManager: Process com.supercell.brawlstars (pid 9144) has died: fg  TOP 
12-29 19:56:34.790   523  3412 W InputManager-JNI: Input channel object 'eec109a Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 19:56:35.256   523   561 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{1952589 u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 19:56:36.328  9245  9426 W ConfigFileUtils: Failed to read asset ChimeraModuleSetList.pb: java.io.FileNotFoundException: ChimeraModuleSetList.pb
--- translation/abort lines (probe) ---
12-29 19:56:35.313   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f3ffe000 0x3f47e7000]
12-29 19:56:35.401   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e7000 0x3f4fd0000]
12-29 19:56:35.440   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd0000 0x3f57b9000]
12-29 19:56:35.523   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7feb000 0x3f7ff2000]
12-29 19:56:35.570   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7ff2000 0x3f7ff9000]
12-29 19:56:35.580   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f85000 0x3f7f8c000]
12-29 19:56:35.612   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f74cd000 0x3f7552000]
12-29 19:56:35.692   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f78c3000 0x3f7906000]
12-29 19:56:35.735   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7906000 0x3f7949000]
12-29 19:56:35.775   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f74cd000 0x3f7552000]
12-29 19:56:35.792   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7552000 0x3f75d7000]
12-29 19:56:35.918   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7949000 0x3f798c000]
12-29 19:56:36.844  9264  9467 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 19:56:36.847  9264  9467 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3ffffe000 size 0x2000
12-29 19:56:36.869   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f57b9000 0x3f5fa2000]
12-29 19:56:36.881   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fa2000 0x3f678b000]
12-29 19:56:36.883   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f678b000 0x3f6f74000]
12-29 19:56:37.669  9599  9599 W android.vendin: Entry not found
12-29 19:56:37.669  9599  9599 W android.vendin: Entry not found
12-29 19:56:37.669  9599  9599 W android.vendin: Entry not found
12-29 19:56:37.670  9599  9599 W android.vendin: Entry not found
12-29 19:56:40.246   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3fa787000 0x3faf70000]
12-29 19:56:40.312  9977 10000 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 19:56:40.312  9977 10000 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3ffffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 9144 (probe) ---
--------- beginning of main
12-29 19:56:23.917  9144  9144 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 19:56:24.029  9144  9144 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 19:56:24.599  9144  9144 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 19:56:24.624  9144  9144 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10152; state: ENABLED
12-29 19:56:24.695  9144  9144 W cell.brawlstar: Entry not found
12-29 19:56:24.695  9144  9144 W cell.brawlstar: Entry not found
12-29 19:56:24.696  9144  9144 W cell.brawlstar: Entry not found
12-29 19:56:24.696  9144  9144 W cell.brawlstar: Entry not found
12-29 19:56:34.720  9144  9161 E Report  : Exiting: 
12-29 19:56:34.720  9144  9161 E Report  : qo.G: !null
12-29 19:56:34.720  9144  9161 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 19:56:34.720  9144  9161 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 19:56:34.720  9144  9161 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 19:56:34.720  9144  9161 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 19:56:34.720  9144  9161 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9144
12-29 19:56:34.720  9144  9161 E AndroidRuntime: qo.G: !null
12-29 19:56:34.720  9144  9161 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 19:56:34.720  9144  9161 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 19:56:34.720  9144  9161 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 19:56:34.749  9144  9161 I Process : Sending signal. PID: 9144 SIG: 9
==> strategy full/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 19:56:41.941
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10153
        ApplicationExitInfo #0:
          timestamp=2026-12-29 19:57:09.401
          pid=10435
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
          rss=93MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 19:57:09.400 10435 10454 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 19:57:09.400 10435 10454 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10435
12-29 19:57:09.400 10435 10454 E AndroidRuntime: qo.G: !null
12-29 19:57:09.400 10435 10454 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 19:57:09.400 10435 10454 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 19:57:09.400 10435 10454 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 19:57:09.401   523 10510 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 19:57:09.401   523   842 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 19:57:09.402   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f678b000 0x3f6c9b000]
12-29 19:57:09.416 10435 10454 I Process : Sending signal. PID: 10435 SIG: 9
12-29 19:57:09.417   523   569 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 19:57:09.417   523  6774 D HostConnection: createUnique: call
12-29 19:57:09.418   523   842 I ActivityManager: Killing 10003:com.android.settings/1000 (adj 985): empty #17
12-29 19:57:09.423   523  6774 D HostConnection: HostConnection::get() New Host Connection established 0x7fa9892d3d90, tid 6774
12-29 19:57:09.434   523   698 I ActivityManager: Process com.supercell.brawlstars (pid 10435) has died: fg  TOP 
12-29 19:57:09.434   428   428 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 19:57:09.436   523  6774 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 19:57:09.436   523   698 W InputManager-JNI: Input channel object '3039c2f Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 19:57:09.452   340   340 I Zygote  : Process 10435 exited due to signal 9 (Killed)
--- brawlstars log tail (probe) ---
12-29 19:56:58.092   523  2115 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 19:56:58.186   523   570 I ActivityManager: Start proc 10435:com.supercell.brawlstars/u0a153 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 19:56:59.980 10457 10457 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 10457 (cell.brawlstars), pid 10457 (cell.brawlstars)
12-29 19:57:00.110 10460 10460 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 19:57:00.110 10460 10460 F DEBUG   : pid: 10457, tid: 10457, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 19:57:09.400 10435 10454 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10435
12-29 19:57:09.401   523   842 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 19:57:09.434   523   698 I ActivityManager: Process com.supercell.brawlstars (pid 10435) has died: fg  TOP 
12-29 19:57:09.436   523   698 W InputManager-JNI: Input channel object '3039c2f Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 19:57:09.905   523   561 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{18f7ab3 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 19:57:09.514   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fa2000 0x3f678b000]
12-29 19:57:09.542   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e7000 0x3f4fd0000]
12-29 19:57:09.643   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7bfb000 0x3f7c80000]
12-29 19:57:09.660   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd0000 0x3f57b9000]
12-29 19:57:09.664   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f57b9000 0x3f5fa2000]
12-29 19:57:09.695   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fa8000 0x3f7faf000]
12-29 19:57:09.773   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fa2000 0x3f678b000]
12-29 19:57:09.776   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f57b9000 0x3f5fa2000]
12-29 19:57:09.800   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f6c9b000 0x3f7484000]
12-29 19:57:09.803   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7faf000 0x3f7fb6000]
12-29 19:57:09.835   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fa2000 0x3f678b000]
12-29 19:57:09.888   362   405 D goldfish-address-space: claimShared: Ask to claim region [0x3fa787000 0x3faf70000]
12-29 19:57:09.904   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fb6000 0x3f7fbd000]
12-29 19:57:09.964   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f3ffe000 0x3f47e7000]
12-29 19:57:09.966   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fbd000 0x3f7fc4000]
12-29 19:57:10.045   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7c80000 0x3f7d05000]
12-29 19:57:10.073   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7d05000 0x3f7d48000]
12-29 19:57:10.109   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7d48000 0x3f7d8b000]
12-29 19:57:10.152   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7c80000 0x3f7d05000]
12-29 19:57:10.163   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7d8b000 0x3f7e10000]
12-29 19:57:10.297   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f7e10000 0x3f7e53000]
12-29 19:57:14.372   362   362 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e7000 0x3f4fd0000]
12-29 19:57:14.393 10524 10525 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 19:57:14.393 10524 10525 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3ffffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 10435 (probe) ---
--------- beginning of main
12-29 19:56:58.145 10435 10435 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 19:56:58.242 10435 10435 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 19:56:59.240 10435 10435 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 19:56:59.295 10435 10435 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10153; state: ENABLED
12-29 19:56:59.382 10435 10435 W cell.brawlstar: Entry not found
12-29 19:56:59.382 10435 10435 W cell.brawlstar: Entry not found
12-29 19:56:59.382 10435 10435 W cell.brawlstar: Entry not found
12-29 19:56:59.383 10435 10435 W cell.brawlstar: Entry not found
12-29 19:57:09.400 10435 10454 E Report  : Exiting: 
12-29 19:57:09.400 10435 10454 E Report  : qo.G: !null
12-29 19:57:09.400 10435 10454 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 19:57:09.400 10435 10454 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 19:57:09.400 10435 10454 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 19:57:09.400 10435 10454 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 19:57:09.400 10435 10454 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10435
12-29 19:57:09.400 10435 10454 E AndroidRuntime: qo.G: !null
12-29 19:57:09.400 10435 10454 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 19:57:09.400 10435 10454 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 19:57:09.400 10435 10454 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 19:57:09.416 10435 10454 I Process : Sending signal. PID: 10435 SIG: 9
==> game install strategy used: none
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
game version:     versionName=56.250
game paths: package:/data/app/~~dIKSAMC0tf4VW80aRZcLVg==/com.supercell.brawlstars-nCE-vQn1BirDK6o6gkh28Q==/base.apk package:/data/app/~~dIKSAMC0tf4VW80aRZcLVg==/com.supercell.brawlstars-nCE-vQn1BirDK6o6gkh28Q==/split_config.arm64_v8a.apk package:/data/app/~~dIKSAMC0tf4VW80aRZcLVg==/com.supercell.brawlstars-nCE-vQn1BirDK6o6gkh28Q==/split_config.en.apk package:/data/app/~~dIKSAMC0tf4VW80aRZcLVg==/com.supercell.brawlstars-nCE-vQn1BirDK6o6gkh28Q==/split_config.mdpi.apk package:/data/app/~~dIKSAMC0tf4VW80aRZcLVg==/com.supercell.brawlstars-nCE-vQn1BirDK6o6gkh28Q==/split_googleplay_asset_pack.apk 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)

---
## Run 52654487300 (Linux/X64) — 2026-12-30T01:41:14Z — sha e176ff7
GAME_TEST_SCRIPT v6 (bounded adb/boot waits only - no unbounded wait-for-device) host_date=2026-12-30T01:37:06Z
==> waiting for boot_completed (up to 600s, bounded polling)...
sys.boot_completed=1
==> device: sdk_gphone64_x86_64 Android 12 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so screen=1080x1920
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=12.0
==> spoofing emulator identity via build.prop rewrite + reboot
--- indicator props (before) ---
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4202496]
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
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.build.id]: [SE1A.211212.001.B1]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.audio.primary]: [goldfish]
[ro.hardware.egl]: [emulation]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emulator64_x86_64_arm64]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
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
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4202496]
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
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.build.id]: [SE1A.211212.001.B1]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.audio.primary]: [goldfish]
[ro.hardware.egl]: [emulation]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emulator64_x86_64_arm64]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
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
==> strategy dir=game-apks-x64 mode=filtered installer=1 files=5
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1969-12-31 16:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10148
        ApplicationExitInfo #0:
          timestamp=2026-12-29 17:37:58.966
          pid=5991
          realUid=10148
          packageUid=10148
          definingUid=10148
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=25MB
          rss=85MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 17:37:58.893  5991  6012 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 17:37:58.893  5991  6012 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5991
12-29 17:37:58.893  5991  6012 E AndroidRuntime: qo.G: !null
12-29 17:37:58.893  5991  6012 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 17:37:58.893  5991  6012 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 17:37:58.893  5991  6012 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 17:37:58.921  1259  5871 I MS_Utils: version of com.google.android.apps.maps = 1065973339
12-29 17:37:58.921  1259  5880 I MdiSyncModule: flag handling is skipping irrelevant intent.
12-29 17:37:58.922  1259  2837 I SystemUpdate: [Installation,ReceiverIntentOperation] Received intent: Intent { act=com.google.gservices.intent.action.GSERVICES_CHANGED flg=0x1000010 pkg=com.google.android.gms cmp=com.google.android.gms/.chimera.GmsIntentOperationService$PersistentInternalReceiver }.
12-29 17:37:58.924   529  6341 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 17:37:58.935  1455  1875 I SP      : GC for 'delight' (10) with ttl of 0 ms took 0 ms (0/0/0)
12-29 17:37:58.937  1455  1972 I SuperDelight: SuperDelightManager$4.onSuccess():669 delight sync success, adding to data file manager
12-29 17:37:58.937  1455  1972 I DataFileManager: DataFileManager.addDataWithoutNotify():167 adding data en-840 delight
12-29 17:37:58.937  1455  1972 I DataFileManager: DataFileManager.addDataWithoutNotify():163 data en-US already exists
12-29 17:37:58.939  1095  4853 I GCoreUlr: WorldUpdater received intent Intent { act=com.google.android.location.reporting.ACTION_UPDATE_WORLD cmp=com.google.android.gms/com.google.android.location.reporting.service.DispatchingService (has extras) } with receiverAction com.google.gservices.intent.action.GSERVICES_CHANGED [CONTEXT service_id=22 ]
12-29 17:37:58.944  1095  4853 I GCoreUlr: WorldUpdater:com.google.gservices.intent.action.GSERVICES_CHANGED: Ensuring that reporting is stopped because of reasons: (no Google accounts) [CONTEXT service_id=22 ]
12-29 17:37:58.949  1095  4853 I GCoreUlr: Unbound from all signal providers. [CONTEXT service_id=22 ]
12-29 17:37:58.969   529  1993 E RecoverySnapshotStorage: Error reading snapshot for 10098 from disk
12-29 17:37:58.969   529  1993 E RecoverySnapshotStorage: java.io.FileNotFoundException: /data/system/recoverablekeystore/snapshots/10098.xml: open failed: ENOENT (No such file or directory)
--- brawlstars log tail (probe) ---
12-29 17:37:50.010  6049  6049 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 17:37:50.010  6049  6049 F DEBUG   : pid: 6040, tid: 6040, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 17:37:54.539  1259  3628 W SingleHostAsyncVerifier: cvjt: DEADLINE_EXCEEDED: deadline exceeded after 7.983932690s. [buffered_nanos=7801275038, remote_addr=digitalassetlinks.googleapis.com/172.217.114.4:443]
12-29 17:37:54.540  1259  2582 W SingleHostAsyncVerifier: cvjt: DEADLINE_EXCEEDED: deadline exceeded after 7.937801291s. [buffered_nanos=7881234031, remote_addr=digitalassetlinks.googleapis.com/172.217.114.4:443]
12-29 17:37:54.631  1259  1847 W SingleHostAsyncVerifier: cvjt: DEADLINE_EXCEEDED: deadline exceeded after 7.978047364s. [buffered_nanos=7795827878, remote_addr=digitalassetlinks.googleapis.com/172.217.114.4:443]
12-29 17:37:56.066  2494  4058 I Finsky  : [141] ggg.a(2): Running asset module service cleaner
12-29 17:37:58.893  5991  6012 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5991
12-29 17:37:58.970   529  3502 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 17:37:59.214   529   841 I ActivityManager: Process com.supercell.brawlstars (pid 5991) has died: fg  TOP 
12-29 17:37:59.232   529   841 W InputManager-JNI: Input channel object 'e6b6200 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 17:37:59.480   529   567 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{9b78aa6 u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 17:38:04.742   529   594 E VerityUtils: Failed to measure fs-verity, errno 1: /data/app/~~GYJyNbOohVas1evjAeuIsA==/com.supercell.brawlstars-_t_C0q83f7X1qqYKKFG-Kw==/base.apk
12-29 17:38:06.020  2494  6204 D GetConfigurationSnapsho: .dev,com.honeywell.oemconfig.qa,com.huawei.mdm.dpc,com.isafemobile.ismconfig,com.iwaylink.oemconfig,com.jlt.oemconfig,com.keyence.autoid.oemconfig.release,com.keyence.autoid.oemconfigs,com.lenovo.oemconfig.dev,com.lenovo.oemconfig.rel,com.lge.oemconfig,com.meferi.oemconfig,com.microsoft.intune,com.microsoft.oemconfig,com.microsoft.surface.config,com.microsoft.surface.oemconfig,com.microsoft.surface.oemconfig.cnry,com.mobiiot.managedconfigurations,com.mobiiot.oem.managedconfigurations,com.motorola.oemconfig.demo,com.motorola.oemconfig.rel,com.motorolasolutions.lexoemconfig,com.oemconfig.janam,com.panasonic.mobile.demo_oemconfig,com.panasonic.mobile.oemconfig,com.panasonic.mobile.oemconfig.internal,com.pointmobile.emkitagent,com.rhinomobility.config,com.rhinomobility.oemc,com.rhinomobility.oemconfig,com.samsung.android.knox.kpu.beta,com.samsung.android.knox.kpu.demo,com.samsung.android.knox.kpu.poc,com.seuic.seuicoemconfig,com.sonim.oemappconfig,com.spectralink.barcode.service,com.spectralink.buttons,com.spectralink.slnkdevicesettings,com.spectralink.slnkdevicesettingstest,com.spectralink.slnklogger,com.spectralink.slnkvqo,com.st_oct.oemconfigtest,com.unitech.oemconfig,com.unitech.oemconfig.betatest,com.urovo.oemconfig,com.urovo.oemconfigs,com.xiaomi.oemconfig,com.zebra.enrollmentmgr,com.zebra.oemconfig.beta1,com.zebra.oemconfig.common,com.zebra.oemconfig.common.beta,com.zebra.oemconfig.release,com.zebra.oemconfig.workaround,device.apps.emkitagent,ezhu.oemconfig.test,jp.co.sharp.android.shoemconfig,jp.co.sharp.android.shoemconfig2,jp.kyocera.corp.manager,jp.kyocera.enterprisedeviceconfig,net.ezkit.oemconfig,net.m3mobile.app.oemconfig,com.google.android.apps.pixel.configurator', 4, 0), Flag(AppRestrictions__disable_setting_app_restrictions_via_dpm, true, 2, 0), Flag(AppsHomeFeed__enable_ahc_preinflation, false, 2, 0), Flag(AppsModularMdp__enable_primary_style_cta_button, false, 2, 0), Flag(ArtProfiles__art_upload_installed_app_info, true, 2, 0), Flag(ArtProfiles__art_upload_optimizing_profiles_max_daily_size_bytes, 2097152, 1, 0), Flag(ArtProfiles__art_upload_optimizing_profiles_max_profile_size_bytes, 1048576, 1, 0), Flag(ArtProfiles__art_upload_optimizing_profiles_sample_threshold, 100, 1, 0), Flag(ArtProfiles__art_upload_optimizing_profiles_snapshot_timeout_seconds, 3, 1, 0), Flag(ArtProfiles__enable_art_upload_app_must_have_code, true, 2, 0), Flag(ArtistRadioStation__enable_artist_radio_station, true, 2, 0), Flag(AssetModules__asset_module_destructive_autoupdates, false, 2, 0), Flag(AssetModules__asset_module_destructive_autoupdates_min_priority, 2, 1, 0), Flag(AssetModules__asset_module_destructive_autoupdates_package_controller, '', 4, 0), Flag(AssetModules__asset_module_download_importance_threshold, 100, 1, 0), Flag(AssetModules__asset_module_fast_follow_size_check_buffer_mb, -300, 1, 0), Flag(AssetModules__asset_module_foreground_extraction_service_timeout_ms, 600000, 1, 0), Flag(AssetModules__asset_module_garbage_collection_timeout_ms, 604800000, 1, 0), Flag(AssetModules__asset_module_package_controller, '-', 4, 0), Flag(AssetModules__asset_module_patching_enabled, true, 2, 0), Flag(AssetModules__asset_module_phonesky_keep_alive_timeout_ms, 10000, 1, 0), Flag(AssetModules__asset_module_rate_limit_ms, 1000, 1, 0), Flag(AssetModules__asset_module_rate_limit_threshold, 60, 1, 0), Flag(AssetModules__asset_module_rate_limit_window_ms, 60000, 1, 0), Flag(AssetModules__asset_module_skip_fast_follow_on_mobile_data, true, 2, 0), Flag(AssetModules__asset_module_upfront_size_check_buffer_mb, 100, 1, 0), Flag(AssetModules__asset_only_updates_client, true, 2, 0), Flag(AssetModules__extraction_service_anr_bugfix, true, 2, 0), Flag(AssetModules__fix_session_restoring_for_app_data_clear, true, 2, 0), Flag(AssetModules__killswitch_asset_module_size_preprocessor, false, 2, 0), Flag(AssetModules__old_extraction_logic_version_controller, 'CgMAlFU', 5, 0), Flag(AssetModules__play_core_size_check_buffer_bugfix, true, 2, 0), Flag(AssetModules__resend_re
12-29 17:38:06.020  2494  6204 D GetConfigurationSnapsho: source_manager_callbacks_when_recycling_session, true, 2, 0), Flag(AssetModules__respect_phonesky_download_preferences_persistent, true, 2, 0), Flag(AssetModules__stop_bundle_information_killswitch, false, 2, 0), Flag(AssetModules__use_extractor_stream, true, 2, 0), Flag(AuthenticationReady__enable_enforce_strong_biometric_auth, false, 2, 0), Flag(AutoUpdateCodegen__app_freshness_hygiene_min_latency, 'CLAJ', 5, 0), Flag(AutoUpdateCodegen__apply_autoupdate_db_optimization, true, 2, 0), Flag(AutoUpdateCodegen__cancel_queued_auto_installs_when_disable_auto_update, true, 2, 0), Flag(AutoUpdateCodegen__collect_update_failure_history, true, 2, 0), Flag(AutoUpdateCodegen__dark_launch_server_policy_logging_delay_ms, 10000, 1, 0), Flag(AutoUpdateCodegen__disable_auto_update_foreground_check, true, 2, 0), Flag(AutoUpdateCodegen__disable_auto_update_hygiene_job, false, 2, 0), Flag(AutoUpdateCodegen__disable_auto_update_mainline_rollback_check, false, 2, 0), Flag(AutoUpdateCodegen__enable_app_update_metrics_v2, true, 2, 0), Flag(AutoUpdateCodegen__enable_auto_update_ar, true, 2, 0), Flag(AutoUpdateCodegen__enable_auto_update_event_policy_logging, true, 2, 0), Flag(AutoUpdateCodegen__enable_auto_update_ranking_score, true, 2, 0), Flag(AutoUpdateCodegen__enable_bg_thread_on_autoupdate_items_generation, false, 2, 0), Flag(AutoUpdateCodegen__enable_cancel_pending_shared_libraries, true, 2, 0), Flag(AutoUpdateCodegen__enable_combined_item_store_get_item_call, true, 2, 0), Flag(AutoUpdateCodegen__enable_custom_param_for_auto_update_volley_cache, true, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_call_autoupdate_before_bulkdetails, true, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_gmscore_server_policy, false, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_mainline_server_policy, false, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_phone_basic_server_policy, false, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_rollout_policy_comparison, false, 2, 0), Flag(AutoUpdateCodegen__enable_gmscore_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_historical_discovered_and_update_time_collection, true, 2, 0), Flag(AutoUpdateCodegen__enable_install_event_policy_logging, true, 2, 0), Flag(AutoUpdateCodegen__enable_isotope_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_mainline_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_phenotype_rapid_auto_update_listing, true, 2, 0), Flag(AutoUpdateCodegen__enable_phone_basic_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_phone_kiosk_mode_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_unauth_bug_fix, true, 2, 0), Flag(AutoUpdateCodegen__enable_update_check_time_track, true, 2, 0), Flag(AutoUpdateCodegen__enable_update_checker_dfe_notification, true, 2, 0), Flag(AutoUpdateCodegen__gmscore_canary_charging_relax_threshold_ms, 0, 1, 0), Flag(AutoUpdateCodegen__gmscore_canary_idle_relax_threshold_ms, 7200000, 1, 0), Flag(AutoUpdateCodegen__gmscore_canary_idle_relaxation_threshold_ms, 0, 1, 0), Flag(AutoUpdateCodegen__gmscore_canary_wifi_charger_relaxation_threshold_ms, 0, 1, 0), Flag(AutoUpdateCodegen__gmscore_canary_wifi_relax_threshold_ms, 7200000, 1, 0), Flag(AutoUpdateCodegen__gmscore_charging_relax_threshold_ms, 259200000, 1, 0), Flag(AutoUpdateCodegen__gmscore_idle_relax_threshold_ms, 345600000, 1, 0), Flag(AutoUpdateCodegen__gmscore_wifi_relax_threshold_ms, 172800000, 1, 0), Flag(AutoUpdateCodegen__historical_days_list_for_staleness_detail, 'CgIBBw', 5, 0), Flag(AutoUpdateCodegen__killswitch_cancel_pending_install, true, 2, 0), Flag(AutoUpdateCodegen__killswitch_include_freshness_data_for_fresh_apps, false, 2, 0), Flag(AutoUpdateCodegen__killswitch_mainline_rollout_policy_on_autoupdate, false, 2, 0), Flag(AutoUpdateCodegen__log_null_item, false, 2, 0), Flag(AutoUpdateCodegen__log_skipped_auto_update_allowed_packages, '', 5, 0), Flag(AutoUpdateCodegen__mainline_spl_packages, 'CiFjb20uZ29vZ2xlLmFuZHJvaWQubW9kdWxlbWV0YWRhdGEKHmNvbS5nb29nbGUubWFpbmxpbmUu
12-29 17:38:06.020  2494  6204 D GetConfigurationSnapsho: sim_state_listeners_event_job_logic, true, 2, 0), Flag(EventTasks__enable_sim_state_changed_event, true, 2, 0), Flag(EventTasks__event_job_on_event_future_timeout, 'CJYB', 5, 0), Flag(Everglades__card_actions_longpress_log, true, 2, 0), Flag(Everglades__enable_everglades, true, 2, 0), Flag(ExperimentFramework__enable_device_config_upload_for_all_unauth, false, 2, 0), Flag(ExposureNotificationClient__ms_delay_for_fallback_apps, 1500, 1, 0), Flag(ExposureNotificationClient__version_regex, '(1[7-9].*)|([2-9].+)', 4, 0), Flag(FEMigration__enable_fe_base_url, true, 2, 0), Flag(Family__enable_books_sharing, true, 2, 0), Flag(Family__enable_family_apps_sharing, true, 2, 0), Flag(Family__enable_family_onboarding, true, 2, 0), Flag(Family__enable_movies_sharing, true, 2, 0), Flag(Family__enable_user_settings_hidden_apps_retriever, false, 2, 0), Flag(FastAppReinstallIpd__enable_fast_app_reinstall_my_apps, false, 2, 0), Flag(FetchBillingUiInstructions__enable_fetch_billing_ui_instructions, true, 2, 0), Flag(FifeImage__ttl_in_days, 15, 1, 0), Flag(FileByFile__required_fbf_compression_levels, 'CgIGCQ', 5, 0), Flag(FilledStyleButtonRipple__enable_filled_style_button_ripple_fix, true, 2, 0), Flag(FinskyLog__enable_extra_finsky_logging_start_up, false, 2, 0), Flag(FirstPartyOnPbl__enable_first_party_on_pbl, true, 2, 0), Flag(FirstPartyOnPbl__first_party_on_pbl_enabled_package, '', 4, 0), Flag(FixLoggingContextForking__authenticated_activity_default_lc_fork, false, 2, 0), Flag(FixMyAppsExtraBulkDetailsCalls__is_enabled, true, 2, 0), Flag(FixMyAppsV2StopAll__is_enabled, true, 2, 0), Flag(FixSearchSuggestionBackButtonLogging__search_suggestions_back_button_logging, true, 2, 0), Flag(FixedBottomSheet__enable_reflow_button_set_background_for_animation, true, 2, 0), Flag(FloatingHighlightsRow__disable_fhr_auto_scrolling, false, 2, 0), Flag(ForeverExperiments__enable_hiding_download_count_in_details_title, true, 2, 0), Flag(FoundersPackPreorder__enable_claim_founders_pack_notification, false, 2, 0), Flag(FoundersPackPreorder__enable_founders_pack_preorder, false, 2, 0), Flag(FoundersPackPreorder__founders_pack_notification_data, '', 5, 0), Flag(FoundersPackPreorder__show_original_price, false, 2, 0), Flag(FreeAcquire__enable_bottom_sheet_aia_quick_install, true, 2, 0), Flag(FreeAcquire__enable_bottom_sheet_apps_permissions, true, 2, 0), Flag(FreeAcquire__enable_bottom_sheet_sweeper, false, 2, 0), Flag(FreeAcquire__enable_decouple_free_from_activity_for_alley_oop, true, 2, 0), Flag(FreeAcquire__enable_dependency_install_ui_jank, true, 2, 0), Flag(FreeAcquire__enable_pre_app_logging_fix, true, 2, 0), Flag(FreeAcquire__enable_prompt_for_fop, true, 2, 0), Flag(FreeAcquire__whitelisted_packages_to_skip_prompt_for_fop, 'Chtnb3YubWljaGlnYW4uTWlDb3ZpZEV4cG9zdXIKHGVkdS51dy5jb21tb25jaXJjbGUucmVzZWFyY2gKF2tyLmdvLmtkY2EuY292aWQxOS5nYWVuCgxtbi5jb3ZpZC5hcHA', 5, 0), Flag(FullStackIntegrity__is_enabled, false, 2, 0), Flag(GameSdkDeviceInfo__enable_collection, false, 2, 0), Flag(GameplayVideos__enable_hype_panel, false, 2, 0), Flag(GameplayVideos__enabled_package_name, '', 4, 0), Flag(GatewayEarlyDiversion__client_diverted_server_features, '', 5, 0), Flag(GmscoreCompliance__activities_to_block_on_uncertified_devices, 'CgxNYWluQWN0aXZpdHkKHU1hcmtldERlZXBMaW5rSGFuZGxlckFjdGl2aXR5ChlMaWdodFB1cmNoYXNlRmxvd0FjdGl2aXR5ChxGYW1pbHlNZW1iZXJTZXR0aW5nc0FjdGl2aXR5Ch9JbnN0YW50QXBwc0luc3RhbGxFbnRyeUFjdGl2aXR5ChZJbmxpbmVBcHBEZXRhaWxzRGlhbG9nChtVbmF1dGhlbnRpY2F0ZWRNYWluQWN0aXZpdHk', 5, 0), Flag(GmscoreCompliance__query_gms_on_app_start, true, 2, 0), Flag(GmscoreRecovery__phonesky_recover_gmscore_target_versions, '', 4, 0), Flag(GooglePlayProtect__enable_blocking_executor_for_install_verification, true, 2, 0), Flag(GooglePlayProtect__enable_client_warnings_autoscan, true, 2, 0), Flag(GooglePlayProtect__enable_default_on_play_protect_consent_model, true, 2, 0), Flag(GooglePlayProtect__enable_gpp_disable_banned, true, 2, 0), Flag(GooglePlayProtect__enable_gpp_installer_warnings_o_plus, false, 2
12-29 17:38:06.021  2494  6204 D GetConfigurationSnapsho: , 'CgEB', 5, 0), Flag(InstantCart__enable_in_store_prefetch_phonesky_backend, 'CgVCT09LUwoIUExBWVBBU1M', 5, 0), Flag(InstantCart__enable_new_cache_key_in_acquire_cache, true, 2, 0), Flag(InstantCart__enable_prefetch_for_yt_product_dummy, false, 2, 0), Flag(IntegrityService__add_caller_package_name_to_dg_extras, true, 2, 0), Flag(IntegrityService__app_access_risk_other_apps_capturing_signals, 'CgUEQxMPFQ', 5, 0), Flag(IntegrityService__app_access_risk_other_apps_controlling_signals, 'CgEI', 5, 0), Flag(IntegrityService__app_access_risk_play_or_system_apps_capturing_signals, 'CgUDBRIOFA', 5, 0), Flag(IntegrityService__app_access_risk_play_or_system_apps_controlling_signals, 'CgEH', 5, 0), Flag(IntegrityService__disable_package_controller, true, 2, 0), Flag(IntegrityService__droidguard_flow_name, 'pia_attest', 4, 0), Flag(IntegrityService__integrity_pgs_call_timeout_seconds, 300, 1, 0), Flag(IntegrityService__is_enabled, true, 2, 0), Flag(IntegrityService__nonce_max_length_bytes, 500, 1, 0), Flag(IntegrityService__nonce_min_length_bytes, 16, 1, 0), Flag(IntegrityService__other_apps_overlay_signals, 'CgEE', 5, 0), Flag(IntegrityService__package_controller, '+com.dynamic.integrity,com.dynamic.integrity.unity,com.dynamic.integrity.nativeapi,com.android.vending,com.gameinsight.gobandroid,com.googlenct.sample.nativegamepad,com.paytmmoney,com.truecaller,com.truecaller.debug,net.wooga.junes_journey_hidden_object_mystery_game', 4, 0), Flag(IntegrityService__play_or_system_apps_overlay_signals, 'CgED', 5, 0), Flag(IntegrityService__remediable_error_codes_exclusion_list, '', 5, 0), Flag(InternalSharing__enable_fix_account_selection_for_installed_internally_shared_apps, true, 2, 0), Flag(InternalSharing__enable_internal_sharing_link_in_resolved_link, true, 2, 0), Flag(InternalSharing__lowest_supported_sdk_version, 16, 1, 0), Flag(InternalSharing__show_warning_module_in_details_page, false, 2, 0), Flag(Ipc__enable_grpc_instant_app_upgrade_to_install, true, 2, 0), Flag(KidSeekingSearch__enable_escape_hatch, false, 2, 0), Flag(KidsAlleyOop__enable_app_available_if_owned, false, 2, 0), Flag(KidsAlleyOop__enable_description_module_details, true, 2, 0), Flag(KidsAlleyOop__enable_flag_item, false, 2, 0), Flag(KidsAlleyOop__enable_secondary_action_menu, true, 2, 0), Flag(KidsAlleyOop__unblockable_packages_whitelist, 'CiFjb20uZ29vZ2xlLmFuZHJvaWQuYXBwcy5raWRzLmhvbWUKJ2NvbS5nb29nbGUuYW5kcm9pZC5nb29nbGVxdWlja3NlYXJjaGJveA', 5, 0), Flag(KidsInfoPage__enable_header_extra_wide_image, false, 2, 0), Flag(KillSwitches__killswitch_clear_fragment_transaction_fade, true, 2, 0), Flag(KoreanAgeVerification__enable_skip_client_document_maturity_check_for_bottom_sheet, true, 2, 0), Flag(LandscapeBuyFlow__enable_launching_instrument_manager_in_full_screen_for_all_flows, false, 2, 0), Flag(LandscapeBuyFlow__enable_launching_instrument_manager_in_full_screen_for_fopless_user, false, 2, 0), Flag(LandscapeBuyFlow__enable_launching_instrument_manager_in_full_screen_for_in_app_purchase, false, 2, 0), Flag(LandscapeBuyFlow__landscape_buy_flow_test_codes, 'CgKtWA', 5, 0), Flag(LanguageSwitcher__enable_ulp_data_fetch, false, 2, 0), Flag(LanguageSwitcher__ulp_testing_override, '', 5, 0), Flag(LargeDownloadWarning__large_download_size_threshold_bytes, 157312000, 1, 0), Flag(LatencySequencerRedesign__custom_dimens_enabled_features, 'CgMEBQY', 5, 0), Flag(LatencySequencerRedesign__disable_use_first_event_page_sub_type_killswitch, false, 2, 0), Flag(LatencySequencerRedesign__disable_use_first_event_page_type_killswitch, false, 2, 0), Flag(LazyPreInflation__enable_check_scroll_idle_state, false, 2, 0), Flag(LazyPreInflation__enable_inflation_on_async_ads_cluster_ready, true, 2, 0), Flag(LazyPreInflation__enable_lazy_pre_inflation_globally, false, 2, 0), Flag(LazyPreInflation__enable_limit_view_type, true, 2, 0), Flag(LazyPreInflation__enable_modulo_preinflation, true, 2, 0), Flag(LazyPreInflation__enabled_clusters, 'CgYBAgMEBQY', 5, 0), Flag(LazyPreInflation__first_data_change_delay_ms, 300,
--- translation/abort lines (probe) ---
12-29 17:37:59.486   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fa02a000 0x3fa813000]
12-29 17:37:59.520   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fb026000 0x3fb80f000]
12-29 17:37:59.567   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 17:37:59.688   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 17:37:59.727   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f9058000 0x3f9841000]
12-29 17:37:59.783   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 17:37:59.813   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fb026000 0x3fb80f000]
12-29 17:37:59.827   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 17:37:59.871   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 17:37:59.947   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78d000 0x3fef76000]
12-29 17:38:00.050   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f9841000 0x3fa02a000]
12-29 17:38:00.054   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fba23000 0x3fbaa8000]
12-29 17:38:00.062   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbb1f000 0x3fbb26000]
12-29 17:38:00.114   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbb26000 0x3fbb2d000]
12-29 17:38:00.121   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbb2d000 0x3fbb34000]
12-29 17:38:00.127   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbb34000 0x3fbb3b000]
12-29 17:38:00.137   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbb3b000 0x3fbbc0000]
12-29 17:38:00.170   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3f900a000 0x3f904d000]
12-29 17:38:00.214   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbbc0000 0x3fbc03000]
12-29 17:38:00.250   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fb80f000 0x3fb894000]
12-29 17:38:00.457   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc03000 0x3fbc46000]
12-29 17:38:04.367   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3f9058000 0x3f9841000]
12-29 17:38:04.522  6426  6429 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 17:38:04.522  6426  6429 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 5991 (probe) ---
--------- beginning of main
12-29 17:37:47.656  5991  5991 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 17:37:47.781  5991  5991 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 17:37:48.697  5991  5991 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 17:37:48.747  5991  5991 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10148; state: ENABLED
12-29 17:37:48.846  5991  5991 W cell.brawlstar: Entry not found
12-29 17:37:48.847  5991  5991 W cell.brawlstar: Entry not found
12-29 17:37:48.847  5991  5991 W cell.brawlstar: Entry not found
12-29 17:37:48.847  5991  5991 W cell.brawlstar: Entry not found
12-29 17:37:58.892  5991  6012 E Report  : Exiting: 
12-29 17:37:58.892  5991  6012 E Report  : qo.G: !null
12-29 17:37:58.892  5991  6012 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 17:37:58.892  5991  6012 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 17:37:58.892  5991  6012 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 17:37:58.893  5991  6012 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 17:37:58.893  5991  6012 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 5991
12-29 17:37:58.893  5991  6012 E AndroidRuntime: qo.G: !null
12-29 17:37:58.893  5991  6012 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 17:37:58.893  5991  6012 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 17:37:58.893  5991  6012 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 17:37:59.140  5991  6012 I Process : Sending signal. PID: 5991 SIG: 9
==> strategy filtered/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
Success
installerPackageName: 
probe_launch waited=25s pid=7206 fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_25s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 17:38:07.190
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10149
        ApplicationExitInfo #0:
          timestamp=2026-12-29 17:38:43.789
          pid=7137
          realUid=10149
          packageUid=10149
          definingUid=10149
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
12-29 17:38:43.785  7137  7157 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 17:38:43.785  7137  7157 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7137
12-29 17:38:43.785  7137  7157 E AndroidRuntime: qo.G: !null
12-29 17:38:43.785  7137  7157 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 17:38:43.785  7137  7157 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 17:38:43.785  7137  7157 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 17:38:43.790   529  7645 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 17:38:43.790   529  3813 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 17:38:43.798   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fa80c000 0x3fad1c000]
12-29 17:38:43.848   529   575 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 17:38:43.849   529   575 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 17:38:43.851  7137  7157 I Process : Sending signal. PID: 7137 SIG: 9
12-29 17:38:43.859   529  1256 D HostConnection: createUnique: call
12-29 17:38:43.862   529  1256 D HostConnection: HostConnection::get() New Host Connection established 0x72f3dcbf0e10, tid 1256
12-29 17:38:43.870   340   340 I Zygote  : Process 7137 exited due to signal 9 (Killed)
12-29 17:38:43.872   529  1256 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 17:38:43.882   529  1256 W OpenGLRenderer: Failed to initialize 101010-2 format, error = EGL_SUCCESS
12-29 17:38:43.884   529  1256 D EGL_emulation: eglCreateContext: 0x72f3dcbf1050: maj 3 min 0 rcv 3
12-29 17:38:43.885   529  1256 D EGL_emulation: eglMakeCurrent: 0x72f3dcbf1050: ver 3 0 (tinfo 0x72f34303e080) (first time)
--- brawlstars log tail (probe) ---
12-29 17:38:41.588  7303  7328 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__higher_rate_limit_threshold
12-29 17:38:41.588  7303  7328 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__lower_rate_limit_packages
12-29 17:38:41.588  7303  7328 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__lower_rate_limit_threshold
12-29 17:38:41.588  7303  7328 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__nonce_max_length_bytes
12-29 17:38:41.588  7303  7328 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__nonce_min_length_bytes
12-29 17:38:41.588  7303  7328 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__rate_limit_window_ms
12-29 17:38:41.588  7303  7328 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__remediable_error_codes_exclusion_list
12-29 17:38:41.609  7303  7328 D HeterodyneSyncer: updateFlag: com.google.android.finsky.stable, 83521960, 0, , DownloadService__asset_module_service_group_by_session
12-29 17:38:41.682  7303  7328 D HeterodyneSyncer: updateFlag: com.google.android.finsky.stable, 83521960, 3, , GameDetailsPage__enable_premium_game_orientation_assets
12-29 17:38:43.785  7137  7157 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7137
12-29 17:38:43.790   529  3813 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 17:38:44.291   529   567 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{1050dce u0 com.supercell.brawlstars/.GameApp t14 f}}
12-29 17:38:44.339   529   567 W ActivityTaskManager: Activity pause timeout for ActivityRecord{1050dce u0 com.supercell.brawlstars/.GameApp t14 f}}
12-29 17:38:44.394   529  1096 W InputManager-JNI: Input channel object '3503285 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 17:38:49.642  7303  7694 I Finsky  : [148] rz.run(11): Initialized AssetModuleDownloader.
12-29 17:39:02.797   529   597 I PackageManager: Integrity check passed for file:///data/app/vmdl525041093.tmp
--- translation/abort lines (probe) ---
12-29 17:38:44.585   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fad1c000 0x3fb505000]
12-29 17:38:44.609   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3f983a000 0x3fa023000]
12-29 17:38:44.653   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbdf9000 0x3fbe7e000]
12-29 17:38:44.671   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fa023000 0x3fa80c000]
12-29 17:38:44.732   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 17:38:44.770   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbef5000 0x3fbefc000]
12-29 17:38:44.789   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fa023000 0x3fa80c000]
12-29 17:38:44.828   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 17:38:44.835   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78d000 0x3fef76000]
12-29 17:38:44.862   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3f9051000 0x3f983a000]
12-29 17:38:44.880   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbefc000 0x3fbf03000]
12-29 17:38:44.930   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf03000 0x3fbf0a000]
12-29 17:38:44.933   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 17:38:44.938   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf0a000 0x3fbf11000]
12-29 17:38:45.020   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf11000 0x3fbf96000]
12-29 17:38:45.072   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf96000 0x3fbfd9000]
12-29 17:38:45.126   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe7e000 0x3fbec1000]
12-29 17:38:45.145   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc5c000 0x3fbce1000]
12-29 17:38:45.163   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf11000 0x3fbf96000]
12-29 17:38:45.297   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbcfd000 0x3fbd40000]
12-29 17:39:02.203   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfd9000 0x3fbfef000]
12-29 17:39:09.764   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f983a000 0x3fa023000]
12-29 17:39:09.811  7791  7792 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 17:39:09.811  7791  7792 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 7137 (probe) ---
--------- beginning of main
12-29 17:38:32.677  7137  7137 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 17:38:32.769  7137  7137 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 17:38:33.731  7137  7137 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 17:38:33.742  7137  7137 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10149; state: ENABLED
12-29 17:38:33.771  7137  7137 W cell.brawlstar: Entry not found
12-29 17:38:33.772  7137  7137 W cell.brawlstar: Entry not found
12-29 17:38:33.772  7137  7137 W cell.brawlstar: Entry not found
12-29 17:38:33.772  7137  7137 W cell.brawlstar: Entry not found
12-29 17:38:43.785  7137  7157 E Report  : Exiting: 
12-29 17:38:43.785  7137  7157 E Report  : qo.G: !null
12-29 17:38:43.785  7137  7157 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 17:38:43.785  7137  7157 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 17:38:43.785  7137  7157 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 17:38:43.785  7137  7157 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 17:38:43.785  7137  7157 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7137
12-29 17:38:43.785  7137  7157 E AndroidRuntime: qo.G: !null
12-29 17:38:43.785  7137  7157 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 17:38:43.785  7137  7157 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 17:38:43.785  7137  7157 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 17:38:43.851  7137  7157 I Process : Sending signal. PID: 7137 SIG: 9
==> strategy filtered/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack installer=1 files=4
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 17:39:11.439
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10150
        ApplicationExitInfo #0:
          timestamp=2026-12-29 17:39:34.781
          pid=8767
          realUid=10150
          packageUid=10150
          definingUid=10150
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
12-29 17:39:34.779  8767  8790 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 17:39:34.779  8767  8790 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8767
12-29 17:39:34.779  8767  8790 E AndroidRuntime: qo.G: !null
12-29 17:39:34.779  8767  8790 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 17:39:34.779  8767  8790 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 17:39:34.779  8767  8790 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 17:39:34.782   529  8971 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 17:39:34.782   529   612 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 17:39:34.791   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fb5f3000 0x3fbb03000]
12-29 17:39:34.816   529   575 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 17:39:34.816   529   575 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 17:39:34.816  8767  8790 I Process : Sending signal. PID: 8767 SIG: 9
12-29 17:39:34.820   529  1256 D HostConnection: createUnique: call
12-29 17:39:34.821   529  1256 D HostConnection: HostConnection::get() New Host Connection established 0x72f3dcc0afd0, tid 1256
12-29 17:39:34.835   529  1256 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 17:39:34.840   529  1256 W OpenGLRenderer: Failed to initialize 101010-2 format, error = EGL_SUCCESS
12-29 17:39:34.841   529  1256 D EGL_emulation: eglCreateContext: 0x72f3dcc19910: maj 3 min 0 rcv 3
12-29 17:39:34.842   529  1256 D EGL_emulation: eglMakeCurrent: 0x72f3dcc19910: ver 3 0 (tinfo 0x72f34303e080) (first time)
12-29 17:39:34.850   529   841 I ActivityManager: Process com.supercell.brawlstars (pid 8767) has died: fg  TOP 
--- brawlstars log tail (probe) ---
12-29 17:39:23.641   529   576 I ActivityManager: Start proc 8767:com.supercell.brawlstars/u0a150 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 17:39:25.852  8811  8811 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 8811 (cell.brawlstars), pid 8811 (cell.brawlstars)
12-29 17:39:26.314  8818  8818 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 17:39:26.314  8818  8818 F DEBUG   : pid: 8811, tid: 8811, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 17:39:26.999   529  1258 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.packageinstaller/com.android.packageinstaller.PackageInstalledReceiver
12-29 17:39:27.001   529   575 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.android.vending/com.google.android.finsky.packagemonitor.impl.PackageMonitorReceiverImpl$RegisteredReceiver
12-29 17:39:27.001   529   575 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.android.vending/com.google.android.finsky.packagemonitor.backgroundimpl.BackgroundPackageMonitorReceiverImpl$RegisteredReceiver
12-29 17:39:27.001   529   575 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.gms/.games.chimera.GamesSystemBroadcastReceiverProxy
12-29 17:39:27.001   529   575 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.gms/.gass.chimera.PackageChangeBroadcastReceiver
12-29 17:39:27.001   529   575 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 17:39:27.001   529   575 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.googlequicksearchbox/com.google.android.apps.gsa.googlequicksearchbox.GelStubAppWatcher
12-29 17:39:34.779  8767  8790 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8767
12-29 17:39:34.782   529   612 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 17:39:34.850   529   841 I ActivityManager: Process com.supercell.brawlstars (pid 8767) has died: fg  TOP 
12-29 17:39:34.852   529   841 W InputManager-JNI: Input channel object '678f82 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 17:39:35.286   529   567 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{512af1b u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 17:39:35.018   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3fa023000 0x3fa80c000]
12-29 17:39:35.034   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fa80c000 0x3faff5000]
12-29 17:39:35.046   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 17:39:35.075   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f983a000 0x3fa023000]
12-29 17:39:35.202   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fa80c000 0x3faff5000]
12-29 17:39:35.226   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe3c000 0x3fbec1000]
12-29 17:39:35.244   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 17:39:35.251   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf96000 0x3fbf9d000]
12-29 17:39:35.291   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f9051000 0x3f983a000]
12-29 17:39:35.294   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 17:39:35.419   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fa023000 0x3fa80c000]
12-29 17:39:35.441   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 17:39:35.474   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf9d000 0x3fbfa4000]
12-29 17:39:35.487   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfa4000 0x3fbfab000]
12-29 17:39:35.501   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfab000 0x3fbfb2000]
12-29 17:39:35.512   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc5c000 0x3fbce1000]
12-29 17:39:35.570   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbce1000 0x3fbd24000]
12-29 17:39:35.639   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf11000 0x3fbf54000]
12-29 17:39:35.651   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc5c000 0x3fbce1000]
12-29 17:39:35.656   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbb03000 0x3fbb88000]
12-29 17:39:35.684   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd24000 0x3fbd67000]
12-29 17:39:39.914   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3f983a000 0x3fa023000]
12-29 17:39:39.942  8986  8987 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 17:39:39.943  8986  8987 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 8767 (probe) ---
--------- beginning of main
12-29 17:39:23.640  8767  8767 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 17:39:23.748  8767  8767 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 17:39:24.714  8767  8767 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 17:39:24.739  8767  8767 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10150; state: ENABLED
12-29 17:39:24.769  8767  8767 W cell.brawlstar: Entry not found
12-29 17:39:24.769  8767  8767 W cell.brawlstar: Entry not found
12-29 17:39:24.769  8767  8767 W cell.brawlstar: Entry not found
12-29 17:39:34.779  8767  8790 E Report  : Exiting: 
12-29 17:39:34.779  8767  8790 E Report  : qo.G: !null
12-29 17:39:34.779  8767  8790 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 17:39:34.779  8767  8790 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 17:39:34.779  8767  8790 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 17:39:34.779  8767  8790 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 17:39:34.779  8767  8790 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8767
12-29 17:39:34.779  8767  8790 E AndroidRuntime: qo.G: !null
12-29 17:39:34.779  8767  8790 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 17:39:34.779  8767  8790 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 17:39:34.779  8767  8790 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 17:39:34.816  8767  8790 I Process : Sending signal. PID: 8767 SIG: 9
==> strategy nopack/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack installer=0 files=4
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 17:39:40.749
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10151
        ApplicationExitInfo #0:
          timestamp=2026-12-29 17:40:09.549
          pid=9892
          realUid=10151
          packageUid=10151
          definingUid=10151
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
12-29 17:40:09.548  9892  9914 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 17:40:09.548  9892  9914 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9892
12-29 17:40:09.548  9892  9914 E AndroidRuntime: qo.G: !null
12-29 17:40:09.548  9892  9914 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 17:40:09.548  9892  9914 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 17:40:09.548  9892  9914 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 17:40:09.549   529 10185 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 17:40:09.549   529   841 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 17:40:09.551   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fa908000 0x3fae18000]
12-29 17:40:09.562  9892  9914 I Process : Sending signal. PID: 9892 SIG: 9
12-29 17:40:09.562   529   575 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 17:40:09.564   529  1256 D HostConnection: createUnique: call
12-29 17:40:09.565   529  1256 D HostConnection: HostConnection::get() New Host Connection established 0x72f3dcc09350, tid 1256
12-29 17:40:09.568   529  1256 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 17:40:09.570   529  1256 W OpenGLRenderer: Failed to initialize 101010-2 format, error = EGL_SUCCESS
12-29 17:40:09.570   529   577 I libprocessgroup: Successfully killed process cgroup uid 10151 pid 9892 in 0ms
12-29 17:40:09.571   529  1256 D EGL_emulation: eglCreateContext: 0x72f3dcc22310: maj 3 min 0 rcv 3
12-29 17:40:09.571   529  1080 I ActivityManager: Process com.supercell.brawlstars (pid 9892) has died: fg  TOP 
12-29 17:40:09.573   529  1080 W InputManager-JNI: Input channel object 'ed77613 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
--- brawlstars log tail (probe) ---
12-29 17:39:58.568   529  1986 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 17:39:58.614   529   576 I ActivityManager: Start proc 9892:com.supercell.brawlstars/u0a151 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 17:39:59.710  9485  9485 I Finsky  : [2] Received an install/uninstall event for package com.supercell.brawlstars
12-29 17:40:00.224  9921  9921 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 9921 (cell.brawlstars), pid 9921 (cell.brawlstars)
12-29 17:40:00.334  9924  9924 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 17:40:00.334  9924  9924 F DEBUG   : pid: 9921, tid: 9921, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 17:40:03.139  9485  9896 I Finsky  : [125] Initialized AssetModuleDownloader.
12-29 17:40:09.548  9892  9914 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9892
12-29 17:40:09.549   529   841 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 17:40:09.571   529  1080 I ActivityManager: Process com.supercell.brawlstars (pid 9892) has died: fg  TOP 
12-29 17:40:09.573   529  1080 W InputManager-JNI: Input channel object 'ed77613 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 17:40:10.082   529   567 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{7a20f76 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 17:40:10.013   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe63000 0x3fbee8000]
12-29 17:40:10.028   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3f983a000 0x3fa023000]
12-29 17:40:10.042   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfce000 0x3fbfd5000]
12-29 17:40:10.084   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3f983a000 0x3fa023000]
12-29 17:40:10.124   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fa023000 0x3fa80c000]
12-29 17:40:10.170   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3f9051000 0x3f983a000]
12-29 17:40:10.259   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfd5000 0x3fbfdc000]
12-29 17:40:10.265   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfdc000 0x3fbfe3000]
12-29 17:40:10.286   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfe3000 0x3fbfea000]
12-29 17:40:10.308   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc5c000 0x3fbce1000]
12-29 17:40:10.340   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbce1000 0x3fbd24000]
12-29 17:40:10.698  9140 10196 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 17:40:10.698  9140 10196 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
12-29 17:40:10.741   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fae18000 0x3fb601000]
12-29 17:40:10.809   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3fbee8000 0x3fbf2b000]
12-29 17:40:10.816   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 17:40:10.817   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 17:40:10.847   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc5c000 0x3fbce1000]
12-29 17:40:10.937   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd24000 0x3fbda9000]
12-29 17:40:11.000   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fa80c000 0x3fa891000]
12-29 17:40:11.026   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf2b000 0x3fbf6e000]
12-29 17:40:14.639   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78d000 0x3fef76000]
12-29 17:40:14.684 10264 10265 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 17:40:14.684 10264 10265 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 9892 (probe) ---
--------- beginning of main
12-29 17:39:58.654  9892  9892 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 17:39:58.787  9892  9892 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 17:39:59.472  9892  9892 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 17:39:59.498  9892  9892 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10151; state: ENABLED
12-29 17:39:59.536  9892  9892 W cell.brawlstar: Entry not found
12-29 17:39:59.536  9892  9892 W cell.brawlstar: Entry not found
12-29 17:39:59.537  9892  9892 W cell.brawlstar: Entry not found
12-29 17:40:09.548  9892  9914 E Report  : Exiting: 
12-29 17:40:09.548  9892  9914 E Report  : qo.G: !null
12-29 17:40:09.548  9892  9914 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 17:40:09.548  9892  9914 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 17:40:09.548  9892  9914 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 17:40:09.548  9892  9914 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 17:40:09.548  9892  9914 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9892
12-29 17:40:09.548  9892  9914 E AndroidRuntime: qo.G: !null
12-29 17:40:09.548  9892  9914 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 17:40:09.548  9892  9914 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 17:40:09.548  9892  9914 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 17:40:09.562  9892  9914 I Process : Sending signal. PID: 9892 SIG: 9
==> strategy nopack/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full installer=1 files=5
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 17:40:15.432
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10152
        ApplicationExitInfo #0:
          timestamp=2026-12-29 17:40:39.180
          pid=10537
          realUid=10152
          packageUid=10152
          definingUid=10152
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
12-29 17:40:39.179 10537 10555 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 17:40:39.179 10537 10555 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10537
12-29 17:40:39.179 10537 10555 E AndroidRuntime: qo.G: !null
12-29 17:40:39.179 10537 10555 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 17:40:39.179 10537 10555 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 17:40:39.179 10537 10555 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 17:40:39.180   529 10587 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 17:40:39.180   529   963 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 17:40:39.182   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f5367000 0x3f5877000]
12-29 17:40:39.193 10537 10555 I Process : Sending signal. PID: 10537 SIG: 9
12-29 17:40:39.200   529   575 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 17:40:39.211   529  1945 I ActivityManager: Process com.supercell.brawlstars (pid 10537) has died: fg  TOP 
12-29 17:40:39.212   529   577 I libprocessgroup: Successfully killed process cgroup uid 10152 pid 10537 in 0ms
12-29 17:40:39.215   529  1945 W InputManager-JNI: Input channel object 'ed8e6b7 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 17:40:39.223   340   340 I Zygote  : Process 10537 exited due to signal 9 (Killed)
12-29 17:40:39.224   529  1945 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=17 attached=false
12-29 17:40:39.224   529  1945 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=17 attached=false
12-29 17:40:39.233   529  1096 W WindowManager: Failed looking up window session=Session{a5a941 785:u0a10136} callers=com.android.server.wm.WindowManagerService.windowForClientLocked:5592 com.android.server.wm.WindowManagerService.relayoutWindow:2223 com.android.server.wm.Session.relayout:235 
12-29 17:40:39.234   529   562 W WindowManager: Failed looking up window session=Session{a5a941 785:u0a10136} callers=com.android.server.wm.WindowManagerService.windowForClientLocked:5592 com.android.server.wm.WindowManagerService.removeWindow:2027 com.android.server.wm.Session.remove:218 
--- brawlstars log tail (probe) ---
12-29 17:40:28.008   529   562 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 17:40:28.038   529   576 I ActivityManager: Start proc 10537:com.supercell.brawlstars/u0a152 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 17:40:30.072 10557 10557 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 10557 (cell.brawlstars), pid 10557 (cell.brawlstars)
12-29 17:40:30.474 10560 10560 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 17:40:30.474 10560 10560 F DEBUG   : pid: 10557, tid: 10557, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 17:40:39.179 10537 10555 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10537
12-29 17:40:39.180   529   963 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 17:40:39.211   529  1945 I ActivityManager: Process com.supercell.brawlstars (pid 10537) has died: fg  TOP 
12-29 17:40:39.215   529  1945 W InputManager-JNI: Input channel object 'ed8e6b7 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 17:40:39.682   529   567 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{c53debf u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 17:40:39.271   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 17:40:39.298   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3f6060000 0x3f6849000]
12-29 17:40:39.300   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f6849000 0x3f7032000]
12-29 17:40:39.327   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 17:40:39.398   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f517d000 0x3f5202000]
12-29 17:40:39.442   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 17:40:39.486   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 17:40:39.523   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3f781b000 0x3f7822000]
12-29 17:40:39.525   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 17:40:39.577   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3fae18000 0x3fb601000]
12-29 17:40:39.636   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3f9051000 0x3f983a000]
12-29 17:40:39.647   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3f7822000 0x3f7829000]
12-29 17:40:39.674   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3f7829000 0x3f7830000]
12-29 17:40:39.720   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3f5877000 0x3f6060000]
12-29 17:40:39.728   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3f7830000 0x3f7837000]
12-29 17:40:39.806   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f5057000]
12-29 17:40:39.842   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3f7837000 0x3f787a000]
12-29 17:40:39.848   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3f787a000 0x3f78bd000]
12-29 17:40:39.856   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f5057000]
12-29 17:40:39.879   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3f5073000 0x3f50f8000]
12-29 17:40:39.948   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3f78bd000 0x3f7900000]
12-29 17:40:44.226   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3f6060000 0x3f6849000]
12-29 17:40:44.266 10598 10599 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 17:40:44.266 10598 10599 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 10537 (probe) ---
--------- beginning of main
12-29 17:40:28.066 10537 10537 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 17:40:28.124 10537 10537 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 17:40:29.072 10537 10537 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 17:40:29.104 10537 10537 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10152; state: ENABLED
12-29 17:40:29.145 10537 10537 W cell.brawlstar: Entry not found
12-29 17:40:29.145 10537 10537 W cell.brawlstar: Entry not found
12-29 17:40:29.145 10537 10537 W cell.brawlstar: Entry not found
12-29 17:40:29.146 10537 10537 W cell.brawlstar: Entry not found
12-29 17:40:39.178 10537 10555 E Report  : Exiting: 
12-29 17:40:39.178 10537 10555 E Report  : qo.G: !null
12-29 17:40:39.178 10537 10555 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 17:40:39.178 10537 10555 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 17:40:39.178 10537 10555 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 17:40:39.179 10537 10555 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 17:40:39.179 10537 10555 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10537
12-29 17:40:39.179 10537 10555 E AndroidRuntime: qo.G: !null
12-29 17:40:39.179 10537 10555 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 17:40:39.179 10537 10555 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 17:40:39.179 10537 10555 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 17:40:39.193 10537 10555 I Process : Sending signal. PID: 10537 SIG: 9
==> strategy full/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 17:40:44.912
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10153
        ApplicationExitInfo #0:
          timestamp=2026-12-29 17:41:06.726
          pid=10749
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
          rss=93MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 17:41:06.724 10749 10767 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 17:41:06.724 10749 10767 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10749
12-29 17:41:06.724 10749 10767 E AndroidRuntime: qo.G: !null
12-29 17:41:06.724 10749 10767 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 17:41:06.724 10749 10767 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 17:41:06.724 10749 10767 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 17:41:06.726   529 10776 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 17:41:06.726   529  1945 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 17:41:06.728   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3f7032000 0x3f7542000]
12-29 17:41:06.738   529   575 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 17:41:06.739 10749 10767 I Process : Sending signal. PID: 10749 SIG: 9
12-29 17:41:06.751   529  1945 I ActivityManager: Process com.supercell.brawlstars (pid 10749) has died: fg  TOP 
12-29 17:41:06.751   529   577 I libprocessgroup: Successfully killed process cgroup uid 10153 pid 10749 in 0ms
12-29 17:41:06.758   529  1945 W InputManager-JNI: Input channel object '50b5428 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 17:41:06.772   340   340 I Zygote  : Process 10749 exited due to signal 9 (Killed)
12-29 17:41:06.778   529  1945 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=18 attached=false
12-29 17:41:06.778   529  1945 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=18 attached=false
12-29 17:41:06.790   529   963 W ActivityManager: Unable to start service Intent { act=android.service.smartspace.SmartspaceService cmp=com.google.android.as/com.google.android.apps.miphone.aiai.app.AiAiSmartspaceService } U=0: not found
12-29 17:41:06.790   529   963 W RemoteSmartspaceService: could not bind to Intent { act=android.service.smartspace.SmartspaceService cmp=com.google.android.as/com.google.android.apps.miphone.aiai.app.AiAiSmartspaceService } using flags 67112961
--- brawlstars log tail (probe) ---
12-29 17:40:55.870   529  2802 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 17:40:55.958   529   576 I ActivityManager: Start proc 10749:com.supercell.brawlstars/u0a153 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 17:40:57.265 10769 10769 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 10769 (cell.brawlstars), pid 10769 (cell.brawlstars)
12-29 17:40:57.356 10772 10772 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 17:40:57.356 10772 10772 F DEBUG   : pid: 10769, tid: 10769, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 17:41:06.724 10749 10767 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10749
12-29 17:41:06.726   529  1945 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 17:41:06.751   529  1945 I ActivityManager: Process com.supercell.brawlstars (pid 10749) has died: fg  TOP 
12-29 17:41:06.758   529  1945 W InputManager-JNI: Input channel object '50b5428 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 17:41:07.234   529   567 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{4f0ce09 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 17:41:06.834   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3f678d000 0x3f6f76000]
12-29 17:41:06.835   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 17:41:06.872   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3f57bb000 0x3f5fa4000]
12-29 17:41:06.921   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3f7b14000 0x3f7b99000]
12-29 17:41:06.965   356   413 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 17:41:06.995   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3f678d000 0x3f6f76000]
12-29 17:41:07.001   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f7c10000 0x3f7c17000]
12-29 17:41:07.053   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 17:41:07.095   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3f678d000 0x3f6f76000]
12-29 17:41:07.149   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3f678d000 0x3f6f76000]
12-29 17:41:07.150   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f7c17000 0x3f7c1e000]
12-29 17:41:07.224   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f9051000 0x3f983a000]
12-29 17:41:07.233   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f983a000 0x3fa023000]
12-29 17:41:07.260   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3f7c1e000 0x3f7c25000]
12-29 17:41:07.328   356   356 D goldfish-address-space: claimShared: Ask to claim region [0x3f7c25000 0x3f7c2c000]
12-29 17:41:07.330   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 17:41:07.342   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f7c2c000 0x3f7cb1000]
12-29 17:41:07.354   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f7cb1000 0x3f7cf4000]
12-29 17:41:07.370   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f7cf4000 0x3f7d37000]
12-29 17:41:07.428   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f7d37000 0x3f7dbc000]
12-29 17:41:07.445   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f7dbc000 0x3f7dff000]
12-29 17:41:11.780   356   414 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 17:41:11.803 10789 10790 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 17:41:11.803 10789 10790 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 10749 (probe) ---
--------- beginning of main
12-29 17:40:55.981 10749 10749 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 17:40:56.117 10749 10749 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 17:40:56.656 10749 10749 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 17:40:56.675 10749 10749 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10153; state: ENABLED
12-29 17:40:56.708 10749 10749 W cell.brawlstar: Entry not found
12-29 17:40:56.708 10749 10749 W cell.brawlstar: Entry not found
12-29 17:40:56.708 10749 10749 W cell.brawlstar: Entry not found
12-29 17:40:56.712 10749 10749 W cell.brawlstar: Entry not found
12-29 17:41:06.723 10749 10767 E Report  : Exiting: 
12-29 17:41:06.723 10749 10767 E Report  : qo.G: !null
12-29 17:41:06.723 10749 10767 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 17:41:06.723 10749 10767 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 17:41:06.723 10749 10767 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 17:41:06.724 10749 10767 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 17:41:06.724 10749 10767 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10749
12-29 17:41:06.724 10749 10767 E AndroidRuntime: qo.G: !null
12-29 17:41:06.724 10749 10767 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 17:41:06.724 10749 10767 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 17:41:06.724 10749 10767 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 17:41:06.739 10749 10767 I Process : Sending signal. PID: 10749 SIG: 9
==> game install strategy used: none
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
game version:     versionName=56.250
game paths: package:/data/app/~~VrB4yf3Ol_lCq-34R5q8mw==/com.supercell.brawlstars-EHtkg2k_DVkn3D26xILTpA==/base.apk package:/data/app/~~VrB4yf3Ol_lCq-34R5q8mw==/com.supercell.brawlstars-EHtkg2k_DVkn3D26xILTpA==/split_config.arm64_v8a.apk package:/data/app/~~VrB4yf3Ol_lCq-34R5q8mw==/com.supercell.brawlstars-EHtkg2k_DVkn3D26xILTpA==/split_config.en.apk package:/data/app/~~VrB4yf3Ol_lCq-34R5q8mw==/com.supercell.brawlstars-EHtkg2k_DVkn3D26xILTpA==/split_config.mdpi.apk package:/data/app/~~VrB4yf3Ol_lCq-34R5q8mw==/com.supercell.brawlstars-EHtkg2k_DVkn3D26xILTpA==/split_googleplay_asset_pack.apk 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)

---
## Run 52656896319 (Linux/X64) — 2026-12-30T01:55:14Z — sha cd54dce
GAME_TEST_SCRIPT v6 (bounded adb/boot waits only - no unbounded wait-for-device) host_date=2026-12-30T01:51:32Z
==> waiting for boot_completed (up to 600s, bounded polling)...
sys.boot_completed=1
==> device: sdk_gphone64_x86_64 Android 12 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so screen=1080x1920
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=12.0
==> spoofing emulator identity via build.prop rewrite + reboot
--- indicator props (before) ---
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4202496]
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
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.build.id]: [SE1A.211212.001.B1]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.audio.primary]: [goldfish]
[ro.hardware.egl]: [emulation]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emulator64_x86_64_arm64]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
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
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4202496]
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
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.build.id]: [SE1A.211212.001.B1]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.audio.primary]: [goldfish]
[ro.hardware.egl]: [emulation]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emulator64_x86_64_arm64]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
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
==> strategy dir=game-apks-x64 mode=filtered installer=1 files=5
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1969-12-31 19:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10148
        ApplicationExitInfo #0:
          timestamp=2026-12-29 20:52:36.887
          pid=6436
          realUid=10148
          packageUid=10148
          definingUid=10148
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=28MB
          rss=93MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 20:52:36.863  6436  6456 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 20:52:36.863  6436  6456 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6436
12-29 20:52:36.863  6436  6456 E AndroidRuntime: qo.G: !null
12-29 20:52:36.863  6436  6456 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 20:52:36.863  6436  6456 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 20:52:36.863  6436  6456 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 20:52:36.867   524   559 D CompanionDeviceManagerService: onPackageModified(packageName = com.google.android.apps.restore)
12-29 20:52:36.868  1503  1503 I MediaProvider: Invalidating LocalCallingIdentity cache for package com.google.android.apps.restore. Reason: package android.intent.action.PACKAGE_ADDED
12-29 20:52:36.868   524   628 I InputReader: Reconfiguring input devices, changes=KEYBOARD_LAYOUTS | 
12-29 20:52:36.869   764   764 V MediaPlayerList: mPackageChangedBroadcastReceiver: action: android.intent.action.PACKAGE_ADDED
12-29 20:52:36.869   764   764 D MediaPlayerList: Name of package changed: com.google.android.apps.restore
12-29 20:52:36.871   524   628 I InputReader: Reconfiguring input devices, changes=KEYBOARD_LAYOUTS | 
12-29 20:52:36.871   339   339 D Zygote  : Forked child process 7057
12-29 20:52:36.876   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_REMOVED dat=package:com.google.android.apps.restore flg=0x4000010 (has extras) } to com.android.vending/com.google.android.finsky.instantapps.appmanagement.InstantAppRemoveMonitor
12-29 20:52:36.876   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_REMOVED dat=package:com.google.android.apps.restore flg=0x4000010 (has extras) } to com.google.android.gms/.games.chimera.GamesSystemBroadcastReceiverProxy
12-29 20:52:36.876   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_REMOVED dat=package:com.google.android.apps.restore flg=0x4000010 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 20:52:36.876   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_REMOVED dat=package:com.google.android.apps.restore flg=0x4000010 (has extras) } to com.google.android.googlequicksearchbox/com.google.android.apps.gsa.googlequicksearchbox.GelStubAppWatcher
12-29 20:52:36.876   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.google.android.apps.restore flg=0x4000010 (has extras) } to com.google.android.packageinstaller/com.android.packageinstaller.PackageInstalledReceiver
12-29 20:52:36.876   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.google.android.apps.restore flg=0x4000010 (has extras) } to com.android.vending/com.google.android.finsky.packagemanager.impl.PackageMonitorReceiverImpl$RegisteredReceiver
--- brawlstars log tail (probe) ---
12-29 20:52:31.554   524  1091 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.packageinstaller/com.android.packageinstaller.PackageInstalledReceiver
12-29 20:52:31.554   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.android.vending/com.google.android.finsky.packagemanager.impl.PackageMonitorReceiverImpl$RegisteredReceiver
12-29 20:52:31.554   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.gms/.games.chimera.GamesSystemBroadcastReceiverProxy
12-29 20:52:31.554   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.gms/.gass.chimera.PackageChangeBroadcastReceiver
12-29 20:52:31.554   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 20:52:31.554   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.googlequicksearchbox/com.google.android.apps.gsa.googlequicksearchbox.GelStubAppWatcher
12-29 20:52:33.149  2447  2447 I Finsky  : [2] fic.c(21): APK integrity will be verified using [SHA-256] method
12-29 20:52:35.548  2447  2447 I Finsky  : [2] fic.c(21): APK integrity will be verified using [SHA-256] method
12-29 20:52:35.682   524   591 I PackageManager: Integrity check passed for file:///data/app/vmdl1809353596.tmp
12-29 20:52:36.863  6436  6456 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6436
12-29 20:52:36.897   524   847 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 20:52:36.921  2447  4148 I Finsky  : [119] ggp.a(10): Cancelled 0 ongoing asset module downloads for package com.google.android.apps.restore due to a concurrent app update.
12-29 20:52:36.963   524  1092 I ActivityManager: Process com.supercell.brawlstars (pid 6436) has died: fg  TOP 
12-29 20:52:36.976   524  1092 W InputManager-JNI: Input channel object '9dd57e8 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 20:52:37.599  2447  4148 I Finsky  : [119] ggp.a(14): Asset module broadcast after update successful for package com.google.android.apps.restore. 0 sessions broadcast.
12-29 20:52:37.648   524   562 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{9d690ef u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 20:52:37.201   363   419 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 20:52:37.232   363   419 D goldfish-address-space: claimShared: Ask to claim region [0x3f7489000 0x3f7964000]
12-29 20:52:37.234   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 20:52:37.328   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 20:52:37.379   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f6ca0000 0x3f7489000]
12-29 20:52:37.520   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f6ca0000 0x3f7489000]
12-29 20:52:37.526   363   419 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fdc000 0x3f97c5000]
12-29 20:52:37.565   363   419 D goldfish-address-space: claimShared: Ask to claim region [0x3f97c5000 0x3f9fae000]
12-29 20:52:37.579   363   419 D goldfish-address-space: claimShared: Ask to claim region [0x3f6694000 0x3f6719000]
12-29 20:52:37.608   363   419 D goldfish-address-space: claimShared: Ask to claim region [0x3f7964000 0x3f796b000]
12-29 20:52:37.609   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 20:52:37.764   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f796b000 0x3f7972000]
12-29 20:52:37.768   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7972000 0x3f7979000]
12-29 20:52:37.774   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7979000 0x3f7980000]
12-29 20:52:37.784   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7980000 0x3f7a05000]
12-29 20:52:37.799   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7a05000 0x3f7a48000]
12-29 20:52:37.835   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7a48000 0x3f7a8b000]
12-29 20:52:37.981   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7a8b000 0x3f7f66000]
12-29 20:52:38.040   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f57bb000 0x3f5c96000]
12-29 20:52:38.064   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fc1000 0x3f6046000]
12-29 20:52:38.166   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f66000 0x3f7fa9000]
12-29 20:52:41.920   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 20:52:41.963  7123  7124 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 20:52:41.963  7123  7124 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 6436 (probe) ---
--------- beginning of main
12-29 20:52:25.892  6436  6436 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 20:52:26.085  6436  6436 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 20:52:26.621  6436  6436 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 20:52:26.715  6436  6436 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10148; state: ENABLED
12-29 20:52:26.836  6436  6436 W cell.brawlstar: Entry not found
12-29 20:52:26.837  6436  6436 W cell.brawlstar: Entry not found
12-29 20:52:26.837  6436  6436 W cell.brawlstar: Entry not found
12-29 20:52:26.837  6436  6436 W cell.brawlstar: Entry not found
12-29 20:52:36.863  6436  6456 E Report  : Exiting: 
12-29 20:52:36.863  6436  6456 E Report  : qo.G: !null
12-29 20:52:36.863  6436  6456 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 20:52:36.863  6436  6456 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 20:52:36.863  6436  6456 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 20:52:36.863  6436  6456 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 20:52:36.863  6436  6456 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6436
12-29 20:52:36.863  6436  6456 E AndroidRuntime: qo.G: !null
12-29 20:52:36.863  6436  6456 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 20:52:36.863  6436  6456 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 20:52:36.863  6436  6456 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 20:52:36.925  6436  6456 I Process : Sending signal. PID: 6436 SIG: 9
==> strategy filtered/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 20:52:42.735
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10149
        ApplicationExitInfo #0:
          timestamp=2026-12-29 20:53:12.200
          pid=7796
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
12-29 20:53:12.198  7796  7849 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 20:53:12.198  7796  7849 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7796
12-29 20:53:12.198  7796  7849 E AndroidRuntime: qo.G: !null
12-29 20:53:12.198  7796  7849 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 20:53:12.198  7796  7849 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 20:53:12.198  7796  7849 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 20:53:12.201   524  7902 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 20:53:12.201   524  1092 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 20:53:12.210   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f5c96000 0x3f61a6000]
12-29 20:53:12.287   524  7072 D HostConnection: createUnique: call
12-29 20:53:12.290   524  7072 D HostConnection: HostConnection::get() New Host Connection established 0x72aaf15b31d0, tid 7072
12-29 20:53:12.305   524  7072 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 20:53:12.311   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 20:53:12.311   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 20:53:12.317  7796  7849 I Process : Sending signal. PID: 7796 SIG: 9
12-29 20:53:12.317   524  7072 W OpenGLRenderer: Failed to initialize 101010-2 format, error = EGL_SUCCESS
12-29 20:53:12.319   524  7072 D EGL_emulation: eglCreateContext: 0x72aaf15b3f50: maj 3 min 0 rcv 3
12-29 20:53:12.326   524  7072 D EGL_emulation: eglMakeCurrent: 0x72aaf15b3f50: ver 3 0 (tinfo 0x72aa614a8100) (first time)
12-29 20:53:12.347   524  1091 I ActivityManager: Process com.supercell.brawlstars (pid 7796) has died: fg  TOP 
--- brawlstars log tail (probe) ---
12-29 20:53:00.807   524  1092 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 20:53:00.949   524   571 I ActivityManager: Start proc 7796:com.supercell.brawlstars/u0a149 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 20:53:02.799  7861  7861 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 7861 (cell.brawlstars), pid 7861 (cell.brawlstars)
12-29 20:53:02.950  7864  7864 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 20:53:02.950  7864  7864 F DEBUG   : pid: 7861, tid: 7861, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 20:53:07.661   524   591 I PackageManager: Integrity check passed for file:///data/app/vmdl709954170.tmp
12-29 20:53:12.198  7796  7849 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7796
12-29 20:53:12.201   524  1092 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 20:53:12.347   524  1091 I ActivityManager: Process com.supercell.brawlstars (pid 7796) has died: fg  TOP 
12-29 20:53:12.361   524  1091 W InputManager-JNI: Input channel object 'd837fe8 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 20:53:12.769   524   562 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{752a1ce u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 20:53:12.913   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fdc000 0x3f97c5000]
12-29 20:53:12.922   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7ff8000 0x3f7fff000]
12-29 20:53:12.930   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7d7f000 0x3f7d86000]
12-29 20:53:12.936   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7d86000 0x3f7d8d000]
12-29 20:53:12.985   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7d8d000 0x3f7e12000]
12-29 20:53:13.015   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7e12000 0x3f7e55000]
12-29 20:53:13.028   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7e55000 0x3f7e98000]
12-29 20:53:13.065   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7e98000 0x3f7edb000]
12-29 20:53:13.172   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7edb000 0x3f7f60000]
12-29 20:53:15.706  7926  7926 W android.vendin: Entry not found
12-29 20:53:15.708  7926  7926 W android.vendin: Entry not found
12-29 20:53:15.708  7926  7926 W android.vendin: Entry not found
12-29 20:53:15.708  7926  7926 W android.vendin: Entry not found
12-29 20:53:16.105  8054  8054 W ding:backgroun: Entry not found
12-29 20:53:16.105  8054  8054 W ding:backgroun: Entry not found
12-29 20:53:16.105  8054  8054 W ding:backgroun: Entry not found
12-29 20:53:16.105  8054  8054 W ding:backgroun: Entry not found
12-29 20:53:17.441   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 20:53:17.449  8180  8180 W ng:quick_launc: Entry not found
12-29 20:53:17.450  8180  8180 W ng:quick_launc: Entry not found
12-29 20:53:17.450  8180  8180 W ng:quick_launc: Entry not found
12-29 20:53:17.450  8180  8180 W ng:quick_launc: Entry not found
12-29 20:53:17.487  8178  8199 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 20:53:17.487  8178  8199 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 7796 (probe) ---
--------- beginning of main
12-29 20:53:00.981  7796  7796 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 20:53:01.312  7796  7796 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 20:53:02.052  7796  7796 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 20:53:02.145  7796  7796 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10149; state: ENABLED
12-29 20:53:02.175  7796  7796 W cell.brawlstar: Entry not found
12-29 20:53:02.176  7796  7796 W cell.brawlstar: Entry not found
12-29 20:53:02.176  7796  7796 W cell.brawlstar: Entry not found
12-29 20:53:02.177  7796  7796 W cell.brawlstar: Entry not found
12-29 20:53:12.197  7796  7849 E Report  : Exiting: 
12-29 20:53:12.197  7796  7849 E Report  : qo.G: !null
12-29 20:53:12.197  7796  7849 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 20:53:12.197  7796  7849 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 20:53:12.197  7796  7849 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 20:53:12.198  7796  7849 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 20:53:12.198  7796  7849 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7796
12-29 20:53:12.198  7796  7849 E AndroidRuntime: qo.G: !null
12-29 20:53:12.198  7796  7849 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 20:53:12.198  7796  7849 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 20:53:12.198  7796  7849 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 20:53:12.317  7796  7849 I Process : Sending signal. PID: 7796 SIG: 9
==> strategy filtered/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack installer=1 files=4
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 20:53:18.219
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10150
        ApplicationExitInfo #0:
          timestamp=2026-12-29 20:53:39.611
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
          pss=0.00
          rss=0.00
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 20:53:39.609  8786  8811 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 20:53:39.609  8786  8811 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8786
12-29 20:53:39.609  8786  8811 E AndroidRuntime: qo.G: !null
12-29 20:53:39.609  8786  8811 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 20:53:39.609  8786  8811 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 20:53:39.609  8786  8811 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 20:53:39.611   524  9042 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 20:53:39.611   524  2229 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 20:53:39.613   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f5c96000 0x3f61a6000]
12-29 20:53:39.634   524  7072 D HostConnection: createUnique: call
12-29 20:53:39.637   524  7072 D HostConnection: HostConnection::get() New Host Connection established 0x72aaf15e9290, tid 7072
12-29 20:53:39.643   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 20:53:39.647  8786  8811 I Process : Sending signal. PID: 8786 SIG: 9
12-29 20:53:39.667   524  1218 I ActivityManager: Process com.supercell.brawlstars (pid 8786) has died: fg  TOP 
12-29 20:53:39.668   524  7072 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 20:53:39.669   524  1218 W InputManager-JNI: Input channel object '54665b0 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 20:53:39.674   524   572 I libprocessgroup: Successfully killed process cgroup uid 10150 pid 8786 in 0ms
12-29 20:53:39.699   339   339 I Zygote  : Process 8786 exited due to signal 9 (Killed)
12-29 20:53:39.700   524  7072 W OpenGLRenderer: Failed to initialize 101010-2 format, error = EGL_SUCCESS
--- brawlstars log tail (probe) ---
12-29 20:53:28.507   524  2229 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 20:53:28.560   524   571 I ActivityManager: Start proc 8786:com.supercell.brawlstars/u0a150 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 20:53:30.538  8844  8844 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 8844 (cell.brawlstars), pid 8844 (cell.brawlstars)
12-29 20:53:30.779  8847  8847 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 20:53:30.779  8847  8847 F DEBUG   : pid: 8844, tid: 8844, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 20:53:37.118   524   591 I PackageManager: Integrity check passed for file:///data/app/vmdl1274590539.tmp
12-29 20:53:39.609  8786  8811 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8786
12-29 20:53:39.611   524  2229 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 20:53:39.667   524  1218 I ActivityManager: Process com.supercell.brawlstars (pid 8786) has died: fg  TOP 
12-29 20:53:39.669   524  1218 W InputManager-JNI: Input channel object '54665b0 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 20:53:40.115   524   562 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{ad977d6 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 20:53:39.741   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7178000 0x3f7961000]
12-29 20:53:39.875   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f698f000 0x3f7178000]
12-29 20:53:39.968   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7178000 0x3f7961000]
12-29 20:53:40.006   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7e04000 0x3f7e89000]
12-29 20:53:40.066   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f7c000 0x3f7f83000]
12-29 20:53:40.104   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7178000 0x3f7961000]
12-29 20:53:40.208   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 20:53:40.240   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f61a6000 0x3f698f000]
12-29 20:53:40.242   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f83000 0x3f7f8a000]
12-29 20:53:40.250   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f8a000 0x3f7f91000]
12-29 20:53:40.257   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f91000 0x3f7f98000]
12-29 20:53:40.319   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7ad4000 0x3f7b59000]
12-29 20:53:40.383   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f98000 0x3f7fdb000]
12-29 20:53:40.406   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7e89000 0x3f7ecc000]
12-29 20:53:40.436   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7ecc000 0x3f7f51000]
12-29 20:53:40.545   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7b59000 0x3f7b9c000]
12-29 20:53:41.105  9044  9081 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 20:53:41.105  9044  9081 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
12-29 20:53:41.133   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f698f000 0x3f7178000]
12-29 20:53:41.153   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 20:53:41.156   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 20:53:44.579   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f698f000 0x3f7178000]
12-29 20:53:44.611  9162  9163 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 20:53:44.611  9162  9163 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 8786 (probe) ---
--------- beginning of main
12-29 20:53:28.549  8786  8786 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 20:53:28.623  8786  8786 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 20:53:29.438  8786  8786 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 20:53:29.528  8786  8786 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10150; state: ENABLED
12-29 20:53:29.598  8786  8786 W cell.brawlstar: Entry not found
12-29 20:53:29.599  8786  8786 W cell.brawlstar: Entry not found
12-29 20:53:29.599  8786  8786 W cell.brawlstar: Entry not found
12-29 20:53:39.609  8786  8811 E Report  : Exiting: 
12-29 20:53:39.609  8786  8811 E Report  : qo.G: !null
12-29 20:53:39.609  8786  8811 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 20:53:39.609  8786  8811 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 20:53:39.609  8786  8811 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 20:53:39.609  8786  8811 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 20:53:39.609  8786  8811 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8786
12-29 20:53:39.609  8786  8811 E AndroidRuntime: qo.G: !null
12-29 20:53:39.609  8786  8811 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 20:53:39.609  8786  8811 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 20:53:39.609  8786  8811 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 20:53:39.647  8786  8811 I Process : Sending signal. PID: 8786 SIG: 9
==> strategy nopack/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack installer=0 files=4
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 20:53:46.480
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10151
        ApplicationExitInfo #0:
          timestamp=2026-12-29 20:54:05.778
          pid=10260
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
12-29 20:54:05.774 10260 10278 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 20:54:05.774 10260 10278 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10260
12-29 20:54:05.774 10260 10278 E AndroidRuntime: qo.G: !null
12-29 20:54:05.774 10260 10278 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 20:54:05.774 10260 10278 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 20:54:05.774 10260 10278 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 20:54:05.780   524 10455 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 20:54:05.781   524   945 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 20:54:05.782   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f647f000 0x3f698f000]
12-29 20:54:05.813 10260 10278 I Process : Sending signal. PID: 10260 SIG: 9
12-29 20:54:05.817   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 20:54:05.831   524  7072 D HostConnection: createUnique: call
12-29 20:54:05.832   524  7072 D HostConnection: HostConnection::get() New Host Connection established 0x72aaf1583110, tid 7072
12-29 20:54:05.850   524  7072 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 20:54:05.853   524  7072 W OpenGLRenderer: Failed to initialize 101010-2 format, error = EGL_SUCCESS
12-29 20:54:05.854   524  7072 D EGL_emulation: eglCreateContext: 0x72aaf15de3d0: maj 3 min 0 rcv 3
12-29 20:54:05.854   524  7072 D EGL_emulation: eglMakeCurrent: 0x72aaf15de3d0: ver 3 0 (tinfo 0x72aa614a8100) (first time)
12-29 20:54:05.862   524  2154 I ActivityManager: Process com.supercell.brawlstars (pid 10260) has died: fg  TOP 
12-29 20:54:05.862   524   572 I libprocessgroup: Successfully killed process cgroup uid 10151 pid 10260 in 0ms
--- brawlstars log tail (probe) ---
12-29 20:53:55.138  9620  9620 I Finsky  : [2] Received an install/uninstall event for package com.supercell.brawlstars
12-29 20:53:55.170   524  2154 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 20:53:55.236   524   571 I ActivityManager: Start proc 10260:com.supercell.brawlstars/u0a151 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 20:53:56.497 10284 10284 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 10284 (cell.brawlstars), pid 10284 (cell.brawlstars)
12-29 20:53:56.630 10287 10287 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 20:53:56.630 10287 10287 F DEBUG   : pid: 10284, tid: 10284, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 20:53:59.047  9620 10323 I Finsky  : [129] Initialized AssetModuleDownloader.
12-29 20:54:05.774 10260 10278 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10260
12-29 20:54:05.781   524   945 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 20:54:05.862   524  2154 I ActivityManager: Process com.supercell.brawlstars (pid 10260) has died: fg  TOP 
12-29 20:54:05.867   524  2154 W InputManager-JNI: Input channel object 'f77c738 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 20:54:06.281   524   562 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{97401d9 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 20:54:06.130   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f698f000 0x3f7178000]
12-29 20:54:06.176   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7178000 0x3f7961000]
12-29 20:54:06.190   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7d94000 0x3f7e19000]
12-29 20:54:06.227   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7ff7000 0x3f7ffe000]
12-29 20:54:06.265   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7178000 0x3f7961000]
12-29 20:54:06.303   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 20:54:06.355   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f5c96000 0x3f647f000]
12-29 20:54:06.363   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f98000 0x3f7f9f000]
12-29 20:54:06.406   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f9f000 0x3f7fa6000]
12-29 20:54:06.520   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fa6000 0x3f7fad000]
12-29 20:54:06.576   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7961000 0x3f79e6000]
12-29 20:54:06.595  9281 10458 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 20:54:06.595  9281 10458 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
12-29 20:54:06.613   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f698f000 0x3f7178000]
12-29 20:54:06.638   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 20:54:06.644   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 20:54:06.709   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f79e6000 0x3f7a29000]
12-29 20:54:06.740   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7e90000 0x3f7ed3000]
12-29 20:54:06.798   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7961000 0x3f79e6000]
12-29 20:54:06.897   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7ed3000 0x3f7f58000]
12-29 20:54:06.965   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7e19000 0x3f7e5c000]
12-29 20:54:10.821   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fdc000 0x3f97c5000]
12-29 20:54:10.846 10497 10498 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 20:54:10.847 10497 10498 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 10260 (probe) ---
--------- beginning of main
12-29 20:53:55.211 10260 10260 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 20:53:55.252 10260 10260 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 20:53:55.663 10260 10260 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 20:53:55.681 10260 10260 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10151; state: ENABLED
12-29 20:53:55.764 10260 10260 W cell.brawlstar: Entry not found
12-29 20:53:55.764 10260 10260 W cell.brawlstar: Entry not found
12-29 20:53:55.764 10260 10260 W cell.brawlstar: Entry not found
12-29 20:54:05.773 10260 10278 E Report  : Exiting: 
12-29 20:54:05.773 10260 10278 E Report  : qo.G: !null
12-29 20:54:05.773 10260 10278 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 20:54:05.773 10260 10278 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 20:54:05.773 10260 10278 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 20:54:05.774 10260 10278 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 20:54:05.774 10260 10278 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10260
12-29 20:54:05.774 10260 10278 E AndroidRuntime: qo.G: !null
12-29 20:54:05.774 10260 10278 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 20:54:05.774 10260 10278 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 20:54:05.774 10260 10278 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 20:54:05.813 10260 10278 I Process : Sending signal. PID: 10260 SIG: 9
==> strategy nopack/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full installer=1 files=5
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 20:54:11.430
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10152
        ApplicationExitInfo #0:
          timestamp=2026-12-29 20:54:38.957
          pid=10721
          realUid=10152
          packageUid=10152
          definingUid=10152
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=32MB
          rss=91MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 20:54:38.952 10721 10738 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 20:54:38.952 10721 10738 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10721
12-29 20:54:38.952 10721 10738 E AndroidRuntime: qo.G: !null
12-29 20:54:38.952 10721 10738 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 20:54:38.952 10721 10738 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 20:54:38.952 10721 10738 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 20:54:38.958   524 10788 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 20:54:38.958   524  2154 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 20:54:38.963   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f698f000 0x3f6e9f000]
12-29 20:54:38.979   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 20:54:38.981 10721 10738 I Process : Sending signal. PID: 10721 SIG: 9
12-29 20:54:39.013   524  4459 I ActivityManager: Process com.supercell.brawlstars (pid 10721) has died: fg  TOP 
12-29 20:54:39.019   524   572 I libprocessgroup: Successfully killed process cgroup uid 10152 pid 10721 in 0ms
12-29 20:54:39.035   339   339 I Zygote  : Process 10721 exited due to signal 9 (Killed)
12-29 20:54:39.037   524  4459 W InputManager-JNI: Input channel object '6060c25 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 20:54:39.041  9304 10789 I DropBoxUtil: (REDACTED) Reading dropbox entry with tag %s and timestamp %d
12-29 20:54:39.050   524  4459 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=17 attached=false
12-29 20:54:39.050   524  4459 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=17 attached=false
12-29 20:54:39.063   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f5c96000 0x3f647f000]
--- brawlstars log tail (probe) ---
12-29 20:54:27.442   524  2154 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 20:54:27.494   524   571 I ActivityManager: Start proc 10721:com.supercell.brawlstars/u0a152 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 20:54:29.705 10742 10742 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 10742 (cell.brawlstars), pid 10742 (cell.brawlstars)
12-29 20:54:30.284 10745 10745 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 20:54:30.284 10745 10745 F DEBUG   : pid: 10742, tid: 10742, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 20:54:38.952 10721 10738 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10721
12-29 20:54:38.958   524  2154 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 20:54:39.013   524  4459 I ActivityManager: Process com.supercell.brawlstars (pid 10721) has died: fg  TOP 
12-29 20:54:39.037   524  4459 W InputManager-JNI: Input channel object '6060c25 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 20:54:39.459   524   562 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{88ba0a2 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 20:54:39.099   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fdc000 0x3f97c5000]
12-29 20:54:39.101   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f97c5000 0x3f9fae000]
12-29 20:54:39.130   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 20:54:39.148   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 20:54:39.240   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f6e9f000 0x3f7688000]
12-29 20:54:39.284   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 20:54:39.292   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7e90000 0x3f7ed3000]
12-29 20:54:39.297   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fdc000 0x3f97c5000]
12-29 20:54:39.307   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f97c5000 0x3f9fae000]
12-29 20:54:39.360   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7c21000 0x3f7c64000]
12-29 20:54:39.366   363   419 D goldfish-address-space: claimShared: Ask to claim region [0x3f5c96000 0x3f647f000]
12-29 20:54:39.392   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7b25000 0x3f7baa000]
12-29 20:54:39.403   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fc9000 0x3f7fd0000]
12-29 20:54:39.435   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 20:54:39.508   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 20:54:39.598   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fd0000 0x3f7fd7000]
12-29 20:54:39.611   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fd7000 0x3f7fde000]
12-29 20:54:39.624   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fde000 0x3f7fe5000]
12-29 20:54:39.639   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7c64000 0x3f7ce9000]
12-29 20:54:39.742   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7ed3000 0x3f7f58000]
12-29 20:54:39.767   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7ce9000 0x3f7d2c000]
12-29 20:54:44.029   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f6e9f000 0x3f7688000]
12-29 20:54:44.082 10799 10800 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 20:54:44.082 10799 10800 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 10721 (probe) ---
--------- beginning of main
12-29 20:54:27.498 10721 10721 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 20:54:27.636 10721 10721 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 20:54:28.681 10721 10721 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 20:54:28.803 10721 10721 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10152; state: ENABLED
12-29 20:54:28.932 10721 10721 W cell.brawlstar: Entry not found
12-29 20:54:28.933 10721 10721 W cell.brawlstar: Entry not found
12-29 20:54:28.933 10721 10721 W cell.brawlstar: Entry not found
12-29 20:54:28.940 10721 10721 W cell.brawlstar: Entry not found
12-29 20:54:38.951 10721 10738 E Report  : Exiting: 
12-29 20:54:38.951 10721 10738 E Report  : qo.G: !null
12-29 20:54:38.951 10721 10738 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 20:54:38.951 10721 10738 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 20:54:38.951 10721 10738 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 20:54:38.952 10721 10738 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 20:54:38.952 10721 10738 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10721
12-29 20:54:38.952 10721 10738 E AndroidRuntime: qo.G: !null
12-29 20:54:38.952 10721 10738 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 20:54:38.952 10721 10738 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 20:54:38.952 10721 10738 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 20:54:38.981 10721 10738 I Process : Sending signal. PID: 10721 SIG: 9
==> strategy full/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 20:54:44.699
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10153
        ApplicationExitInfo #0:
          timestamp=2026-12-29 20:55:06.465
          pid=10970
          realUid=10153
          packageUid=10153
          definingUid=10153
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=33MB
          rss=91MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 20:55:06.463 10970 10987 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 20:55:06.463 10970 10987 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10970
12-29 20:55:06.463 10970 10987 E AndroidRuntime: qo.G: !null
12-29 20:55:06.463 10970 10987 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 20:55:06.463 10970 10987 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 20:55:06.463 10970 10987 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 20:55:06.465   524 10997 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 20:55:06.465   524  2154 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 20:55:06.467   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7688000 0x3f7b98000]
12-29 20:55:06.485   524   570 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 20:55:06.486 10970 10987 I Process : Sending signal. PID: 10970 SIG: 9
12-29 20:55:06.534   524   944 I ActivityManager: Process com.supercell.brawlstars (pid 10970) has died: fg  TOP 
12-29 20:55:06.542   524   572 I libprocessgroup: Successfully killed process cgroup uid 10153 pid 10970 in 0ms
12-29 20:55:06.550  9304 11000 I DropBoxUtil: (REDACTED) Reading dropbox entry with tag %s and timestamp %d
12-29 20:55:06.551   524   944 W InputManager-JNI: Input channel object 'd7f4dd1 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 20:55:06.554   339   339 I Zygote  : Process 10970 exited due to signal 9 (Killed)
12-29 20:55:06.577   524   944 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=18 attached=false
12-29 20:55:06.577   524   944 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=18 attached=false
12-29 20:55:06.582   524  1129 W WindowManager: Failed looking up window session=Session{8c9edea 771:u0a10136} callers=com.android.server.wm.WindowManagerService.windowForClientLocked:5592 com.android.server.wm.WindowManagerService.relayoutWindow:2223 com.android.server.wm.Session.relayout:235 
--- brawlstars log tail (probe) ---
12-29 20:54:55.592   524  2154 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 20:54:55.631   524   571 I ActivityManager: Start proc 10970:com.supercell.brawlstars/u0a153 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 20:54:57.008 10989 10989 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 10989 (cell.brawlstars), pid 10989 (cell.brawlstars)
12-29 20:54:57.143 10993 10993 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 20:54:57.143 10993 10993 F DEBUG   : pid: 10989, tid: 10989, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 20:55:06.463 10970 10987 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10970
12-29 20:55:06.465   524  2154 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 20:55:06.534   524   944 I ActivityManager: Process com.supercell.brawlstars (pid 10970) has died: fg  TOP 
12-29 20:55:06.551   524   944 W InputManager-JNI: Input channel object 'd7f4dd1 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 20:55:06.969   524   562 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{516a499 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 20:55:06.687   363   419 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 20:55:06.703   363   419 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 20:55:06.766   363   419 D goldfish-address-space: claimShared: Ask to claim region [0x3f647f000 0x3f6c68000]
12-29 20:55:06.818   363   419 D goldfish-address-space: claimShared: Ask to claim region [0x3f7e28000 0x3f7ead000]
12-29 20:55:06.909   363   419 D goldfish-address-space: claimShared: Ask to claim region [0x3f6c68000 0x3f7451000]
12-29 20:55:06.920   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f647f000 0x3f6c68000]
12-29 20:55:06.920   363   363 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f5f000 0x3f7f66000]
12-29 20:55:06.985   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f6c68000 0x3f7451000]
12-29 20:55:07.071   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f5c96000 0x3f647f000]
12-29 20:55:07.086   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 20:55:07.127   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fdc000 0x3f97c5000]
12-29 20:55:07.138   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f66000 0x3f7f6d000]
12-29 20:55:07.179   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f6d000 0x3f7f74000]
12-29 20:55:07.193   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f74000 0x3f7f7b000]
12-29 20:55:07.215   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7c98000 0x3f7d1d000]
12-29 20:55:07.275   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7ead000 0x3f7f32000]
12-29 20:55:07.302   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7c98000 0x3f7d1d000]
12-29 20:55:07.330   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f7b000 0x3f7fbe000]
12-29 20:55:07.338   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7d1d000 0x3f7d60000]
12-29 20:55:07.351   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7d60000 0x3f7de5000]
12-29 20:55:07.390   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7de5000 0x3f7e28000]
12-29 20:55:11.516   363   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 20:55:11.559 11014 11015 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 20:55:11.559 11014 11015 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 10970 (probe) ---
--------- beginning of main
12-29 20:54:55.687 10970 10970 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 20:54:55.778 10970 10970 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 20:54:56.310 10970 10970 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 20:54:56.338 10970 10970 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10153; state: ENABLED
12-29 20:54:56.442 10970 10970 W cell.brawlstar: Entry not found
12-29 20:54:56.443 10970 10970 W cell.brawlstar: Entry not found
12-29 20:54:56.443 10970 10970 W cell.brawlstar: Entry not found
12-29 20:54:56.443 10970 10970 W cell.brawlstar: Entry not found
12-29 20:55:06.462 10970 10987 E Report  : Exiting: 
12-29 20:55:06.462 10970 10987 E Report  : qo.G: !null
12-29 20:55:06.462 10970 10987 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 20:55:06.462 10970 10987 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 20:55:06.462 10970 10987 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 20:55:06.463 10970 10987 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 20:55:06.463 10970 10987 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10970
12-29 20:55:06.463 10970 10987 E AndroidRuntime: qo.G: !null
12-29 20:55:06.463 10970 10987 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 20:55:06.463 10970 10987 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 20:55:06.463 10970 10987 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 20:55:06.486 10970 10987 I Process : Sending signal. PID: 10970 SIG: 9
==> game install strategy used: none
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
game version:     versionName=56.250
game paths: package:/data/app/~~7kakVtpAHIL7aJ1YBHWe8Q==/com.supercell.brawlstars-Y90TXZVa1Y9xFXqZXEeXHQ==/base.apk package:/data/app/~~7kakVtpAHIL7aJ1YBHWe8Q==/com.supercell.brawlstars-Y90TXZVa1Y9xFXqZXEeXHQ==/split_config.arm64_v8a.apk package:/data/app/~~7kakVtpAHIL7aJ1YBHWe8Q==/com.supercell.brawlstars-Y90TXZVa1Y9xFXqZXEeXHQ==/split_config.en.apk package:/data/app/~~7kakVtpAHIL7aJ1YBHWe8Q==/com.supercell.brawlstars-Y90TXZVa1Y9xFXqZXEeXHQ==/split_config.mdpi.apk package:/data/app/~~7kakVtpAHIL7aJ1YBHWe8Q==/com.supercell.brawlstars-Y90TXZVa1Y9xFXqZXEeXHQ==/split_googleplay_asset_pack.apk 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)

---
## Run 52659741468 (Linux/X64) — 2026-12-30T02:17:52Z — sha b221cbf
GAME_TEST_SCRIPT v6 (bounded adb/boot waits only - no unbounded wait-for-device) host_date=2026-12-30T02:14:35Z
==> waiting for boot_completed (up to 600s, bounded polling)...
sys.boot_completed=1
==> device: sdk_gphone64_x86_64 Android 12 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so screen=1080x1920
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=12.0
==> spoofing emulator identity via build.prop rewrite + reboot
--- indicator props (before) ---
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4202496]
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
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.build.id]: [SE1A.211212.001.B1]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.audio.primary]: [goldfish]
[ro.hardware.egl]: [emulation]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emulator64_x86_64_arm64]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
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
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4202496]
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
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.build.id]: [SE1A.211212.001.B1]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.audio.primary]: [goldfish]
[ro.hardware.egl]: [emulation]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emulator64_x86_64_arm64]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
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
==> strategy dir=game-apks-x64 mode=filtered installer=1 files=5
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1969-12-31 16:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10148
        ApplicationExitInfo #0:
          timestamp=2026-12-29 18:15:22.757
          pid=6138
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
          rss=109MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 18:15:22.730  6138  6164 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:15:22.730  6138  6164 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6138
12-29 18:15:22.730  6138  6164 E AndroidRuntime: qo.G: !null
12-29 18:15:22.730  6138  6164 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:15:22.730  6138  6164 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:15:22.730  6138  6164 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:15:22.748   520  6395 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 18:15:22.749   520   565 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 18:15:22.749   520   565 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 18:15:22.765   520   919 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:15:22.779   390   432 D PermissionCache: checking android.permission.READ_FRAME_BUFFER for uid=1000 => granted (155 us)
12-29 18:15:22.781   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f52e2000 0x3f57f2000]
12-29 18:15:22.931  6138  6164 I Process : Sending signal. PID: 6138 SIG: 9
12-29 18:15:22.948   390   390 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 18:15:22.964   520   567 I libprocessgroup: Successfully killed process cgroup uid 10148 pid 6138 in 0ms
12-29 18:15:22.966   520  2017 I ActivityManager: Process com.supercell.brawlstars (pid 6138) has died: fg  TOP 
12-29 18:15:22.974   520  2017 W InputManager-JNI: Input channel object '4ca34de Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:15:22.980   338   338 I Zygote  : Process 6138 exited due to signal 9 (Killed)
12-29 18:15:22.989   520  6397 D HostConnection: createUnique: call
--- brawlstars log tail (probe) ---
12-29 18:15:16.405  2384  3035 D GetConfigurationSnapsho: .dev,com.honeywell.oemconfig.qa,com.huawei.mdm.dpc,com.isafemobile.ismconfig,com.iwaylink.oemconfig,com.jlt.oemconfig,com.keyence.autoid.oemconfig.release,com.keyence.autoid.oemconfigs,com.lenovo.oemconfig.dev,com.lenovo.oemconfig.rel,com.lge.oemconfig,com.meferi.oemconfig,com.microsoft.intune,com.microsoft.oemconfig,com.microsoft.surface.config,com.microsoft.surface.oemconfig,com.microsoft.surface.oemconfig.cnry,com.mobiiot.managedconfigurations,com.mobiiot.oem.managedconfigurations,com.motorola.oemconfig.demo,com.motorola.oemconfig.rel,com.motorolasolutions.lexoemconfig,com.oemconfig.janam,com.panasonic.mobile.demo_oemconfig,com.panasonic.mobile.oemconfig,com.panasonic.mobile.oemconfig.internal,com.pointmobile.emkitagent,com.rhinomobility.config,com.rhinomobility.oemc,com.rhinomobility.oemconfig,com.samsung.android.knox.kpu.beta,com.samsung.android.knox.kpu.demo,com.samsung.android.knox.kpu.poc,com.seuic.seuicoemconfig,com.sonim.oemappconfig,com.spectralink.barcode.service,com.spectralink.buttons,com.spectralink.slnkdevicesettings,com.spectralink.slnkdevicesettingstest,com.spectralink.slnklogger,com.spectralink.slnkvqo,com.st_oct.oemconfigtest,com.unitech.oemconfig,com.unitech.oemconfig.betatest,com.urovo.oemconfig,com.urovo.oemconfigs,com.xiaomi.oemconfig,com.zebra.enrollmentmgr,com.zebra.oemconfig.beta1,com.zebra.oemconfig.common,com.zebra.oemconfig.common.beta,com.zebra.oemconfig.release,com.zebra.oemconfig.workaround,device.apps.emkitagent,ezhu.oemconfig.test,jp.co.sharp.android.shoemconfig,jp.co.sharp.android.shoemconfig2,jp.kyocera.corp.manager,jp.kyocera.enterprisedeviceconfig,net.ezkit.oemconfig,net.m3mobile.app.oemconfig,com.google.android.apps.pixel.configurator', 4, 0), Flag(AppRestrictions__disable_setting_app_restrictions_via_dpm, true, 2, 0), Flag(AppsHomeFeed__enable_ahc_preinflation, false, 2, 0), Flag(AppsModularMdp__enable_primary_style_cta_button, false, 2, 0), Flag(ArtProfiles__art_upload_installed_app_info, true, 2, 0), Flag(ArtProfiles__art_upload_optimizing_profiles_max_daily_size_bytes, 2097152, 1, 0), Flag(ArtProfiles__art_upload_optimizing_profiles_max_profile_size_bytes, 1048576, 1, 0), Flag(ArtProfiles__art_upload_optimizing_profiles_sample_threshold, 100, 1, 0), Flag(ArtProfiles__art_upload_optimizing_profiles_snapshot_timeout_seconds, 3, 1, 0), Flag(ArtProfiles__enable_art_upload_app_must_have_code, true, 2, 0), Flag(ArtistRadioStation__enable_artist_radio_station, true, 2, 0), Flag(AssetModules__asset_module_destructive_autoupdates, false, 2, 0), Flag(AssetModules__asset_module_destructive_autoupdates_min_priority, 2, 1, 0), Flag(AssetModules__asset_module_destructive_autoupdates_package_controller, '', 4, 0), Flag(AssetModules__asset_module_download_importance_threshold, 100, 1, 0), Flag(AssetModules__asset_module_fast_follow_size_check_buffer_mb, -300, 1, 0), Flag(AssetModules__asset_module_foreground_extraction_service_timeout_ms, 600000, 1, 0), Flag(AssetModules__asset_module_garbage_collection_timeout_ms, 604800000, 1, 0), Flag(AssetModules__asset_module_package_controller, '-', 4, 0), Flag(AssetModules__asset_module_patching_enabled, true, 2, 0), Flag(AssetModules__asset_module_phonesky_keep_alive_timeout_ms, 10000, 1, 0), Flag(AssetModules__asset_module_rate_limit_ms, 1000, 1, 0), Flag(AssetModules__asset_module_rate_limit_threshold, 60, 1, 0), Flag(AssetModules__asset_module_rate_limit_window_ms, 60000, 1, 0), Flag(AssetModules__asset_module_skip_fast_follow_on_mobile_data, true, 2, 0), Flag(AssetModules__asset_module_upfront_size_check_buffer_mb, 100, 1, 0), Flag(AssetModules__asset_only_updates_client, true, 2, 0), Flag(AssetModules__extraction_service_anr_bugfix, true, 2, 0), Flag(AssetModules__fix_session_restoring_for_app_data_clear, true, 2, 0), Flag(AssetModules__killswitch_asset_module_size_preprocessor, false, 2, 0), Flag(AssetModules__old_extraction_logic_version_controller, 'CgMAlFU', 5, 0), Flag(AssetModules__play_core_size_check_buffer_bugfix, true, 2, 0), Flag(AssetModules__resend_re
12-29 18:15:16.405  2384  3035 D GetConfigurationSnapsho: source_manager_callbacks_when_recycling_session, true, 2, 0), Flag(AssetModules__respect_phonesky_download_preferences_persistent, true, 2, 0), Flag(AssetModules__stop_bundle_information_killswitch, false, 2, 0), Flag(AssetModules__use_extractor_stream, true, 2, 0), Flag(AuthenticationReady__enable_enforce_strong_biometric_auth, false, 2, 0), Flag(AutoUpdateCodegen__app_freshness_hygiene_min_latency, 'CLAJ', 5, 0), Flag(AutoUpdateCodegen__apply_autoupdate_db_optimization, true, 2, 0), Flag(AutoUpdateCodegen__cancel_queued_auto_installs_when_disable_auto_update, true, 2, 0), Flag(AutoUpdateCodegen__collect_update_failure_history, true, 2, 0), Flag(AutoUpdateCodegen__dark_launch_server_policy_logging_delay_ms, 10000, 1, 0), Flag(AutoUpdateCodegen__disable_auto_update_foreground_check, true, 2, 0), Flag(AutoUpdateCodegen__disable_auto_update_hygiene_job, false, 2, 0), Flag(AutoUpdateCodegen__disable_auto_update_mainline_rollback_check, false, 2, 0), Flag(AutoUpdateCodegen__enable_app_update_metrics_v2, true, 2, 0), Flag(AutoUpdateCodegen__enable_auto_update_ar, true, 2, 0), Flag(AutoUpdateCodegen__enable_auto_update_event_policy_logging, true, 2, 0), Flag(AutoUpdateCodegen__enable_auto_update_ranking_score, true, 2, 0), Flag(AutoUpdateCodegen__enable_bg_thread_on_autoupdate_items_generation, false, 2, 0), Flag(AutoUpdateCodegen__enable_cancel_pending_shared_libraries, true, 2, 0), Flag(AutoUpdateCodegen__enable_combined_item_store_get_item_call, true, 2, 0), Flag(AutoUpdateCodegen__enable_custom_param_for_auto_update_volley_cache, true, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_call_autoupdate_before_bulkdetails, true, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_gmscore_server_policy, false, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_mainline_server_policy, false, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_phone_basic_server_policy, false, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_rollout_policy_comparison, false, 2, 0), Flag(AutoUpdateCodegen__enable_gmscore_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_historical_discovered_and_update_time_collection, true, 2, 0), Flag(AutoUpdateCodegen__enable_install_event_policy_logging, true, 2, 0), Flag(AutoUpdateCodegen__enable_isotope_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_mainline_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_phenotype_rapid_auto_update_listing, true, 2, 0), Flag(AutoUpdateCodegen__enable_phone_basic_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_phone_kiosk_mode_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_unauth_bug_fix, true, 2, 0), Flag(AutoUpdateCodegen__enable_update_check_time_track, true, 2, 0), Flag(AutoUpdateCodegen__enable_update_checker_dfe_notification, true, 2, 0), Flag(AutoUpdateCodegen__gmscore_canary_charging_relax_threshold_ms, 0, 1, 0), Flag(AutoUpdateCodegen__gmscore_canary_idle_relax_threshold_ms, 7200000, 1, 0), Flag(AutoUpdateCodegen__gmscore_canary_idle_relaxation_threshold_ms, 0, 1, 0), Flag(AutoUpdateCodegen__gmscore_canary_wifi_charger_relaxation_threshold_ms, 0, 1, 0), Flag(AutoUpdateCodegen__gmscore_canary_wifi_relax_threshold_ms, 7200000, 1, 0), Flag(AutoUpdateCodegen__gmscore_charging_relax_threshold_ms, 259200000, 1, 0), Flag(AutoUpdateCodegen__gmscore_idle_relax_threshold_ms, 345600000, 1, 0), Flag(AutoUpdateCodegen__gmscore_wifi_relax_threshold_ms, 172800000, 1, 0), Flag(AutoUpdateCodegen__historical_days_list_for_staleness_detail, 'CgIBBw', 5, 0), Flag(AutoUpdateCodegen__killswitch_cancel_pending_install, true, 2, 0), Flag(AutoUpdateCodegen__killswitch_include_freshness_data_for_fresh_apps, false, 2, 0), Flag(AutoUpdateCodegen__killswitch_mainline_rollout_policy_on_autoupdate, false, 2, 0), Flag(AutoUpdateCodegen__log_null_item, false, 2, 0), Flag(AutoUpdateCodegen__log_skipped_auto_update_allowed_packages, '', 5, 0), Flag(AutoUpdateCodegen__mainline_spl_packages, 'CiFjb20uZ29vZ2xlLmFuZHJvaWQubW9kdWxlbWV0YWRhdGEKHmNvbS5nb29nbGUubWFpbmxpbmUu
12-29 18:15:16.405  2384  3035 D GetConfigurationSnapsho: sim_state_listeners_event_job_logic, true, 2, 0), Flag(EventTasks__enable_sim_state_changed_event, true, 2, 0), Flag(EventTasks__event_job_on_event_future_timeout, 'CJYB', 5, 0), Flag(Everglades__card_actions_longpress_log, true, 2, 0), Flag(Everglades__enable_everglades, true, 2, 0), Flag(ExperimentFramework__enable_device_config_upload_for_all_unauth, false, 2, 0), Flag(ExposureNotificationClient__ms_delay_for_fallback_apps, 1500, 1, 0), Flag(ExposureNotificationClient__version_regex, '(1[7-9].*)|([2-9].+)', 4, 0), Flag(FEMigration__enable_fe_base_url, true, 2, 0), Flag(Family__enable_books_sharing, true, 2, 0), Flag(Family__enable_family_apps_sharing, true, 2, 0), Flag(Family__enable_family_onboarding, true, 2, 0), Flag(Family__enable_movies_sharing, true, 2, 0), Flag(Family__enable_user_settings_hidden_apps_retriever, false, 2, 0), Flag(FastAppReinstallIpd__enable_fast_app_reinstall_my_apps, false, 2, 0), Flag(FetchBillingUiInstructions__enable_fetch_billing_ui_instructions, true, 2, 0), Flag(FifeImage__ttl_in_days, 15, 1, 0), Flag(FileByFile__required_fbf_compression_levels, 'CgIGCQ', 5, 0), Flag(FilledStyleButtonRipple__enable_filled_style_button_ripple_fix, true, 2, 0), Flag(FinskyLog__enable_extra_finsky_logging_start_up, false, 2, 0), Flag(FirstPartyOnPbl__enable_first_party_on_pbl, true, 2, 0), Flag(FirstPartyOnPbl__first_party_on_pbl_enabled_package, '', 4, 0), Flag(FixLoggingContextForking__authenticated_activity_default_lc_fork, false, 2, 0), Flag(FixMyAppsExtraBulkDetailsCalls__is_enabled, false, 2, 0), Flag(FixMyAppsV2StopAll__is_enabled, true, 2, 0), Flag(FixSearchSuggestionBackButtonLogging__search_suggestions_back_button_logging, true, 2, 0), Flag(FixedBottomSheet__enable_reflow_button_set_background_for_animation, true, 2, 0), Flag(FloatingHighlightsRow__disable_fhr_auto_scrolling, false, 2, 0), Flag(ForeverExperiments__enable_hiding_download_count_in_details_title, true, 2, 0), Flag(FoundersPackPreorder__enable_claim_founders_pack_notification, false, 2, 0), Flag(FoundersPackPreorder__enable_founders_pack_preorder, false, 2, 0), Flag(FoundersPackPreorder__founders_pack_notification_data, '', 5, 0), Flag(FoundersPackPreorder__show_original_price, false, 2, 0), Flag(FreeAcquire__enable_bottom_sheet_aia_quick_install, true, 2, 0), Flag(FreeAcquire__enable_bottom_sheet_apps_permissions, true, 2, 0), Flag(FreeAcquire__enable_bottom_sheet_sweeper, false, 2, 0), Flag(FreeAcquire__enable_decouple_free_from_activity_for_alley_oop, true, 2, 0), Flag(FreeAcquire__enable_dependency_install_ui_jank, true, 2, 0), Flag(FreeAcquire__enable_pre_app_logging_fix, true, 2, 0), Flag(FreeAcquire__enable_prompt_for_fop, true, 2, 0), Flag(FreeAcquire__whitelisted_packages_to_skip_prompt_for_fop, 'Chtnb3YubWljaGlnYW4uTWlDb3ZpZEV4cG9zdXIKHGVkdS51dy5jb21tb25jaXJjbGUucmVzZWFyY2gKF2tyLmdvLmtkY2EuY292aWQxOS5nYWVuCgxtbi5jb3ZpZC5hcHA', 5, 0), Flag(FullStackIntegrity__is_enabled, false, 2, 0), Flag(GameSdkDeviceInfo__enable_collection, false, 2, 0), Flag(GameplayVideos__enable_hype_panel, false, 2, 0), Flag(GameplayVideos__enabled_package_name, '', 4, 0), Flag(GatewayEarlyDiversion__client_diverted_server_features, '', 5, 0), Flag(GmscoreCompliance__activities_to_block_on_uncertified_devices, 'CgxNYWluQWN0aXZpdHkKHU1hcmtldERlZXBMaW5rSGFuZGxlckFjdGl2aXR5ChlMaWdodFB1cmNoYXNlRmxvd0FjdGl2aXR5ChxGYW1pbHlNZW1iZXJTZXR0aW5nc0FjdGl2aXR5Ch9JbnN0YW50QXBwc0luc3RhbGxFbnRyeUFjdGl2aXR5ChZJbmxpbmVBcHBEZXRhaWxzRGlhbG9nChtVbmF1dGhlbnRpY2F0ZWRNYWluQWN0aXZpdHk', 5, 0), Flag(GmscoreCompliance__query_gms_on_app_start, true, 2, 0), Flag(GmscoreRecovery__phonesky_recover_gmscore_target_versions, '', 4, 0), Flag(GooglePlayProtect__enable_blocking_executor_for_install_verification, true, 2, 0), Flag(GooglePlayProtect__enable_client_warnings_autoscan, true, 2, 0), Flag(GooglePlayProtect__enable_default_on_play_protect_consent_model, true, 2, 0), Flag(GooglePlayProtect__enable_gpp_disable_banned, true, 2, 0), Flag(GooglePlayProtect__enable_gpp_installer_warnings_o_plus, false, 
12-29 18:15:16.406  2384  3035 D GetConfigurationSnapsho: e, 'CgEB', 5, 0), Flag(InstantCart__enable_in_store_prefetch_phonesky_backend, 'CgVCT09LUwoIUExBWVBBU1M', 5, 0), Flag(InstantCart__enable_new_cache_key_in_acquire_cache, true, 2, 0), Flag(InstantCart__enable_prefetch_for_yt_product_dummy, false, 2, 0), Flag(IntegrityService__add_caller_package_name_to_dg_extras, true, 2, 0), Flag(IntegrityService__app_access_risk_other_apps_capturing_signals, 'CgUEQxMPFQ', 5, 0), Flag(IntegrityService__app_access_risk_other_apps_controlling_signals, 'CgEI', 5, 0), Flag(IntegrityService__app_access_risk_play_or_system_apps_capturing_signals, 'CgUDBRIOFA', 5, 0), Flag(IntegrityService__app_access_risk_play_or_system_apps_controlling_signals, 'CgEH', 5, 0), Flag(IntegrityService__disable_package_controller, true, 2, 0), Flag(IntegrityService__droidguard_flow_name, 'pia_attest', 4, 0), Flag(IntegrityService__integrity_pgs_call_timeout_seconds, 300, 1, 0), Flag(IntegrityService__is_enabled, true, 2, 0), Flag(IntegrityService__nonce_max_length_bytes, 500, 1, 0), Flag(IntegrityService__nonce_min_length_bytes, 16, 1, 0), Flag(IntegrityService__other_apps_overlay_signals, 'CgEE', 5, 0), Flag(IntegrityService__package_controller, '+com.dynamic.integrity,com.dynamic.integrity.unity,com.dynamic.integrity.nativeapi,com.android.vending,com.gameinsight.gobandroid,com.googlenct.sample.nativegamepad,com.paytmmoney,com.truecaller,com.truecaller.debug,net.wooga.junes_journey_hidden_object_mystery_game', 4, 0), Flag(IntegrityService__play_or_system_apps_overlay_signals, 'CgED', 5, 0), Flag(IntegrityService__remediable_error_codes_exclusion_list, '', 5, 0), Flag(InternalSharing__enable_fix_account_selection_for_installed_internally_shared_apps, true, 2, 0), Flag(InternalSharing__enable_internal_sharing_link_in_resolved_link, true, 2, 0), Flag(InternalSharing__lowest_supported_sdk_version, 16, 1, 0), Flag(InternalSharing__show_warning_module_in_details_page, false, 2, 0), Flag(Ipc__enable_grpc_instant_app_upgrade_to_install, true, 2, 0), Flag(KidSeekingSearch__enable_escape_hatch, false, 2, 0), Flag(KidsAlleyOop__enable_app_available_if_owned, false, 2, 0), Flag(KidsAlleyOop__enable_description_module_details, true, 2, 0), Flag(KidsAlleyOop__enable_flag_item, false, 2, 0), Flag(KidsAlleyOop__enable_secondary_action_menu, true, 2, 0), Flag(KidsAlleyOop__unblockable_packages_whitelist, 'CiFjb20uZ29vZ2xlLmFuZHJvaWQuYXBwcy5raWRzLmhvbWUKJ2NvbS5nb29nbGUuYW5kcm9pZC5nb29nbGVxdWlja3NlYXJjaGJveA', 5, 0), Flag(KidsInfoPage__enable_header_extra_wide_image, false, 2, 0), Flag(KillSwitches__killswitch_clear_fragment_transaction_fade, true, 2, 0), Flag(KoreanAgeVerification__enable_skip_client_document_maturity_check_for_bottom_sheet, true, 2, 0), Flag(LandscapeBuyFlow__enable_launching_instrument_manager_in_full_screen_for_all_flows, false, 2, 0), Flag(LandscapeBuyFlow__enable_launching_instrument_manager_in_full_screen_for_fopless_user, false, 2, 0), Flag(LandscapeBuyFlow__enable_launching_instrument_manager_in_full_screen_for_in_app_purchase, false, 2, 0), Flag(LandscapeBuyFlow__landscape_buy_flow_test_codes, 'CgKtWA', 5, 0), Flag(LanguageSwitcher__enable_ulp_data_fetch, false, 2, 0), Flag(LanguageSwitcher__ulp_testing_override, '', 5, 0), Flag(LargeDownloadWarning__large_download_size_threshold_bytes, 157312000, 1, 0), Flag(LatencySequencerRedesign__custom_dimens_enabled_features, 'CgMEBQY', 5, 0), Flag(LatencySequencerRedesign__disable_use_first_event_page_sub_type_killswitch, false, 2, 0), Flag(LatencySequencerRedesign__disable_use_first_event_page_type_killswitch, false, 2, 0), Flag(LazyPreInflation__enable_check_scroll_idle_state, false, 2, 0), Flag(LazyPreInflation__enable_inflation_on_async_ads_cluster_ready, true, 2, 0), Flag(LazyPreInflation__enable_lazy_pre_inflation_globally, false, 2, 0), Flag(LazyPreInflation__enable_limit_view_type, true, 2, 0), Flag(LazyPreInflation__enable_modulo_preinflation, true, 2, 0), Flag(LazyPreInflation__enabled_clusters, 'CgYBAgMEBQY', 5, 0), Flag(LazyPreInflation__first_data_change_delay_ms, 300
12-29 18:15:16.462  2384  3035 D GetConfigurationSnapsho: .dev,com.honeywell.oemconfig.qa,com.huawei.mdm.dpc,com.isafemobile.ismconfig,com.iwaylink.oemconfig,com.jlt.oemconfig,com.keyence.autoid.oemconfig.release,com.keyence.autoid.oemconfigs,com.lenovo.oemconfig.dev,com.lenovo.oemconfig.rel,com.lge.oemconfig,com.meferi.oemconfig,com.microsoft.intune,com.microsoft.oemconfig,com.microsoft.surface.config,com.microsoft.surface.oemconfig,com.microsoft.surface.oemconfig.cnry,com.mobiiot.managedconfigurations,com.mobiiot.oem.managedconfigurations,com.motorola.oemconfig.demo,com.motorola.oemconfig.rel,com.motorolasolutions.lexoemconfig,com.oemconfig.janam,com.panasonic.mobile.demo_oemconfig,com.panasonic.mobile.oemconfig,com.panasonic.mobile.oemconfig.internal,com.pointmobile.emkitagent,com.rhinomobility.config,com.rhinomobility.oemc,com.rhinomobility.oemconfig,com.samsung.android.knox.kpu.beta,com.samsung.android.knox.kpu.demo,com.samsung.android.knox.kpu.poc,com.seuic.seuicoemconfig,com.sonim.oemappconfig,com.spectralink.barcode.service,com.spectralink.buttons,com.spectralink.slnkdevicesettings,com.spectralink.slnkdevicesettingstest,com.spectralink.slnklogger,com.spectralink.slnkvqo,com.st_oct.oemconfigtest,com.unitech.oemconfig,com.unitech.oemconfig.betatest,com.urovo.oemconfig,com.urovo.oemconfigs,com.xiaomi.oemconfig,com.zebra.enrollmentmgr,com.zebra.oemconfig.beta1,com.zebra.oemconfig.common,com.zebra.oemconfig.common.beta,com.zebra.oemconfig.release,com.zebra.oemconfig.workaround,device.apps.emkitagent,ezhu.oemconfig.test,jp.co.sharp.android.shoemconfig,jp.co.sharp.android.shoemconfig2,jp.kyocera.corp.manager,jp.kyocera.enterprisedeviceconfig,net.ezkit.oemconfig,net.m3mobile.app.oemconfig,com.google.android.apps.pixel.configurator', 4, 0), Flag(AppRestrictions__disable_setting_app_restrictions_via_dpm, true, 2, 0), Flag(AppsHomeFeed__enable_ahc_preinflation, false, 2, 0), Flag(AppsModularMdp__enable_primary_style_cta_button, false, 2, 0), Flag(ArtProfiles__art_upload_installed_app_info, true, 2, 0), Flag(ArtProfiles__art_upload_optimizing_profiles_max_daily_size_bytes, 2097152, 1, 0), Flag(ArtProfiles__art_upload_optimizing_profiles_max_profile_size_bytes, 1048576, 1, 0), Flag(ArtProfiles__art_upload_optimizing_profiles_sample_threshold, 100, 1, 0), Flag(ArtProfiles__art_upload_optimizing_profiles_snapshot_timeout_seconds, 3, 1, 0), Flag(ArtProfiles__enable_art_upload_app_must_have_code, true, 2, 0), Flag(ArtistRadioStation__enable_artist_radio_station, true, 2, 0), Flag(AssetModules__asset_module_destructive_autoupdates, false, 2, 0), Flag(AssetModules__asset_module_destructive_autoupdates_min_priority, 2, 1, 0), Flag(AssetModules__asset_module_destructive_autoupdates_package_controller, '', 4, 0), Flag(AssetModules__asset_module_download_importance_threshold, 100, 1, 0), Flag(AssetModules__asset_module_fast_follow_size_check_buffer_mb, -300, 1, 0), Flag(AssetModules__asset_module_foreground_extraction_service_timeout_ms, 600000, 1, 0), Flag(AssetModules__asset_module_garbage_collection_timeout_ms, 604800000, 1, 0), Flag(AssetModules__asset_module_package_controller, '-', 4, 0), Flag(AssetModules__asset_module_patching_enabled, true, 2, 0), Flag(AssetModules__asset_module_phonesky_keep_alive_timeout_ms, 10000, 1, 0), Flag(AssetModules__asset_module_rate_limit_ms, 1000, 1, 0), Flag(AssetModules__asset_module_rate_limit_threshold, 60, 1, 0), Flag(AssetModules__asset_module_rate_limit_window_ms, 60000, 1, 0), Flag(AssetModules__asset_module_skip_fast_follow_on_mobile_data, true, 2, 0), Flag(AssetModules__asset_module_upfront_size_check_buffer_mb, 100, 1, 0), Flag(AssetModules__asset_only_updates_client, true, 2, 0), Flag(AssetModules__extraction_service_anr_bugfix, true, 2, 0), Flag(AssetModules__fix_session_restoring_for_app_data_clear, true, 2, 0), Flag(AssetModules__killswitch_asset_module_size_preprocessor, false, 2, 0), Flag(AssetModules__old_extraction_logic_version_controller, 'CgMAlFU', 5, 0), Flag(AssetModules__play_core_size_check_buffer_bugfix, true, 2, 0), Flag(AssetModules__resend_re
12-29 18:15:16.462  2384  3035 D GetConfigurationSnapsho: source_manager_callbacks_when_recycling_session, true, 2, 0), Flag(AssetModules__respect_phonesky_download_preferences_persistent, true, 2, 0), Flag(AssetModules__stop_bundle_information_killswitch, false, 2, 0), Flag(AssetModules__use_extractor_stream, true, 2, 0), Flag(AuthenticationReady__enable_enforce_strong_biometric_auth, false, 2, 0), Flag(AutoUpdateCodegen__app_freshness_hygiene_min_latency, 'CLAJ', 5, 0), Flag(AutoUpdateCodegen__apply_autoupdate_db_optimization, true, 2, 0), Flag(AutoUpdateCodegen__cancel_queued_auto_installs_when_disable_auto_update, true, 2, 0), Flag(AutoUpdateCodegen__collect_update_failure_history, true, 2, 0), Flag(AutoUpdateCodegen__dark_launch_server_policy_logging_delay_ms, 10000, 1, 0), Flag(AutoUpdateCodegen__disable_auto_update_foreground_check, true, 2, 0), Flag(AutoUpdateCodegen__disable_auto_update_hygiene_job, false, 2, 0), Flag(AutoUpdateCodegen__disable_auto_update_mainline_rollback_check, false, 2, 0), Flag(AutoUpdateCodegen__enable_app_update_metrics_v2, true, 2, 0), Flag(AutoUpdateCodegen__enable_auto_update_ar, true, 2, 0), Flag(AutoUpdateCodegen__enable_auto_update_event_policy_logging, true, 2, 0), Flag(AutoUpdateCodegen__enable_auto_update_ranking_score, true, 2, 0), Flag(AutoUpdateCodegen__enable_bg_thread_on_autoupdate_items_generation, false, 2, 0), Flag(AutoUpdateCodegen__enable_cancel_pending_shared_libraries, true, 2, 0), Flag(AutoUpdateCodegen__enable_combined_item_store_get_item_call, true, 2, 0), Flag(AutoUpdateCodegen__enable_custom_param_for_auto_update_volley_cache, true, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_call_autoupdate_before_bulkdetails, true, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_gmscore_server_policy, false, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_mainline_server_policy, false, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_phone_basic_server_policy, false, 2, 0), Flag(AutoUpdateCodegen__enable_dark_launch_rollout_policy_comparison, false, 2, 0), Flag(AutoUpdateCodegen__enable_gmscore_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_historical_discovered_and_update_time_collection, true, 2, 0), Flag(AutoUpdateCodegen__enable_install_event_policy_logging, true, 2, 0), Flag(AutoUpdateCodegen__enable_isotope_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_mainline_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_phenotype_rapid_auto_update_listing, true, 2, 0), Flag(AutoUpdateCodegen__enable_phone_basic_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_phone_kiosk_mode_server_policy, true, 2, 0), Flag(AutoUpdateCodegen__enable_unauth_bug_fix, true, 2, 0), Flag(AutoUpdateCodegen__enable_update_check_time_track, true, 2, 0), Flag(AutoUpdateCodegen__enable_update_checker_dfe_notification, true, 2, 0), Flag(AutoUpdateCodegen__gmscore_canary_charging_relax_threshold_ms, 0, 1, 0), Flag(AutoUpdateCodegen__gmscore_canary_idle_relax_threshold_ms, 7200000, 1, 0), Flag(AutoUpdateCodegen__gmscore_canary_idle_relaxation_threshold_ms, 0, 1, 0), Flag(AutoUpdateCodegen__gmscore_canary_wifi_charger_relaxation_threshold_ms, 0, 1, 0), Flag(AutoUpdateCodegen__gmscore_canary_wifi_relax_threshold_ms, 7200000, 1, 0), Flag(AutoUpdateCodegen__gmscore_charging_relax_threshold_ms, 259200000, 1, 0), Flag(AutoUpdateCodegen__gmscore_idle_relax_threshold_ms, 345600000, 1, 0), Flag(AutoUpdateCodegen__gmscore_wifi_relax_threshold_ms, 172800000, 1, 0), Flag(AutoUpdateCodegen__historical_days_list_for_staleness_detail, 'CgIBBw', 5, 0), Flag(AutoUpdateCodegen__killswitch_cancel_pending_install, true, 2, 0), Flag(AutoUpdateCodegen__killswitch_include_freshness_data_for_fresh_apps, false, 2, 0), Flag(AutoUpdateCodegen__killswitch_mainline_rollout_policy_on_autoupdate, false, 2, 0), Flag(AutoUpdateCodegen__log_null_item, false, 2, 0), Flag(AutoUpdateCodegen__log_skipped_auto_update_allowed_packages, '', 5, 0), Flag(AutoUpdateCodegen__mainline_spl_packages, 'CiFjb20uZ29vZ2xlLmFuZHJvaWQubW9kdWxlbWV0YWRhdGEKHmNvbS5nb29nbGUubWFpbmxpbmUu
12-29 18:15:16.462  2384  3035 D GetConfigurationSnapsho: sim_state_listeners_event_job_logic, true, 2, 0), Flag(EventTasks__enable_sim_state_changed_event, true, 2, 0), Flag(EventTasks__event_job_on_event_future_timeout, 'CJYB', 5, 0), Flag(Everglades__card_actions_longpress_log, true, 2, 0), Flag(Everglades__enable_everglades, true, 2, 0), Flag(ExperimentFramework__enable_device_config_upload_for_all_unauth, false, 2, 0), Flag(ExposureNotificationClient__ms_delay_for_fallback_apps, 1500, 1, 0), Flag(ExposureNotificationClient__version_regex, '(1[7-9].*)|([2-9].+)', 4, 0), Flag(FEMigration__enable_fe_base_url, true, 2, 0), Flag(Family__enable_books_sharing, true, 2, 0), Flag(Family__enable_family_apps_sharing, true, 2, 0), Flag(Family__enable_family_onboarding, true, 2, 0), Flag(Family__enable_movies_sharing, true, 2, 0), Flag(Family__enable_user_settings_hidden_apps_retriever, false, 2, 0), Flag(FastAppReinstallIpd__enable_fast_app_reinstall_my_apps, false, 2, 0), Flag(FetchBillingUiInstructions__enable_fetch_billing_ui_instructions, true, 2, 0), Flag(FifeImage__ttl_in_days, 15, 1, 0), Flag(FileByFile__required_fbf_compression_levels, 'CgIGCQ', 5, 0), Flag(FilledStyleButtonRipple__enable_filled_style_button_ripple_fix, true, 2, 0), Flag(FinskyLog__enable_extra_finsky_logging_start_up, false, 2, 0), Flag(FirstPartyOnPbl__enable_first_party_on_pbl, true, 2, 0), Flag(FirstPartyOnPbl__first_party_on_pbl_enabled_package, '', 4, 0), Flag(FixLoggingContextForking__authenticated_activity_default_lc_fork, false, 2, 0), Flag(FixMyAppsExtraBulkDetailsCalls__is_enabled, false, 2, 0), Flag(FixMyAppsV2StopAll__is_enabled, true, 2, 0), Flag(FixSearchSuggestionBackButtonLogging__search_suggestions_back_button_logging, true, 2, 0), Flag(FixedBottomSheet__enable_reflow_button_set_background_for_animation, true, 2, 0), Flag(FloatingHighlightsRow__disable_fhr_auto_scrolling, false, 2, 0), Flag(ForeverExperiments__enable_hiding_download_count_in_details_title, true, 2, 0), Flag(FoundersPackPreorder__enable_claim_founders_pack_notification, false, 2, 0), Flag(FoundersPackPreorder__enable_founders_pack_preorder, false, 2, 0), Flag(FoundersPackPreorder__founders_pack_notification_data, '', 5, 0), Flag(FoundersPackPreorder__show_original_price, false, 2, 0), Flag(FreeAcquire__enable_bottom_sheet_aia_quick_install, true, 2, 0), Flag(FreeAcquire__enable_bottom_sheet_apps_permissions, true, 2, 0), Flag(FreeAcquire__enable_bottom_sheet_sweeper, false, 2, 0), Flag(FreeAcquire__enable_decouple_free_from_activity_for_alley_oop, true, 2, 0), Flag(FreeAcquire__enable_dependency_install_ui_jank, true, 2, 0), Flag(FreeAcquire__enable_pre_app_logging_fix, true, 2, 0), Flag(FreeAcquire__enable_prompt_for_fop, true, 2, 0), Flag(FreeAcquire__whitelisted_packages_to_skip_prompt_for_fop, 'Chtnb3YubWljaGlnYW4uTWlDb3ZpZEV4cG9zdXIKHGVkdS51dy5jb21tb25jaXJjbGUucmVzZWFyY2gKF2tyLmdvLmtkY2EuY292aWQxOS5nYWVuCgxtbi5jb3ZpZC5hcHA', 5, 0), Flag(FullStackIntegrity__is_enabled, false, 2, 0), Flag(GameSdkDeviceInfo__enable_collection, false, 2, 0), Flag(GameplayVideos__enable_hype_panel, false, 2, 0), Flag(GameplayVideos__enabled_package_name, '', 4, 0), Flag(GatewayEarlyDiversion__client_diverted_server_features, '', 5, 0), Flag(GmscoreCompliance__activities_to_block_on_uncertified_devices, 'CgxNYWluQWN0aXZpdHkKHU1hcmtldERlZXBMaW5rSGFuZGxlckFjdGl2aXR5ChlMaWdodFB1cmNoYXNlRmxvd0FjdGl2aXR5ChxGYW1pbHlNZW1iZXJTZXR0aW5nc0FjdGl2aXR5Ch9JbnN0YW50QXBwc0luc3RhbGxFbnRyeUFjdGl2aXR5ChZJbmxpbmVBcHBEZXRhaWxzRGlhbG9nChtVbmF1dGhlbnRpY2F0ZWRNYWluQWN0aXZpdHk', 5, 0), Flag(GmscoreCompliance__query_gms_on_app_start, true, 2, 0), Flag(GmscoreRecovery__phonesky_recover_gmscore_target_versions, '', 4, 0), Flag(GooglePlayProtect__enable_blocking_executor_for_install_verification, true, 2, 0), Flag(GooglePlayProtect__enable_client_warnings_autoscan, true, 2, 0), Flag(GooglePlayProtect__enable_default_on_play_protect_consent_model, true, 2, 0), Flag(GooglePlayProtect__enable_gpp_disable_banned, true, 2, 0), Flag(GooglePlayProtect__enable_gpp_installer_warnings_o_plus, false, 
12-29 18:15:16.462  2384  3035 D GetConfigurationSnapsho: e, 'CgEB', 5, 0), Flag(InstantCart__enable_in_store_prefetch_phonesky_backend, 'CgVCT09LUwoIUExBWVBBU1M', 5, 0), Flag(InstantCart__enable_new_cache_key_in_acquire_cache, true, 2, 0), Flag(InstantCart__enable_prefetch_for_yt_product_dummy, false, 2, 0), Flag(IntegrityService__add_caller_package_name_to_dg_extras, true, 2, 0), Flag(IntegrityService__app_access_risk_other_apps_capturing_signals, 'CgUEQxMPFQ', 5, 0), Flag(IntegrityService__app_access_risk_other_apps_controlling_signals, 'CgEI', 5, 0), Flag(IntegrityService__app_access_risk_play_or_system_apps_capturing_signals, 'CgUDBRIOFA', 5, 0), Flag(IntegrityService__app_access_risk_play_or_system_apps_controlling_signals, 'CgEH', 5, 0), Flag(IntegrityService__disable_package_controller, true, 2, 0), Flag(IntegrityService__droidguard_flow_name, 'pia_attest', 4, 0), Flag(IntegrityService__integrity_pgs_call_timeout_seconds, 300, 1, 0), Flag(IntegrityService__is_enabled, true, 2, 0), Flag(IntegrityService__nonce_max_length_bytes, 500, 1, 0), Flag(IntegrityService__nonce_min_length_bytes, 16, 1, 0), Flag(IntegrityService__other_apps_overlay_signals, 'CgEE', 5, 0), Flag(IntegrityService__package_controller, '+com.dynamic.integrity,com.dynamic.integrity.unity,com.dynamic.integrity.nativeapi,com.android.vending,com.gameinsight.gobandroid,com.googlenct.sample.nativegamepad,com.paytmmoney,com.truecaller,com.truecaller.debug,net.wooga.junes_journey_hidden_object_mystery_game', 4, 0), Flag(IntegrityService__play_or_system_apps_overlay_signals, 'CgED', 5, 0), Flag(IntegrityService__remediable_error_codes_exclusion_list, '', 5, 0), Flag(InternalSharing__enable_fix_account_selection_for_installed_internally_shared_apps, true, 2, 0), Flag(InternalSharing__enable_internal_sharing_link_in_resolved_link, true, 2, 0), Flag(InternalSharing__lowest_supported_sdk_version, 16, 1, 0), Flag(InternalSharing__show_warning_module_in_details_page, false, 2, 0), Flag(Ipc__enable_grpc_instant_app_upgrade_to_install, true, 2, 0), Flag(KidSeekingSearch__enable_escape_hatch, false, 2, 0), Flag(KidsAlleyOop__enable_app_available_if_owned, false, 2, 0), Flag(KidsAlleyOop__enable_description_module_details, true, 2, 0), Flag(KidsAlleyOop__enable_flag_item, false, 2, 0), Flag(KidsAlleyOop__enable_secondary_action_menu, true, 2, 0), Flag(KidsAlleyOop__unblockable_packages_whitelist, 'CiFjb20uZ29vZ2xlLmFuZHJvaWQuYXBwcy5raWRzLmhvbWUKJ2NvbS5nb29nbGUuYW5kcm9pZC5nb29nbGVxdWlja3NlYXJjaGJveA', 5, 0), Flag(KidsInfoPage__enable_header_extra_wide_image, false, 2, 0), Flag(KillSwitches__killswitch_clear_fragment_transaction_fade, true, 2, 0), Flag(KoreanAgeVerification__enable_skip_client_document_maturity_check_for_bottom_sheet, true, 2, 0), Flag(LandscapeBuyFlow__enable_launching_instrument_manager_in_full_screen_for_all_flows, false, 2, 0), Flag(LandscapeBuyFlow__enable_launching_instrument_manager_in_full_screen_for_fopless_user, false, 2, 0), Flag(LandscapeBuyFlow__enable_launching_instrument_manager_in_full_screen_for_in_app_purchase, false, 2, 0), Flag(LandscapeBuyFlow__landscape_buy_flow_test_codes, 'CgKtWA', 5, 0), Flag(LanguageSwitcher__enable_ulp_data_fetch, false, 2, 0), Flag(LanguageSwitcher__ulp_testing_override, '', 5, 0), Flag(LargeDownloadWarning__large_download_size_threshold_bytes, 157312000, 1, 0), Flag(LatencySequencerRedesign__custom_dimens_enabled_features, 'CgMEBQY', 5, 0), Flag(LatencySequencerRedesign__disable_use_first_event_page_sub_type_killswitch, false, 2, 0), Flag(LatencySequencerRedesign__disable_use_first_event_page_type_killswitch, false, 2, 0), Flag(LazyPreInflation__enable_check_scroll_idle_state, false, 2, 0), Flag(LazyPreInflation__enable_inflation_on_async_ads_cluster_ready, true, 2, 0), Flag(LazyPreInflation__enable_lazy_pre_inflation_globally, false, 2, 0), Flag(LazyPreInflation__enable_limit_view_type, true, 2, 0), Flag(LazyPreInflation__enable_modulo_preinflation, true, 2, 0), Flag(LazyPreInflation__enabled_clusters, 'CgYBAgMEBQY', 5, 0), Flag(LazyPreInflation__first_data_change_delay_ms, 300
12-29 18:15:22.730  6138  6164 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6138
12-29 18:15:22.765   520   919 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:15:22.966   520  2017 I ActivityManager: Process com.supercell.brawlstars (pid 6138) has died: fg  TOP 
12-29 18:15:22.974   520  2017 W InputManager-JNI: Input channel object '4ca34de Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:15:23.432   520   557 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{b5875c7 u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 18:15:26.020  2384  2384 I Finsky  : [2] fic.c(21): APK integrity will be verified using [SHA-256] method
12-29 18:15:26.902  2384  2384 I Finsky  : [2] fic.c(21): APK integrity will be verified using [SHA-256] method
12-29 18:15:28.234  2384  2384 I Finsky  : [2] fic.c(21): APK integrity will be verified using [SHA-256] method
--- translation/abort lines (probe) ---
12-29 18:15:23.085   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 18:15:23.090   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fdb000 0x3f67c4000]
12-29 18:15:23.231   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f525d000 0x3f52e2000]
12-29 18:15:23.250   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 18:15:23.260   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f6fad000 0x3f7796000]
12-29 18:15:23.263   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f7796000 0x3f779d000]
12-29 18:15:23.413   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f779d000 0x3f7f86000]
12-29 18:15:23.421   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f86000 0x3f7f8d000]
12-29 18:15:23.422   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f57f2000 0x3f5fdb000]
12-29 18:15:23.428   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f8d000 0x3f7f94000]
12-29 18:15:23.431   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f94000 0x3f7f9b000]
12-29 18:15:23.459   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 18:15:23.466   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f779d000 0x3f7822000]
12-29 18:15:23.489   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fdb000 0x3f67c4000]
12-29 18:15:23.523   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f67c4000 0x3f6fad000]
12-29 18:15:23.589   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f5057000]
12-29 18:15:23.687   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f779d000 0x3f7822000]
12-29 18:15:23.697   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f9b000 0x3f7fde000]
12-29 18:15:23.733   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7822000 0x3f7865000]
12-29 18:15:23.782   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f5073000 0x3f50f8000]
12-29 18:15:23.855   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7865000 0x3f78a8000]
12-29 18:15:27.760   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 18:15:27.824  6480  6481 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:15:27.824  6480  6481 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 6138 (probe) ---
--------- beginning of main
12-29 18:15:11.617  6138  6138 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 18:15:11.727  6138  6138 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 18:15:12.581  6138  6138 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 18:15:12.587  6138  6138 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10148; state: ENABLED
12-29 18:15:12.630  6138  6138 W cell.brawlstar: Entry not found
12-29 18:15:12.630  6138  6138 W cell.brawlstar: Entry not found
12-29 18:15:12.630  6138  6138 W cell.brawlstar: Entry not found
12-29 18:15:12.630  6138  6138 W cell.brawlstar: Entry not found
12-29 18:15:22.730  6138  6164 E Report  : Exiting: 
12-29 18:15:22.730  6138  6164 E Report  : qo.G: !null
12-29 18:15:22.730  6138  6164 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 18:15:22.730  6138  6164 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 18:15:22.730  6138  6164 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 18:15:22.730  6138  6164 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:15:22.730  6138  6164 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6138
12-29 18:15:22.730  6138  6164 E AndroidRuntime: qo.G: !null
12-29 18:15:22.730  6138  6164 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:15:22.730  6138  6164 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:15:22.730  6138  6164 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:15:22.931  6138  6164 I Process : Sending signal. PID: 6138 SIG: 9
==> strategy filtered/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 18:15:29.475
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10149
        ApplicationExitInfo #0:
          timestamp=2026-12-29 18:15:51.632
          pid=6756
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
          rss=109MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 18:15:51.627  6756  6773 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:15:51.627  6756  6773 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6756
12-29 18:15:51.627  6756  6773 E AndroidRuntime: qo.G: !null
12-29 18:15:51.627  6756  6773 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:15:51.627  6756  6773 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:15:51.627  6756  6773 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:15:51.633   520   828 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:15:51.634   520  7160 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 18:15:51.635   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fdb000 0x3f64eb000]
12-29 18:15:51.650  6756  6773 I Process : Sending signal. PID: 6756 SIG: 9
12-29 18:15:51.650   520   565 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 18:15:51.651   520  6397 D HostConnection: createUnique: call
12-29 18:15:51.653   520  6397 D HostConnection: HostConnection::get() New Host Connection established 0x70c47e4825d0, tid 6397
12-29 18:15:51.656   520  6397 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 18:15:51.657   520  6397 W OpenGLRenderer: Failed to initialize 101010-2 format, error = EGL_SUCCESS
12-29 18:15:51.658   520  6397 D EGL_emulation: eglCreateContext: 0x70c47e4870d0: maj 3 min 0 rcv 3
12-29 18:15:51.658   520  6397 D EGL_emulation: eglMakeCurrent: 0x70c47e4870d0: ver 3 0 (tinfo 0x70c67f744100) (first time)
12-29 18:15:51.660   520   565 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 18:15:51.660   520   828 I ActivityManager: Process com.supercell.brawlstars (pid 6756) has died: fg  TOP 
--- brawlstars log tail (probe) ---
12-29 18:15:46.013  6791  6825 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__higher_rate_limit_packages
12-29 18:15:46.013  6791  6825 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__higher_rate_limit_threshold
12-29 18:15:46.013  6791  6825 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__lower_rate_limit_packages
12-29 18:15:46.013  6791  6825 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__lower_rate_limit_threshold
12-29 18:15:46.013  6791  6825 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__nonce_max_length_bytes
12-29 18:15:46.013  6791  6825 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__nonce_min_length_bytes
12-29 18:15:46.013  6791  6825 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__rate_limit_window_ms
12-29 18:15:46.013  6791  6825 D HeterodyneSyncer: updateFlag: com.google.android.finsky.regular, 83521960, 3, , IntegrityService__remediable_error_codes_exclusion_list
12-29 18:15:46.018  6791  6825 D HeterodyneSyncer: updateFlag: com.google.android.finsky.stable, 83521960, 0, , DownloadService__asset_module_service_group_by_session
12-29 18:15:46.028  6791  6825 D HeterodyneSyncer: updateFlag: com.google.android.finsky.stable, 83521960, 3, , GameDetailsPage__enable_premium_game_orientation_assets
12-29 18:15:51.627  6756  6773 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6756
12-29 18:15:51.633   520   828 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:15:51.660   520   828 I ActivityManager: Process com.supercell.brawlstars (pid 6756) has died: fg  TOP 
12-29 18:15:51.685   520   828 W InputManager-JNI: Input channel object '3eefc50 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:15:52.155   520   557 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{6529e38 u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 18:15:53.475  6791  7177 I Finsky  : [156] rz.run(11): Initialized AssetModuleDownloader.
--- translation/abort lines (probe) ---
12-29 18:15:51.875   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 18:15:51.888   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f57bb000 0x3f5fa4000]
12-29 18:15:51.915   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3fa077000 0x3fa860000]
12-29 18:15:51.928   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 18:15:51.963   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7ab5000 0x3f7b3a000]
12-29 18:15:52.059   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f9b000 0x3f7fa2000]
12-29 18:15:52.131   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 18:15:52.175   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f57bb000 0x3f5fa4000]
12-29 18:15:52.213   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 18:15:52.240   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3fa077000 0x3fa860000]
12-29 18:15:52.241   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3fa860000 0x3fb049000]
12-29 18:15:52.280   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f64eb000 0x3f6cd4000]
12-29 18:15:52.290   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fa2000 0x3f7fa9000]
12-29 18:15:52.321   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fa9000 0x3f7fb0000]
12-29 18:15:52.329   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fb0000 0x3f7fb7000]
12-29 18:15:52.342   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7bb1000 0x3f7c36000]
12-29 18:15:52.356   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7c36000 0x3f7c79000]
12-29 18:15:52.360   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7c79000 0x3f7cbc000]
12-29 18:15:52.407   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7cbc000 0x3f7d41000]
12-29 18:15:52.455   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7d41000 0x3f7dc6000]
12-29 18:15:52.470   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7dc6000 0x3f7e09000]
12-29 18:15:56.725   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 18:15:56.752  7192  7193 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:15:56.752  7192  7193 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 6756 (probe) ---
--------- beginning of main
12-29 18:15:40.773  6756  6756 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 18:15:40.815  6756  6756 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 18:15:41.540  6756  6756 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 18:15:41.554  6756  6756 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10149; state: ENABLED
12-29 18:15:41.596  6756  6756 W cell.brawlstar: Entry not found
12-29 18:15:41.596  6756  6756 W cell.brawlstar: Entry not found
12-29 18:15:41.596  6756  6756 W cell.brawlstar: Entry not found
12-29 18:15:41.597  6756  6756 W cell.brawlstar: Entry not found
12-29 18:15:51.627  6756  6773 E Report  : Exiting: 
12-29 18:15:51.627  6756  6773 E Report  : qo.G: !null
12-29 18:15:51.627  6756  6773 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 18:15:51.627  6756  6773 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 18:15:51.627  6756  6773 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 18:15:51.627  6756  6773 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:15:51.627  6756  6773 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6756
12-29 18:15:51.627  6756  6773 E AndroidRuntime: qo.G: !null
12-29 18:15:51.627  6756  6773 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:15:51.627  6756  6773 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:15:51.627  6756  6773 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:15:51.650  6756  6773 I Process : Sending signal. PID: 6756 SIG: 9
==> strategy filtered/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack installer=1 files=4
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 18:15:57.407
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10150
        ApplicationExitInfo #0:
          timestamp=2026-12-29 18:16:16.110
          pid=7537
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
          rss=109MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 18:16:16.109  7537  7554 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:16:16.109  7537  7554 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7537
12-29 18:16:16.109  7537  7554 E AndroidRuntime: qo.G: !null
12-29 18:16:16.109  7537  7554 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:16:16.109  7537  7554 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:16:16.109  7537  7554 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:16:16.110   520   552 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:16:16.112   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f75b9000 0x3f7ac9000]
12-29 18:16:16.123  7783  7819 I Finsky:quick_launch: [63] [Counters Flush] Successfully flushed counter events
12-29 18:16:16.125   520  7875 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 18:16:16.126  7537  7554 I Process : Sending signal. PID: 7537 SIG: 9
12-29 18:16:16.127   520   565 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 18:16:16.127   520   565 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 18:16:16.139   520   552 I ActivityManager: Process com.supercell.brawlstars (pid 7537) has died: fg  TOP 
12-29 18:16:16.146   520   552 W InputManager-JNI: Input channel object '252843f Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:16:16.146   520   567 I libprocessgroup: Successfully killed process cgroup uid 10150 pid 7537 in 0ms
12-29 18:16:16.147   390   390 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 18:16:16.152   338   338 I Zygote  : Process 7537 exited due to signal 9 (Killed)
12-29 18:16:16.169   520   552 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=15 attached=false
--- brawlstars log tail (probe) ---
12-29 18:16:15.571  7566  7842 I PlayCore: UID: [10103]  PID: [7566] StandardIntegrity : linkToDeath
12-29 18:16:16.109  7537  7554 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7537
12-29 18:16:16.110   520   552 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:16:16.139   520   552 I ActivityManager: Process com.supercell.brawlstars (pid 7537) has died: fg  TOP 
12-29 18:16:16.146   520   552 W InputManager-JNI: Input channel object '252843f Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:16:16.612   520   557 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{dd8cd12 u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 18:16:17.179  7566  7665 I Finsky  : [90] Running asset module service cleaner
12-29 18:16:18.218  7566  7637 I PlayCore: UID: [10103]  PID: [7566] OnWarmUpIntegrityTokenCallback : onWarmUpExpressIntegrityToken
12-29 18:16:18.218  7566  7842 I PlayCore: UID: [10103]  PID: [7566] StandardIntegrity : Unbind from service.
12-29 18:16:18.219  7566  7621 I PlayCore: UID: [10103]  PID: [7566] StandardIntegrity : requestExpressIntegrityToken(6857658301478364327)
12-29 18:16:18.220  7566  7842 I PlayCore: UID: [10103]  PID: [7566] StandardIntegrity : Initiate binding to the service.
12-29 18:16:18.222  7566  7566 I PlayCore: UID: [10103]  PID: [7566] StandardIntegrity : ServiceConnectionImpl.onServiceConnected(ComponentInfo{com.android.vending/com.google.android.finsky.expressintegrityservice.ExpressIntegrityService})
12-29 18:16:18.222  7566  7842 I PlayCore: UID: [10103]  PID: [7566] StandardIntegrity : linkToDeath
12-29 18:16:18.226  7566  7623 I PlayCore: UID: [10103]  PID: [7566] OnRequestIntegrityTokenCallback : onRequestExpressIntegrityToken
12-29 18:16:18.227  7566  7842 I PlayCore: UID: [10103]  PID: [7566] StandardIntegrity : Unbind from service.
12-29 18:16:19.315  7566  7635 I Finsky  : [60] Running play integrity cleaner.
--- translation/abort lines (probe) ---
12-29 18:16:16.213   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 18:16:16.221   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f57bb000 0x3f5fa4000]
12-29 18:16:16.224   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 18:16:16.260   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f6cd4000 0x3f74bd000]
12-29 18:16:16.339   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 18:16:16.378   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f6cd4000 0x3f74bd000]
12-29 18:16:16.451   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f74bd000 0x3f7542000]
12-29 18:16:16.486   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f57bb000 0x3f5fa4000]
12-29 18:16:16.537   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f83000 0x3f7f8a000]
12-29 18:16:16.697   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f64eb000 0x3f6cd4000]
12-29 18:16:16.747   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 18:16:16.797   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f64eb000 0x3f6cd4000]
12-29 18:16:16.839   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 18:16:16.857   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f8a000 0x3f7f91000]
12-29 18:16:16.865   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f91000 0x3f7f98000]
12-29 18:16:16.874   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7dc6000 0x3f7dcd000]
12-29 18:16:16.896   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7ac9000 0x3f7b4e000]
12-29 18:16:16.918   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7b4e000 0x3f7b91000]
12-29 18:16:16.954   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f0c000 0x3f7f4f000]
12-29 18:16:17.089   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7b91000 0x3f7c16000]
12-29 18:16:17.096   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7c16000 0x3f7c59000]
12-29 18:16:21.360   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 18:16:21.410  8014  8016 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:16:21.410  8014  8016 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 7537 (probe) ---
--------- beginning of main
12-29 18:16:05.346  7537  7537 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 18:16:05.477  7537  7537 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 18:16:06.045  7537  7537 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 18:16:06.063  7537  7537 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10150; state: ENABLED
12-29 18:16:06.104  7537  7537 W cell.brawlstar: Entry not found
12-29 18:16:06.104  7537  7537 W cell.brawlstar: Entry not found
12-29 18:16:06.105  7537  7537 W cell.brawlstar: Entry not found
12-29 18:16:16.109  7537  7554 E Report  : Exiting: 
12-29 18:16:16.109  7537  7554 E Report  : qo.G: !null
12-29 18:16:16.109  7537  7554 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 18:16:16.109  7537  7554 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 18:16:16.109  7537  7554 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 18:16:16.109  7537  7554 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:16:16.109  7537  7554 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7537
12-29 18:16:16.109  7537  7554 E AndroidRuntime: qo.G: !null
12-29 18:16:16.109  7537  7554 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:16:16.109  7537  7554 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:16:16.109  7537  7554 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:16:16.126  7537  7554 I Process : Sending signal. PID: 7537 SIG: 9
==> strategy nopack/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack installer=0 files=4
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 18:16:22.706
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10151
        ApplicationExitInfo #0:
          timestamp=2026-12-29 18:16:46.327
          pid=8368
          realUid=10151
          packageUid=10151
          definingUid=10151
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=32MB
          rss=92MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 18:16:46.312  8368  8385 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:16:46.312  8368  8385 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8368
12-29 18:16:46.312  8368  8385 E AndroidRuntime: qo.G: !null
12-29 18:16:46.312  8368  8385 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:16:46.312  8368  8385 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:16:46.312  8368  8385 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:16:46.312  7566  7566 I Finsky  : [2] aqia - Received: android.intent.action.PACKAGE_ADDED, [5RgnIEJQaOQbqneqo2SF47BEgT9fG5svDK6hS_daqhI]
12-29 18:16:46.314  7566  7629 I Finsky  : [54] WM::SCH: Logging work initialize for 12-1
12-29 18:16:46.318  8484  8484 W droid.apps.doc: Unexpected CPU variant for X86 using defaults: x86_64
12-29 18:16:46.318  8461  8461 W gle.android.gm: JIT profile information will not be recorded: profile file does not exist.
12-29 18:16:46.318  8461  8461 W gle.android.gm: JIT profile information will not be recorded: profile file does not exist.
12-29 18:16:46.320  8461  8461 W gle.android.gm: Unknown chunk type '200'.
12-29 18:16:46.321  8484  8484 E droid.apps.doc: Not starting debugger since process cannot load the jdwp agent.
12-29 18:16:46.321  8461  8461 W gle.android.gm: Unknown chunk type '200'.
12-29 18:16:46.321  8461  8461 W gle.android.gm: Unknown chunk type '200'.
12-29 18:16:46.322  8461  8461 V GraphicsEnvironment: ANGLE Developer option for 'com.google.android.gms' set to: 'default'
12-29 18:16:46.322  8461  8461 V GraphicsEnvironment: Neither updatable production driver nor prerelease driver is supported.
12-29 18:16:46.322  8461  8461 D NetworkSecurityConfig: Using Network Security Config from resource network_security_config debugBuild: false
12-29 18:16:46.325  8461  8461 D NetworkSecurityConfig: Using Network Security Config from resource network_security_config debugBuild: false
--- brawlstars log tail (probe) ---
12-29 18:16:35.070   520  2018 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 18:16:35.214   520   566 I ActivityManager: Start proc 8368:com.supercell.brawlstars/u0a151 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 18:16:36.962  8387  8387 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 8387 (cell.brawlstars), pid 8387 (cell.brawlstars)
12-29 18:16:37.407  8390  8390 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:16:37.407  8390  8390 F DEBUG   : pid: 8387, tid: 8387, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:16:40.056   520   588 I PackageManager: Integrity check passed for file:///data/app/vmdl297707378.tmp
12-29 18:16:46.312  8368  8385 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8368
12-29 18:16:46.331   520   907 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:16:46.362  7566  7665 I Finsky  : [90] Asset module broadcast after update successful for package com.google.android.gms.
12-29 18:16:46.526   520  2017 I ActivityManager: Process com.supercell.brawlstars (pid 8368) has died: fg  TOP 
12-29 18:16:46.547   520   907 W InputManager-JNI: Input channel object '76113c5 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:16:46.835   520   557 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{a80a537 u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 18:16:47.802  8461  8656 W ConfigFileUtils: Failed to read asset ChimeraModuleSetList.pb: java.io.FileNotFoundException: ChimeraModuleSetList.pb
--- translation/abort lines (probe) ---
12-29 18:16:46.978   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fb4000 0x3f7fbb000]
12-29 18:16:47.028   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 18:16:47.059   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f6c9d000 0x3f7486000]
12-29 18:16:47.088   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fbb000 0x3f7fc2000]
12-29 18:16:47.097   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fc2000 0x3f7fc9000]
12-29 18:16:47.105   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fc9000 0x3f7fd0000]
12-29 18:16:47.133   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7486000 0x3f750b000]
12-29 18:16:47.152   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7c16000 0x3f7c59000]
12-29 18:16:47.158   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7ec9000 0x3f7f0c000]
12-29 18:16:47.193   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7486000 0x3f750b000]
12-29 18:16:47.260   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f750b000 0x3f7590000]
12-29 18:16:47.290   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f0c000 0x3f7f4f000]
12-29 18:16:48.128  8481  8678 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:16:48.129  8481  8678 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
12-29 18:16:48.181   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 18:16:48.192   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f57bb000 0x3f5fa4000]
12-29 18:16:48.194   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fa4000 0x3f678d000]
12-29 18:16:48.913  8796  8796 W android.vendin: Entry not found
12-29 18:16:48.913  8796  8796 W android.vendin: Entry not found
12-29 18:16:48.913  8796  8796 W android.vendin: Entry not found
12-29 18:16:48.913  8796  8796 W android.vendin: Entry not found
12-29 18:16:51.542   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3fa077000 0x3fa860000]
12-29 18:16:51.642  9245  9247 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:16:51.642  9245  9247 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 8368 (probe) ---
--------- beginning of main
12-29 18:16:35.247  8368  8368 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 18:16:35.325  8368  8368 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 18:16:36.219  8368  8368 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 18:16:36.241  8368  8368 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10151; state: ENABLED
12-29 18:16:36.295  8368  8368 W cell.brawlstar: Entry not found
12-29 18:16:36.296  8368  8368 W cell.brawlstar: Entry not found
12-29 18:16:36.296  8368  8368 W cell.brawlstar: Entry not found
12-29 18:16:46.312  8368  8385 E Report  : Exiting: 
12-29 18:16:46.312  8368  8385 E Report  : qo.G: !null
12-29 18:16:46.312  8368  8385 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 18:16:46.312  8368  8385 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 18:16:46.312  8368  8385 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 18:16:46.312  8368  8385 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:16:46.312  8368  8385 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8368
12-29 18:16:46.312  8368  8385 E AndroidRuntime: qo.G: !null
12-29 18:16:46.312  8368  8385 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:16:46.312  8368  8385 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:16:46.312  8368  8385 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:16:46.414  8368  8385 I Process : Sending signal. PID: 8368 SIG: 9
==> strategy nopack/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full installer=1 files=5
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 18:16:52.884
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10152
        ApplicationExitInfo #0:
          timestamp=2026-12-29 18:17:17.573
          pid=9641
          realUid=10152
          packageUid=10152
          definingUid=10152
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=30MB
          rss=92MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 18:17:17.571  9641  9661 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:17:17.571  9641  9661 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9641
12-29 18:17:17.571  9641  9661 E AndroidRuntime: qo.G: !null
12-29 18:17:17.571  9641  9661 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:17:17.571  9641  9661 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:17:17.571  9641  9661 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:17:17.573   520   828 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:17:17.574   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f6f76000 0x3f7486000]
12-29 18:17:17.575   520  9766 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 18:17:17.584   520   565 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 18:17:17.585  9641  9661 I Process : Sending signal. PID: 9641 SIG: 9
12-29 18:17:17.589   520  6397 D HostConnection: createUnique: call
12-29 18:17:17.589   520  6397 D HostConnection: HostConnection::get() New Host Connection established 0x70c47e4d5f10, tid 6397
12-29 18:17:17.592   520  6397 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 18:17:17.594  8461  9768 I DropBoxUtil: (REDACTED) Reading dropbox entry with tag %s and timestamp %d
12-29 18:17:17.599   520  6397 W OpenGLRenderer: Failed to initialize 101010-2 format, error = EGL_SUCCESS
12-29 18:17:17.604   520  6397 D EGL_emulation: eglCreateContext: 0x70c47e4c4750: maj 3 min 0 rcv 3
12-29 18:17:17.607   520   828 I ActivityManager: Process com.supercell.brawlstars (pid 9641) has died: fg  TOP 
12-29 18:17:17.608   520   567 I libprocessgroup: Successfully killed process cgroup uid 10152 pid 9641 in 0ms
--- brawlstars log tail (probe) ---
12-29 18:17:06.262   520  1290 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 18:17:06.325   520   566 I ActivityManager: Start proc 9641:com.supercell.brawlstars/u0a152 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 18:17:07.963  9663  9663 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 9663 (cell.brawlstars), pid 9663 (cell.brawlstars)
12-29 18:17:08.057  9666  9666 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:17:08.057  9666  9666 F DEBUG   : pid: 9663, tid: 9663, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:17:17.571  9641  9661 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9641
12-29 18:17:17.573   520   828 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:17:17.607   520   828 I ActivityManager: Process com.supercell.brawlstars (pid 9641) has died: fg  TOP 
12-29 18:17:17.613   520   828 W InputManager-JNI: Input channel object 'e4aa55a Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:17:18.075   520   557 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{350513 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 18:17:17.735   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 18:17:17.742   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 18:17:17.782   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f57bb000 0x3f5fa4000]
12-29 18:17:17.794   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 18:17:17.840   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 18:17:17.864   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 18:17:17.876   354   354 D goldfish-address-space: claimShared: Ask to claim region [0x3f7dda000 0x3f7e5f000]
12-29 18:17:17.879   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 18:17:17.911   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f57bb000 0x3f5fa4000]
12-29 18:17:17.914   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fec000 0x3f7ff3000]
12-29 18:17:17.968   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fa4000 0x3f678d000]
12-29 18:17:18.010   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f678d000 0x3f6f76000]
12-29 18:17:18.052   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f7ff3000 0x3f7ffa000]
12-29 18:17:18.069   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f4d000 0x3f7f54000]
12-29 18:17:18.072   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f54000 0x3f7f5b000]
12-29 18:17:18.091   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f7486000 0x3f750b000]
12-29 18:17:18.109   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f5b000 0x3f7f9e000]
12-29 18:17:18.138   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f7ed6000 0x3f7f19000]
12-29 18:17:18.205   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f7d55000 0x3f7d98000]
12-29 18:17:18.216   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f7486000 0x3f750b000]
12-29 18:17:18.270   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f750b000 0x3f7590000]
12-29 18:17:22.661   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 18:17:22.694  9785  9786 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:17:22.694  9785  9786 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 9641 (probe) ---
--------- beginning of main
12-29 18:17:06.346  9641  9641 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 18:17:06.441  9641  9641 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 18:17:07.465  9641  9641 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 18:17:07.499  9641  9641 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10152; state: ENABLED
12-29 18:17:07.562  9641  9641 W cell.brawlstar: Entry not found
12-29 18:17:07.562  9641  9641 W cell.brawlstar: Entry not found
12-29 18:17:07.562  9641  9641 W cell.brawlstar: Entry not found
12-29 18:17:07.563  9641  9641 W cell.brawlstar: Entry not found
12-29 18:17:17.571  9641  9661 E Report  : Exiting: 
12-29 18:17:17.571  9641  9661 E Report  : qo.G: !null
12-29 18:17:17.571  9641  9661 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 18:17:17.571  9641  9661 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 18:17:17.571  9641  9661 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 18:17:17.571  9641  9661 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:17:17.571  9641  9661 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9641
12-29 18:17:17.571  9641  9661 E AndroidRuntime: qo.G: !null
12-29 18:17:17.571  9641  9661 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:17:17.571  9641  9661 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:17:17.571  9641  9661 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:17:17.585  9641  9661 I Process : Sending signal. PID: 9641 SIG: 9
==> strategy full/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 18:17:23.327
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10153
        ApplicationExitInfo #0:
          timestamp=2026-12-29 18:17:44.860
          pid=9964
          realUid=10153
          packageUid=10153
          definingUid=10153
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=30MB
          rss=92MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 18:17:44.860  9964  9981 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:17:44.860  9964  9981 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9964
12-29 18:17:44.860  9964  9981 E AndroidRuntime: qo.G: !null
12-29 18:17:44.860  9964  9981 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:17:44.860  9964  9981 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:17:44.860  9964  9981 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:17:44.861   520  9990 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 18:17:44.861   520   919 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:17:44.862   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f7711000 0x3f7c21000]
12-29 18:17:44.874   520   565 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 18:17:44.875  9964  9981 I Process : Sending signal. PID: 9964 SIG: 9
12-29 18:17:44.900   520   828 I ActivityManager: Process com.supercell.brawlstars (pid 9964) has died: fg  TOP 
12-29 18:17:44.900   520   567 I libprocessgroup: Successfully killed process cgroup uid 10153 pid 9964 in 0ms
12-29 18:17:44.901  8461  9993 I DropBoxUtil: (REDACTED) Reading dropbox entry with tag %s and timestamp %d
12-29 18:17:44.906   520   828 W InputManager-JNI: Input channel object '9fa6d27 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:17:44.912   338   338 I Zygote  : Process 9964 exited due to signal 9 (Killed)
12-29 18:17:44.914   390   390 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 18:17:44.921   520   828 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=18 attached=false
12-29 18:17:44.921   520   828 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=18 attached=false
--- brawlstars log tail (probe) ---
12-29 18:17:34.093   520   838 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 18:17:34.128   520   566 I ActivityManager: Start proc 9964:com.supercell.brawlstars/u0a153 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 18:17:35.263  9983  9983 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 9983 (cell.brawlstars), pid 9983 (cell.brawlstars)
12-29 18:17:35.370  9986  9986 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:17:35.370  9986  9986 F DEBUG   : pid: 9983, tid: 9983, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:17:44.860  9964  9981 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9964
12-29 18:17:44.861   520   919 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:17:44.900   520   828 I ActivityManager: Process com.supercell.brawlstars (pid 9964) has died: fg  TOP 
12-29 18:17:44.906   520   828 W InputManager-JNI: Input channel object '9fa6d27 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:17:45.362   520   557 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{aeec72f u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 18:17:44.953   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 18:17:44.954   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3fa077000 0x3fa860000]
12-29 18:17:44.958   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fa4000 0x3f678d000]
12-29 18:17:44.973   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f678d000 0x3f6f76000]
12-29 18:17:44.999   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 18:17:45.012   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f7486000 0x3f750b000]
12-29 18:17:45.019   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fba000 0x3f7fc1000]
12-29 18:17:45.054   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f678d000 0x3f6f76000]
12-29 18:17:45.127   354   421 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 18:17:45.165   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f57bb000 0x3f5fa4000]
12-29 18:17:45.213   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 18:17:45.218   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fc1000 0x3f7fc8000]
12-29 18:17:45.293   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fc8000 0x3f7fcf000]
12-29 18:17:45.295   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3fa077000 0x3fa860000]
12-29 18:17:45.307   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fcf000 0x3f7fd6000]
12-29 18:17:45.340   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 18:17:45.413   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f768c000 0x3f7711000]
12-29 18:17:45.448   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f5b000 0x3f7f9e000]
12-29 18:17:45.459   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f7ed6000 0x3f7f19000]
12-29 18:17:45.500   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f750b000 0x3f7590000]
12-29 18:17:45.578   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f7c21000 0x3f7c64000]
12-29 18:17:49.896   354   392 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 18:17:49.923 10005 10006 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:17:49.923 10005 10006 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 9964 (probe) ---
--------- beginning of main
12-29 18:17:34.158  9964  9964 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 18:17:34.245  9964  9964 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 18:17:34.721  9964  9964 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 18:17:34.808  9964  9964 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10153; state: ENABLED
12-29 18:17:34.840  9964  9964 W cell.brawlstar: Entry not found
12-29 18:17:34.840  9964  9964 W cell.brawlstar: Entry not found
12-29 18:17:34.840  9964  9964 W cell.brawlstar: Entry not found
12-29 18:17:34.841  9964  9964 W cell.brawlstar: Entry not found
12-29 18:17:44.859  9964  9981 E Report  : Exiting: 
12-29 18:17:44.859  9964  9981 E Report  : qo.G: !null
12-29 18:17:44.859  9964  9981 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 18:17:44.859  9964  9981 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 18:17:44.859  9964  9981 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 18:17:44.860  9964  9981 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:17:44.860  9964  9981 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9964
12-29 18:17:44.860  9964  9981 E AndroidRuntime: qo.G: !null
12-29 18:17:44.860  9964  9981 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:17:44.860  9964  9981 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:17:44.860  9964  9981 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:17:44.875  9964  9981 I Process : Sending signal. PID: 9964 SIG: 9
==> game install strategy used: none
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
game version:     versionName=56.250
game paths: package:/data/app/~~Fg97Gh9b3PO5btj59c9bPA==/com.supercell.brawlstars-js_zbhtw5vf7srdKfQTtNg==/base.apk package:/data/app/~~Fg97Gh9b3PO5btj59c9bPA==/com.supercell.brawlstars-js_zbhtw5vf7srdKfQTtNg==/split_config.arm64_v8a.apk package:/data/app/~~Fg97Gh9b3PO5btj59c9bPA==/com.supercell.brawlstars-js_zbhtw5vf7srdKfQTtNg==/split_config.en.apk package:/data/app/~~Fg97Gh9b3PO5btj59c9bPA==/com.supercell.brawlstars-js_zbhtw5vf7srdKfQTtNg==/split_config.mdpi.apk package:/data/app/~~Fg97Gh9b3PO5btj59c9bPA==/com.supercell.brawlstars-js_zbhtw5vf7srdKfQTtNg==/split_googleplay_asset_pack.apk 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)

---
## Run 52662594135 (Linux/X64) — 2026-12-30T02:39:50Z — sha 3ec3ece
GAME_TEST_SCRIPT v6 (bounded adb/boot waits only - no unbounded wait-for-device) host_date=2026-12-30T02:36:25Z
==> waiting for boot_completed (up to 600s, bounded polling)...
sys.boot_completed=1
==> device: sdk_gphone64_x86_64 Android 12 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so screen=1080x1920
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=12.0
==> spoofing emulator identity via build.prop rewrite + reboot
--- indicator props (before) ---
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4202496]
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
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.build.id]: [SE1A.211212.001.B1]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.audio.primary]: [goldfish]
[ro.hardware.egl]: [emulation]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emulator64_x86_64_arm64]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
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
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4202496]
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
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.build.id]: [SE1A.211212.001.B1]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.audio.primary]: [goldfish]
[ro.hardware.egl]: [emulation]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emulator64_x86_64_arm64]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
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
==> strategy dir=game-apks-x64 mode=filtered installer=1 files=5
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1969-12-31 16:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10148
        ApplicationExitInfo #0:
          timestamp=2026-12-29 18:37:20.084
          pid=6295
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
12-29 18:37:20.078  6295  6313 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:37:20.078  6295  6313 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6295
12-29 18:37:20.078  6295  6313 E AndroidRuntime: qo.G: !null
12-29 18:37:20.078  6295  6313 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:37:20.078  6295  6313 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:37:20.078  6295  6313 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:37:20.080   523  6525 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 18:37:20.081   523   568 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 18:37:20.081   523   568 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 18:37:20.092   523  2298 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:37:20.095   419   433 D PermissionCache: checking android.permission.READ_FRAME_BUFFER for uid=1000 => granted (104 us)
12-29 18:37:20.096   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fa8d8000 0x3fade8000]
12-29 18:37:20.163  6295  6313 I Process : Sending signal. PID: 6295 SIG: 9
12-29 18:37:20.178   523  6526 D HostConnection: createUnique: call
12-29 18:37:20.182   523  6526 D HostConnection: HostConnection::get() New Host Connection established 0x783e3714ce90, tid 6526
12-29 18:37:20.182   523   836 I ActivityManager: Process com.supercell.brawlstars (pid 6295) has died: fg  TOP 
12-29 18:37:20.183   344   344 I Zygote  : Process 6295 exited due to signal 9 (Killed)
12-29 18:37:20.184   523   836 W InputManager-JNI: Input channel object 'd935b2d Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:37:20.191   523  6526 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
--- brawlstars log tail (probe) ---
12-29 18:37:08.756   523   569 I ActivityManager: Start proc 6295:com.supercell.brawlstars/u0a148 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 18:37:10.894  6316  6316 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 6316 (cell.brawlstars), pid 6316 (cell.brawlstars)
12-29 18:37:11.470  6319  6319 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:37:11.470  6319  6319 F DEBUG   : pid: 6316, tid: 6316, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:37:12.939  2429  2429 I Finsky  : [2] fic.c(21): APK integrity will be verified using [SHA-256] method
12-29 18:37:14.141  2429  2429 I Finsky  : [2] fic.c(21): APK integrity will be verified using [SHA-256] method
12-29 18:37:15.251  2429  2429 I Finsky  : [2] fic.c(21): APK integrity will be verified using [SHA-256] method
12-29 18:37:15.358   523   590 I PackageManager: Integrity check passed for file:///data/app/vmdl2076811819.tmp
12-29 18:37:16.417  2429  4172 I Finsky  : [113] ggp.a(10): Cancelled 0 ongoing asset module downloads for package com.google.android.apps.restore due to a concurrent app update.
12-29 18:37:16.473  2429  4172 I Finsky  : [113] ggp.a(14): Asset module broadcast after update successful for package com.google.android.apps.restore. 0 sessions broadcast.
12-29 18:37:20.078  6295  6313 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6295
12-29 18:37:20.092   523  2298 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:37:20.182   523   836 I ActivityManager: Process com.supercell.brawlstars (pid 6295) has died: fg  TOP 
12-29 18:37:20.184   523   836 W InputManager-JNI: Input channel object 'd935b2d Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:37:20.799   523   560 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{8def20a u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 18:37:24.768   523   590 I PackageManager: Integrity check passed for file:///data/app/vmdl2073070676.tmp
--- translation/abort lines (probe) ---
12-29 18:37:20.349   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f87e9000 0x3f8fd2000]
12-29 18:37:20.361   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fd2000 0x3f97bb000]
12-29 18:37:20.493   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fbcf0000 0x3fbd75000]
12-29 18:37:20.509   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f9906000 0x3fa0ef000]
12-29 18:37:20.551   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f8000000 0x3f87e9000]
12-29 18:37:20.603   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd75000 0x3fbd7c000]
12-29 18:37:20.629   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f87e9000 0x3f8fd2000]
12-29 18:37:20.705   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fd2000 0x3f97bb000]
12-29 18:37:20.759   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fd2000 0x3f97bb000]
12-29 18:37:20.794   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd7c000 0x3fbd83000]
12-29 18:37:20.803   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fa0ef000 0x3fa8d8000]
12-29 18:37:20.819   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd83000 0x3fbd8a000]
12-29 18:37:20.825   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f9906000 0x3fa0ef000]
12-29 18:37:20.852   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd8a000 0x3fbd91000]
12-29 18:37:20.891   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd91000 0x3fbe16000]
12-29 18:37:20.915   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe16000 0x3fbe59000]
12-29 18:37:20.929   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe59000 0x3fbe9c000]
12-29 18:37:20.968   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3fba65000 0x3fbaea000]
12-29 18:37:20.989   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd91000 0x3fbe16000]
12-29 18:37:21.048   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe9c000 0x3fbedf000]
12-29 18:37:24.189   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3fbedf000 0x3fbef5000]
12-29 18:37:25.117   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3fade8000 0x3fb5d1000]
12-29 18:37:25.173  6583  6584 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:37:25.173  6583  6584 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 6295 (probe) ---
--------- beginning of main
12-29 18:37:08.773  6295  6295 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 18:37:08.850  6295  6295 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 18:37:09.731  6295  6295 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 18:37:09.913  6295  6295 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10148; state: ENABLED
12-29 18:37:10.055  6295  6295 W cell.brawlstar: Entry not found
12-29 18:37:10.056  6295  6295 W cell.brawlstar: Entry not found
12-29 18:37:10.056  6295  6295 W cell.brawlstar: Entry not found
12-29 18:37:10.063  6295  6295 W cell.brawlstar: Entry not found
12-29 18:37:20.078  6295  6313 E Report  : Exiting: 
12-29 18:37:20.078  6295  6313 E Report  : qo.G: !null
12-29 18:37:20.078  6295  6313 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 18:37:20.078  6295  6313 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 18:37:20.078  6295  6313 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 18:37:20.078  6295  6313 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:37:20.078  6295  6313 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6295
12-29 18:37:20.078  6295  6313 E AndroidRuntime: qo.G: !null
12-29 18:37:20.078  6295  6313 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:37:20.078  6295  6313 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:37:20.078  6295  6313 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:37:20.163  6295  6313 I Process : Sending signal. PID: 6295 SIG: 9
==> strategy filtered/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 18:37:26.529
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10149
        ApplicationExitInfo #0:
          timestamp=2026-12-29 18:37:53.921
          pid=7425
          realUid=10149
          packageUid=10149
          definingUid=10149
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
12-29 18:37:53.916  7425  7444 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:37:53.916  7425  7444 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7425
12-29 18:37:53.916  7425  7444 E AndroidRuntime: qo.G: !null
12-29 18:37:53.916  7425  7444 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:37:53.916  7425  7444 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:37:53.916  7425  7444 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:37:53.922   523   704 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:37:53.924   523  7968 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 18:37:53.925   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f9906000 0x3f9e16000]
12-29 18:37:53.952   523   568 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 18:37:53.952   523   568 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 18:37:53.965  7425  7444 I Process : Sending signal. PID: 7425 SIG: 9
12-29 18:37:53.990   419   419 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 18:37:53.991   523  6526 D HostConnection: createUnique: call
12-29 18:37:54.005   523  6526 D HostConnection: HostConnection::get() New Host Connection established 0x783e37168790, tid 6526
12-29 18:37:54.007   523  1127 I ActivityManager: Process com.supercell.brawlstars (pid 7425) has died: fg  TOP 
12-29 18:37:54.010   523  1127 W InputManager-JNI: Input channel object '9b2743e Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:37:54.011   523   570 I libprocessgroup: Successfully killed process cgroup uid 10149 pid 7425 in 0ms
12-29 18:37:54.016   344   344 I Zygote  : Process 7425 exited due to signal 9 (Killed)
--- brawlstars log tail (probe) ---
12-29 18:37:54.010   523  1127 W InputManager-JNI: Input channel object '9b2743e Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:37:54.424   523   560 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{39de35c u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 18:37:56.217  7773  7975 I PlayCore: UID: [10103]  PID: [7773] StandardIntegrity : warmUpIntegrityToken(815409574534)
12-29 18:37:56.220  7773  8061 I PlayCore: UID: [10103]  PID: [7773] StandardIntegrity : Initiate binding to the service.
12-29 18:37:56.230  7773  7773 I PlayCore: UID: [10103]  PID: [7773] StandardIntegrity : ServiceConnectionImpl.onServiceConnected(ComponentInfo{com.android.vending/com.google.android.finsky.expressintegrityservice.ExpressIntegrityService})
12-29 18:37:56.231  7773  8061 I PlayCore: UID: [10103]  PID: [7773] StandardIntegrity : linkToDeath
12-29 18:37:57.297  7773  7850 I Finsky  : [90] Running asset module service cleaner
12-29 18:37:58.052  7773  7819 I PlayCore: UID: [10103]  PID: [7773] OnWarmUpIntegrityTokenCallback : onWarmUpExpressIntegrityToken
12-29 18:37:58.052  7773  8061 I PlayCore: UID: [10103]  PID: [7773] StandardIntegrity : Unbind from service.
12-29 18:37:58.053  7773  7803 I PlayCore: UID: [10103]  PID: [7773] StandardIntegrity : requestExpressIntegrityToken(5645995028720097782)
12-29 18:37:58.053  7773  8061 I PlayCore: UID: [10103]  PID: [7773] StandardIntegrity : Initiate binding to the service.
12-29 18:37:58.063  7773  7773 I PlayCore: UID: [10103]  PID: [7773] StandardIntegrity : ServiceConnectionImpl.onServiceConnected(ComponentInfo{com.android.vending/com.google.android.finsky.expressintegrityservice.ExpressIntegrityService})
12-29 18:37:58.063  7773  8061 I PlayCore: UID: [10103]  PID: [7773] StandardIntegrity : linkToDeath
12-29 18:37:58.069  7773  7803 I PlayCore: UID: [10103]  PID: [7773] OnRequestIntegrityTokenCallback : onRequestExpressIntegrityToken
12-29 18:37:58.074  7773  8061 I PlayCore: UID: [10103]  PID: [7773] StandardIntegrity : Unbind from service.
12-29 18:37:59.537  7773  7819 I Finsky  : [61] Running play integrity cleaner.
--- translation/abort lines (probe) ---
12-29 18:37:54.356   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fd2000 0x3f97bb000]
12-29 18:37:54.407   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f87e9000 0x3f8fd2000]
12-29 18:37:54.408   375   375 D goldfish-address-space: claimShared: Ask to claim region [0x3fba65000 0x3fbaea000]
12-29 18:37:54.431   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fbea3000 0x3fbeaa000]
12-29 18:37:54.451   375   375 D goldfish-address-space: claimShared: Ask to claim region [0x3fade8000 0x3fb5d1000]
12-29 18:37:54.456   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fd2000 0x3f97bb000]
12-29 18:37:54.518   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 18:37:54.579   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f8000000 0x3f87e9000]
12-29 18:37:54.590   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fbeaa000 0x3fbeb1000]
12-29 18:37:54.597   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fbeb1000 0x3fbeb8000]
12-29 18:37:54.600   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fbeb8000 0x3fbebf000]
12-29 18:37:54.627   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fbb61000 0x3fbbe6000]
12-29 18:37:54.682   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fbbe6000 0x3fbc29000]
12-29 18:37:54.687   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf88000 0x3fbfcb000]
12-29 18:37:54.746   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc29000 0x3fbcae000]
12-29 18:37:54.820   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fbcae000 0x3fbd33000]
12-29 18:37:54.908   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf03000 0x3fbf46000]
12-29 18:37:55.957  7997  7997 W ng:quick_launc: Entry not found
12-29 18:37:55.957  7997  7997 W ng:quick_launc: Entry not found
12-29 18:37:55.957  7997  7997 W ng:quick_launc: Entry not found
12-29 18:37:55.957  7997  7997 W ng:quick_launc: Entry not found
12-29 18:37:59.265   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f9e16000 0x3fa5ff000]
12-29 18:37:59.316  8233  8238 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:37:59.316  8233  8238 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 7425 (probe) ---
--------- beginning of main
12-29 18:37:43.031  7425  7425 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 18:37:43.074  7425  7425 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 18:37:43.812  7425  7425 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 18:37:43.831  7425  7425 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10149; state: ENABLED
12-29 18:37:43.872  7425  7425 W cell.brawlstar: Entry not found
12-29 18:37:43.872  7425  7425 W cell.brawlstar: Entry not found
12-29 18:37:43.873  7425  7425 W cell.brawlstar: Entry not found
12-29 18:37:43.873  7425  7425 W cell.brawlstar: Entry not found
12-29 18:37:53.914  7425  7444 E Report  : Exiting: 
12-29 18:37:53.914  7425  7444 E Report  : qo.G: !null
12-29 18:37:53.914  7425  7444 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 18:37:53.914  7425  7444 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 18:37:53.914  7425  7444 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 18:37:53.916  7425  7444 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:37:53.916  7425  7444 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 7425
12-29 18:37:53.916  7425  7444 E AndroidRuntime: qo.G: !null
12-29 18:37:53.916  7425  7444 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:37:53.916  7425  7444 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:37:53.916  7425  7444 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:37:53.965  7425  7444 I Process : Sending signal. PID: 7425 SIG: 9
==> strategy filtered/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack installer=1 files=4
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 18:38:00.655
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10150
        ApplicationExitInfo #0:
          timestamp=2026-12-29 18:38:21.107
          pid=8657
          realUid=10150
          packageUid=10150
          definingUid=10150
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
12-29 18:38:21.105  8657  8675 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:38:21.105  8657  8675 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8657
12-29 18:38:21.105  8657  8675 E AndroidRuntime: qo.G: !null
12-29 18:38:21.105  8657  8675 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:38:21.105  8657  8675 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:38:21.105  8657  8675 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:38:21.105  8802  8802 D NetworkSecurityConfig: Using Network Security Config from resource network_security_config debugBuild: false
12-29 18:38:21.106  8802  8802 D NetworkSecurityConfig: Using Network Security Config from resource network_security_config debugBuild: false
12-29 18:38:21.107   523  2294 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:38:21.107  8773  8773 I MultiDex: VM with version 2.1.0 has multidex support
12-29 18:38:21.107  8773  8773 I MultiDex: install
12-29 18:38:21.107  8773  8773 I MultiDex: VM has multidex support, MultiDex support library is disabled.
12-29 18:38:21.109   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fa5ff000 0x3fab0f000]
12-29 18:38:21.109   523  8823 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 18:38:21.118   523   532 I system_server: Background concurrent copying GC freed 438039(20MB) AllocSpace objects, 61(3516KB) LOS objects, 49% free, 18MB/37MB, paused 72us,32us total 193.539ms
12-29 18:38:21.120  8657  8675 I Process : Sending signal. PID: 8657 SIG: 9
12-29 18:38:21.121  7773  7810 I Finsky  : [54] [ContentSync] finished, scheduled=true
12-29 18:38:21.121  7773  7817 I Finsky  : [59] SCH: Scheduling phonesky job Id: 12-1, CT: 1798598301042, Constraints: [{ L: 15000, D: 86400000, C: CHARGING_NONE, I: IDLE_NONE, N: NET_ANY, B: BATTERY_ANY }]
12-29 18:38:21.127  8788  8788 W gle.android.gm: Unknown chunk type '200'.
--- brawlstars log tail (probe) ---
12-29 18:38:09.920   523  2297 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 18:38:10.077   523   569 I ActivityManager: Start proc 8657:com.supercell.brawlstars/u0a150 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 18:38:11.678  8677  8677 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 8677 (cell.brawlstars), pid 8677 (cell.brawlstars)
12-29 18:38:11.814  8680  8680 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:38:11.814  8680  8680 F DEBUG   : pid: 8677, tid: 8677, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:38:14.794   523   590 I PackageManager: Integrity check passed for file:///data/app/vmdl1751028093.tmp
12-29 18:38:21.038  7773  7850 I Finsky  : [90] Asset module broadcast after update successful for package com.google.android.gms.
12-29 18:38:21.105  8657  8675 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8657
12-29 18:38:21.107   523  2294 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:38:21.136   523  1126 I ActivityManager: Process com.supercell.brawlstars (pid 8657) has died: fg  TOP 
12-29 18:38:21.138   523  1126 W InputManager-JNI: Input channel object 'f7658d Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:38:21.616   523   560 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{cdbda78 u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 18:38:22.771  8788  8958 W ConfigFileUtils: Failed to read asset ChimeraModuleSetList.pb: java.io.FileNotFoundException: ChimeraModuleSetList.pb
--- translation/abort lines (probe) ---
12-29 18:38:21.428   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f8000000 0x3f87e9000]
12-29 18:38:21.474   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfe0000 0x3fbfe7000]
12-29 18:38:21.490   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfe7000 0x3fbfee000]
12-29 18:38:21.526   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfee000 0x3fbff5000]
12-29 18:38:21.559   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f8000000 0x3f87e9000]
12-29 18:38:21.611   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f87e9000 0x3f8fd2000]
12-29 18:38:21.628   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fd2000 0x3f97bb000]
12-29 18:38:21.664   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf44000 0x3fbfc9000]
12-29 18:38:21.755   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe2f000 0x3fbe72000]
12-29 18:38:21.838   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fbdb8000 0x3fbdfb000]
12-29 18:38:21.920   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fbadc000 0x3fbb1f000]
12-29 18:38:21.943   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fbb1f000 0x3fbba4000]
12-29 18:38:22.860  8773  8909 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:38:22.861  8773  8909 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
12-29 18:38:22.989   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f9e16000 0x3fa5ff000]
12-29 18:38:23.003   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fab0f000 0x3fb2f8000]
12-29 18:38:23.004   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 18:38:23.340  9039  9039 W android.vendin: Entry not found
12-29 18:38:23.340  9039  9039 W android.vendin: Entry not found
12-29 18:38:23.340  9039  9039 W android.vendin: Entry not found
12-29 18:38:23.341  9039  9039 W android.vendin: Entry not found
12-29 18:38:26.395   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 18:38:26.505  9477  9484 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:38:26.505  9477  9484 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 8657 (probe) ---
--------- beginning of main
12-29 18:38:10.098  8657  8657 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 18:38:10.175  8657  8657 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 18:38:11.006  8657  8657 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 18:38:11.048  8657  8657 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10150; state: ENABLED
12-29 18:38:11.081  8657  8657 W cell.brawlstar: Entry not found
12-29 18:38:11.085  8657  8657 W cell.brawlstar: Entry not found
12-29 18:38:11.086  8657  8657 W cell.brawlstar: Entry not found
12-29 18:38:21.105  8657  8675 E Report  : Exiting: 
12-29 18:38:21.105  8657  8675 E Report  : qo.G: !null
12-29 18:38:21.105  8657  8675 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 18:38:21.105  8657  8675 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 18:38:21.105  8657  8675 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 18:38:21.105  8657  8675 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:38:21.105  8657  8675 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8657
12-29 18:38:21.105  8657  8675 E AndroidRuntime: qo.G: !null
12-29 18:38:21.105  8657  8675 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:38:21.105  8657  8675 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:38:21.105  8657  8675 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:38:21.120  8657  8675 I Process : Sending signal. PID: 8657 SIG: 9
==> strategy nopack/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack installer=0 files=4
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 18:38:27.407
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10151
        ApplicationExitInfo #0:
          timestamp=2026-12-29 18:38:46.687
          pid=9928
          realUid=10151
          packageUid=10151
          definingUid=10151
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
--- AndroidRuntime tail (probe) ---
12-29 18:38:46.685  9928  9945 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:38:46.685  9928  9945 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9928
12-29 18:38:46.685  9928  9945 E AndroidRuntime: qo.G: !null
12-29 18:38:46.685  9928  9945 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:38:46.685  9928  9945 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:38:46.685  9928  9945 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:38:46.687   523 10062 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 18:38:46.687   523   556 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:38:46.689   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f52e2000 0x3f57f2000]
12-29 18:38:46.700  9928  9945 I Process : Sending signal. PID: 9928 SIG: 9
12-29 18:38:46.700   523   568 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 18:38:46.701  8788  9037 I AggregationService: (REDACTED) Starting finalization task for expired aggregation windows. Total number of expired files: %s
12-29 18:38:46.703   419   419 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 18:38:46.703   523  6526 D HostConnection: createUnique: call
12-29 18:38:46.705   523  6526 D HostConnection: HostConnection::get() New Host Connection established 0x783e3712dd50, tid 6526
12-29 18:38:46.718   523   835 I ActivityManager: Process com.supercell.brawlstars (pid 9928) has died: fg  TOP 
12-29 18:38:46.718   523   570 I libprocessgroup: Successfully killed process cgroup uid 10151 pid 9928 in 0ms
12-29 18:38:46.723   523  6526 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 18:38:46.725   523   835 W InputManager-JNI: Input channel object '634d99 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
--- brawlstars log tail (probe) ---
12-29 18:38:36.009   523   835 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 18:38:36.084   523   569 I ActivityManager: Start proc 9928:com.supercell.brawlstars/u0a151 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 18:38:37.455  9949  9949 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 9949 (cell.brawlstars), pid 9949 (cell.brawlstars)
12-29 18:38:37.613  9954  9954 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:38:37.613  9954  9954 F DEBUG   : pid: 9949, tid: 9949, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:38:43.565  9039  9559 I Finsky  : [106] Initialized AssetModuleDownloader.
12-29 18:38:46.685  9928  9945 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9928
12-29 18:38:46.687   523   556 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:38:46.718   523   835 I ActivityManager: Process com.supercell.brawlstars (pid 9928) has died: fg  TOP 
12-29 18:38:46.725   523   835 W InputManager-JNI: Input channel object '634d99 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:38:47.191   523   560 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{4307e86 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 18:38:46.855   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fdb000 0x3f67c4000]
12-29 18:38:46.866   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f67c4000 0x3f6fad000]
12-29 18:38:46.881   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 18:38:46.937   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fdb000 0x3f67c4000]
12-29 18:38:46.960   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f51e6000 0x3f526b000]
12-29 18:38:46.977   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f67c4000 0x3f6fad000]
12-29 18:38:47.014   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f7f000 0x3f7f86000]
12-29 18:38:47.073   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 18:38:47.126   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 18:38:47.208   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 18:38:47.288   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f86000 0x3f7f8d000]
12-29 18:38:47.291   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f57f2000 0x3f5fdb000]
12-29 18:38:47.296   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f8d000 0x3f7f94000]
12-29 18:38:47.301   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f94000 0x3f7f9b000]
12-29 18:38:47.314   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f6fad000 0x3f7796000]
12-29 18:38:47.393   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f7796000 0x3f781b000]
12-29 18:38:47.416   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f9b000 0x3f7fde000]
12-29 18:38:47.419   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f781b000 0x3f785e000]
12-29 18:38:47.463   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f5057000]
12-29 18:38:47.524   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f7796000 0x3f781b000]
12-29 18:38:47.573   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f785e000 0x3f78a1000]
12-29 18:38:51.762   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fdb000 0x3f67c4000]
12-29 18:38:51.785 10173 10174 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:38:51.785 10173 10174 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 9928 (probe) ---
--------- beginning of main
12-29 18:38:36.094  9928  9928 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 18:38:36.157  9928  9928 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 18:38:36.612  9928  9928 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 18:38:36.620  9928  9928 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10151; state: ENABLED
12-29 18:38:36.645  9928  9928 W cell.brawlstar: Entry not found
12-29 18:38:36.646  9928  9928 W cell.brawlstar: Entry not found
12-29 18:38:36.646  9928  9928 W cell.brawlstar: Entry not found
12-29 18:38:46.685  9928  9945 E Report  : Exiting: 
12-29 18:38:46.685  9928  9945 E Report  : qo.G: !null
12-29 18:38:46.685  9928  9945 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 18:38:46.685  9928  9945 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 18:38:46.685  9928  9945 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 18:38:46.685  9928  9945 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:38:46.685  9928  9945 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9928
12-29 18:38:46.685  9928  9945 E AndroidRuntime: qo.G: !null
12-29 18:38:46.685  9928  9945 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:38:46.685  9928  9945 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:38:46.685  9928  9945 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:38:46.700  9928  9945 I Process : Sending signal. PID: 9928 SIG: 9
==> strategy nopack/0 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full installer=1 files=5
Success

Exception occurred while executing 'set-installer':
java.lang.SecurityException: Caller does not have same cert as new installer package com.android.vending
	at com.android.server.pm.PackageManagerService.setInstallerPackageName(PackageManagerService.java:17193)
	at com.android.server.pm.PackageManagerShellCommand.runSetInstaller(PackageManagerShellCommand.java:2960)
	at com.android.server.pm.PackageManagerShellCommand.onCommand(PackageManagerShellCommand.java:288)
	at com.android.modules.utils.BasicShellCommandHandler.exec(BasicShellCommandHandler.java:97)
	at android.os.ShellCommand.exec(ShellCommand.java:38)
	at com.android.server.pm.PackageManagerService.onShellCommand(PackageManagerService.java:24616)
	at android.os.Binder.shellCommand(Binder.java:950)
	at android.os.Binder.onTransact(Binder.java:834)
	at android.content.pm.IPackageManager$Stub.onTransact(IPackageManager.java:4818)
	at com.android.server.pm.PackageManagerService.onTransact(PackageManagerService.java:8506)
	at android.os.Binder.execTransactInternal(Binder.java:1184)
	at android.os.Binder.execTransact(Binder.java:1143)
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 18:38:52.510
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10152
        ApplicationExitInfo #0:
          timestamp=2026-12-29 18:39:16.547
          pid=10385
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
12-29 18:39:16.545 10385 10403 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:39:16.545 10385 10403 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10385
12-29 18:39:16.545 10385 10403 E AndroidRuntime: qo.G: !null
12-29 18:39:16.545 10385 10403 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:39:16.545 10385 10403 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:39:16.545 10385 10403 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:39:16.547   523 10412 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 18:39:16.547   523  2297 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:39:16.549   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f67c4000 0x3f6cd4000]
12-29 18:39:16.561   523   568 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 18:39:16.561 10385 10403 I Process : Sending signal. PID: 10385 SIG: 9
12-29 18:39:16.577   344   344 I Zygote  : Process 10385 exited due to signal 9 (Killed)
12-29 18:39:16.581   523  2297 I ActivityManager: Process com.supercell.brawlstars (pid 10385) has died: fg  TOP 
12-29 18:39:16.581   523   570 I libprocessgroup: Successfully killed process cgroup uid 10152 pid 10385 in 0ms
12-29 18:39:16.583   523  2297 W InputManager-JNI: Input channel object '1dde52d Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:39:16.587   419   419 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 18:39:16.609   523  2297 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=17 attached=false
12-29 18:39:16.609   523  2297 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=17 attached=false
12-29 18:39:16.615   523  2298 W WindowManager: Failed looking up window session=Session{7af1802 779:u0a10136} callers=com.android.server.wm.WindowManagerService.windowForClientLocked:5592 com.android.server.wm.WindowManagerService.relayoutWindow:2223 com.android.server.wm.Session.relayout:235 
--- brawlstars log tail (probe) ---
12-29 18:39:05.383   523  1583 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 18:39:05.402   523   569 I ActivityManager: Start proc 10385:com.supercell.brawlstars/u0a152 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 18:39:07.015 10405 10405 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 10405 (cell.brawlstars), pid 10405 (cell.brawlstars)
12-29 18:39:07.269 10408 10408 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:39:07.269 10408 10408 F DEBUG   : pid: 10405, tid: 10405, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:39:16.545 10385 10403 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10385
12-29 18:39:16.547   523  2297 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:39:16.581   523  2297 I ActivityManager: Process com.supercell.brawlstars (pid 10385) has died: fg  TOP 
12-29 18:39:16.583   523  2297 W InputManager-JNI: Input channel object '1dde52d Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:39:17.056   523   560 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{9419c75 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 18:39:16.651   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f9906000 0x3fa0ef000]
12-29 18:39:16.674   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f57f2000 0x3f5fdb000]
12-29 18:39:16.686   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fdb000 0x3f67c4000]
12-29 18:39:16.720   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 18:39:16.785   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fdb000 0x3f67c4000]
12-29 18:39:16.817   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7b10000 0x3f7b95000]
12-29 18:39:16.887   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f9906000 0x3fa0ef000]
12-29 18:39:16.895   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7f9b000 0x3f7fa2000]
12-29 18:39:16.907   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f6cd4000 0x3f74bd000]
12-29 18:39:16.942   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f6cd4000 0x3f74bd000]
12-29 18:39:16.951   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fa2000 0x3f7fa9000]
12-29 18:39:16.992   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f57f2000 0x3f5fdb000]
12-29 18:39:16.996   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fa9000 0x3f7fb0000]
12-29 18:39:17.010   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3fa0ef000 0x3fa8d8000]
12-29 18:39:17.014   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fb0000 0x3f7fb7000]
12-29 18:39:17.102   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7b95000 0x3f7c1a000]
12-29 18:39:17.146   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7c1a000 0x3f7c5d000]
12-29 18:39:17.154   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7c5d000 0x3f7ca0000]
12-29 18:39:17.166   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7b95000 0x3f7c1a000]
12-29 18:39:17.170   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7ca0000 0x3f7d25000]
12-29 18:39:17.220   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7d25000 0x3f7d68000]
12-29 18:39:21.462   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 18:39:21.488 10425 10426 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:39:21.488 10425 10426 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 10385 (probe) ---
--------- beginning of main
12-29 18:39:05.424 10385 10385 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 18:39:05.528 10385 10385 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 18:39:06.252 10385 10385 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 18:39:06.472 10385 10385 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10152; state: ENABLED
12-29 18:39:06.533 10385 10385 W cell.brawlstar: Entry not found
12-29 18:39:06.539 10385 10385 W cell.brawlstar: Entry not found
12-29 18:39:06.539 10385 10385 W cell.brawlstar: Entry not found
12-29 18:39:06.540 10385 10385 W cell.brawlstar: Entry not found
12-29 18:39:16.545 10385 10403 E Report  : Exiting: 
12-29 18:39:16.545 10385 10403 E Report  : qo.G: !null
12-29 18:39:16.545 10385 10403 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 18:39:16.545 10385 10403 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 18:39:16.545 10385 10403 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 18:39:16.545 10385 10403 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:39:16.545 10385 10403 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10385
12-29 18:39:16.545 10385 10403 E AndroidRuntime: qo.G: !null
12-29 18:39:16.545 10385 10403 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:39:16.545 10385 10403 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:39:16.545 10385 10403 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:39:16.561 10385 10403 I Process : Sending signal. PID: 10385 SIG: 9
==> strategy full/1 did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered installer=0 files=5
Success
installerPackageName: 
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 18:39:22.110
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10153
        ApplicationExitInfo #0:
          timestamp=2026-12-29 18:39:42.849
          pid=10575
          realUid=10153
          packageUid=10153
          definingUid=10153
          user=0
          process=com.supercell.brawlstars
          reason=4 (APP CRASH(EXCEPTION))
          subreason=0 (UNKNOWN)
          status=0
          importance=100
          pss=31MB
          rss=90MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 18:39:42.848 10575 10592 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:39:42.848 10575 10592 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10575
12-29 18:39:42.848 10575 10592 E AndroidRuntime: qo.G: !null
12-29 18:39:42.848 10575 10592 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:39:42.848 10575 10592 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:39:42.848 10575 10592 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:39:42.849   523 10602 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 18:39:42.850   523  2303 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:39:42.851   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f6d4b000 0x3f725b000]
12-29 18:39:42.860 10575 10592 I Process : Sending signal. PID: 10575 SIG: 9
12-29 18:39:42.860   523   568 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 18:39:42.872   523  2307 I ActivityManager: Process com.supercell.brawlstars (pid 10575) has died: fg  TOP 
12-29 18:39:42.873   523   570 I libprocessgroup: Successfully killed process cgroup uid 10153 pid 10575 in 0ms
12-29 18:39:42.879   523  2307 W InputManager-JNI: Input channel object '4893d60 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:39:42.888   344   344 I Zygote  : Process 10575 exited due to signal 9 (Killed)
12-29 18:39:42.888   419   419 I BpBinder: onLastStrongRef automatically unlinking death recipients: <uncached descriptor>
12-29 18:39:42.897   523  2307 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=18 attached=false
12-29 18:39:42.898   523  2307 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=18 attached=false
12-29 18:39:42.906  8788 10605 I DropBoxUtil: (REDACTED) Reading dropbox entry with tag %s and timestamp %d
--- brawlstars log tail (probe) ---
12-29 18:39:31.967   523  2303 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 18:39:31.996   523   569 I ActivityManager: Start proc 10575:com.supercell.brawlstars/u0a153 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 18:39:32.192  9039  9039 I Finsky  : [2] Received an install/uninstall event for package com.supercell.brawlstars
12-29 18:39:33.302 10594 10594 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 10594 (cell.brawlstars), pid 10594 (cell.brawlstars)
12-29 18:39:33.399 10598 10598 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:39:33.399 10598 10598 F DEBUG   : pid: 10594, tid: 10594, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:39:42.848 10575 10592 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10575
12-29 18:39:42.850   523  2303 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:39:42.872   523  2307 I ActivityManager: Process com.supercell.brawlstars (pid 10575) has died: fg  TOP 
12-29 18:39:42.879   523  2307 W InputManager-JNI: Input channel object '4893d60 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:39:43.351   523   560 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{525fbeb u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 18:39:42.934   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fa4000 0x3f678d000]
12-29 18:39:42.962   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 18:39:42.972   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f725b000 0x3f7a44000]
12-29 18:39:42.995   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f57bb000 0x3f5fa4000]
12-29 18:39:43.004   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f7edb000 0x3f7f60000]
12-29 18:39:43.034   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fd3000 0x3f7fda000]
12-29 18:39:43.085   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f725b000 0x3f7a44000]
12-29 18:39:43.097   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fa4000 0x3f678d000]
12-29 18:39:43.106   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f4000000 0x3f47e9000]
12-29 18:39:43.135   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f5fa4000 0x3f678d000]
12-29 18:39:43.135   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fda000 0x3f7fe1000]
12-29 18:39:43.146   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fe1000 0x3f7fe8000]
12-29 18:39:43.202   375   443 D goldfish-address-space: claimShared: Ask to claim region [0x3f47e9000 0x3f4fd2000]
12-29 18:39:43.240   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f7fe8000 0x3f7fef000]
12-29 18:39:43.274   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f4fd2000 0x3f57bb000]
12-29 18:39:43.377   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f7a44000 0x3f7ac9000]
12-29 18:39:43.461   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f7ac9000 0x3f7b0c000]
12-29 18:39:43.532   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f7ded000 0x3f7e30000]
12-29 18:39:43.544   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f7a44000 0x3f7ac9000]
12-29 18:39:43.552   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f7b0c000 0x3f7b91000]
12-29 18:39:43.659   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f7e30000 0x3f7e73000]
12-29 18:39:47.873   375   415 D goldfish-address-space: claimShared: Ask to claim region [0x3f57bb000 0x3f5fa4000]
12-29 18:39:47.905 10615 10616 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:39:47.905 10615 10616 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f3ffe000 size 0x2000
--- tombstones (probe) ---
--- logcat crashed pid 10575 (probe) ---
--------- beginning of main
12-29 18:39:32.070 10575 10575 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 18:39:32.146 10575 10575 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 18:39:32.708 10575 10575 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 18:39:32.755 10575 10575 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10153; state: ENABLED
12-29 18:39:32.834 10575 10575 W cell.brawlstar: Entry not found
12-29 18:39:32.834 10575 10575 W cell.brawlstar: Entry not found
12-29 18:39:32.834 10575 10575 W cell.brawlstar: Entry not found
12-29 18:39:32.835 10575 10575 W cell.brawlstar: Entry not found
12-29 18:39:42.848 10575 10592 E Report  : Exiting: 
12-29 18:39:42.848 10575 10592 E Report  : qo.G: !null
12-29 18:39:42.848 10575 10592 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 18:39:42.848 10575 10592 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 18:39:42.848 10575 10592 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 18:39:42.848 10575 10592 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:39:42.848 10575 10592 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 10575
12-29 18:39:42.848 10575 10592 E AndroidRuntime: qo.G: !null
12-29 18:39:42.848 10575 10592 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:39:42.848 10575 10592 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:39:42.848 10575 10592 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:39:42.860 10575 10592 I Process : Sending signal. PID: 10575 SIG: 9
==> game install strategy used: none
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
game version:     versionName=56.250
game paths: package:/data/app/~~sIyzdAjISQ13X3PM3iXYhQ==/com.supercell.brawlstars-EePv6-1kax27qOTpXHeKQw==/base.apk package:/data/app/~~sIyzdAjISQ13X3PM3iXYhQ==/com.supercell.brawlstars-EePv6-1kax27qOTpXHeKQw==/split_config.arm64_v8a.apk package:/data/app/~~sIyzdAjISQ13X3PM3iXYhQ==/com.supercell.brawlstars-EePv6-1kax27qOTpXHeKQw==/split_config.en.apk package:/data/app/~~sIyzdAjISQ13X3PM3iXYhQ==/com.supercell.brawlstars-EePv6-1kax27qOTpXHeKQw==/split_config.mdpi.apk package:/data/app/~~sIyzdAjISQ13X3PM3iXYhQ==/com.supercell.brawlstars-EePv6-1kax27qOTpXHeKQw==/split_googleplay_asset_pack.apk 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)

---
## Run 52664837332 (Linux/X64) — 2026-12-30T02:55:40Z — sha 059d6f3
GAME_TEST_SCRIPT v7 (session install with Play installer + deep qo.G death capture) host_date=2026-12-30T02:51:51Z
==> waiting for boot_completed (up to 600s, bounded polling)...
sys.boot_completed=1
==> device: sdk_gphone64_x86_64 Android 12 abi=x86_64 abis=x86_64,arm64-v8a native_bridge=libndk_translation.so screen=1080x1920
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=12.0
==> spoofing emulator identity via build.prop rewrite + reboot
--- indicator props (before) ---
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4202496]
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
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.build.id]: [SE1A.211212.001.B1]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.audio.primary]: [goldfish]
[ro.hardware.egl]: [emulation]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emulator64_x86_64_arm64]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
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
[ro.boot.qemu.avd_name]: [test]
[ro.boot.qemu.camera_hq_edge_processing]: [0]
[ro.boot.qemu.camera_protocol_ver]: [1]
[ro.boot.qemu.cpuvulkan.version]: [4202496]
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
[ro.bootimage.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/dev-keys]
[ro.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.build.id]: [SE1A.211212.001.B1]
[ro.build.tags]: [release-keys]
[ro.build.type]: [user]
[ro.dalvik.vm.native.bridge]: [libndk_translation.so]
[ro.debuggable]: [0]
[ro.hardware]: [ranchu]
[ro.hardware.audio.primary]: [goldfish]
[ro.hardware.egl]: [emulation]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.brand]: [google]
[ro.product.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64,arm64-v8a]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64,arm64-v8a]
[ro.product.device]: [emulator64_x86_64_arm64]
[ro.product.manufacturer]: [Google]
[ro.product.model]: [sdk_gphone64_x86_64]
[ro.product.name]: [sdk_gphone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [sdk_gphone64_x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.system_ext.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[ro.vendor_dlkm.build.fingerprint]: [google/sdk_gphone64_x86_64/emulator64_x86_64_arm64:12/SE1A.211212.001.B1/8023802:user/release-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport7p2]
[vendor.qemu.vport.modem]: [/dev/vport8p1]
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
install-create out: Success: created install session [1880226467]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~ESV-XQNysGY1PgZu8G5XVg==/com.supercell.brawlstars-ED4Bh-zVf05DQMjs1jS8Sg==/lib
probe_tick 5s pid= top= tcp_lines=15
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 1969-12-31 16:00:00.000
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10148
        ApplicationExitInfo #0:
          timestamp=2026-12-29 18:53:03.663
          pid=6536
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
--- AndroidRuntime tail (probe) ---
12-29 18:53:03.648  6536  6568 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:53:03.648  6536  6568 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6536
12-29 18:53:03.648  6536  6568 E AndroidRuntime: qo.G: !null
12-29 18:53:03.648  6536  6568 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:53:03.648  6536  6568 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:53:03.648  6536  6568 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:53:03.658   768  6926 D BluetoothPbapUtils: primaryVersionCounter = 0, secondaryVersionCounter=0
12-29 18:53:03.661   527  6927 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 18:53:03.666  6832  6883 I ChimeraCfgMgr: Received com.google.android.chimera.IntentOperation.NEW_MODULE(1/0): 1,false
12-29 18:53:03.666   527  2439 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:53:03.670   361   361 D goldfish-address-space: claimShared: Ask to claim region [0x3fb75c000 0x3fbc6c000]
12-29 18:53:03.688  6832  6880 W ModuleInitIntentOp: Dropping unexpected action com.google.android.gms.phenotype.COMMITTED
12-29 18:53:03.688  6832  6880 I ChromeSync: [Sync,SyncIntentOperation] Handling the intent: Intent { act=com.google.android.gms.phenotype.COMMITTED flg=0x10 pkg=com.google.android.gms cmp=com.google.android.gms/.chimera.GmsIntentOperationService (has extras) }.
12-29 18:53:03.691  6832  6885 W ModuleInitIntentOp: Dropping unexpected action com.google.android.gms.phenotype.COMMITTED
12-29 18:53:03.698  6832  6883 I MdiSyncModule: flag handling is skipping irrelevant intent.
12-29 18:53:03.700  6536  6568 I Process : Sending signal. PID: 6536 SIG: 9
12-29 18:53:03.701   527  6928 D HostConnection: createUnique: call
12-29 18:53:03.703   527  6928 D HostConnection: HostConnection::get() New Host Connection established 0x712ff6634c90, tid 6928
12-29 18:53:03.707   527  6928 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
--- brawlstars log tail (probe) ---
12-29 18:52:54.325  6605  6605 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 6605 (cell.brawlstars), pid 6605 (cell.brawlstars)
12-29 18:52:55.024  6609  6609 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:52:55.024  6609  6609 F DEBUG   : pid: 6605, tid: 6605, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:52:55.825   527  2702 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.packageinstaller/com.android.packageinstaller.PackageInstalledReceiver
12-29 18:52:55.825   527   573 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.android.vending/com.google.android.finsky.packagemanager.impl.PackageMonitorReceiverImpl$RegisteredReceiver
12-29 18:52:55.825   527   573 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.gms/.games.chimera.GamesSystemBroadcastReceiverProxy
12-29 18:52:55.825   527   573 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.gms/.gass.chimera.PackageChangeBroadcastReceiver
12-29 18:52:55.825   527   573 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 18:52:55.825   527   573 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.googlequicksearchbox/com.google.android.apps.gsa.googlequicksearchbox.GelStubAppWatcher
12-29 18:52:56.013  2458  2458 I Finsky  : [2] tho.n(8): Invalidating cached PackageState for com.supercell.brawlstars
12-29 18:53:03.648  6536  6568 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6536
12-29 18:53:03.666   527  2439 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:53:03.716   527  2439 I ActivityManager: Process com.supercell.brawlstars (pid 6536) has died: fg  TOP 
12-29 18:53:03.735   527  2439 W InputManager-JNI: Input channel object '3a669ee Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:53:04.167   527   565 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{ed7bf9f u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 18:53:08.401   527   594 I PackageManager: Integrity check passed for file:///data/app/vmdl155575570.tmp
--- translation/abort lines (probe) ---
12-29 18:53:03.957   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3f97c5000 0x3f9fae000]
12-29 18:53:03.998   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3f9fae000 0x3fa797000]
12-29 18:53:04.068   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3f97c5000 0x3f9fae000]
12-29 18:53:04.121   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 18:53:04.165   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 18:53:04.197   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 18:53:04.229   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 18:53:04.236   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78d000 0x3fef76000]
12-29 18:53:04.250   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3f8bc4000 0x3f8c49000]
12-29 18:53:04.285   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbff3000 0x3fbffa000]
12-29 18:53:04.308   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fa797000 0x3faf80000]
12-29 18:53:04.334   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fda000 0x3f97c3000]
12-29 18:53:04.450   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc6c000 0x3fbc73000]
12-29 18:53:04.454   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc73000 0x3fbc7a000]
12-29 18:53:04.470   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc7a000 0x3fbc81000]
12-29 18:53:04.503   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc81000 0x3fbd06000]
12-29 18:53:04.525   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3f8f41000 0x3f8f84000]
12-29 18:53:04.541   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd06000 0x3fbd49000]
12-29 18:53:04.607   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3f8a43000 0x3f8ac8000]
12-29 18:53:04.747   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd49000 0x3fbd8c000]
12-29 18:53:06.059   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd8c000 0x3fbda2000]
12-29 18:53:08.955   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3f97c5000 0x3f9fae000]
12-29 18:53:09.008  7286  7293 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:53:09.008  7286  7293 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- package splits/installer (probe) ---
package:/data/app/~~rISeE6tthGqjSMSikvUepw==/com.brawldns.app-Zq8UGf_WwXd4A60arTuw3g==/base.apk=com.brawldns.app
package:/data/app/~~ESV-XQNysGY1PgZu8G5XVg==/com.supercell.brawlstars-ED4Bh-zVf05DQMjs1jS8Sg==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        45855ed com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter d4bf470
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        45855ed com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 618fc22
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        45855ed com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 9c1e6b3
--- external data (probe) ---
--- crash buffer (probe) ---
12-29 18:52:55.024  6609  6609 F DEBUG   : ABI: 'x86_64'
12-29 18:52:55.024  6609  6609 F DEBUG   : Timestamp: 2026-12-29 18:52:54.492612931-0800
12-29 18:52:55.024  6609  6609 F DEBUG   : Process uptime: 0s
12-29 18:52:55.024  6609  6609 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:52:55.024  6609  6609 F DEBUG   : pid: 6605, tid: 6605, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:52:55.024  6609  6609 F DEBUG   : uid: 10148
12-29 18:52:55.024  6609  6609 F DEBUG   : signal 6 (SIGABRT), code -1 (SI_QUEUE), fault addr --------
12-29 18:52:55.024  6609  6609 F DEBUG   : Abort message: 'Unknown arm64 sa_restorer in guest sigaction!'
12-29 18:52:55.024  6609  6609 F DEBUG   :     rax 0000000000000000  rbx 00000000000019cd  rcx 0000713201a7c5cf  rdx 0000000000000006
12-29 18:52:55.024  6609  6609 F DEBUG   :     r8  0000712f865e6051  r9  0000712f865e6051  r10 00007ffd155b8f60  r11 0000000000000207
12-29 18:52:55.024  6609  6609 F DEBUG   :     r12 0000712f865e5ed0  r13 0000000000000001  r14 00007ffd155b8f58  r15 00000000000019cd
12-29 18:52:55.024  6609  6609 F DEBUG   :     rdi 00000000000019cd  rsi 00000000000019cd
12-29 18:52:55.024  6609  6609 F DEBUG   :     rbp 0000000000000001  rsp 00007ffd155b8f50  rip 0000713201a7c5cf
12-29 18:52:55.024  6609  6609 F DEBUG   : backtrace:
12-29 18:52:55.024  6609  6609 F DEBUG   :       #00 pc 000000000005e5cf  /apex/com.android.runtime/lib64/bionic/libc.so (abort+191) (BuildId: 5db8d317d3741b337ef046540bbdd0f7)
12-29 18:52:55.024  6609  6609 F DEBUG   :       #01 pc 0000000000822064  /apex/com.android.art/lib64/libart.so (art::Runtime::Abort(char const*)+596) (BuildId: cfc3de5d1c7b2855effeb77a784fc353)
12-29 18:52:55.024  6609  6609 F DEBUG   :       #02 pc 00000000000194ac  /apex/com.android.art/lib64/libbase.so (android::base::SetAborter(std::__1::function<void (char const*)>&&)::$_3::__invoke(char const*)+60) (BuildId: a5f823bb6cb32d94038f9d5b24374cd9)
12-29 18:52:55.024  6609  6609 F DEBUG   :       #03 pc 00000000000075f2  /system/lib64/liblog.so (__android_log_assert+370) (BuildId: 93b6eea29968e6806b1f68e2a8476ae0)
12-29 18:52:55.024  6609  6609 F DEBUG   :       #04 pc 000000000013f612  /system/lib64/libndk_translation.so (ndk_translation::GuestSignalAction::Change(int, ndk_translation::Guest_sigaction const*, void (*)(int, siginfo*, void*), ndk_translation::Guest_sigaction*, int*)+706) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:52:55.024  6609  6609 F DEBUG   :       #05 pc 000000000013ff81  /system/lib64/libndk_translation.so (ndk_translation::SetGuestSignalHandler(int, ndk_translation::Guest_sigaction const*, ndk_translation::Guest_sigaction*, int*)+145) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:52:55.024  6609  6609 F DEBUG   :       #06 pc 00000000001a4f72  /system/lib64/libndk_translation.so (ndk_translation::RunGuestSyscall___NR_rt_sigaction(long, long, long, long)+98) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:52:55.024  6609  6609 F DEBUG   :       #07 pc 00000000001a3b4f  /system/lib64/libndk_translation.so (ndk_translation::RunKernelSyscall(ndk_translation::ProcessState*)+79) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:52:55.024  6609  6609 F DEBUG   :       #08 pc 00000000001760c6  /system/lib64/libndk_translation.so (ndk_translation::InterpretInsn(ndk_translation::ProcessState*)+4342) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:52:55.024  6609  6609 F DEBUG   :       #09 pc 00000000001acd8e  /system/lib64/libndk_translation.so (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:53:03.648  6536  6568 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:53:03.648  6536  6568 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6536
12-29 18:53:03.648  6536  6568 E AndroidRuntime: qo.G: !null
12-29 18:53:03.648  6536  6568 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:53:03.648  6536  6568 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:53:03.648  6536  6568 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-29 18:52:51.862   527  2439 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 18:52:52.135   527   574 I ActivityManager: Start proc 6536:com.supercell.brawlstars/u0a148 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 18:52:53.210   527   839 I WindowManager: finishDrawing of orientation change: Window{3a669ee u0 Splash Screen com.supercell.brawlstars} 246ms
12-29 18:52:53.262   527   566 I WindowManager: Screen frozen for +1s12ms due to Window{3a669ee u0 Splash Screen com.supercell.brawlstars}
12-29 18:52:55.024  6609  6609 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:52:55.024  6609  6609 F DEBUG   : pid: 6605, tid: 6605, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:52:55.825   527  2702 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.packageinstaller/com.android.packageinstaller.PackageInstalledReceiver
12-29 18:52:55.825   527   573 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.android.vending/com.google.android.finsky.packagemanager.impl.PackageMonitorReceiverImpl$RegisteredReceiver
12-29 18:52:55.825   527   573 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.gms/.games.chimera.GamesSystemBroadcastReceiverProxy
12-29 18:52:55.825   527   573 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.gms/.gass.chimera.PackageChangeBroadcastReceiver
12-29 18:52:55.825   527   573 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 18:52:55.825   527   573 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.PACKAGE_ADDED dat=package:com.supercell.brawlstars flg=0x4000010 (has extras) } to com.google.android.googlequicksearchbox/com.google.android.apps.gsa.googlequicksearchbox.GelStubAppWatcher
12-29 18:52:56.013  2458  2458 I Finsky  : [2] tho.n(8): Invalidating cached PackageState for com.supercell.brawlstars
12-29 18:53:03.648  6536  6568 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6536
12-29 18:53:03.666   527  2439 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:53:03.716   527  2439 I ActivityManager: Process com.supercell.brawlstars (pid 6536) has died: fg  TOP 
12-29 18:53:03.735   527  2439 W InputManager-JNI: Input channel object '3a669ee Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:53:04.167   527   565 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{ed7bf9f u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 18:53:08.401   527   594 I PackageManager: Integrity check passed for file:///data/app/vmdl155575570.tmp
--- logcat crashed pid 6536 (probe) ---
--------- beginning of main
12-29 18:52:52.121  6536  6536 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 18:52:52.319  6536  6536 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 18:52:53.250  6536  6536 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 18:52:53.544  6536  6536 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10148; state: ENABLED
12-29 18:52:53.589  6536  6536 W cell.brawlstar: Entry not found
12-29 18:52:53.590  6536  6536 W cell.brawlstar: Entry not found
12-29 18:52:53.590  6536  6536 W cell.brawlstar: Entry not found
12-29 18:52:53.591  6536  6536 W cell.brawlstar: Entry not found
12-29 18:53:03.648  6536  6568 E Report  : Exiting: 
12-29 18:53:03.648  6536  6568 E Report  : qo.G: !null
12-29 18:53:03.648  6536  6568 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 18:53:03.648  6536  6568 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 18:53:03.648  6536  6568 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 18:53:03.648  6536  6568 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:53:03.648  6536  6568 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 6536
12-29 18:53:03.648  6536  6568 E AndroidRuntime: qo.G: !null
12-29 18:53:03.648  6536  6568 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:53:03.648  6536  6568 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:53:03.648  6536  6568 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:53:03.700  6536  6568 I Process : Sending signal. PID: 6536 SIG: 9
==> strategy filtered/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
Success
installerPackageName: 
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~TUQMIXLYXiFH8_qry2zNag==/com.supercell.brawlstars-jER2uefWZfsxryQJAeSrOw==/lib
probe_tick 5s pid= top= tcp_lines=15
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 18:53:13.121
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10149
        ApplicationExitInfo #0:
          timestamp=2026-12-29 18:53:47.167
          pid=8167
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
          rss=90MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 18:53:47.166  8167  8194 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:53:47.166  8167  8194 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8167
12-29 18:53:47.166  8167  8194 E AndroidRuntime: qo.G: !null
12-29 18:53:47.166  8167  8194 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:53:47.166  8167  8194 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:53:47.166  8167  8194 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:53:47.168   527  8223 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 18:53:47.168   527  1958 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:53:47.169   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3f97c5000 0x3f9cd5000]
12-29 18:53:47.186   527   573 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 18:53:47.187   527   573 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.chimera.GmsIntentOperationService$PersistentTrustedReceiver
12-29 18:53:47.187  8167  8194 I Process : Sending signal. PID: 8167 SIG: 9
12-29 18:53:47.194   527  6928 D HostConnection: createUnique: call
12-29 18:53:47.203   527  6928 D HostConnection: HostConnection::get() New Host Connection established 0x712ff6642f10, tid 6928
12-29 18:53:47.210   527  1958 I ActivityManager: Process com.supercell.brawlstars (pid 8167) has died: fg  TOP 
12-29 18:53:47.210   527   575 I libprocessgroup: Successfully killed process cgroup uid 10149 pid 8167 in 0ms
12-29 18:53:47.216   527  1958 W InputManager-JNI: Input channel object 'e12c4a1 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:53:47.218   527  6928 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 18:53:47.220   527  6928 W OpenGLRenderer: Failed to initialize 101010-2 format, error = EGL_SUCCESS
--- brawlstars log tail (probe) ---
12-29 18:53:35.592   527  1958 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 18:53:35.758   527   574 I ActivityManager: Start proc 8167:com.supercell.brawlstars/u0a149 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 18:53:37.790  8197  8197 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 8197 (cell.brawlstars), pid 8197 (cell.brawlstars)
12-29 18:53:38.023  8200  8200 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:53:38.023  8200  8200 F DEBUG   : pid: 8197, tid: 8197, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:53:38.918   527   594 I PackageManager: Integrity check passed for file:///data/app/vmdl248190633.tmp
12-29 18:53:47.166  8167  8194 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8167
12-29 18:53:47.168   527  1958 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:53:47.210   527  1958 I ActivityManager: Process com.supercell.brawlstars (pid 8167) has died: fg  TOP 
12-29 18:53:47.216   527  1958 W InputManager-JNI: Input channel object 'e12c4a1 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:53:47.675   527   565 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{6c2d31c u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 18:53:52.118  8242  8400 I PlayCore: UID: [10103]  PID: [8242] StandardIntegrity : warmUpIntegrityToken(815409574534)
12-29 18:53:52.118  8242  8541 I PlayCore: UID: [10103]  PID: [8242] StandardIntegrity : Initiate binding to the service.
12-29 18:53:52.124  8242  8242 I PlayCore: UID: [10103]  PID: [8242] StandardIntegrity : ServiceConnectionImpl.onServiceConnected(ComponentInfo{com.android.vending/com.google.android.finsky.expressintegrityservice.ExpressIntegrityService})
12-29 18:53:52.124  8242  8541 I PlayCore: UID: [10103]  PID: [8242] StandardIntegrity : linkToDeath
--- translation/abort lines (probe) ---
12-29 18:53:47.909   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfc4000 0x3fbfcb000]
12-29 18:53:47.924   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfcb000 0x3fbfd2000]
12-29 18:53:47.942   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fa4be000 0x3fa543000]
12-29 18:53:47.955   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fbc81000 0x3fbcc4000]
12-29 18:53:47.977   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd7d000 0x3fbdc0000]
12-29 18:53:48.064   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fa4be000 0x3fa543000]
12-29 18:53:48.074   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fa543000 0x3fa5c8000]
12-29 18:53:48.147   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe2d000 0x3fbeb2000]
12-29 18:53:48.240   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fbeb2000 0x3fbef5000]
12-29 18:53:49.548  8242  8242 W android.vendin: Entry not found
12-29 18:53:49.548  8242  8242 W android.vendin: Entry not found
12-29 18:53:49.549  8242  8242 W android.vendin: Entry not found
12-29 18:53:49.550  8242  8242 W android.vendin: Entry not found
12-29 18:53:49.911  8360  8360 W ding:backgroun: Entry not found
12-29 18:53:49.911  8360  8360 W ding:backgroun: Entry not found
12-29 18:53:49.911  8360  8360 W ding:backgroun: Entry not found
12-29 18:53:49.911  8360  8360 W ding:backgroun: Entry not found
12-29 18:53:51.958  8482  8482 W ng:quick_launc: Entry not found
12-29 18:53:51.959  8482  8482 W ng:quick_launc: Entry not found
12-29 18:53:51.959  8482  8482 W ng:quick_launc: Entry not found
12-29 18:53:51.959  8482  8482 W ng:quick_launc: Entry not found
12-29 18:53:52.487   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fda000 0x3f97c3000]
12-29 18:53:52.541  8566  8576 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:53:52.541  8566  8576 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- package splits/installer (probe) ---
package:/data/app/~~rISeE6tthGqjSMSikvUepw==/com.brawldns.app-Zq8UGf_WwXd4A60arTuw3g==/base.apk=com.brawldns.app
package:/data/app/~~TUQMIXLYXiFH8_qry2zNag==/com.supercell.brawlstars-jER2uefWZfsxryQJAeSrOw==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        56aa6fe com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 814c175
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        56aa6fe com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 3beae5f
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        56aa6fe com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter dcb60ac
--- external data (probe) ---
--- crash buffer (probe) ---
12-29 18:53:38.022  8200  8200 F DEBUG   : ABI: 'x86_64'
12-29 18:53:38.022  8200  8200 F DEBUG   : Timestamp: 2026-12-29 18:53:37.841461076-0800
12-29 18:53:38.022  8200  8200 F DEBUG   : Process uptime: 0s
12-29 18:53:38.023  8200  8200 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:53:38.023  8200  8200 F DEBUG   : pid: 8197, tid: 8197, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:53:38.023  8200  8200 F DEBUG   : uid: 10149
12-29 18:53:38.023  8200  8200 F DEBUG   : signal 6 (SIGABRT), code -1 (SI_QUEUE), fault addr --------
12-29 18:53:38.023  8200  8200 F DEBUG   : Abort message: 'Unknown arm64 sa_restorer in guest sigaction!'
12-29 18:53:38.023  8200  8200 F DEBUG   :     rax 0000000000000000  rbx 0000000000002005  rcx 0000713201a7c5cf  rdx 0000000000000006
12-29 18:53:38.023  8200  8200 F DEBUG   :     r8  0000712f865e6051  r9  0000712f865e6051  r10 00007ffd155b8f60  r11 0000000000000203
12-29 18:53:38.023  8200  8200 F DEBUG   :     r12 0000712f865e5ed0  r13 0000000000000001  r14 00007ffd155b8f58  r15 0000000000002005
12-29 18:53:38.023  8200  8200 F DEBUG   :     rdi 0000000000002005  rsi 0000000000002005
12-29 18:53:38.023  8200  8200 F DEBUG   :     rbp 0000000000000001  rsp 00007ffd155b8f50  rip 0000713201a7c5cf
12-29 18:53:38.023  8200  8200 F DEBUG   : backtrace:
12-29 18:53:38.023  8200  8200 F DEBUG   :       #00 pc 000000000005e5cf  /apex/com.android.runtime/lib64/bionic/libc.so (abort+191) (BuildId: 5db8d317d3741b337ef046540bbdd0f7)
12-29 18:53:38.023  8200  8200 F DEBUG   :       #01 pc 0000000000822064  /apex/com.android.art/lib64/libart.so (art::Runtime::Abort(char const*)+596) (BuildId: cfc3de5d1c7b2855effeb77a784fc353)
12-29 18:53:38.023  8200  8200 F DEBUG   :       #02 pc 00000000000194ac  /apex/com.android.art/lib64/libbase.so (android::base::SetAborter(std::__1::function<void (char const*)>&&)::$_3::__invoke(char const*)+60) (BuildId: a5f823bb6cb32d94038f9d5b24374cd9)
12-29 18:53:38.023  8200  8200 F DEBUG   :       #03 pc 00000000000075f2  /system/lib64/liblog.so (__android_log_assert+370) (BuildId: 93b6eea29968e6806b1f68e2a8476ae0)
12-29 18:53:38.023  8200  8200 F DEBUG   :       #04 pc 000000000013f612  /system/lib64/libndk_translation.so (ndk_translation::GuestSignalAction::Change(int, ndk_translation::Guest_sigaction const*, void (*)(int, siginfo*, void*), ndk_translation::Guest_sigaction*, int*)+706) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:53:38.023  8200  8200 F DEBUG   :       #05 pc 000000000013ff81  /system/lib64/libndk_translation.so (ndk_translation::SetGuestSignalHandler(int, ndk_translation::Guest_sigaction const*, ndk_translation::Guest_sigaction*, int*)+145) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:53:38.023  8200  8200 F DEBUG   :       #06 pc 00000000001a4f72  /system/lib64/libndk_translation.so (ndk_translation::RunGuestSyscall___NR_rt_sigaction(long, long, long, long)+98) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:53:38.023  8200  8200 F DEBUG   :       #07 pc 00000000001a3b4f  /system/lib64/libndk_translation.so (ndk_translation::RunKernelSyscall(ndk_translation::ProcessState*)+79) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:53:38.023  8200  8200 F DEBUG   :       #08 pc 00000000001760c6  /system/lib64/libndk_translation.so (ndk_translation::InterpretInsn(ndk_translation::ProcessState*)+4342) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:53:38.023  8200  8200 F DEBUG   :       #09 pc 00000000001acd8e  /system/lib64/libndk_translation.so (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:53:47.166  8167  8194 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:53:47.166  8167  8194 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8167
12-29 18:53:47.166  8167  8194 E AndroidRuntime: qo.G: !null
12-29 18:53:47.166  8167  8194 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:53:47.166  8167  8194 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:53:47.166  8167  8194 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-29 18:53:35.592   527  1958 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 18:53:35.758   527   574 I ActivityManager: Start proc 8167:com.supercell.brawlstars/u0a149 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 18:53:38.023  8200  8200 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:53:38.023  8200  8200 F DEBUG   : pid: 8197, tid: 8197, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:53:38.918   527   594 I PackageManager: Integrity check passed for file:///data/app/vmdl248190633.tmp
12-29 18:53:47.166  8167  8194 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8167
12-29 18:53:47.168   527  1958 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:53:47.210   527  1958 I ActivityManager: Process com.supercell.brawlstars (pid 8167) has died: fg  TOP 
12-29 18:53:47.216   527  1958 W InputManager-JNI: Input channel object 'e12c4a1 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:53:47.675   527   565 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{6c2d31c u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-29 18:53:52.118  8242  8400 I PlayCore: UID: [10103]  PID: [8242] StandardIntegrity : warmUpIntegrityToken(815409574534)
12-29 18:53:52.118  8242  8541 I PlayCore: UID: [10103]  PID: [8242] StandardIntegrity : Initiate binding to the service.
12-29 18:53:52.124  8242  8242 I PlayCore: UID: [10103]  PID: [8242] StandardIntegrity : ServiceConnectionImpl.onServiceConnected(ComponentInfo{com.android.vending/com.google.android.finsky.expressintegrityservice.ExpressIntegrityService})
12-29 18:53:52.124  8242  8541 I PlayCore: UID: [10103]  PID: [8242] StandardIntegrity : linkToDeath
--- logcat crashed pid 8167 (probe) ---
--------- beginning of main
12-29 18:53:35.829  8167  8167 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 18:53:35.965  8167  8167 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 18:53:37.093  8167  8167 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 18:53:37.126  8167  8167 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10149; state: ENABLED
12-29 18:53:37.158  8167  8167 W cell.brawlstar: Entry not found
12-29 18:53:37.158  8167  8167 W cell.brawlstar: Entry not found
12-29 18:53:37.158  8167  8167 W cell.brawlstar: Entry not found
12-29 18:53:37.159  8167  8167 W cell.brawlstar: Entry not found
12-29 18:53:47.166  8167  8194 E Report  : Exiting: 
12-29 18:53:47.166  8167  8194 E Report  : qo.G: !null
12-29 18:53:47.166  8167  8194 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 18:53:47.166  8167  8194 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 18:53:47.166  8167  8194 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 18:53:47.166  8167  8194 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:53:47.166  8167  8194 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 8167
12-29 18:53:47.166  8167  8194 E AndroidRuntime: qo.G: !null
12-29 18:53:47.166  8167  8194 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:53:47.166  8167  8194 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:53:47.166  8167  8194 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:53:47.187  8167  8194 I Process : Sending signal. PID: 8167 SIG: 9
==> strategy filtered/plain did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack method=session files=4
install-create out: Success: created install session [939771109]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~TllFEtJZ17-21wm3VKO08Q==/com.supercell.brawlstars-rKyHei0KveX5OLXKBv2nRQ==/lib
probe_tick 5s pid= top= tcp_lines=11
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 18:53:54.752
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10150
        ApplicationExitInfo #0:
          timestamp=2026-12-29 18:54:18.814
          pid=9132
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
          rss=90MB
          description=crash
          state=empty
          trace=null
--- AndroidRuntime tail (probe) ---
12-29 18:54:18.813  9132  9150 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:54:18.813  9132  9150 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9132
12-29 18:54:18.813  9132  9150 E AndroidRuntime: qo.G: !null
12-29 18:54:18.813  9132  9150 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:54:18.813  9132  9150 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:54:18.813  9132  9150 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:54:18.815   527  9499 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 18:54:18.815   527  1959 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:54:18.816   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fb59a000 0x3fbaaa000]
12-29 18:54:18.829  9132  9150 I Process : Sending signal. PID: 9132 SIG: 9
12-29 18:54:18.840   527  1978 I ActivityManager: Process com.supercell.brawlstars (pid 9132) has died: fg  TOP 
12-29 18:54:18.841   527  1978 W InputManager-JNI: Input channel object 'e24f273 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:54:18.846   527   575 I libprocessgroup: Successfully killed process cgroup uid 10120 pid 9444 in 43ms
12-29 18:54:18.854   345   345 I Zygote  : Process 9132 exited due to signal 9 (Killed)
12-29 18:54:18.856   527  1978 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=15 attached=false
12-29 18:54:18.856   527  1978 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=15 attached=false
12-29 18:54:18.863  6125  6125 I A       : Trimming objects from memory, since app is in the background.
12-29 18:54:18.865  8360  8360 I Finsky:background: [2] Memory trim requested to level 5
12-29 18:54:18.865  8242  8242 I Finsky  : [2] Memory trim requested to level 5
--- brawlstars log tail (probe) ---
12-29 18:54:07.973   527   560 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 18:54:08.038   527   574 I ActivityManager: Start proc 9132:com.supercell.brawlstars/u0a150 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 18:54:09.411  9152  9152 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 9152 (cell.brawlstars), pid 9152 (cell.brawlstars)
12-29 18:54:09.581  9155  9155 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:54:09.581  9155  9155 F DEBUG   : pid: 9152, tid: 9152, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:54:16.583   527   594 I PackageManager: Integrity check passed for file:///data/app/vmdl1099984790.tmp
12-29 18:54:18.813  9132  9150 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9132
12-29 18:54:18.815   527  1959 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:54:18.840   527  1978 I ActivityManager: Process com.supercell.brawlstars (pid 9132) has died: fg  TOP 
12-29 18:54:18.841   527  1978 W InputManager-JNI: Input channel object 'e24f273 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:54:19.317   527   565 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{16e356 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 18:54:18.889   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fadb1000 0x3fb59a000]
12-29 18:54:19.003   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fbdb2000 0x3fbe37000]
12-29 18:54:19.022   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3f9cd5000 0x3fa4be000]
12-29 18:54:19.079   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfee000 0x3fbff5000]
12-29 18:54:19.168   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fa543000 0x3fad2c000]
12-29 18:54:19.222   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fbff5000 0x3fbffc000]
12-29 18:54:19.255   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fa543000 0x3fad2c000]
12-29 18:54:19.340   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf7a000 0x3fbf81000]
12-29 18:54:19.400   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fad2c000 0x3fb515000]
12-29 18:54:19.402   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fbf81000 0x3fbf88000]
12-29 18:54:19.436   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fda000 0x3f97c3000]
12-29 18:54:19.507   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fb515000 0x3fb59a000]
12-29 18:54:19.547   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe37000 0x3fbe7a000]
12-29 18:54:19.566   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe7a000 0x3fbebd000]
12-29 18:54:19.703   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fbebd000 0x3fbf00000]
12-29 18:54:19.758   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fbaaa000 0x3fbb2f000]
12-29 18:54:20.477  9502  9664 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:54:20.477  9502  9664 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
12-29 18:54:20.540   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3f9cd5000 0x3fa4be000]
12-29 18:54:20.557   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 18:54:20.558   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 18:54:24.123   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3f9cd5000 0x3fa4be000]
12-29 18:54:24.218 10451 10453 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:54:24.218 10451 10453 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- package splits/installer (probe) ---
package:/data/app/~~rISeE6tthGqjSMSikvUepw==/com.brawldns.app-Zq8UGf_WwXd4A60arTuw3g==/base.apk=com.brawldns.app
package:/data/app/~~TllFEtJZ17-21wm3VKO08Q==/com.supercell.brawlstars-rKyHei0KveX5OLXKBv2nRQ==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        5116b7e com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 3cbaff5
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        5116b7e com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 89f58df
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        5116b7e com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 466f92c
--- external data (probe) ---
--- crash buffer (probe) ---
12-29 18:54:09.580  9155  9155 F DEBUG   : ABI: 'x86_64'
12-29 18:54:09.580  9155  9155 F DEBUG   : Timestamp: 2026-12-29 18:54:09.459705408-0800
12-29 18:54:09.580  9155  9155 F DEBUG   : Process uptime: 0s
12-29 18:54:09.581  9155  9155 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:54:09.581  9155  9155 F DEBUG   : pid: 9152, tid: 9152, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:54:09.581  9155  9155 F DEBUG   : uid: 10150
12-29 18:54:09.581  9155  9155 F DEBUG   : signal 6 (SIGABRT), code -1 (SI_QUEUE), fault addr --------
12-29 18:54:09.581  9155  9155 F DEBUG   : Abort message: 'Unknown arm64 sa_restorer in guest sigaction!'
12-29 18:54:09.581  9155  9155 F DEBUG   :     rax 0000000000000000  rbx 00000000000023c0  rcx 0000713201a7c5cf  rdx 0000000000000006
12-29 18:54:09.581  9155  9155 F DEBUG   :     r8  0000712f865e6051  r9  0000712f865e6051  r10 00007ffd155b8f60  r11 0000000000000207
12-29 18:54:09.581  9155  9155 F DEBUG   :     r12 0000712f865e5ed0  r13 0000000000000001  r14 00007ffd155b8f58  r15 00000000000023c0
12-29 18:54:09.581  9155  9155 F DEBUG   :     rdi 00000000000023c0  rsi 00000000000023c0
12-29 18:54:09.581  9155  9155 F DEBUG   :     rbp 0000000000000001  rsp 00007ffd155b8f50  rip 0000713201a7c5cf
12-29 18:54:09.581  9155  9155 F DEBUG   : backtrace:
12-29 18:54:09.581  9155  9155 F DEBUG   :       #00 pc 000000000005e5cf  /apex/com.android.runtime/lib64/bionic/libc.so (abort+191) (BuildId: 5db8d317d3741b337ef046540bbdd0f7)
12-29 18:54:09.581  9155  9155 F DEBUG   :       #01 pc 0000000000822064  /apex/com.android.art/lib64/libart.so (art::Runtime::Abort(char const*)+596) (BuildId: cfc3de5d1c7b2855effeb77a784fc353)
12-29 18:54:09.581  9155  9155 F DEBUG   :       #02 pc 00000000000194ac  /apex/com.android.art/lib64/libbase.so (android::base::SetAborter(std::__1::function<void (char const*)>&&)::$_3::__invoke(char const*)+60) (BuildId: a5f823bb6cb32d94038f9d5b24374cd9)
12-29 18:54:09.581  9155  9155 F DEBUG   :       #03 pc 00000000000075f2  /system/lib64/liblog.so (__android_log_assert+370) (BuildId: 93b6eea29968e6806b1f68e2a8476ae0)
12-29 18:54:09.581  9155  9155 F DEBUG   :       #04 pc 000000000013f612  /system/lib64/libndk_translation.so (ndk_translation::GuestSignalAction::Change(int, ndk_translation::Guest_sigaction const*, void (*)(int, siginfo*, void*), ndk_translation::Guest_sigaction*, int*)+706) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:54:09.581  9155  9155 F DEBUG   :       #05 pc 000000000013ff81  /system/lib64/libndk_translation.so (ndk_translation::SetGuestSignalHandler(int, ndk_translation::Guest_sigaction const*, ndk_translation::Guest_sigaction*, int*)+145) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:54:09.581  9155  9155 F DEBUG   :       #06 pc 00000000001a4f72  /system/lib64/libndk_translation.so (ndk_translation::RunGuestSyscall___NR_rt_sigaction(long, long, long, long)+98) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:54:09.581  9155  9155 F DEBUG   :       #07 pc 00000000001a3b4f  /system/lib64/libndk_translation.so (ndk_translation::RunKernelSyscall(ndk_translation::ProcessState*)+79) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:54:09.581  9155  9155 F DEBUG   :       #08 pc 00000000001760c6  /system/lib64/libndk_translation.so (ndk_translation::InterpretInsn(ndk_translation::ProcessState*)+4342) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:54:09.581  9155  9155 F DEBUG   :       #09 pc 00000000001acd8e  /system/lib64/libndk_translation.so (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:54:18.813  9132  9150 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:54:18.813  9132  9150 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9132
12-29 18:54:18.813  9132  9150 E AndroidRuntime: qo.G: !null
12-29 18:54:18.813  9132  9150 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:54:18.813  9132  9150 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:54:18.813  9132  9150 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-29 18:54:07.973   527   560 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 18:54:08.038   527   574 I ActivityManager: Start proc 9132:com.supercell.brawlstars/u0a150 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 18:54:09.581  9155  9155 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:54:09.581  9155  9155 F DEBUG   : pid: 9152, tid: 9152, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:54:16.583   527   594 I PackageManager: Integrity check passed for file:///data/app/vmdl1099984790.tmp
12-29 18:54:18.813  9132  9150 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9132
12-29 18:54:18.815   527  1959 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:54:18.840   527  1978 I ActivityManager: Process com.supercell.brawlstars (pid 9132) has died: fg  TOP 
12-29 18:54:18.841   527  1978 W InputManager-JNI: Input channel object 'e24f273 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:54:19.317   527   565 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{16e356 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- logcat crashed pid 9132 (probe) ---
--------- beginning of main
12-29 18:54:08.025  9132  9132 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 18:54:08.102  9132  9132 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 18:54:08.746  9132  9132 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 18:54:08.771  9132  9132 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10150; state: ENABLED
12-29 18:54:08.802  9132  9132 W cell.brawlstar: Entry not found
12-29 18:54:08.806  9132  9132 W cell.brawlstar: Entry not found
12-29 18:54:08.806  9132  9132 W cell.brawlstar: Entry not found
12-29 18:54:18.813  9132  9150 E Report  : Exiting: 
12-29 18:54:18.813  9132  9150 E Report  : qo.G: !null
12-29 18:54:18.813  9132  9150 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 18:54:18.813  9132  9150 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 18:54:18.813  9132  9150 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 18:54:18.813  9132  9150 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:54:18.813  9132  9150 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 9132
12-29 18:54:18.813  9132  9150 E AndroidRuntime: qo.G: !null
12-29 18:54:18.813  9132  9150 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:54:18.813  9132  9150 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:54:18.813  9132  9150 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:54:18.829  9132  9150 I Process : Sending signal. PID: 9132 SIG: 9
==> strategy nopack/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full method=session files=5
install-create out: Success: created install session [550927494]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Success
installerPackageName:     installerPackageName=com.android.vending
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~1ZY3SPp5b57kjlD6d3xjzw==/com.supercell.brawlstars-MAjdYGn3r3lhjLjl1mY1Iw==/lib
probe_tick 5s pid= top= tcp_lines=20
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 18:54:30.651
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10151
        ApplicationExitInfo #0:
          timestamp=2026-12-29 18:55:05.570
          pid=14126
          realUid=10151
          packageUid=10151
          definingUid=10151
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
12-29 18:55:05.569 14126 14143 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:55:05.569 14126 14143 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 14126
12-29 18:55:05.569 14126 14143 E AndroidRuntime: qo.G: !null
12-29 18:55:05.569 14126 14143 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:55:05.569 14126 14143 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:55:05.569 14126 14143 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:55:05.571   527 14227 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 18:55:05.571   527  1118 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:55:05.572   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fb817000 0x3fbd27000]
12-29 18:55:05.583   527   573 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 18:55:05.584 14126 14143 I Process : Sending signal. PID: 14126 SIG: 9
12-29 18:55:05.589   527  6928 D HostConnection: createUnique: call
12-29 18:55:05.592 12803 14228 I DropBoxUtil: (REDACTED) Reading dropbox entry with tag %s and timestamp %d
12-29 18:55:05.592   527  6928 D HostConnection: HostConnection::get() New Host Connection established 0x712ff6616510, tid 6928
12-29 18:55:05.598   527  6928 D HostConnection: HostComposition ext ANDROID_EMU_CHECKSUM_HELPER_v1 ANDROID_EMU_native_sync_v2 ANDROID_EMU_dma_v1 ANDROID_EMU_direct_mem ANDROID_EMU_host_composition_v1 ANDROID_EMU_host_composition_v2 ANDROID_EMU_vulkan ANDROID_EMU_deferred_vulkan_commands ANDROID_EMU_vulkan_null_optional_strings ANDROID_EMU_vulkan_create_resources_with_requirements ANDROID_EMU_YUV_Cache ANDROID_EMU_vulkan_ignored_handles ANDROID_EMU_has_shared_slots_host_memory_allocator ANDROID_EMU_vulkan_free_memory_sync ANDROID_EMU_vulkan_shader_float16_int8 ANDROID_EMU_vulkan_async_queue_submit ANDROID_EMU_vulkan_queue_submit_with_commands ANDROID_EMU_sync_buffer_data ANDROID_EMU_vulkan_async_qsri ANDROID_EMU_read_color_buffer_dma ANDROID_EMU_hwc_color_transform ANDROID_EMU_hwc_display_power_mode GL_OES_EGL_image_external_essl3 GL_OES_vertex_array_object GL_KHR_texture_compression_astc_ldr ANDROID_EMU_host_side_tracing ANDROID_EMU_gles_max_version_3_0 
12-29 18:55:05.598   527   560 I ActivityManager: Process com.supercell.brawlstars (pid 14126) has died: fg  TOP 
12-29 18:55:05.602   527   575 I libprocessgroup: Successfully killed process cgroup uid 10151 pid 14126 in 0ms
12-29 18:55:05.606   345   345 I Zygote  : Process 14126 exited due to signal 9 (Killed)
12-29 18:55:05.608   527  6928 W OpenGLRenderer: Failed to initialize 101010-2 format, error = EGL_SUCCESS
--- brawlstars log tail (probe) ---
12-29 18:54:53.939   527  2108 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 18:54:53.998   527   574 I ActivityManager: Start proc 14126:com.supercell.brawlstars/u0a151 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 18:54:56.166 14145 14145 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 14145 (cell.brawlstars), pid 14145 (cell.brawlstars)
12-29 18:54:56.463 14149 14149 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:54:56.463 14149 14149 F DEBUG   : pid: 14145, tid: 14145, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:55:05.569 14126 14143 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 14126
12-29 18:55:05.571   527  1118 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:55:05.598   527   560 I ActivityManager: Process com.supercell.brawlstars (pid 14126) has died: fg  TOP 
12-29 18:55:05.610   527   560 W InputManager-JNI: Input channel object 'cf63886 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:55:06.071   527   565 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{bc719a8 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 18:55:05.851   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3f97c5000 0x3f9fae000]
12-29 18:55:05.877   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fb71b000 0x3fb7a0000]
12-29 18:55:05.910   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfa4000 0x3fbfab000]
12-29 18:55:06.026   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3f9fae000 0x3fa797000]
12-29 18:55:06.052   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3f9fae000 0x3fa797000]
12-29 18:55:06.072   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfab000 0x3fbfb2000]
12-29 18:55:06.111   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfb2000 0x3fbfb9000]
12-29 18:55:06.112   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fa797000 0x3faf80000]
12-29 18:55:06.114   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfb9000 0x3fbfc0000]
12-29 18:55:06.119   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd27000 0x3fbdac000]
12-29 18:55:06.123 12741 14230 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:55:06.124 12741 14230 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
12-29 18:55:06.155   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fda000 0x3f97c3000]
12-29 18:55:06.186   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 18:55:06.213   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3f97c5000 0x3f9fae000]
12-29 18:55:06.230   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbdac000 0x3fbdef000]
12-29 18:55:06.244   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 18:55:06.401   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbdef000 0x3fbe32000]
12-29 18:55:06.434   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd27000 0x3fbdac000]
12-29 18:55:06.570   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe32000 0x3fbeb7000]
12-29 18:55:06.796   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbeb7000 0x3fbefa000]
12-29 18:55:10.712   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78d000 0x3fef76000]
12-29 18:55:10.746 14266 14267 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:55:10.746 14266 14267 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- package splits/installer (probe) ---
package:/data/app/~~rISeE6tthGqjSMSikvUepw==/com.brawldns.app-Zq8UGf_WwXd4A60arTuw3g==/base.apk=com.brawldns.app
package:/data/app/~~1ZY3SPp5b57kjlD6d3xjzw==/com.supercell.brawlstars-MAjdYGn3r3lhjLjl1mY1Iw==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        2615c21 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 19f8734
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        2615c21 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter c7846
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        2615c21 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter e18ba07
--- external data (probe) ---
--- crash buffer (probe) ---
12-29 18:54:56.463 14149 14149 F DEBUG   : ABI: 'x86_64'
12-29 18:54:56.463 14149 14149 F DEBUG   : Timestamp: 2026-12-29 18:54:56.207738145-0800
12-29 18:54:56.463 14149 14149 F DEBUG   : Process uptime: 0s
12-29 18:54:56.463 14149 14149 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:54:56.463 14149 14149 F DEBUG   : pid: 14145, tid: 14145, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:54:56.463 14149 14149 F DEBUG   : uid: 10151
12-29 18:54:56.463 14149 14149 F DEBUG   : signal 6 (SIGABRT), code -1 (SI_QUEUE), fault addr --------
12-29 18:54:56.463 14149 14149 F DEBUG   : Abort message: 'Unknown arm64 sa_restorer in guest sigaction!'
12-29 18:54:56.463 14149 14149 F DEBUG   :     rax 0000000000000000  rbx 0000000000003741  rcx 0000713201a7c5cf  rdx 0000000000000006
12-29 18:54:56.463 14149 14149 F DEBUG   :     r8  0000712f865e6051  r9  0000712f865e6051  r10 00007ffd155b8f60  r11 0000000000000207
12-29 18:54:56.463 14149 14149 F DEBUG   :     r12 0000712f865e5ed0  r13 0000000000000001  r14 00007ffd155b8f58  r15 0000000000003741
12-29 18:54:56.463 14149 14149 F DEBUG   :     rdi 0000000000003741  rsi 0000000000003741
12-29 18:54:56.463 14149 14149 F DEBUG   :     rbp 0000000000000001  rsp 00007ffd155b8f50  rip 0000713201a7c5cf
12-29 18:54:56.463 14149 14149 F DEBUG   : backtrace:
12-29 18:54:56.463 14149 14149 F DEBUG   :       #00 pc 000000000005e5cf  /apex/com.android.runtime/lib64/bionic/libc.so (abort+191) (BuildId: 5db8d317d3741b337ef046540bbdd0f7)
12-29 18:54:56.463 14149 14149 F DEBUG   :       #01 pc 0000000000822064  /apex/com.android.art/lib64/libart.so (art::Runtime::Abort(char const*)+596) (BuildId: cfc3de5d1c7b2855effeb77a784fc353)
12-29 18:54:56.463 14149 14149 F DEBUG   :       #02 pc 00000000000194ac  /apex/com.android.art/lib64/libbase.so (android::base::SetAborter(std::__1::function<void (char const*)>&&)::$_3::__invoke(char const*)+60) (BuildId: a5f823bb6cb32d94038f9d5b24374cd9)
12-29 18:54:56.463 14149 14149 F DEBUG   :       #03 pc 00000000000075f2  /system/lib64/liblog.so (__android_log_assert+370) (BuildId: 93b6eea29968e6806b1f68e2a8476ae0)
12-29 18:54:56.463 14149 14149 F DEBUG   :       #04 pc 000000000013f612  /system/lib64/libndk_translation.so (ndk_translation::GuestSignalAction::Change(int, ndk_translation::Guest_sigaction const*, void (*)(int, siginfo*, void*), ndk_translation::Guest_sigaction*, int*)+706) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:54:56.463 14149 14149 F DEBUG   :       #05 pc 000000000013ff81  /system/lib64/libndk_translation.so (ndk_translation::SetGuestSignalHandler(int, ndk_translation::Guest_sigaction const*, ndk_translation::Guest_sigaction*, int*)+145) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:54:56.463 14149 14149 F DEBUG   :       #06 pc 00000000001a4f72  /system/lib64/libndk_translation.so (ndk_translation::RunGuestSyscall___NR_rt_sigaction(long, long, long, long)+98) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:54:56.463 14149 14149 F DEBUG   :       #07 pc 00000000001a3b4f  /system/lib64/libndk_translation.so (ndk_translation::RunKernelSyscall(ndk_translation::ProcessState*)+79) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:54:56.463 14149 14149 F DEBUG   :       #08 pc 00000000001760c6  /system/lib64/libndk_translation.so (ndk_translation::InterpretInsn(ndk_translation::ProcessState*)+4342) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:54:56.463 14149 14149 F DEBUG   :       #09 pc 00000000001acd8e  /system/lib64/libndk_translation.so (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:55:05.569 14126 14143 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:55:05.569 14126 14143 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 14126
12-29 18:55:05.569 14126 14143 E AndroidRuntime: qo.G: !null
12-29 18:55:05.569 14126 14143 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:55:05.569 14126 14143 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:55:05.569 14126 14143 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-29 18:54:53.939   527  2108 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 18:54:53.998   527   574 I ActivityManager: Start proc 14126:com.supercell.brawlstars/u0a151 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 18:54:56.463 14149 14149 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:54:56.463 14149 14149 F DEBUG   : pid: 14145, tid: 14145, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:55:05.569 14126 14143 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 14126
12-29 18:55:05.571   527  1118 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:55:05.598   527   560 I ActivityManager: Process com.supercell.brawlstars (pid 14126) has died: fg  TOP 
12-29 18:55:05.610   527   560 W InputManager-JNI: Input channel object 'cf63886 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:55:06.071   527   565 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{bc719a8 u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- logcat crashed pid 14126 (probe) ---
--------- beginning of main
12-29 18:54:54.010 14126 14126 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 18:54:54.134 14126 14126 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 18:54:55.477 14126 14126 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 18:54:55.510 14126 14126 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10151; state: ENABLED
12-29 18:54:55.551 14126 14126 W cell.brawlstar: Entry not found
12-29 18:54:55.552 14126 14126 W cell.brawlstar: Entry not found
12-29 18:54:55.552 14126 14126 W cell.brawlstar: Entry not found
12-29 18:54:55.553 14126 14126 W cell.brawlstar: Entry not found
12-29 18:55:05.569 14126 14143 E Report  : Exiting: 
12-29 18:55:05.569 14126 14143 E Report  : qo.G: !null
12-29 18:55:05.569 14126 14143 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 18:55:05.569 14126 14143 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 18:55:05.569 14126 14143 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 18:55:05.569 14126 14143 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:55:05.569 14126 14143 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 14126
12-29 18:55:05.569 14126 14143 E AndroidRuntime: qo.G: !null
12-29 18:55:05.569 14126 14143 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:55:05.569 14126 14143 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:55:05.569 14126 14143 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:55:05.584 14126 14143 I Process : Sending signal. PID: 14126 SIG: 9
==> strategy full/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
Success
installerPackageName: 
legacyNativeLibraryDir:     legacyNativeLibraryDir=/data/app/~~SWirgrtM_kutQnB1ijDA6g==/com.supercell.brawlstars-nxRUuR-kYVwjH3yJpswJwA==/lib
probe_tick 5s pid= top= tcp_lines=11
probe_launch waited=5s pid= fatal=1 launcher=com.supercell.brawlstars/.GameApp
screenshot: game-test-artifacts/probe_5s.png
--- exit-info (probe) ---
ACTIVITY MANAGER PROCESS EXIT INFO (dumpsys activity exit-info)
Last Timestamp of Persistence Into Persistent Storage: 2026-12-29 18:55:11.769
  package: com.supercell.brawlstars
    Historical Process Exit for uid=10152
        ApplicationExitInfo #0:
          timestamp=2026-12-29 18:55:32.456
          pid=14568
          realUid=10152
          packageUid=10152
          definingUid=10152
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
12-29 18:55:32.454 14568 14585 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:55:32.454 14568 14585 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 14568
12-29 18:55:32.454 14568 14585 E AndroidRuntime: qo.G: !null
12-29 18:55:32.454 14568 14585 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:55:32.454 14568 14585 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:55:32.454 14568 14585 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:55:32.456   527   708 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:55:32.457   527 14598 I DropBoxManagerService: add tag=data_app_crash isTagEnabled=true flags=0x2
12-29 18:55:32.458   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fb0f3000 0x3fb603000]
12-29 18:55:32.467   527   573 W BroadcastQueue: Background execution not allowed: receiving Intent { act=android.intent.action.DROPBOX_ENTRY_ADDED flg=0x10 (has extras) } to com.google.android.gms/.stats.service.DropBoxEntryAddedReceiver
12-29 18:55:32.468 14568 14585 I Process : Sending signal. PID: 14568 SIG: 9
12-29 18:55:32.478   527   575 I libprocessgroup: Successfully killed process cgroup uid 10152 pid 14568 in 0ms
12-29 18:55:32.478   527   617 I ActivityManager: Process com.supercell.brawlstars (pid 14568) has died: fg  TOP 
12-29 18:55:32.481   527   617 W InputManager-JNI: Input channel object '7307a57 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:55:32.488 12803 14601 I DropBoxUtil: (REDACTED) Reading dropbox entry with tag %s and timestamp %d
12-29 18:55:32.506   527   617 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=17 attached=false
12-29 18:55:32.506   527   617 W ActivityTaskManager: Can't find TaskDisplayArea to determine support for multi window. Task id=17 attached=false
12-29 18:55:32.510   527  2439 W WindowManager: Failed looking up window session=Session{decd271 782:u0a10136} callers=com.android.server.wm.WindowManagerService.windowForClientLocked:5592 com.android.server.wm.WindowManagerService.relayoutWindow:2223 com.android.server.wm.Session.relayout:235 
12-29 18:55:32.512   345   345 I Zygote  : Process 14568 exited due to signal 9 (Killed)
--- brawlstars log tail (probe) ---
12-29 18:55:21.704   527   708 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 18:55:21.721   527   574 I ActivityManager: Start proc 14568:com.supercell.brawlstars/u0a152 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 18:55:22.947 14587 14587 F libc    : Fatal signal 6 (SIGABRT), code -1 (SI_QUEUE) in tid 14587 (cell.brawlstars), pid 14587 (cell.brawlstars)
12-29 18:55:23.019 14590 14590 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:55:23.019 14590 14590 F DEBUG   : pid: 14587, tid: 14587, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:55:32.454 14568 14585 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 14568
12-29 18:55:32.456   527   708 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:55:32.478   527   617 I ActivityManager: Process com.supercell.brawlstars (pid 14568) has died: fg  TOP 
12-29 18:55:32.481   527   617 W InputManager-JNI: Input channel object '7307a57 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:55:32.957   527   565 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{6b71e5f u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- translation/abort lines (probe) ---
12-29 18:55:32.556   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 18:55:32.565   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3f9fae000 0x3fa797000]
12-29 18:55:32.600   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fa797000 0x3faf80000]
12-29 18:55:32.602   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fd7bb000 0x3fdfa4000]
12-29 18:55:32.667   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fa797000 0x3faf80000]
12-29 18:55:32.669   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fdfa4000 0x3fe78d000]
12-29 18:55:32.719   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fa797000 0x3faf80000]
12-29 18:55:32.736   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fb06e000 0x3fb0f3000]
12-29 18:55:32.758   361   449 D goldfish-address-space: claimShared: Ask to claim region [0x3fe78d000 0x3fef76000]
12-29 18:55:32.766   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfdc000 0x3fbfe3000]
12-29 18:55:32.810   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3f8fda000 0x3f97c3000]
12-29 18:55:32.854   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3f97c5000 0x3f9fae000]
12-29 18:55:32.938   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfe3000 0x3fbfea000]
12-29 18:55:33.043   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbfea000 0x3fbff1000]
12-29 18:55:33.094   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbff1000 0x3fbff8000]
12-29 18:55:33.121   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd9e000 0x3fbe23000]
12-29 18:55:33.134   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbeb7000 0x3fbefa000]
12-29 18:55:33.137   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd27000 0x3fbd6a000]
12-29 18:55:33.177   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbd6a000 0x3fbdef000]
12-29 18:55:33.246   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbdef000 0x3fbe74000]
12-29 18:55:33.324   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3fbe74000 0x3fbeb7000]
12-29 18:55:37.529   361   423 D goldfish-address-space: claimShared: Ask to claim region [0x3f9fae000 0x3fa797000]
12-29 18:55:37.544 14616 14617 D goldfish-address-space: allocate: Ask for block of size 0x100
12-29 18:55:37.544 14616 14617 D goldfish-address-space: allocate: ioctl allocate returned offset 0x3f7ffe000 size 0x2000
--- tombstones (probe) ---
--- package splits/installer (probe) ---
package:/data/app/~~rISeE6tthGqjSMSikvUepw==/com.brawldns.app-Zq8UGf_WwXd4A60arTuw3g==/base.apk=com.brawldns.app
package:/data/app/~~SWirgrtM_kutQnB1ijDA6g==/com.supercell.brawlstars-nxRUuR-kYVwjH3yJpswJwA==/base.apk=com.supercell.brawlstars
      androidx.profileinstaller.action.SAVE_PROFILE:
        1667f16 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 78e2a6d
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        1667f16 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 4610097
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      androidx.profileinstaller.action.SKIP_FILE:
        1667f16 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 7457284
--- external data (probe) ---
--- crash buffer (probe) ---
12-29 18:55:23.019 14590 14590 F DEBUG   : ABI: 'x86_64'
12-29 18:55:23.019 14590 14590 F DEBUG   : Timestamp: 2026-12-29 18:55:22.969240790-0800
12-29 18:55:23.019 14590 14590 F DEBUG   : Process uptime: 0s
12-29 18:55:23.019 14590 14590 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:55:23.019 14590 14590 F DEBUG   : pid: 14587, tid: 14587, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:55:23.019 14590 14590 F DEBUG   : uid: 10152
12-29 18:55:23.019 14590 14590 F DEBUG   : signal 6 (SIGABRT), code -1 (SI_QUEUE), fault addr --------
12-29 18:55:23.019 14590 14590 F DEBUG   : Abort message: 'Unknown arm64 sa_restorer in guest sigaction!'
12-29 18:55:23.019 14590 14590 F DEBUG   :     rax 0000000000000000  rbx 00000000000038fb  rcx 0000713201a7c5cf  rdx 0000000000000006
12-29 18:55:23.019 14590 14590 F DEBUG   :     r8  0000712f865e6051  r9  0000712f865e6051  r10 00007ffd155b8f60  r11 0000000000000203
12-29 18:55:23.019 14590 14590 F DEBUG   :     r12 0000712f865e5ed0  r13 0000000000000001  r14 00007ffd155b8f58  r15 00000000000038fb
12-29 18:55:23.019 14590 14590 F DEBUG   :     rdi 00000000000038fb  rsi 00000000000038fb
12-29 18:55:23.019 14590 14590 F DEBUG   :     rbp 0000000000000001  rsp 00007ffd155b8f50  rip 0000713201a7c5cf
12-29 18:55:23.019 14590 14590 F DEBUG   : backtrace:
12-29 18:55:23.019 14590 14590 F DEBUG   :       #00 pc 000000000005e5cf  /apex/com.android.runtime/lib64/bionic/libc.so (abort+191) (BuildId: 5db8d317d3741b337ef046540bbdd0f7)
12-29 18:55:23.019 14590 14590 F DEBUG   :       #01 pc 0000000000822064  /apex/com.android.art/lib64/libart.so (art::Runtime::Abort(char const*)+596) (BuildId: cfc3de5d1c7b2855effeb77a784fc353)
12-29 18:55:23.019 14590 14590 F DEBUG   :       #02 pc 00000000000194ac  /apex/com.android.art/lib64/libbase.so (android::base::SetAborter(std::__1::function<void (char const*)>&&)::$_3::__invoke(char const*)+60) (BuildId: a5f823bb6cb32d94038f9d5b24374cd9)
12-29 18:55:23.019 14590 14590 F DEBUG   :       #03 pc 00000000000075f2  /system/lib64/liblog.so (__android_log_assert+370) (BuildId: 93b6eea29968e6806b1f68e2a8476ae0)
12-29 18:55:23.019 14590 14590 F DEBUG   :       #04 pc 000000000013f612  /system/lib64/libndk_translation.so (ndk_translation::GuestSignalAction::Change(int, ndk_translation::Guest_sigaction const*, void (*)(int, siginfo*, void*), ndk_translation::Guest_sigaction*, int*)+706) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:55:23.019 14590 14590 F DEBUG   :       #05 pc 000000000013ff81  /system/lib64/libndk_translation.so (ndk_translation::SetGuestSignalHandler(int, ndk_translation::Guest_sigaction const*, ndk_translation::Guest_sigaction*, int*)+145) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:55:23.019 14590 14590 F DEBUG   :       #06 pc 00000000001a4f72  /system/lib64/libndk_translation.so (ndk_translation::RunGuestSyscall___NR_rt_sigaction(long, long, long, long)+98) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:55:23.019 14590 14590 F DEBUG   :       #07 pc 00000000001a3b4f  /system/lib64/libndk_translation.so (ndk_translation::RunKernelSyscall(ndk_translation::ProcessState*)+79) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:55:23.019 14590 14590 F DEBUG   :       #08 pc 00000000001760c6  /system/lib64/libndk_translation.so (ndk_translation::InterpretInsn(ndk_translation::ProcessState*)+4342) (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:55:23.019 14590 14590 F DEBUG   :       #09 pc 00000000001acd8e  /system/lib64/libndk_translation.so (BuildId: 1862bd8eec615da2545e0af18654e2ee)
12-29 18:55:32.454 14568 14585 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:55:32.454 14568 14585 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 14568
12-29 18:55:32.454 14568 14585 E AndroidRuntime: qo.G: !null
12-29 18:55:32.454 14568 14585 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:55:32.454 14568 14585 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:55:32.454 14568 14585 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
--- playcore/finsky/supercell lines (probe) ---
12-29 18:55:21.704   527   708 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-29 18:55:21.721   527   574 I ActivityManager: Start proc 14568:com.supercell.brawlstars/u0a152 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-29 18:55:23.019 14590 14590 F DEBUG   : Cmdline: com.supercell.brawlstars
12-29 18:55:23.019 14590 14590 F DEBUG   : pid: 14587, tid: 14587, name: cell.brawlstars  >>> com.supercell.brawlstars <<<
12-29 18:55:32.454 14568 14585 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 14568
12-29 18:55:32.456   527   708 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-29 18:55:32.478   527   617 I ActivityManager: Process com.supercell.brawlstars (pid 14568) has died: fg  TOP 
12-29 18:55:32.481   527   617 W InputManager-JNI: Input channel object '7307a57 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-29 18:55:32.957   527   565 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{6b71e5f u0 com.supercell.brawlstars/.GameApp t-1 f}}
--- logcat crashed pid 14568 (probe) ---
--------- beginning of main
12-29 18:55:21.723 14568 14568 W cell.brawlstar: Unexpected CPU variant for X86 using defaults: x86_64
12-29 18:55:21.793 14568 14568 I ndk_translation: Initialized NDK translation (aarch64), version 0.2.3
12-29 18:55:22.388 14568 14568 E cell.brawlstar: Not starting debugger since process cannot load the jdwp agent.
12-29 18:55:22.409 14568 14568 D CompatibilityChangeReporter: Compat change id reported: 171979766; UID 10152; state: ENABLED
12-29 18:55:22.436 14568 14568 W cell.brawlstar: Entry not found
12-29 18:55:22.437 14568 14568 W cell.brawlstar: Entry not found
12-29 18:55:22.437 14568 14568 W cell.brawlstar: Entry not found
12-29 18:55:22.437 14568 14568 W cell.brawlstar: Entry not found
12-29 18:55:32.453 14568 14585 E Report  : Exiting: 
12-29 18:55:32.453 14568 14585 E Report  : qo.G: !null
12-29 18:55:32.453 14568 14585 E Report  : 	at qo.c.a(Unknown Source:197)
12-29 18:55:32.453 14568 14585 E Report  : 	at qo.c.b(Unknown Source:0)
12-29 18:55:32.453 14568 14585 E Report  : 	at qo.f.run(Unknown Source:27)
--------- beginning of crash
12-29 18:55:32.454 14568 14585 E AndroidRuntime: FATAL EXCEPTION: Thread-2
12-29 18:55:32.454 14568 14585 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 14568
12-29 18:55:32.454 14568 14585 E AndroidRuntime: qo.G: !null
12-29 18:55:32.454 14568 14585 E AndroidRuntime: 	at qo.c.a(Unknown Source:197)
12-29 18:55:32.454 14568 14585 E AndroidRuntime: 	at qo.c.b(Unknown Source:0)
12-29 18:55:32.454 14568 14585 E AndroidRuntime: 	at qo.f.run(Unknown Source:27)
12-29 18:55:32.468 14568 14585 I Process : Sending signal. PID: 14568 SIG: 9
==> game install strategy used: none
primaryCpuAbi after install:     primaryCpuAbi=arm64-v8a
game version:     versionName=56.250
game paths: package:/data/app/~~SWirgrtM_kutQnB1ijDA6g==/com.supercell.brawlstars-nxRUuR-kYVwjH3yJpswJwA==/base.apk package:/data/app/~~SWirgrtM_kutQnB1ijDA6g==/com.supercell.brawlstars-nxRUuR-kYVwjH3yJpswJwA==/split_config.arm64_v8a.apk package:/data/app/~~SWirgrtM_kutQnB1ijDA6g==/com.supercell.brawlstars-nxRUuR-kYVwjH3yJpswJwA==/split_config.en.apk package:/data/app/~~SWirgrtM_kutQnB1ijDA6g==/com.supercell.brawlstars-nxRUuR-kYVwjH3yJpswJwA==/split_config.mdpi.apk package:/data/app/~~SWirgrtM_kutQnB1ijDA6g==/com.supercell.brawlstars-nxRUuR-kYVwjH3yJpswJwA==/split_googleplay_asset_pack.apk 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)

---
## Run 52667120448 (Linux/X64) — 2026-12-30T03:07:13Z — sha fda7b9d
GAME_TEST_SCRIPT v7 (session install with Play installer + deep qo.G death capture) host_date=2026-12-30T03:06:29Z
==> waiting for boot_completed (up to 600s, bounded polling)...
sys.boot_completed=1
libndk_translation_lib: ls: /system/lib64/libndk_translation.so: No such file or directory ls: /system/lib/libndk_translation.so: No such file or directory 
==> device: Android SDK built for x86_64 Android 14 abi=x86_64 abis=x86_64 native_bridge=0 screen=1080x1920
==> installing BrawlDNS from release/BrawlDNS.apk
brawldns version:     versionName=12.0
==> spoofing emulator identity via build.prop rewrite + reboot
--- indicator props (before) ---
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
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
[ro.bootimage.build.fingerprint]: [Android/sdk_phone64_x86_64/emu64x:14/UE1A.230829.036.A1/11228894:userdebug/test-keys]
[ro.build.fingerprint]: [Android/sdk_phone64_x86_64/emu64x:14/UE1A.230829.036.A1/11228894:userdebug/test-keys]
[ro.build.id]: [UE1A.230829.036.A1]
[ro.build.tags]: [test-keys]
[ro.build.type]: [userdebug]
[ro.dalvik.vm.native.bridge]: [0]
[ro.debuggable]: [1]
[ro.hardware]: [ranchu]
[ro.hardware.egl]: [emulation]
[ro.hardware.gralloc]: [ranchu]
[ro.hardware.power]: [ranchu]
[ro.hardware.vulkan]: [ranchu]
[ro.kernel.qemu]: [1]
[ro.odm.build.fingerprint]: [Android/sdk_phone64_x86_64/emu64x:14/UE1A.230829.036.A1/11228894:userdebug/test-keys]
[ro.product.brand]: [Android]
[ro.product.build.fingerprint]: [Android/sdk_phone64_x86_64/emu64x:14/UE1A.230829.036.A1/11228894:userdebug/test-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64]
[ro.product.device]: [emu64x]
[ro.product.manufacturer]: [unknown]
[ro.product.model]: [Android SDK built for x86_64]
[ro.product.name]: [sdk_phone64_x86_64]
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [Android SDK built for x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [Android/sdk_phone64_x86_64/emu64x:14/UE1A.230829.036.A1/11228894:userdebug/test-keys]
[ro.system_dlkm.build.fingerprint]: [Android/sdk_phone64_x86_64/emu64x:14/UE1A.230829.036.A1/11228894:userdebug/test-keys]
[ro.system_ext.build.fingerprint]: [Android/sdk_phone64_x86_64/emu64x:14/UE1A.230829.036.A1/11228894:userdebug/test-keys]
[ro.vendor.build.fingerprint]: [Android/sdk_phone64_x86_64/emu64x:14/UE1A.230829.036.A1/11228894:userdebug/test-keys]
[ro.vendor_dlkm.build.fingerprint]: [Android/sdk_phone64_x86_64/emu64x:14/UE1A.230829.036.A1/11228894:userdebug/test-keys]
[vendor.qemu.sf.fake_camera]: [back]
[vendor.qemu.timezone]: [Etc/UTC]
[vendor.qemu.vport.bluetooth]: [/dev/vport8p2]
[vendor.qemu.vport.modem]: [/dev/vport9p1]
selinux_enforce=Enforcing uname_m=x86_64
cpuinfo_head: processor	: 0 vendor_id	: AuthenticAMD cpu family	: 6 model		: 6 model name	: Android virtual processor 
adb_root_out=
uid_after_adb_root=0 su_probe=su: invalid uid/gid '-c' 
adb_remount_out=Successfully disabled verity virtual bool android::fiemap::ImageManagerBinder::MapImageDevice(const std::string &, const std::chrono::milliseconds &, std::string *) binder returned: Failed to map [libfs_mgr] could not map scratch image Fail
sed /system/build.prop output: sed: no temp file
sed /vendor/build.prop output: sed: no temp file
build.prop files edited: 0
--- indicator props (after) ---
[qemu.hw.mainkeys]: [0]
[qemu.sf.lcd_density]: [420]
[ro.boot.hardware]: [ranchu]
[ro.boot.hardware.gltransport]: [pipe]
[ro.boot.hardware.vulkan]: [ranchu]
[ro.boot.qemu]: [1]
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
[ro.bootimage.build.fingerprint]: [Android/sdk_phone64_x86_64/emu64x:14/UE1A.230829.036.A1/11228894:userdebug/test-keys]
[ro.build.fingerprint]: [Android/sdk_phone64_x86_64/emu64x:14/UE1A.230829.036.A1/11228894:userdebug/test-keys]
[ro.build.id]: [UE1A.230829.036.A1]
[ro.build.tags]: [test-keys]
[ro.build.type]: [userdebug]
[ro.dalvik.vm.native.bridge]: [0]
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
[ro.odm.build.fingerprint]: [Android/sdk_phone64_x86_64/emu64x:14/UE1A.230829.036.A1/11228894:userdebug/test-keys]
[ro.product.brand]: [Android]
[ro.product.brand_for_attestation]: []
[ro.product.build.fingerprint]: [Android/sdk_phone64_x86_64/emu64x:14/UE1A.230829.036.A1/11228894:userdebug/test-keys]
[ro.product.cpu.abi]: [x86_64]
[ro.product.cpu.abilist]: [x86_64]
[ro.product.cpu.abilist32]: []
[ro.product.cpu.abilist64]: [x86_64]
[ro.product.device]: [emu64x]
[ro.product.manufacturer]: [unknown]
[ro.product.model]: [Android SDK built for x86_64]
[ro.product.model_for_attestation]: []
[ro.product.name]: [sdk_phone64_x86_64]
[ro.product.name_for_attestation]: []
[ro.product.system.model]: [mainline]
[ro.product.vendor.model]: [Android SDK built for x86_64]
[ro.secure]: [1]
[ro.serialno]: [EMULATOR37X3X10X0]
[ro.system.build.fingerprint]: [Android/sdk_phone64_x86_64/emu64x:14/UE1A.230829.036.A1/11228894:userdebug/test-keys]
[ro.system_dlkm.build.fingerprint]: [Android/sdk_phone64_x86_64/emu64x:14/UE1A.230829.036.A1/11228894:userdebug/test-keys]
[ro.system_ext.build.fingerprint]: [Android/sdk_phone64_x86_64/emu64x:14/UE1A.230829.036.A1/11228894:userdebug/test-keys]
[ro.vendor.build.fingerprint]: [Android/sdk_phone64_x86_64/emu64x:14/UE1A.230829.036.A1/11228894:userdebug/test-keys]
[ro.vendor_dlkm.build.fingerprint]: [Android/sdk_phone64_x86_64/emu64x:14/UE1A.230829.036.A1/11228894:userdebug/test-keys]
[vendor.qemu.dev.bootcomplete]: [1]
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
install-create out: Success: created install session [787030471]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Failure [INSTALL_FAILED_NO_MATCHING_ABIS: INSTALL_FAILED_NO_MATCHING_ABIS: Failed to extract native libraries, res=-113]
strategy filtered/session install FAILED
==> strategy filtered/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
adb: failed to finalize session
Failure [INSTALL_FAILED_NO_MATCHING_ABIS: INSTALL_FAILED_NO_MATCHING_ABIS: Failed to extract native libraries, res=-113]
strategy filtered/plain install FAILED
==> strategy filtered/plain did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=nopack method=session files=4
install-create out: Success: created install session [493076320]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-commit: Failure [INSTALL_FAILED_NO_MATCHING_ABIS: INSTALL_FAILED_NO_MATCHING_ABIS: Failed to extract native libraries, res=-113]
strategy nopack/session install FAILED
==> strategy nopack/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=full method=session files=5
install-create out: Success: created install session [1335181001]
install-write com.supercell.brawlstars.apk: Success: streamed 342243049 bytes
install-write config.arm64_v8a.apk: Success: streamed 68543800 bytes
install-write config.en.apk: Success: streamed 61849 bytes
install-write config.mdpi.apk: Success: streamed 696228 bytes
install-write googleplay_asset_pack.apk: Success: streamed 695634078 bytes
install-commit: Failure [INSTALL_FAILED_NO_MATCHING_ABIS: INSTALL_FAILED_NO_MATCHING_ABIS: Failed to extract native libraries, res=-113]
strategy full/session install FAILED
==> strategy full/session did not survive probe — trying next
==> strategy dir=game-apks-x64 mode=filtered method=plain files=5
adb: failed to finalize session
Failure [INSTALL_FAILED_NO_MATCHING_ABIS: INSTALL_FAILED_NO_MATCHING_ABIS: Failed to extract native libraries, res=-113]
strategy filtered/plain install FAILED
==> game install strategy used: none
primaryCpuAbi after install: 
game version: 
game paths: 
GAME_TEST_FAILED game never survived the 25s probe under any install strategy (see crash contexts in report)
