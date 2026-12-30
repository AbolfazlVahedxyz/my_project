# Boot Probe Report

Matrix decid­ing which same-length image patches (ramdisk / super /
vendor) keep the API35 google_apis_playstore x86_64 emulator bootable.
Appended automatically by `.github/workflows/boot-probe.yml`.

---
## Run 52736823893 — 2026-12-30T11:11:32Z — sha 09bbba8
=== BOOT PROBE 2026-12-30T11:06:51Z IMG=/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64 sdk=/usr/local/lib/android/sdk
total 2213052
drwxr-xr-x 3 runner runner       4096 Dec 30 11:06 .
drwxr-xr-x 3 runner runner       4096 Dec 30 11:06 ..
-rw-r--r-- 1 runner runner   20019141 Dec 30 11:06 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 11:06 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 30 11:06 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 30 11:06 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 11:06 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 11:06 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 30 11:06 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 11:06 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 30 11:06 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 30 11:06 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 30 11:06 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 30 11:06 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 30 11:06 vendor.img
--- emulator help (serial/verity/avb) ---
--- emulator -help plain (first lines) ---
scripts/boot_probe.sh: line 25: emulator: command not found
manifest:
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/system.img	2048	1048576	vbmeta
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/system.img	4096	2151677952	super
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/vendor.img	2048	49283072	vendor
scripts/boot_probe.sh: line 134: avdmanager: command not found
--- boot_test V0_pristine (timeout 300s) ---
BOOTRESULT V0_pristine FAIL after 5s
--- emu log tail V0_pristine
scripts/boot_probe.sh: line 95: emulator: command not found
--- logcat probe V0_pristine
--- dmesg probe V0_pristine
bytepatch ramdisk: target=b'emu64xa' x1 line=b'ro.product.bootimage.device=emu64xa'
bytepatch ramdisk: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.bootimage.model=sdk_gphone64_x86_64'
bytepatch ramdisk: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.bootimage.name=sdk_gphone64_x86_64'
bytepatch ramdisk: target=b'sdk_gphone64_x86_64' x1 line=b'ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys'
bytepatch ramdisk: target=b'emu64xa' x1 line=b'ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys'
bytepatch ramdisk: target=b'user/dev-keys' x1 line=b'ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys'
bytepatch ramdisk: total=6 size=3806976 nsfilter=''
Read : 3 MiB   ==> 49.04%                                                                                  Compressed 3806976 bytes into 1866838 bytes ==> 49.04%
ramdisk repacked size=1866838
--- boot_test V5_ramdisk_only (timeout 240s) ---
BOOTRESULT V5_ramdisk_only FAIL after 5s
--- emu log tail V5_ramdisk_only
scripts/boot_probe.sh: line 95: emulator: command not found
--- logcat probe V5_ramdisk_only
--- dmesg probe V5_ramdisk_only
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
bytepatch super: total=15 size=2151677952 nsfilter='system'
--- boot_test V1_super_systemns (timeout 240s) ---
BOOTRESULT V1_super_systemns FAIL after 5s
--- emu log tail V1_super_systemns
scripts/boot_probe.sh: line 95: emulator: command not found
--- logcat probe V1_super_systemns
--- dmesg probe V1_super_systemns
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
bytepatch super: total=35 size=2151677952 nsfilter=''
--- boot_test V3_super_allns (timeout 240s) ---
BOOTRESULT V3_super_allns FAIL after 5s
--- emu log tail V3_super_allns
scripts/boot_probe.sh: line 95: emulator: command not found
--- logcat probe V3_super_allns
--- dmesg probe V3_super_allns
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
bytepatch vendor: total=20 size=49283072 nsfilter=''
--- boot_test V2_vendor_only (timeout 240s) ---
BOOTRESULT V2_vendor_only FAIL after 5s
--- emu log tail V2_vendor_only
scripts/boot_probe.sh: line 95: emulator: command not found
--- logcat probe V2_vendor_only
--- dmesg probe V2_vendor_only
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
bytepatch super: total=35 size=2151677952 nsfilter=''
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
bytepatch vendor: total=20 size=49283072 nsfilter=''
bytepatch ramdisk: target=b'emu64xa' x1 line=b'ro.product.bootimage.device=emu64xa'
bytepatch ramdisk: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.bootimage.model=sdk_gphone64_x86_64'
bytepatch ramdisk: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.bootimage.name=sdk_gphone64_x86_64'
bytepatch ramdisk: target=b'sdk_gphone64_x86_64' x1 line=b'ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys'
bytepatch ramdisk: target=b'emu64xa' x1 line=b'ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys'
bytepatch ramdisk: target=b'user/dev-keys' x1 line=b'ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys'
bytepatch ramdisk: total=6 size=3806976 nsfilter=''
Read : 3 MiB   ==> 49.04%                                                                                  Compressed 3806976 bytes into 1866838 bytes ==> 49.04%
ramdisk repacked size=1866838
--- boot_test V4_all_v22repro (timeout 240s) ---
BOOTRESULT V4_all_v22repro FAIL after 5s
--- emu log tail V4_all_v22repro
scripts/boot_probe.sh: line 95: emulator: command not found
--- logcat probe V4_all_v22repro
--- dmesg probe V4_all_v22repro
=== BOOTRESULT SUMMARY ===
BOOTRESULT V0_pristine FAIL after 5s
BOOTRESULT V5_ramdisk_only FAIL after 5s
BOOTRESULT V1_super_systemns FAIL after 5s
BOOTRESULT V3_super_allns FAIL after 5s
BOOTRESULT V2_vendor_only FAIL after 5s
BOOTRESULT V4_all_v22repro FAIL after 5s
=== BOOTRESULT SUMMARY ===
=== PROBE DONE ===

---
## Run 52737935813 — 2026-12-30T11:35:35Z — sha 0d49073
binary ok: emulator=/usr/local/lib/android/sdk/emulator/emulator
binary ok: avdmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/avdmanager
binary ok: adb=/usr/local/lib/android/sdk/platform-tools/adb
=== BOOT PROBE 2026-12-30T11:13:49Z IMG=/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64 sdk=/usr/local/lib/android/sdk
total 2213052
drwxr-xr-x 3 runner runner       4096 Dec 30 11:13 .
drwxr-xr-x 3 runner runner       4096 Dec 30 11:13 ..
-rw-r--r-- 1 runner runner   20019141 Dec 30 11:13 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 11:13 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 30 11:13 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 30 11:13 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 11:13 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 11:13 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 30 11:13 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 11:13 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 30 11:13 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 30 11:13 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 30 11:13 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 30 11:13 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 30 11:13 vendor.img
--- emulator help (serial/verity/avb) ---
--- emulator -help plain (first lines) ---
Android Emulator usage: emulator [options] [-qemu args]
  options:
    -list-avds                                                          list available AVDs
    -sysdir <dir>                                                       search for system disk images in <dir>
    -system <file>                                                      read initial system image from <file>
    -vendor <file>                                                      read initial vendor image from <file>
    -writable-system                                                    make system & vendor image writable after 'adb remount'
    -delay-adb                                                          delay adb communication till boot completes
manifest:
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/system.img	2048	1048576	vbmeta
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/system.img	4096	2151677952	super
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/vendor.img	2048	49283072	vendor
Loading local repository...                                                     [=========                              ] 25% Loading local repository...       Auto-selecting single ABI x86_64
--- boot_test V0_pristine (timeout 300s) ---
BOOTRESULT V0_pristine SUCCESS 35s
bytepatch ramdisk: target=b'emu64xa' x1 line=b'ro.product.bootimage.device=emu64xa'
bytepatch ramdisk: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.bootimage.model=sdk_gphone64_x86_64'
bytepatch ramdisk: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.bootimage.name=sdk_gphone64_x86_64'
bytepatch ramdisk: target=b'sdk_gphone64_x86_64' x1 line=b'ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys'
bytepatch ramdisk: target=b'emu64xa' x1 line=b'ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys'
bytepatch ramdisk: target=b'user/dev-keys' x1 line=b'ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys'
bytepatch ramdisk: total=6 size=3806976 nsfilter=''
Read : 3 MiB   ==> 49.04%                                                                                  Compressed 3806976 bytes into 1866838 bytes ==> 49.04%
ramdisk repacked size=1866838
--- boot_test V5_ramdisk_only (timeout 240s) ---
BOOTRESULT V5_ramdisk_only FAIL after 240s
--- emu log tail V5_ramdisk_only
INFO         |   androidboot.qemu.camera_protocol_ver=1
INFO         |   androidboot.qemu.cpuvulkan.version=4206592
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
INFO         |   androidboot.vbmeta.digest=9b597927025d4f62f4594a14632a8d3763239f29c0b7af229e0b6ebcddcdea60
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6720
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
WARNING: cannnot unmap ptr 0x7fc330601000 as it is in the protected range from 0x7fc290600000 to 0x7fc330800000
INFO         | Monitoring duration of emulator setup.
INFO         | Activated packet streamer for bluetooth emulation
INFO         | Successfully initialized netsim WiFi
INFO         | Setting display: 0 configuration to: 1080x2400, dpi: 420x420 
INFO         | setDisplayActiveConfig: id:0, 1080x2400
INFO         | emulatorSetupEnvironment: Environment scene is not required
USER_INFO    | Emulator is performing a full startup. This may take upto two minutes, or more.
--- logcat probe V5_ramdisk_only
--- dmesg probe V5_ramdisk_only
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
bytepatch super: total=15 size=2151677952 nsfilter='system'
--- boot_test V1_super_systemns (timeout 240s) ---
BOOTRESULT V1_super_systemns FAIL after 240s
--- emu log tail V1_super_systemns
INFO         |   androidboot.qemu.camera_protocol_ver=1
INFO         |   androidboot.qemu.cpuvulkan.version=4206592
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
INFO         |   androidboot.vbmeta.digest=9b597927025d4f62f4594a14632a8d3763239f29c0b7af229e0b6ebcddcdea60
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6720
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
WARNING: cannnot unmap ptr 0x7efc9ec01000 as it is in the protected range from 0x7efbfec00000 to 0x7efc9ee00000
INFO         | Monitoring duration of emulator setup.
INFO         | Activated packet streamer for bluetooth emulation
INFO         | Successfully initialized netsim WiFi
INFO         | Setting display: 0 configuration to: 1080x2400, dpi: 420x420 
INFO         | setDisplayActiveConfig: id:0, 1080x2400
INFO         | emulatorSetupEnvironment: Environment scene is not required
USER_INFO    | Emulator is performing a full startup. This may take upto two minutes, or more.
--- logcat probe V1_super_systemns
--- dmesg probe V1_super_systemns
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
bytepatch super: total=35 size=2151677952 nsfilter=''
--- boot_test V3_super_allns (timeout 240s) ---
BOOTRESULT V3_super_allns FAIL after 241s
--- emu log tail V3_super_allns
INFO         |   androidboot.qemu.camera_protocol_ver=1
INFO         |   androidboot.qemu.cpuvulkan.version=4206592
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
INFO         |   androidboot.vbmeta.digest=9b597927025d4f62f4594a14632a8d3763239f29c0b7af229e0b6ebcddcdea60
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6720
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
WARNING: cannnot unmap ptr 0x7f54aec01000 as it is in the protected range from 0x7f540ec00000 to 0x7f54aee00000
INFO         | Monitoring duration of emulator setup.
INFO         | Activated packet streamer for bluetooth emulation
INFO         | Successfully initialized netsim WiFi
INFO         | Setting display: 0 configuration to: 1080x2400, dpi: 420x420 
INFO         | setDisplayActiveConfig: id:0, 1080x2400
INFO         | emulatorSetupEnvironment: Environment scene is not required
USER_INFO    | Emulator is performing a full startup. This may take upto two minutes, or more.
--- logcat probe V3_super_allns
--- dmesg probe V3_super_allns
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
bytepatch vendor: total=20 size=49283072 nsfilter=''
--- boot_test V2_vendor_only (timeout 240s) ---
BOOTRESULT V2_vendor_only SUCCESS 35s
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
bytepatch super: total=35 size=2151677952 nsfilter=''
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
bytepatch vendor: total=20 size=49283072 nsfilter=''
bytepatch ramdisk: target=b'emu64xa' x1 line=b'ro.product.bootimage.device=emu64xa'
bytepatch ramdisk: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.bootimage.model=sdk_gphone64_x86_64'
bytepatch ramdisk: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.bootimage.name=sdk_gphone64_x86_64'
bytepatch ramdisk: target=b'sdk_gphone64_x86_64' x1 line=b'ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys'
bytepatch ramdisk: target=b'emu64xa' x1 line=b'ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys'
bytepatch ramdisk: target=b'user/dev-keys' x1 line=b'ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys'
bytepatch ramdisk: total=6 size=3806976 nsfilter=''
Read : 3 MiB   ==> 49.04%                                                                                  Compressed 3806976 bytes into 1866838 bytes ==> 49.04%
ramdisk repacked size=1866838
--- boot_test V4_all_v22repro (timeout 240s) ---
BOOTRESULT V4_all_v22repro FAIL after 240s
--- emu log tail V4_all_v22repro
INFO         |   androidboot.qemu.camera_protocol_ver=1
INFO         |   androidboot.qemu.cpuvulkan.version=4206592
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
INFO         |   androidboot.vbmeta.digest=9b597927025d4f62f4594a14632a8d3763239f29c0b7af229e0b6ebcddcdea60
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6720
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
WARNING: cannnot unmap ptr 0x7f09c2801000 as it is in the protected range from 0x7f0922800000 to 0x7f09c2a00000
INFO         | Monitoring duration of emulator setup.
INFO         | Successfully initialized netsim WiFi
INFO         | Activated packet streamer for bluetooth emulation
INFO         | Setting display: 0 configuration to: 1080x2400, dpi: 420x420 
INFO         | setDisplayActiveConfig: id:0, 1080x2400
INFO         | emulatorSetupEnvironment: Environment scene is not required
USER_INFO    | Emulator is performing a full startup. This may take upto two minutes, or more.
--- logcat probe V4_all_v22repro
--- dmesg probe V4_all_v22repro
=== BOOTRESULT SUMMARY ===
BOOTRESULT V0_pristine SUCCESS 35s
BOOTRESULT V5_ramdisk_only FAIL after 240s
BOOTRESULT V1_super_systemns FAIL after 240s
BOOTRESULT V3_super_allns FAIL after 241s
BOOTRESULT V2_vendor_only SUCCESS 35s
BOOTRESULT V4_all_v22repro FAIL after 240s
=== BOOTRESULT SUMMARY ===
=== PROBE DONE ===
