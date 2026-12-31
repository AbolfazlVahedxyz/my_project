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

---
## Run 52741794161 — 2026-12-30T11:47:09Z — sha 705f946
binary ok: emulator=/usr/local/lib/android/sdk/emulator/emulator
binary ok: avdmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/avdmanager
binary ok: adb=/usr/local/lib/android/sdk/platform-tools/adb
=== BOOT PROBE 2026-12-30T11:38:11Z IMG=/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64 sdk=/usr/local/lib/android/sdk
total 2213052
drwxr-xr-x 3 runner runner       4096 Dec 30 11:38 .
drwxr-xr-x 3 runner runner       4096 Dec 30 11:38 ..
-rw-r--r-- 1 runner runner   20019141 Dec 30 11:37 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 11:37 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 30 11:37 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 30 11:37 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 11:37 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 11:37 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 30 11:37 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 11:37 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 30 11:38 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 30 11:37 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 30 11:37 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 30 11:38 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 30 11:38 vendor.img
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
--- ramdisk.img format diag
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/ramdisk.img: LZ4 compressed data (v0.1-v0.9)
00000000: 0221 4c18 4239 1b00 e030 3730 3730 3130  .!L.B9...0707010
00000010: 3030 3439 3365 3001 005f 3431 6564 3001  00493e0.._41ed0.
--- boot_test V0_pristine avd=probe (timeout 300s) ---
BOOTRESULT V0_pristine SUCCESS 36s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
ramdisk: recompress only (no patch), fmt=legacy
Incorrect parameters
Usage : 
      lz4 [arg] [input] [output] 

input   : a filename 
          with no FILE, or when FILE is - or stdin, read standard input
Arguments : 
 -1     : fast compression (default) 
 -12    : slowest compression level 
 -T#    : use # threads for compression (default:0==auto) 
 -d     : decompression (default for .lz4 extension)
 -f     : overwrite output without prompting 
 -k     : preserve source files(s)  (default) 
--rm    : remove source file(s) after successful de/compression 
 -h/-H  : display help/long help and exit 
ramdisk repacked fmt=legacy size=1860748
--- boot_test R0_ramdisk_legacy_repack_only avd=probe (timeout 240s) ---
BOOTRESULT R0_ramdisk_legacy_repack_only SUCCESS 35s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
bytepatch ramdisk: target=b'emu64xa' x1 line=b'ro.product.bootimage.device=emu64xa'
bytepatch ramdisk: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.bootimage.model=sdk_gphone64_x86_64'
bytepatch ramdisk: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.bootimage.name=sdk_gphone64_x86_64'
bytepatch ramdisk: target=b'sdk_gphone64_x86_64' x1 line=b'ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys'
bytepatch ramdisk: target=b'emu64xa' x1 line=b'ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys'
bytepatch ramdisk: target=b'user/dev-keys' x1 line=b'ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys'
bytepatch ramdisk: total=6 size=3806976 nsfilter=''
Incorrect parameters
Usage : 
      lz4 [arg] [input] [output] 

input   : a filename 
          with no FILE, or when FILE is - or stdin, read standard input
Arguments : 
 -1     : fast compression (default) 
 -12    : slowest compression level 
 -T#    : use # threads for compression (default:0==auto) 
 -d     : decompression (default for .lz4 extension)
 -f     : overwrite output without prompting 
 -k     : preserve source files(s)  (default) 
--rm    : remove source file(s) after successful de/compression 
 -h/-H  : display help/long help and exit 
ramdisk repacked fmt=legacy size=1860748
--- boot_test R1_ramdisk_legacy_patch avd=probe (timeout 240s) ---
BOOTRESULT R1_ramdisk_legacy_patch SUCCESS 35s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
ramdisk: recompress only (no patch), fmt=frame
Read : 3 MiB   ==> 49.04%                                                                                  Compressed 3806976 bytes into 1866839 bytes ==> 49.04%
ramdisk repacked fmt=frame size=1866839
--- boot_test R2_ramdisk_frame_repack_only avd=probe (timeout 240s) ---
BOOTRESULT R2_ramdisk_frame_repack_only FAIL after 240s
--- emu log tail R2_ramdisk_frame_repack_only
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
WARNING: cannnot unmap ptr 0x7fb49a401000 as it is in the protected range from 0x7fb3fa400000 to 0x7fb49a600000
INFO         | Monitoring duration of emulator setup.
INFO         | Successfully initialized netsim WiFi
INFO         | Activated packet streamer for bluetooth emulation
INFO         | Setting display: 0 configuration to: 1080x2400, dpi: 420x420 
INFO         | setDisplayActiveConfig: id:0, 1080x2400
INFO         | emulatorSetupEnvironment: Environment scene is not required
USER_INFO    | Emulator is performing a full startup. This may take upto two minutes, or more.
--- logcat probe R2_ramdisk_frame_repack_only
--- dmesg probe R2_ramdisk_frame_repack_only
=== G1 google_apis userdebug: bridge? root? remount overlay edit persists? ===
Loading local repository...                                                     [=========                              ] 25% Loading local repository...       Auto-selecting single ABI x86_64
--- boot_test G1_google_apis_boot avd=probe2 (timeout 300s) ---
BOOTRESULT G1_google_apis_boot SUCCESS 30s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
G1 native_bridge=libndk_translation.so
G1 debuggable=1
G1 build_type=userdebug
G1 fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
G1 abilist=x86_64,arm64-v8a
G1 after adb root id: uid=0(root) gid=0(root) groups=0(root),1004(input),1007(log),1011(adb),1015(sdcard_rw),1028(sdcard_r),1078(ext_data_rw),1079(ext_obb_rw),3001(net_bt_admin),3002(net_bt),3003(inet),3006(net_bw_stats),3009(readproc),3011(uhid),3012(readtracefs) context=u:r:su:s0
Successfully disabled verity
virtual bool android::fiemap::ImageManagerBinder::MapImageDevice(const std::string &, const std::chrono::milliseconds &, std::string *) binder returned: Failed to map
[libfs_mgr] could not map scratch image
Failed to allocate scratch on /data, fallback to use free space on super
Using overlayfs for /system
Using overlayfs for /vendor
Using overlayfs for /product
Using overlayfs for /system_dlkm
Using overlayfs for /system_ext
Verity disabled; overlayfs enabled.
Now reboot your device for settings to take effect
sed: no temp file
sed: no temp file
G1 edited system prop:
ro.product.system.model=mainline
ro.system.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
G1 edited vendor prop:
ro.product.vendor.model=sdk_gphone64_x86_64
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
G1 after reboot model=sdk_gphone64_x86_64
G1 after reboot system_fp=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
G1 after reboot vendor_fp=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
=== BOOTRESULT SUMMARY ===
BOOTRESULT V0_pristine SUCCESS 36s
BOOTRESULT R0_ramdisk_legacy_repack_only SUCCESS 35s
BOOTRESULT R1_ramdisk_legacy_patch SUCCESS 35s
BOOTRESULT R2_ramdisk_frame_repack_only FAIL after 240s
BOOTRESULT G1_google_apis_boot SUCCESS 30s
=== BOOTRESULT SUMMARY ===
=== PROBE DONE ===

---
## Run 52743594998 — 2026-12-30T11:55:09Z — sha f31bc94
binary ok: emulator=/usr/local/lib/android/sdk/emulator/emulator
binary ok: avdmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/avdmanager
binary ok: adb=/usr/local/lib/android/sdk/platform-tools/adb
=== BOOT PROBE 2026-12-30T11:49:40Z IMG=/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64 sdk=/usr/local/lib/android/sdk
total 2213052
drwxr-xr-x 3 runner runner       4096 Dec 30 11:49 .
drwxr-xr-x 3 runner runner       4096 Dec 30 11:49 ..
-rw-r--r-- 1 runner runner   20019141 Dec 30 11:49 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 11:49 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 30 11:49 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 30 11:49 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 11:49 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 11:49 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 30 11:49 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 11:49 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 30 11:49 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 30 11:49 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 30 11:49 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 30 11:49 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 30 11:49 vendor.img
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
--- ramdisk.img format diag
/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64/ramdisk.img: LZ4 compressed data (v0.1-v0.9)
00000000: 0221 4c18 4239 1b00 e030 3730 3730 3130  .!L.B9...0707010
00000010: 3030 3439 3365 3001 005f 3431 6564 3001  00493e0.._41ed0.
--- emulator -help full (serial hunt) ---
Android Emulator usage: emulator [options] [-qemu args]
  options:
    -list-avds                                                          list available AVDs
    -sysdir <dir>                                                       search for system disk images in <dir>
    -system <file>                                                      read initial system image from <file>
    -vendor <file>                                                      read initial vendor image from <file>
    -writable-system                                                    make system & vendor image writable after 'adb remount'
    -delay-adb                                                          delay adb communication till boot completes
    -datadir <dir>                                                      write user data into <dir>
    -kernel <file>                                                      use specific emulated kernel
    -ramdisk <file>                                                     ramdisk image (default <system>/ramdisk.img
    -image <file>                                                       obsolete, use -system <file> instead
    -initdata <file>                                                    initial user data image (default <system>/userdata.img)
    -data <file>                                                        data image (default <datadir>/userdata-qemu.img
    -encryption-key <file>                                              read initial encryption key image from <file>
    -logcat-output <file>                                               output file of logcat(default none)
    -partition-size <size>                                              system/data partition size in MBs
    -cache <file>                                                       cache partition image (default is temporary file)
    -cache-size <size>                                                  cache partition size in MBs
    -no-cache                                                           disable the cache partition
    -nocache                                                            same as -no-cache
    -sdcard <file>                                                      SD card image (default <datadir>/sdcard.img
    -quit-after-boot <timeout>                                          quit emulator after guest boots completely, or after timeout in seconds
    -qemu-top-dir <dir>                                                 Use the emulator in the specified dir (relative or absolute path)
    -monitor-adb <verbose_level>                                        monitor the adb messages between guest and host, default not
    -snapshot <name>                                                    name of snapshot within storage file for auto-start and auto-save (default 'default-boot')
    -no-snapshot                                                        perform a full boot and do not auto-save, but qemu vmload and vmsave operate on snapstorage
    -no-snapshot-save                                                   do not auto-save to snapshot on exit: abandon changed state
    -no-snapshot-load                                                   do not auto-start from snapshot: perform a full boot
    -force-snapshot-load                                                force starting from snapshot: exit emulator if loading from snapshot fails
    -qcow2-for-userdata                                                 use qcow2 for userdata
    -snapshot-list                                                      show a list of available snapshots
    -no-snapshot-update-time                                            do not try to correct snapshot time on restore
    -wipe-data                                                          reset the user data image (copy it from initdata)
    -avd <name>                                                         use a specific android virtual device
    -avd-arch <target>                                                  use a specific target architecture
    -skindir <dir>                                                      search skins in <dir> (default <system>/skins)
    -skin <name>                                                        select a given skin
    -no-skin                                                            deprecated: create an AVD with no skin instead
    -noskin                                                             same as -no-skin
    -memory <size>                                                      physical RAM size in MBs
    -ui-only <UI feature>                                               run only the UI feature requested
    -id <name>                                                          assign an id to this virtual device (separate from the avd name)
    -cores <number>                                                     Set number of CPU cores to emulator
    -accel <mode>                                                       Configure emulation acceleration
    -netspeed <speed>                                                   maximum network download/upload speeds
    -netdelay <delay>                                                   network latency emulation
    -netfast                                                            disable network shaping
    -show-kernel                                                        display kernel messages
    -shell                                                              enable root shell on current terminal
    -dalvik-vm-checkjni                                                 Enable dalvik.vm.checkjni
    -logcat <tags>                                                      enable logcat output with given tags
    -log-nofilter                                                       Disable the duplicate log filter (DEPRECATED)
    -log-detailed                                                       Enable detailed logging info
    -stdouterr-file <file-name>                                         redirect stdout/stderr to a specific file
    -no-qt                                                              disable qt windowing system
    -no-audio                                                           disable audio support
    -noaudio                                                            same as -no-audio
    -audio <backend>                                                    use specific audio backend
    -port <port>                                                        TCP port that will be used for the console
    -ports <consoleport>,<adbport>                                      TCP ports used for the console and adb bridge
    -modem-simulator-port <port>                                        TCP port that will be used for android modem simulator
    -onion <image>                                                      use overlay PNG image over screen
    -onion-alpha <%age>                                                 specify onion-skin translucency
    -onion-rotation 0|1|2|3                                             specify onion-skin rotation
    -dpi-device <dpi>                                                   specify device's resolution in dpi (default DEFAULT_DEVICE_DPI)
    -scale <scale>                                                      scale emulator window (deprecated)
    -wifi-client-port <port>                                            connect to other emulator for WiFi forwarding
    -wifi-server-port <port>                                            listen to other emulator for WiFi forwarding
    -http-proxy <proxy>                                                 make TCP connections through a HTTP/HTTPS proxy
    -timezone <timezone>                                                use this timezone instead of the host's default
    -change-language <language>                                         use this language instead of the current one. Restarts the framework.
    -change-country <country>                                           use this country instead of the current one. Restarts the framework.
    -change-locale <locale>                                             use this locale instead of the current one. Restarts the framework.
    -dns-server <servers>                                               use this DNS server(s) in the emulated system
    -net-tap <interface>                                                use this TAP interface for networking
    -net-socket option                                                  use Socket interface for network, one of fd=, listen=, or connect=
    -net-tap-script-up <script>                                         script to run when the TAP interface goes up
    -net-tap-script-down <script>                                       script to run when the TAP interface goes down
    -no-boot-anim                                                       disable animation for faster boot
    -no-window                                                          disable graphical window display
    -qt-hide-window                                                     Start QT window but hide window display
    -no-sim                                                             device has no SIM card
    -lowram                                                             device is a low ram device
    -version                                                            display emulator version number
    -no-passive-gps                                                     disable passive gps updates
    -gnss-file-path <path>                                              Use the specified filepath to read gnss data
    -gnss-grpc-port <port number>                                       Use the specified port number to start grpc service to receive gnss data
    -virtio-console                                                     using virtio console as console
    -read-only                                                          allow running multiple instances of emulators on the same AVD, but cannot save snapshot.
    -is-restart <restart-pid>                                           specifies that this emulator was a restart, and to wait out <restart-pid> before proceeding
    -report-console <socket>                                            report console port to remote socket
    -shell-serial <device>                                              specific character device for root shell
    -tcpdump <file>                                                     capture network packets to file
    -bootchart <timeout>                                                enable bootcharting
    -charmap <file>                                                     use specific key character map
    -studio-params <file>                                               used by Android Studio to provide parameters
    -prop <name>=<value>                                                set system property on boot
    -shared-net-id <number>                                             join the shared network, using IP address 10.1.2.<number>
    -gpu <mode>                                                         set hardware GPU mode
    -vulkan-validation <mode>                                           Vulkan validation mode (off|print|fail|crash)
    -vulkan-validation-include-filte <filters>                         Comma-separated list of app/engine filters to include for Vulkan validation
    -vulkan-validation-exclude-filte <filters>                         Comma-separated list of app/engine filters to exclude for Vulkan validation
    -vsync-rate <rate>                                                  set the vsync rate (refresh rate) in Hz for the guest display
    -camera-back <mode>                                                 set emulation mode for a camera facing back
    -camera-front <mode>                                                set emulation mode for a camera facing front
    -webcam-list                                                        lists web cameras available for emulation
    -virtualscene-poster <name>=<filename>                              Load a png or jpeg image as a poster in the virtual scene
    -screen <mode>                                                      set emulated screen mode
    -selinux <disabled|permissive>                                      Set SELinux to either disabled or permissive mode
    -unix-pipe <path>                                                   Add <path> to the list of allowed Unix pipes
    -fixed-scale                                                        Use fixed 1:1 scale for the initial emulator window.
    -wait-for-debugger                                                  Pause on launch and wait for a debugger process to attach before resuming
    -skip-adb-auth                                                      Skip adb authentication dialogue
    -metrics-to-console                                                 Enable usage metrics and print the messages to stdout
    -metrics-collection                                                 Enable usage metrics and send them to google play
    -metrics-to-file <file>                                             Enable usage metrics and write the messages into specified file
    -no-metrics                                                         Disable metrics collection
    -detect-image-hang                                                  Enable the detection of system image hangs.
    -feature <name|-name>                                               Force-enable or disable (-name) the features
    -icc-profile <file>                                                 Use icc profile from specified file
    -sim-access-rules-file <file>                                       Use SIM access rules from specified file
    -phone-number <phone_number>                                        Sets the phone number of the emulated device
    -acpi-config <file>                                                 specify acpi device proprerties (hierarchical key=value pair)
    -fuchsia                                                            Run Fuchsia image. Bypasses android-specific setup; args after are treated as standard QEMU args
    -window-size <size>                                                 Set window size for when bypassing android-specific setup. (Fuchsia only)
    -allow-host-audio                                                   Allows sending of audio from audio input devices. Otherwise, zeroes out audio.
    -restart-when-stalled                                               Allows restarting guest when it is stalled.
    -perf-stat <file>                                                   Run periodic perf stat reporter in the background and write output to specified file.
    -share-vid                                                          Share current video state in shared memory region.
    -grpc <port>                                                        TCP ports used for the gRPC bridge.
    -grpc-tls-key <pem>                                                 File with the private key used to enable gRPC TLS.
    -grpc-tls-cer <pem>                                                 File with the public X509 certificate used to enable gRPC TLS.
    -grpc-tls-ca <pem>                                                  File with the Certificate Authorities used to validate client certificates.
    -grpc-use-token                                                     Use the emulator console token for gRPC authentication.
    -grpc-use-jwt                                                       Use a signed JWT token for gRPC authentication. (default, disable with -grpc flag)
    -grpc-allowlist <file>                                              Use a custom allow list for gRPC authentication.
    -idle-grpc-timeout <timeout>                                        Terminate the emulator if there is no gRPC activity within <timeout> seconds.
    -waterfall <mode>                                                   Mode in which to run waterfall.
    -grpc-ui                                                            Use the experimental gRPRC ui.
    -turncfg cmd                                                        Command to execute to obtain turn configuration for the webrtc connection.
    -dump-audio <file>                                                  Dump audio to apointed file for the webrtc connection.
    -packet-streamer-endpoint <uri>                                     Use the provided packet streamer endpoint when present.
    -netsim-args <arg1> [<arg2> ...]                                    Additional netsim arguments.
    -multidisplay index width height dpi flag                           config multiple displays.
    -google-maps-key <API key>                                          API key to use with the Google Maps GUI.
    -no-location-ui                                                     Disable the location UI in the extended window.
    -use-keycode-forwarding                                             Use keycode forwarding instead of host charmap translation.
    -record-session <file>,<delay>[,<duration>]                         Screen record the emulator session.
    -legacy-fake-camera                                                 Use legacy camera HAL for the emulated fake camera.
    -camera-hq-edge                                                     Enable high qualify edge processing for emulated camera.
    -no-direct-adb                                                      Use external adb executable for internal communication.
    -check-snapshot-loadable <snapshot name|exported snapshot tar file> Check if a snasphot is loadable.
    -no-hidpi-scaling                                                   Disable HiDPI scaling of guest display on macOS devices.
    -no-mouse-reposition                                                Do not reposition the mouse to emulator window center if mouse pointer gets out of the window.
    -usb-passthrough VID PID BUS PORTS                                  Host USB device Passthrough
    -append-userspace-opt key=value                                     Appends a property which is passed to the userspace.
    -save-path <file path>                                              Override save path for screenshot and bug report. The value will not be persisted on host OS.
    -no-nested-warnings                                                 Disable the warning dialog when emulator is running in nested virtualization.
    -wifi-tap <interface>                                               use this TAP interface for Virtio Wi-Fi
    -wifi-tap-script-up <script>                                        script to run when the TAP interface goes up
    -wifi-tap-script-down <script>                                      script to run when the TAP interface goes down
    -wifi-socket <option>                                               use Socket interface for Virtio Wi-Fi, one of fd=, listen=, or connect=
    -wifi-user-mode-options <option list>                               Override default user mode networking option for wifi network in Android Emulator for API 31 and above.
    -network-user-mode-options <option list>                            Override default user mode networking option for both radio and wifi network in Android Emulator for API 30 and below. Override default user mode networking optionfor radio network for API 31 and above.
    -adb-path <path>                                                    use adb binary from <path>
    -hotplug-multi-display                                              Use the HAL hotplug display to implement multiDisplay.
    -xts                                                                Use android64-xts CPU profile instead of the default one
    -wifi-mac-address <mac address>                                     Override the mac address of the wlan0 interface in AVD. This option only applies to situation where AVD is loaded from snapshot using read-only mode. Example: -wifi-mac-address 00:11:22:33:44:55.
    -no-ethernet                                                        Disable virtual Ethernet interface en0. This option is only effective for Android TV virtual device and when feature VirtioWifi is enabled.
    -android-serialno <android serialno>                                Set customized android serial number. The value of this field must be encodable as 7-bit ASCII and match the regular expression “^[a-zA-Z0-9._-,]+$”.
    -hands-in-space                                                     Enable hands input for XR spatial application.
    -systemui-renderer <option list>                                    Set guest side renderer backend. Available options: skiagl, skiavk
    -display-modality <modality>                                        Set display modality. Available options: ost, vst
    -fishtank <discovery_file>                                          The fishtank ui for emulator <discovery_file>
    -crash-report-mode <option list>                                    Override crash reporting mode. Available options: disabled, never, always, ask
    -no-display-layout                                                  Disable display layout from the environment configuration.
    -lcd-scaling-factor <value>                                         Set scaling factor for the LCD dimensions of the AVD, experimental.

     -qemu args...                                                      pass arguments to qemu
     -qemu -h                                                           display qemu help

     -verbose                                                           same as '-debug-init'
     -debug <tags>                                                      enable/disable debug messages
     -debug-<tag>                                                       enable specific debug messages
     -debug-no-<tag>                                                    disable specific debug messages

     -help                                                              print this help
     -help-<option>                                                     print option-specific help

     -help-disk-images                                                  about disk images
     -help-debug-tags                                                   debug tags for -debug <tags>
     -help-char-devices                                                 character <device> specification
     -help-environment                                                  environment variables
     -help-virtual-device                                               virtual device management
     -help-sdk-images                                                   about disk images when using the SDK
     -help-build-images                                                 about disk images when building Android
     -help-all                                                          prints all help content

bytepatch ramdisk: target=b'emu64xa' x1 line=b'ro.product.bootimage.device=emu64xa'
bytepatch ramdisk: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.bootimage.model=sdk_gphone64_x86_64'
bytepatch ramdisk: target=b'sdk_gphone64_x86_64' x1 line=b'ro.product.bootimage.name=sdk_gphone64_x86_64'
bytepatch ramdisk: target=b'sdk_gphone64_x86_64' x1 line=b'ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys'
bytepatch ramdisk: target=b'emu64xa' x1 line=b'ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys'
bytepatch ramdisk: target=b'user/dev-keys' x1 line=b'ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys'
bytepatch ramdisk: total=6 size=3806976 nsfilter=''
Incorrect parameters
Usage : 
      lz4 [arg] [input] [output] 

input   : a filename 
          with no FILE, or when FILE is - or stdin, read standard input
Arguments : 
 -1     : fast compression (default) 
 -12    : slowest compression level 
 -T#    : use # threads for compression (default:0==auto) 
 -d     : decompression (default for .lz4 extension)
 -f     : overwrite output without prompting 
 -k     : preserve source files(s)  (default) 
--rm    : remove source file(s) after successful de/compression 
 -h/-H  : display help/long help and exit 
ramdisk repacked fmt=legacy size=1860748
--- boot_test R1_ramdisk_legacy_patch avd=probe (timeout 240s) ---
BOOTRESULT R1_ramdisk_legacy_patch SUCCESS 40s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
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
--- boot_test V2b_vendor_only avd=probe (timeout 240s) ---
BOOTRESULT V2b_vendor_only SUCCESS 40s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
=== G1b google_apis userdebug overlay edit (cat-method, 2 phases) ===
Loading local repository...                                                     [=========                              ] 25% Loading local repository...       Auto-selecting single ABI x86_64
--- boot_test G1b_google_apis_boot avd=probe2 (timeout 300s) ---
BOOTRESULT G1b_google_apis_boot SUCCESS 40s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
Successfully disabled verity
virtual bool android::fiemap::ImageManagerBinder::MapImageDevice(const std::string &, const std::chrono::milliseconds &, std::string *) binder returned: Failed to map
[libfs_mgr] could not map scratch image
Failed to allocate scratch on /data, fallback to use free space on super
Using overlayfs for /system
Using overlayfs for /vendor
Using overlayfs for /product
Using overlayfs for /system_dlkm
Using overlayfs for /system_ext
Verity disabled; overlayfs enabled.
Now reboot your device for settings to take effect
/system/bin/sh: can't create /system/build.prop: Read-only file system
/system/bin/sh: can't create /vendor/build.prop: Read-only file system
phase 1 edited check:
ro.product.system.model=mainline
ro.system.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.build.type=userdebug
phase 1 rebooted boot_completed=1 model=sdk_gphone64_x86_64 type=userdebug debuggable=1
Successfully disabled verity
Remounted /system as RW
Remounted /vendor as RW
Remounted /product as RW
Remounted /system_dlkm as RW
Remounted /system_ext as RW
Remount succeeded
edited /system/build.prop
edited /vendor/build.prop
phase 2 edited check:
ro.product.system.model=mainline
ro.system.build.fingerprint=google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys
ro.build.type=user
phase 2 rebooted boot_completed=1 model=sdk_gphone64_x86_64 type=user debuggable=0
G1b final system_fp=google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys
G1b final vendor_fp=google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys
G1b final bootimage_fp=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
G1b final model=sdk_gphone64_x86_64
=== G2 abilist edit (x86_64,arm64-v8a -> arm64-v8a,arm64v) + reboot ===
adbd cannot run as root in production builds
Not running as root. Try "adb root" first.
sed: /system/build.prop: Permission denied
grep: /system/build.prop: Permission denied
G2 after abilist reboot boot_completed=1
G2 abilist=x86_64,arm64-v8a
G2 abi=x86_64
=== BOOTRESULT SUMMARY ===
BOOTRESULT R1_ramdisk_legacy_patch SUCCESS 40s
BOOTRESULT V2b_vendor_only SUCCESS 40s
BOOTRESULT G1b_google_apis_boot SUCCESS 40s
=== BOOTRESULT SUMMARY ===
=== PROBE DONE ===

---
## Run 52744852510 — 2026-12-30T12:02:43Z — sha af9ccea
binary ok: emulator=/usr/local/lib/android/sdk/emulator/emulator
binary ok: avdmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/avdmanager
binary ok: adb=/usr/local/lib/android/sdk/platform-tools/adb
=== BOOT PROBE 2026-12-30T11:58:20Z IMG=/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64 sdk=/usr/local/lib/android/sdk
total 2213052
drwxr-xr-x 3 runner runner       4096 Dec 30 11:58 .
drwxr-xr-x 3 runner runner       4096 Dec 30 11:58 ..
-rw-r--r-- 1 runner runner   20019141 Dec 30 11:58 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 11:58 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 30 11:58 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 30 11:58 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 11:58 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 11:58 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 30 11:58 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 11:58 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 30 11:58 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 30 11:58 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 30 11:58 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 30 11:58 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 30 11:58 vendor.img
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
=== ROUND4: AVD image resolution + explicit-image launch ===
--- AVD dir listing
total 12
drwxr-xr-x 2 runner runner 4096 Dec 30 11:58 .
drwxr-xr-x 3 runner runner 4096 Dec 30 11:58 ..
-rw-r--r-- 1 runner runner 3617 Dec 30 11:58 config.ini
--- probe config.ini image paths
disk.dataPartition.path=<temp>
image.sysdir.1=system-images/android-35/google_apis_playstore/x86_64/
target=android-35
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
Incorrect parameters
Usage : 
      lz4 [arg] [input] [output] 

input   : a filename 
          with no FILE, or when FILE is - or stdin, read standard input
Arguments : 
 -1     : fast compression (default) 
 -12    : slowest compression level 
 -T#    : use # threads for compression (default:0==auto) 
 -d     : decompression (default for .lz4 extension)
 -f     : overwrite output without prompting 
 -k     : preserve source files(s)  (default) 
--rm    : remove source file(s) after successful de/compression 
 -h/-H  : display help/long help and exit 
ramdisk repacked fmt=legacy size=1860748
verify vendor after dd: Pixel_6 x12 sdk x5
--- boot_test V2c_vendor_ramdisk_explicit avd=probe (timeout 240s) ---
BOOTRESULT V2c_vendor_ramdisk_explicit SUCCESS 36s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
--- androidboot cmdline (V2c_vendor_ramdisk_explicit)
INFO         |   androidboot.boot_devices=pci0000:00/0000:00:03.0 pci0000:00/0000:00:06.0
INFO         |   androidboot.dalvik.vm.heapsize=576m
INFO         |   androidboot.debug.hwui.renderer=skiagl
INFO         |   androidboot.debug.sf.nobootanimation=1
INFO         |   androidboot.hardware=ranchu
INFO         |   androidboot.hardware.gltransport=pipe
INFO         |   androidboot.hardware.vulkan=ranchu
INFO         |   androidboot.logcat=*:V
INFO         |   androidboot.opengles.version=196608
INFO         |   androidboot.qemu=1
INFO         |   androidboot.qemu.adb.pubkey=QAAAACdVJvFpNepexvM82T9OplQaabhS87XJpjqwOx4NlLklA5KnG5r4BJKLQ9Zi5QrJvJAys+GbjYyxp7C4CcCERMdSujZ3jnyUsDjV3tZfxA4JEDkryXSf5UmRjihUHZ1/cquhsojWZ0a+6VbZsVcesnDqKFtS1nRMDSlfzL/2EpOOuRpGzRQFQmZ13mqrGXd5+5q9VzFMmD6sG9ziJ6MOX2E6zVI3fqOmI96VdaeojWr06reiQk1FaXwpg7ZNR5+r9fFSu9Mc6vxoWjkWaTf+6qyL9LdUtP4DdjjbJMCVKyb0uEmeg9hlWzgPZ3ogN2GjQoPUIqMjvtPxKTMM5XX8J5JCNnbD8ZO0qW6xI4Hd+7MNlVwRNDYLUvkTy3IuI48/l4Rvib5rosJ+DgVSeCsMw5nVzaMVhgi9mwQ0V6aFK0xcBsj6lX4dBT7t99cfuQ+wRnpWGgnu6NA5inmxWuiYA6etjz5mDROphc8DnnWLyKcc8fcpUxmdNoaQIju5NKuL1QW/Va97GgZjX8dGZAebzQIGcOqnIMqjBp9SHEvLVRNiK3cuHP0T1kKLW8dXVezJJ8XP7mh8YPE5kudf9OL9I5a0wJbheXIB/ZbF8oAT+2AxS6V/P2JmT5XWQv81BDZ8yTOJDaFZMZ+IblXYcCkjR+cdz55bk1Cp2u8FjGlR2Nl20kKdrgEAAQA= runner@unknown
INFO         |   androidboot.qemu.avd_name=probe
INFO         |   androidboot.qemu.camera_hq_edge_processing=0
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
=== G1c google_apis: map every build.prop source, phaseA identity, phaseB abilist+abi ===
Loading local repository...                                                     [=========                              ] 25% Loading local repository...       Auto-selecting single ABI x86_64
--- boot_test G1c_google_apis_boot avd=probe2 (timeout 300s) ---
BOOTRESULT G1c_google_apis_boot SUCCESS 36s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
--- androidboot cmdline (G1c_google_apis_boot)
INFO         |   androidboot.boot_devices=pci0000:00/0000:00:03.0 pci0000:00/0000:00:06.0
INFO         |   androidboot.dalvik.vm.heapsize=576m
INFO         |   androidboot.debug.hwui.renderer=skiagl
INFO         |   androidboot.debug.sf.nobootanimation=1
INFO         |   androidboot.hardware=ranchu
INFO         |   androidboot.hardware.gltransport=pipe
INFO         |   androidboot.hardware.vulkan=ranchu
INFO         |   androidboot.logcat=*:V
INFO         |   androidboot.opengles.version=196608
INFO         |   androidboot.qemu=1
INFO         |   androidboot.qemu.adb.pubkey=QAAAACdVJvFpNepexvM82T9OplQaabhS87XJpjqwOx4NlLklA5KnG5r4BJKLQ9Zi5QrJvJAys+GbjYyxp7C4CcCERMdSujZ3jnyUsDjV3tZfxA4JEDkryXSf5UmRjihUHZ1/cquhsojWZ0a+6VbZsVcesnDqKFtS1nRMDSlfzL/2EpOOuRpGzRQFQmZ13mqrGXd5+5q9VzFMmD6sG9ziJ6MOX2E6zVI3fqOmI96VdaeojWr06reiQk1FaXwpg7ZNR5+r9fFSu9Mc6vxoWjkWaTf+6qyL9LdUtP4DdjjbJMCVKyb0uEmeg9hlWzgPZ3ogN2GjQoPUIqMjvtPxKTMM5XX8J5JCNnbD8ZO0qW6xI4Hd+7MNlVwRNDYLUvkTy3IuI48/l4Rvib5rosJ+DgVSeCsMw5nVzaMVhgi9mwQ0V6aFK0xcBsj6lX4dBT7t99cfuQ+wRnpWGgnu6NA5inmxWuiYA6etjz5mDROphc8DnnWLyKcc8fcpUxmdNoaQIju5NKuL1QW/Va97GgZjX8dGZAebzQIGcOqnIMqjBp9SHEvLVRNiK3cuHP0T1kKLW8dXVezJJ8XP7mh8YPE5kudf9OL9I5a0wJbheXIB/ZbF8oAT+2AxS6V/P2JmT5XWQv81BDZ8yTOJDaFZMZ+IblXYcCkjR+cdz55bk1Cp2u8FjGlR2Nl20kKdrgEAAQA= runner@unknown
INFO         |   androidboot.qemu.avd_name=probe2
INFO         |   androidboot.qemu.camera_hq_edge_processing=0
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
INFO         |   androidboot.vbmeta.digest=b3271ba499104f4631ae3723913d5c12574e01715fce5b82d60beed097ead264
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6720
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
Successfully disabled verity
virtual bool android::fiemap::ImageManagerBinder::MapImageDevice(const std::string &, const std::chrono::milliseconds &, std::string *) binder returned: Failed to map
[libfs_mgr] could not map scratch image
Failed to allocate scratch on /data, fallback to use free space on super
Using overlayfs for /system
Using overlayfs for /vendor
Using overlayfs for /product
Using overlayfs for /system_dlkm
Using overlayfs for /system_ext
Verity disabled; overlayfs enabled.
Now reboot your device for settings to take effect
Successfully disabled verity
Remounted /system as RW
Remounted /vendor as RW
Remounted /product as RW
Remounted /system_dlkm as RW
Remounted /system_ext as RW
Remount succeeded
G1c prop files: /system/build.prop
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
phaseA-edited /system/build.prop
phaseA-edited /vendor/build.prop
phaseA-edited /product/etc/build.prop
phaseA-edited /system_ext/etc/build.prop
phaseA-edited /system_dlkm/etc/build.prop
G1c phaseA boot_completed=1
G1c phaseA model=Pixel_6
G1c phaseA device=oriole_
G1c phaseA abilist=x86_64,arm64-v8a
G1c phaseA system_fp=google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys
adbd cannot run as root in production builds
Not running as root. Try "adb root" first.
sed: /system/build.prop: Permission denied
sed: /vendor/build.prop: Permission denied
/system/bin/sh: can't create /product/etc/build.prop: Read-only file system
/system/bin/sh: can't create /system_ext/etc/build.prop: Read-only file system
sed: /system_dlkm/etc/build.prop: Permission denied
G1c phaseB boot_completed=1
G1c phaseB abilist=x86_64,arm64-v8a
G1c phaseB abi=x86_64
=== BOOTRESULT SUMMARY ===
BOOTRESULT V2c_vendor_ramdisk_explicit SUCCESS 36s
BOOTRESULT G1c_google_apis_boot SUCCESS 36s
=== BOOTRESULT SUMMARY ===
=== PROBE DONE ===

---
## Run 52746031387 — 2026-12-30T12:11:55Z — sha 8aa7abf
binary ok: emulator=/usr/local/lib/android/sdk/emulator/emulator
binary ok: avdmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/avdmanager
binary ok: adb=/usr/local/lib/android/sdk/platform-tools/adb
=== BOOT PROBE 2026-12-30T12:06:39Z IMG=/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64 sdk=/usr/local/lib/android/sdk
total 2213052
drwxr-xr-x 3 runner runner       4096 Dec 30 12:06 .
drwxr-xr-x 3 runner runner       4096 Dec 30 12:06 ..
-rw-r--r-- 1 runner runner   20019141 Dec 30 12:06 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 12:06 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 30 12:06 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 30 12:06 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 12:06 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 12:06 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 30 12:06 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 12:06 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 30 12:06 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 30 12:06 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 30 12:06 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 30 12:06 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 30 12:06 vendor.img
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
=== ROUND5 ===
--- VerifiedBootParams playstore
# androidboot.vbmeta.size=6720 androidboot.vbmeta.hash_alg=sha256 androidboot.vbmeta.digest=9b597927025d4f62f4594a14632a8d3763239f29c0b7af229e0b6ebcddcdea60
major_version: 2
param: "androidboot.vbmeta.size=6720"
param: "androidboot.vbmeta.hash_alg=sha256"
param: "androidboot.vbmeta.digest=9b597927025d4f62f4594a14632a8d3763239f29c0b7af229e0b6ebcddcdea60"
--- google_apis IMG_DIR
NOTICE.txt
VerifiedBootParams.textproto
advancedFeatures.ini
build.prop
data
encryptionkey.img
kernel-ranchu
kernel_cmdline.txt
package.xml
ramdisk.img
source.properties
system.img
vendor.img
--- VerifiedBootParams google_apis
# androidboot.vbmeta.size=6720 androidboot.vbmeta.hash_alg=sha256 androidboot.vbmeta.digest=b3271ba499104f4631ae3723913d5c12574e01715fce5b82d60beed097ead264
major_version: 2
param: "androidboot.vbmeta.size=6720"
param: "androidboot.vbmeta.hash_alg=sha256"
param: "androidboot.vbmeta.digest=b3271ba499104f4631ae3723913d5c12574e01715fce5b82d60beed097ead264"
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
bytepatch super: total=20 size=2151677952 nsfilter='vendor'
--- boot_test V6_super_vendoronly avd=probe (timeout 240s) ---
BOOTRESULT V6_super_vendoronly SUCCESS 46s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/release-keys
ro.vendor.build.fingerprint=google/Pixel_6____________/oriole_:15/AE3A.240806.036/12592187:user/release-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.036/12592187:user/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
--- androidboot cmdline (V6_super_vendoronly)
INFO         |   androidboot.boot_devices=pci0000:00/0000:00:03.0 pci0000:00/0000:00:06.0
INFO         |   androidboot.dalvik.vm.heapsize=576m
INFO         |   androidboot.debug.hwui.renderer=skiagl
INFO         |   androidboot.debug.sf.nobootanimation=1
INFO         |   androidboot.hardware=ranchu
INFO         |   androidboot.hardware.gltransport=pipe
INFO         |   androidboot.hardware.vulkan=ranchu
INFO         |   androidboot.logcat=*:V
INFO         |   androidboot.opengles.version=196608
INFO         |   androidboot.qemu=1
INFO         |   androidboot.qemu.adb.pubkey=QAAAAKv8B3H94Rvg0imWxPsvg/7ZLqt3AQEq8mBufgibzDcE4MI3iBCCJ4QI7Z9bdfWuJVOIIlqRLL99kF4cjV78aHfC0BP45fxvNremRx2noD0jG5o098at8UaeyhR5sb3itPEXZvs4Up+wogUjVYzV6euHRfF5nf8eJieB5y1/p361oZQQoDKXhjcEf4rN789ozj8RDV9y3eGvV/OcpFvgCZf34OWmnzE2XGvsMIuCqugL0tfuN6PyhxFn5R2/iTsG+yw8Aw2MNZt+QIsXiN05xtpPrOIrcR58ZFC+dJI2/IDXAnaIdiLsjK0GwT8rEegyxSqs1pA1OlOYmbezTMkdkL8qVTrLgE+7E0S44vEOQRAEljx1B7CYlOg6FwA8k8AYiffXFRjPVV+lqY6tzStUCcIfxZto2ZKfiWE97LkJLA7di5kDt3qeaiwahEXLoPn0qBMDOJnfH9xHLcc2jpLl3ydrU1V9SZD3TQolV4Wd8IXN8he7EvAu5U8THJyAZn9ejw2WZnBcSlVobDEz9CUVFP1zq/5ko68S2b8Ii/os2mdFdknw0nAOUuKMXZl9DmpEuFA+j6oFtkc/mIdvhm5OSN2O/itAh7Ikkp5Bx1FpRwxzfbBGapytQd77oFiY7smLMbXtJGDtBo7aEolwgK1KJh1TrehMVWrCIKmXdw4VCWE2lTdOKwEAAQA= runner@unknown
INFO         |   androidboot.qemu.avd_name=probe
INFO         |   androidboot.qemu.camera_hq_edge_processing=0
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
=== G1d google_apis single-session combined edit ===
Loading local repository...                                                     [=========                              ] 25% Loading local repository...       Auto-selecting single ABI x86_64
--- boot_test G1d_boot avd=probe2 (timeout 300s) ---
BOOTRESULT G1d_boot SUCCESS 40s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
--- androidboot cmdline (G1d_boot)
INFO         |   androidboot.boot_devices=pci0000:00/0000:00:03.0 pci0000:00/0000:00:06.0
INFO         |   androidboot.dalvik.vm.heapsize=576m
INFO         |   androidboot.debug.hwui.renderer=skiagl
INFO         |   androidboot.debug.sf.nobootanimation=1
INFO         |   androidboot.hardware=ranchu
INFO         |   androidboot.hardware.gltransport=pipe
INFO         |   androidboot.hardware.vulkan=ranchu
INFO         |   androidboot.logcat=*:V
INFO         |   androidboot.opengles.version=196608
INFO         |   androidboot.qemu=1
INFO         |   androidboot.qemu.adb.pubkey=QAAAAKv8B3H94Rvg0imWxPsvg/7ZLqt3AQEq8mBufgibzDcE4MI3iBCCJ4QI7Z9bdfWuJVOIIlqRLL99kF4cjV78aHfC0BP45fxvNremRx2noD0jG5o098at8UaeyhR5sb3itPEXZvs4Up+wogUjVYzV6euHRfF5nf8eJieB5y1/p361oZQQoDKXhjcEf4rN789ozj8RDV9y3eGvV/OcpFvgCZf34OWmnzE2XGvsMIuCqugL0tfuN6PyhxFn5R2/iTsG+yw8Aw2MNZt+QIsXiN05xtpPrOIrcR58ZFC+dJI2/IDXAnaIdiLsjK0GwT8rEegyxSqs1pA1OlOYmbezTMkdkL8qVTrLgE+7E0S44vEOQRAEljx1B7CYlOg6FwA8k8AYiffXFRjPVV+lqY6tzStUCcIfxZto2ZKfiWE97LkJLA7di5kDt3qeaiwahEXLoPn0qBMDOJnfH9xHLcc2jpLl3ydrU1V9SZD3TQolV4Wd8IXN8he7EvAu5U8THJyAZn9ejw2WZnBcSlVobDEz9CUVFP1zq/5ko68S2b8Ii/os2mdFdknw0nAOUuKMXZl9DmpEuFA+j6oFtkc/mIdvhm5OSN2O/itAh7Ikkp5Bx1FpRwxzfbBGapytQd77oFiY7smLMbXtJGDtBo7aEolwgK1KJh1TrehMVWrCIKmXdw4VCWE2lTdOKwEAAQA= runner@unknown
INFO         |   androidboot.qemu.avd_name=probe2
INFO         |   androidboot.qemu.camera_hq_edge_processing=0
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
INFO         |   androidboot.vbmeta.digest=b3271ba499104f4631ae3723913d5c12574e01715fce5b82d60beed097ead264
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6720
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
Successfully disabled verity
virtual bool android::fiemap::ImageManagerBinder::MapImageDevice(const std::string &, const std::chrono::milliseconds &, std::string *) binder returned: Failed to map
[libfs_mgr] could not map scratch image
Failed to allocate scratch on /data, fallback to use free space on super
Using overlayfs for /system
Using overlayfs for /vendor
Using overlayfs for /product
Using overlayfs for /system_dlkm
Using overlayfs for /system_ext
Verity disabled; overlayfs enabled.
Now reboot your device for settings to take effect
G1d after remount-reboot boot_completed=1
Successfully disabled verity
Remounted /system as RW
Remounted /vendor as RW
Remounted /product as RW
Remounted /system_dlkm as RW
Remounted /system_ext as RW
Remount succeeded
G1d prop files: /system/build.prop
/vendor/build.prop
/product/etc/build.prop
/system_ext/etc/build.prop
/system_dlkm/etc/build.prop
G1d-edited /system/build.prop
G1d-edited /vendor/build.prop
G1d-edited /product/etc/build.prop
G1d-edited /system_ext/etc/build.prop
G1d-edited /system_dlkm/etc/build.prop
G1d final boot_completed=1
G1d ro.build.fingerprint=google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys
G1d ro.system.build.fingerprint=google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys
G1d ro.vendor.build.fingerprint=google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys
G1d ro.product.build.fingerprint=google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys
G1d ro.system_ext.build.fingerprint=google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys
G1d ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
G1d ro.product.model=Pixel_6
G1d ro.product.device=oriole_
G1d ro.product.name=Pixel_6
G1d ro.build.type=user
G1d ro.build.tags=rel-keys
G1d ro.debuggable=0
G1d ro.secure=1
G1d ro.boot.serialno=EMULATOR37X3X10X0
G1d ro.serialno=EMULATOR37X3X10X0
G1d qemu.hw.mainkeys=
G1d vendor.qemu.sf.fake_camera=back
G1d vendor.qemu.timezone=Etc/UTC
G1d ro.kernel.qemu=1
G1d ro.hardware=ranchu
G1d ro.product.cpu.abi=arm64-v8a
G1d ro.product.cpu.abilist=x86_64,arm64-v8a
G1d ro.product.cpu.abilist64=x86_64,arm64-v8a
G1d ro.dalvik.vm.native.bridge=libndk_translation.so
G1d ro.boot.verifiedbootstate=orange
=== BOOTRESULT SUMMARY ===
BOOTRESULT V6_super_vendoronly SUCCESS 46s
BOOTRESULT G1d_boot SUCCESS 40s
=== BOOTRESULT SUMMARY ===
=== PROBE DONE ===

---
## Run 52747464862 — 2026-12-30T13:07:58Z — sha f7043bc
binary ok: emulator=/usr/local/lib/android/sdk/emulator/emulator
binary ok: avdmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/avdmanager
binary ok: adb=/usr/local/lib/android/sdk/platform-tools/adb
=== BOOT PROBE 2026-12-30T12:15:23Z IMG=/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64 sdk=/usr/local/lib/android/sdk
total 2213052
drwxr-xr-x 3 runner runner       4096 Dec 30 12:15 .
drwxr-xr-x 3 runner runner       4096 Dec 30 12:15 ..
-rw-r--r-- 1 runner runner   20019141 Dec 30 12:15 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 12:15 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 30 12:15 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 30 12:15 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 12:15 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 12:15 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 30 12:15 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 12:15 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 30 12:15 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 30 12:15 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 30 12:15 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 30 12:15 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 30 12:15 vendor.img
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
=== ROUND6: emulator flags for serialno/bootimage/camera/qemu ===
--- kernel_cmdline.txt playstore
8250.nr_uarts=1 clocksource=pit
--- kernel_cmdline.txt google_apis
8250.nr_uarts=1 clocksource=pit
Loading local repository...                                                     [=========                              ] 25% Loading local repository...       Auto-selecting single ABI x86_64
--- boot_test F1_flags_androidbootform avd=probe2 (timeout 300s) ---
BOOTRESULT F1_flags_androidbootform FAIL after 5s
--- emu log tail F1_flags_androidbootform
INFO         | queryConfigs: Host EGL config 0xb was not added
INFO         | queryConfigs: Host EGL config 0xc was not added
INFO         | queryConfigs: Host EGL config 0xd was not added
INFO         | queryConfigs: Host EGL config 0xe was not added
INFO         | queryConfigs: Host EGL config 0xf was not added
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
INFO         | Graphics Adapter Vendor Google (Google Inc.)
INFO         | Graphics Adapter Android Emulator OpenGL ES Translator (Google SwiftShader)
INFO         | Graphics API Version OpenGL ES 3.0 (OpenGL ES 3.0 SwiftShader 4.0.0.1)
INFO         | Graphics API Extensions GL_OES_EGL_sync GL_OES_EGL_image GL_OES_EGL_image_external GL_OES_depth24 GL_OES_depth32 GL_OES_element_index_uint GL_OES_texture_float GL_OES_texture_float_linear GL_OES_compressed_paletted_texture GL_OES_compressed_ETC1_RGB8_texture GL_OES_depth_texture GL_OES_texture_half_float GL_OES_texture_half_float_linear GL_OES_packed_depth_stencil GL_OES_vertex_half_float GL_OES_standard_derivatives GL_OES_texture_npot GL_OES_rgb8_rgba8 GL_EXT_color_buffer_float GL_EXT_color_buffer_half_float GL_EXT_texture_format_BGRA8888 GL_APPLE_texture_format_BGRA8888 
INFO         | Graphics Device Extensions N/A
INFO         | Disabling sparse binding feature support
regex_error was thrown in -fno-exceptions mode--- logcat probe F1_flags_androidbootform
--- dmesg probe F1_flags_androidbootform
F1 ro.boot.serialno=
F1 ro.serialno=
F1 ro.bootimage.build.fingerprint=
F1 vendor.qemu.sf.fake_camera=
F1 vendor.qemu.timezone=
F1 ro.kernel.qemu=
F1 ro.hardware=
F1 cmdline: 

---
## Run 52756684563 — 2026-12-30T13:15:39Z — sha ac48917
binary ok: emulator=/usr/local/lib/android/sdk/emulator/emulator
binary ok: avdmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/avdmanager
binary ok: adb=/usr/local/lib/android/sdk/platform-tools/adb
=== BOOT PROBE 2026-12-30T13:12:44Z IMG=/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64 sdk=/usr/local/lib/android/sdk
total 2213052
drwxr-xr-x 3 runner runner       4096 Dec 30 13:12 .
drwxr-xr-x 3 runner runner       4096 Dec 30 13:12 ..
-rw-r--r-- 1 runner runner   20019141 Dec 30 13:12 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 13:12 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 30 13:12 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 30 13:12 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 13:12 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 13:12 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 30 13:12 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 13:12 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 30 13:12 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 30 13:12 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 30 13:12 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 30 13:12 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 30 13:12 vendor.img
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
=== ROUND7: isolate emulator flags ===
Loading local repository...                                                     [=========                              ] 25% Loading local repository...       Auto-selecting single ABI x86_64
--- loose build.prop (google_apis) head
####################################
# from generate-common-build-props
# These properties identify this partition image.
####################################
ro.product.system.brand=google
ro.product.system.device=generic
ro.product.system.manufacturer=Google
ro.product.system.model=mainline
ro.product.system.name=mainline
ro.system.product.cpu.abilist=x86_64,arm64-v8a
ro.system.product.cpu.abilist32=
ro.system.product.cpu.abilist64=x86_64,arm64-v8a
ro.system.build.date=Thu Jan 23 17:05:06 UTC 2025
ro.system.build.date.utc=1737651906
ro.system.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.system.build.id=AE3A.240806.043
ro.system.build.tags=dev-keys
ro.system.build.type=userdebug
ro.system.build.version.incremental=12960925
ro.system.build.version.release=15
--- boot_test F3_serialno_flag avd=probe2 (timeout 240s) ---
BOOTRESULT F3_serialno_flag FAIL after 6s
--- emu log tail F3_serialno_flag
INFO         | queryConfigs: Host EGL config 0xb was not added
INFO         | queryConfigs: Host EGL config 0xc was not added
INFO         | queryConfigs: Host EGL config 0xd was not added
INFO         | queryConfigs: Host EGL config 0xe was not added
INFO         | queryConfigs: Host EGL config 0xf was not added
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
INFO         | Graphics Adapter Vendor Google (Google Inc.)
INFO         | Graphics Adapter Android Emulator OpenGL ES Translator (Google SwiftShader)
INFO         | Graphics API Version OpenGL ES 3.0 (OpenGL ES 3.0 SwiftShader 4.0.0.1)
INFO         | Graphics API Extensions GL_OES_EGL_sync GL_OES_EGL_image GL_OES_EGL_image_external GL_OES_depth24 GL_OES_depth32 GL_OES_element_index_uint GL_OES_texture_float GL_OES_texture_float_linear GL_OES_compressed_paletted_texture GL_OES_compressed_ETC1_RGB8_texture GL_OES_depth_texture GL_OES_texture_half_float GL_OES_texture_half_float_linear GL_OES_packed_depth_stencil GL_OES_vertex_half_float GL_OES_standard_derivatives GL_OES_texture_npot GL_OES_rgb8_rgba8 GL_EXT_color_buffer_float GL_EXT_color_buffer_half_float GL_EXT_texture_format_BGRA8888 GL_APPLE_texture_format_BGRA8888 
INFO         | Graphics Device Extensions N/A
INFO         | Disabling sparse binding feature support
regex_error was thrown in -fno-exceptions mode--- logcat probe F3_serialno_flag
--- dmesg probe F3_serialno_flag
F3 not booted - skip dumps
--- boot_test F4_camera_none avd=probe2 (timeout 240s) ---
BOOTRESULT F4_camera_none SUCCESS 30s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=none
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
--- androidboot cmdline (F4_camera_none)
INFO         |   androidboot.boot_devices=pci0000:00/0000:00:03.0 pci0000:00/0000:00:06.0
INFO         |   androidboot.dalvik.vm.heapsize=576m
INFO         |   androidboot.debug.hwui.renderer=skiagl
INFO         |   androidboot.debug.sf.nobootanimation=1
INFO         |   androidboot.hardware=ranchu
INFO         |   androidboot.hardware.gltransport=pipe
INFO         |   androidboot.hardware.vulkan=ranchu
INFO         |   androidboot.logcat=*:V
INFO         |   androidboot.opengles.version=196608
INFO         |   androidboot.qemu=1
INFO         |   androidboot.qemu.adb.pubkey=QAAAAGUiKryTQJEwuZnr6MDOVs1RY7Uwf2xCRoymLHOxRcVkalLKoc4SSUfY2hNmCRsEPJN/02snQHMgnJ2WKbH/pT8/CZiWMCvUqo+0JlHZ1AGCSquK/OnP6nyvkfOO16V2hPUrgFqNhgRkyGcqw2RZwkzvm2YgZHcQfjwJ7c/qUSXKsa1UZXk3ymVbspgpUwwBPfPLBCG+AAgqFg+rJkHCkn0H2HUrF0sYyved2Gua3Zho6D2td++lZ4DmaIn6c7pzdTBtWr4ry3g+lEtZhw+Ps3koiL88LRoYC3lvMdN0kUfdHd7qwc7RDImaO9YYCzPt2XH383BcIKEKGTBEV6uzr9Nz0grCkddn21XalZSubUv06QNL0RU0EOSwgHvWhOY09dYy1htEQwEpzZ7OoQ0Vwim5heXvIfJQxfalHPe4eec/WYoycxbVQHj2gyLbnF7gW+GZjVJelj2UmtiS5WRYEp8nKR3EN4LnLGnbr/PyYiGUarMOmEvtEPXCLekVDPENuwd/pB5ZtxVWtkh1fbNd35RQBXqOQ9AfKpa5XUougxcU6oIyk5Pwu8T7Hhr6tDLqiatIXoiMjr45VAxOSdr5vBcrxznWzTwPqGQhu3qoLr1CR8MQQtLZ8Hwv6xdzi/mzf+0bWnOWGgvGcyCRAsTOU0WrYtkbjNgzxIojFjj2NGpBuF6ueAEAAQA= runner@unknown
INFO         |   androidboot.qemu.avd_name=probe2
INFO         |   androidboot.qemu.camera_hq_edge_processing=0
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
INFO         |   androidboot.vbmeta.digest=b3271ba499104f4631ae3723913d5c12574e01715fce5b82d60beed097ead264
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6720
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
F4 ro.boot.serialno=EMULATOR37X3X10X0
F4 ro.serialno=EMULATOR37X3X10X0
F4 ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
F4 vendor.qemu.sf.fake_camera=none
F4 vendor.qemu.timezone=Etc/UTC
F4 ro.kernel.qemu=1
F4 ro.hardware=ranchu
F4 cmdline: 
F4 bootconfig:
androidboot.boot_devices = "pci0000:00/0000:00:03.0 pci0000:00/0000:00:06.0"
androidboot.dalvik.vm.heapsize = "576m"
androidboot.debug.hwui.renderer = "skiagl"
androidboot.debug.sf.nobootanimation = "1"
androidboot.hardware = "ranchu"
androidboot.hardware.gltransport = "pipe"
androidboot.hardware.vulkan = "ranchu"
androidboot.logcat = "*:V"
androidboot.opengles.version = "196608"
androidboot.qemu = "1"
androidboot.qemu.adb.pubkey = "QAAAAGUiKryTQJEwuZnr6MDOVs1RY7Uwf2xCRoymLHOxRcVkalLKoc4SSUfY2hNmCRsEPJN/02snQHMgnJ2WKbH/pT8/CZiWMCvUqo+0JlHZ1AGCSquK/OnP6nyvkfOO16V2hPUrgFqNhgRkyGcqw2RZwkzvm2YgZHcQfjwJ7c/qUSXKsa1UZXk3ymVbspgpUwwBPfPLBCG+AAgqFg+rJkHCkn0H2HUrF0sYyved2Gua3Zho6D2td++lZ4DmaIn6c7pzdTBtWr4ry3g+lEtZhw+Ps3koiL88LRoYC3lvMdN0kUfdHd7qwc7RDImaO9YYCzPt2XH383BcIKEKGTBEV6uzr9Nz0grCkddn21XalZSubUv06QNL0RU0EOSwgHvWhOY09dYy1htEQwEpzZ7OoQ0Vwim5heXvIfJQxfalHPe4eec/WYoycxbVQHj2gyLbnF7gW+GZjVJelj2UmtiS5WRYEp8nKR3EN4LnLGnbr/PyYiGUarMOmEvtEPXCLekVDPENuwd/pB5ZtxVWtkh1fbNd35RQBXqOQ9AfKpa5XUougxcU6oIyk5Pwu8T7Hhr6tDLqiatIXoiMjr45VAxOSdr5vBcrxznWzTwPqGQhu3qoLr1CR8MQQtLZ8Hwv6xdzi/mzf+0bWnOWGgvGcyCRAsTOU0WrYtkbjNgzxIojFjj2NGpBuF6ueAEAAQA= runner@unknown"
androidboot.qemu.avd_name = "probe2"
androidboot.qemu.camera_hq_edge_processing = "0"
androidboot.qemu.camera_protocol_ver = "1"
androidboot.qemu.cpuvulkan.version = "4206592"
androidboot.qemu.gltransport.drawFlushInterval = "800"
androidboot.qemu.gltransport.name = "pipe"
androidboot.qemu.hwcodec.avcdec = "2"
androidboot.qemu.hwcodec.hevcdec = "2"
androidboot.qemu.hwcodec.vpxdec = "2"
androidboot.qemu.settings.system.screen_off_timeout = "2147483647"
androidboot.qemu.skin = "1080x2400"
androidboot.qemu.virtiowifi = "1"
androidboot.qemu.vsync = "60"
androidboot.serialno = "EMULATOR37X3X10X0"
androidboot.vbmeta.digest = "b3271ba499104f4631ae3723913d5c12574e01715fce5b82d60beed097ead264"
androidboot.vbmeta.hash_alg = "sha256"
androidboot.vbmeta.size = "6720"
androidboot.verifiedbootstate = "orange"
androidboot.veritymode = "enforcing"
--- boot_test F5_append_bootimage avd=probe2 (timeout 240s) ---
BOOTRESULT F5_append_bootimage SUCCESS 30s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
--- androidboot cmdline (F5_append_bootimage)
INFO         |   androidboot.boot_devices=pci0000:00/0000:00:03.0 pci0000:00/0000:00:06.0
INFO         |   androidboot.bootimage.build.fingerprint=google/Pixel_6/oriole:15/AE3A.240806.043/12960925:user/release-keys
INFO         |   androidboot.dalvik.vm.heapsize=576m
INFO         |   androidboot.debug.hwui.renderer=skiagl
INFO         |   androidboot.debug.sf.nobootanimation=1
INFO         |   androidboot.hardware=ranchu
INFO         |   androidboot.hardware.gltransport=pipe
INFO         |   androidboot.hardware.vulkan=ranchu
INFO         |   androidboot.logcat=*:V
INFO         |   androidboot.opengles.version=196608
INFO         |   androidboot.qemu=1
INFO         |   androidboot.qemu.adb.pubkey=QAAAAGUiKryTQJEwuZnr6MDOVs1RY7Uwf2xCRoymLHOxRcVkalLKoc4SSUfY2hNmCRsEPJN/02snQHMgnJ2WKbH/pT8/CZiWMCvUqo+0JlHZ1AGCSquK/OnP6nyvkfOO16V2hPUrgFqNhgRkyGcqw2RZwkzvm2YgZHcQfjwJ7c/qUSXKsa1UZXk3ymVbspgpUwwBPfPLBCG+AAgqFg+rJkHCkn0H2HUrF0sYyved2Gua3Zho6D2td++lZ4DmaIn6c7pzdTBtWr4ry3g+lEtZhw+Ps3koiL88LRoYC3lvMdN0kUfdHd7qwc7RDImaO9YYCzPt2XH383BcIKEKGTBEV6uzr9Nz0grCkddn21XalZSubUv06QNL0RU0EOSwgHvWhOY09dYy1htEQwEpzZ7OoQ0Vwim5heXvIfJQxfalHPe4eec/WYoycxbVQHj2gyLbnF7gW+GZjVJelj2UmtiS5WRYEp8nKR3EN4LnLGnbr/PyYiGUarMOmEvtEPXCLekVDPENuwd/pB5ZtxVWtkh1fbNd35RQBXqOQ9AfKpa5XUougxcU6oIyk5Pwu8T7Hhr6tDLqiatIXoiMjr45VAxOSdr5vBcrxznWzTwPqGQhu3qoLr1CR8MQQtLZ8Hwv6xdzi/mzf+0bWnOWGgvGcyCRAsTOU0WrYtkbjNgzxIojFjj2NGpBuF6ueAEAAQA= runner@unknown
INFO         |   androidboot.qemu.avd_name=probe2
INFO         |   androidboot.qemu.camera_hq_edge_processing=0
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
INFO         |   androidboot.vbmeta.digest=b3271ba499104f4631ae3723913d5c12574e01715fce5b82d60beed097ead264
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6720
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
F5 ro.boot.serialno=EMULATOR37X3X10X0
F5 ro.serialno=EMULATOR37X3X10X0
F5 ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
F5 vendor.qemu.sf.fake_camera=back
F5 vendor.qemu.timezone=Etc/UTC
F5 ro.kernel.qemu=1
F5 ro.hardware=ranchu
F5 cmdline: 
F5 bootconfig:
androidboot.boot_devices = "pci0000:00/0000:00:03.0 pci0000:00/0000:00:06.0"
androidboot.bootimage.build.fingerprint = "google/Pixel_6/oriole:15/AE3A.240806.043/12960925:user/release-keys"
androidboot.dalvik.vm.heapsize = "576m"
androidboot.debug.hwui.renderer = "skiagl"
androidboot.debug.sf.nobootanimation = "1"
androidboot.hardware = "ranchu"
androidboot.hardware.gltransport = "pipe"
androidboot.hardware.vulkan = "ranchu"
androidboot.logcat = "*:V"
androidboot.opengles.version = "196608"
androidboot.qemu = "1"
androidboot.qemu.adb.pubkey = "QAAAAGUiKryTQJEwuZnr6MDOVs1RY7Uwf2xCRoymLHOxRcVkalLKoc4SSUfY2hNmCRsEPJN/02snQHMgnJ2WKbH/pT8/CZiWMCvUqo+0JlHZ1AGCSquK/OnP6nyvkfOO16V2hPUrgFqNhgRkyGcqw2RZwkzvm2YgZHcQfjwJ7c/qUSXKsa1UZXk3ymVbspgpUwwBPfPLBCG+AAgqFg+rJkHCkn0H2HUrF0sYyved2Gua3Zho6D2td++lZ4DmaIn6c7pzdTBtWr4ry3g+lEtZhw+Ps3koiL88LRoYC3lvMdN0kUfdHd7qwc7RDImaO9YYCzPt2XH383BcIKEKGTBEV6uzr9Nz0grCkddn21XalZSubUv06QNL0RU0EOSwgHvWhOY09dYy1htEQwEpzZ7OoQ0Vwim5heXvIfJQxfalHPe4eec/WYoycxbVQHj2gyLbnF7gW+GZjVJelj2UmtiS5WRYEp8nKR3EN4LnLGnbr/PyYiGUarMOmEvtEPXCLekVDPENuwd/pB5ZtxVWtkh1fbNd35RQBXqOQ9AfKpa5XUougxcU6oIyk5Pwu8T7Hhr6tDLqiatIXoiMjr45VAxOSdr5vBcrxznWzTwPqGQhu3qoLr1CR8MQQtLZ8Hwv6xdzi/mzf+0bWnOWGgvGcyCRAsTOU0WrYtkbjNgzxIojFjj2NGpBuF6ueAEAAQA= runner@unknown"
androidboot.qemu.avd_name = "probe2"
androidboot.qemu.camera_hq_edge_processing = "0"
androidboot.qemu.camera_protocol_ver = "1"
androidboot.qemu.cpuvulkan.version = "4206592"
androidboot.qemu.gltransport.drawFlushInterval = "800"
androidboot.qemu.gltransport.name = "pipe"
androidboot.qemu.hwcodec.avcdec = "2"
androidboot.qemu.hwcodec.hevcdec = "2"
androidboot.qemu.hwcodec.vpxdec = "2"
androidboot.qemu.settings.system.screen_off_timeout = "2147483647"
androidboot.qemu.skin = "1080x2400"
androidboot.qemu.virtiowifi = "1"
androidboot.qemu.vsync = "60"
androidboot.serialno = "EMULATOR37X3X10X0"
androidboot.vbmeta.digest = "b3271ba499104f4631ae3723913d5c12574e01715fce5b82d60beed097ead264"
androidboot.vbmeta.hash_alg = "sha256"
androidboot.vbmeta.size = "6720"
androidboot.verifiedbootstate = "orange"
androidboot.veritymode = "enforcing"
--- loose build.prop after sed (fingerprint lines)
ro.system.build.fingerprint=google/Pixel_6/oriole_:15/AE3A.240806.043/12960925:user/rel-keys
ro.build.version.preview_sdk_fingerprint=REL
--- boot_test F6_loose_buildprop avd=probe2 (timeout 240s) ---
BOOTRESULT F6_loose_buildprop SUCCESS 30s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
--- androidboot cmdline (F6_loose_buildprop)
INFO         |   androidboot.boot_devices=pci0000:00/0000:00:03.0 pci0000:00/0000:00:06.0
INFO         |   androidboot.dalvik.vm.heapsize=576m
INFO         |   androidboot.debug.hwui.renderer=skiagl
INFO         |   androidboot.debug.sf.nobootanimation=1
INFO         |   androidboot.hardware=ranchu
INFO         |   androidboot.hardware.gltransport=pipe
INFO         |   androidboot.hardware.vulkan=ranchu
INFO         |   androidboot.logcat=*:V
INFO         |   androidboot.opengles.version=196608
INFO         |   androidboot.qemu=1
INFO         |   androidboot.qemu.adb.pubkey=QAAAAGUiKryTQJEwuZnr6MDOVs1RY7Uwf2xCRoymLHOxRcVkalLKoc4SSUfY2hNmCRsEPJN/02snQHMgnJ2WKbH/pT8/CZiWMCvUqo+0JlHZ1AGCSquK/OnP6nyvkfOO16V2hPUrgFqNhgRkyGcqw2RZwkzvm2YgZHcQfjwJ7c/qUSXKsa1UZXk3ymVbspgpUwwBPfPLBCG+AAgqFg+rJkHCkn0H2HUrF0sYyved2Gua3Zho6D2td++lZ4DmaIn6c7pzdTBtWr4ry3g+lEtZhw+Ps3koiL88LRoYC3lvMdN0kUfdHd7qwc7RDImaO9YYCzPt2XH383BcIKEKGTBEV6uzr9Nz0grCkddn21XalZSubUv06QNL0RU0EOSwgHvWhOY09dYy1htEQwEpzZ7OoQ0Vwim5heXvIfJQxfalHPe4eec/WYoycxbVQHj2gyLbnF7gW+GZjVJelj2UmtiS5WRYEp8nKR3EN4LnLGnbr/PyYiGUarMOmEvtEPXCLekVDPENuwd/pB5ZtxVWtkh1fbNd35RQBXqOQ9AfKpa5XUougxcU6oIyk5Pwu8T7Hhr6tDLqiatIXoiMjr45VAxOSdr5vBcrxznWzTwPqGQhu3qoLr1CR8MQQtLZ8Hwv6xdzi/mzf+0bWnOWGgvGcyCRAsTOU0WrYtkbjNgzxIojFjj2NGpBuF6ueAEAAQA= runner@unknown
INFO         |   androidboot.qemu.avd_name=probe2
INFO         |   androidboot.qemu.camera_hq_edge_processing=0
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
INFO         |   androidboot.vbmeta.digest=b3271ba499104f4631ae3723913d5c12574e01715fce5b82d60beed097ead264
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6720
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
F6 ro.boot.serialno=EMULATOR37X3X10X0
F6 ro.serialno=EMULATOR37X3X10X0
F6 ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
F6 vendor.qemu.sf.fake_camera=back
F6 vendor.qemu.timezone=Etc/UTC
F6 ro.kernel.qemu=1
F6 ro.hardware=ranchu
F6 cmdline: 
F6 bootconfig:
androidboot.boot_devices = "pci0000:00/0000:00:03.0 pci0000:00/0000:00:06.0"
androidboot.dalvik.vm.heapsize = "576m"
androidboot.debug.hwui.renderer = "skiagl"
androidboot.debug.sf.nobootanimation = "1"
androidboot.hardware = "ranchu"
androidboot.hardware.gltransport = "pipe"
androidboot.hardware.vulkan = "ranchu"
androidboot.logcat = "*:V"
androidboot.opengles.version = "196608"
androidboot.qemu = "1"
androidboot.qemu.adb.pubkey = "QAAAAGUiKryTQJEwuZnr6MDOVs1RY7Uwf2xCRoymLHOxRcVkalLKoc4SSUfY2hNmCRsEPJN/02snQHMgnJ2WKbH/pT8/CZiWMCvUqo+0JlHZ1AGCSquK/OnP6nyvkfOO16V2hPUrgFqNhgRkyGcqw2RZwkzvm2YgZHcQfjwJ7c/qUSXKsa1UZXk3ymVbspgpUwwBPfPLBCG+AAgqFg+rJkHCkn0H2HUrF0sYyved2Gua3Zho6D2td++lZ4DmaIn6c7pzdTBtWr4ry3g+lEtZhw+Ps3koiL88LRoYC3lvMdN0kUfdHd7qwc7RDImaO9YYCzPt2XH383BcIKEKGTBEV6uzr9Nz0grCkddn21XalZSubUv06QNL0RU0EOSwgHvWhOY09dYy1htEQwEpzZ7OoQ0Vwim5heXvIfJQxfalHPe4eec/WYoycxbVQHj2gyLbnF7gW+GZjVJelj2UmtiS5WRYEp8nKR3EN4LnLGnbr/PyYiGUarMOmEvtEPXCLekVDPENuwd/pB5ZtxVWtkh1fbNd35RQBXqOQ9AfKpa5XUougxcU6oIyk5Pwu8T7Hhr6tDLqiatIXoiMjr45VAxOSdr5vBcrxznWzTwPqGQhu3qoLr1CR8MQQtLZ8Hwv6xdzi/mzf+0bWnOWGgvGcyCRAsTOU0WrYtkbjNgzxIojFjj2NGpBuF6ueAEAAQA= runner@unknown"
androidboot.qemu.avd_name = "probe2"
androidboot.qemu.camera_hq_edge_processing = "0"
androidboot.qemu.camera_protocol_ver = "1"
androidboot.qemu.cpuvulkan.version = "4206592"
androidboot.qemu.gltransport.drawFlushInterval = "800"
androidboot.qemu.gltransport.name = "pipe"
androidboot.qemu.hwcodec.avcdec = "2"
androidboot.qemu.hwcodec.hevcdec = "2"
androidboot.qemu.hwcodec.vpxdec = "2"
androidboot.qemu.settings.system.screen_off_timeout = "2147483647"
androidboot.qemu.skin = "1080x2400"
androidboot.qemu.virtiowifi = "1"
androidboot.qemu.vsync = "60"
androidboot.serialno = "EMULATOR37X3X10X0"
androidboot.vbmeta.digest = "b3271ba499104f4631ae3723913d5c12574e01715fce5b82d60beed097ead264"
androidboot.vbmeta.hash_alg = "sha256"
androidboot.vbmeta.size = "6720"
androidboot.verifiedbootstate = "orange"
androidboot.veritymode = "enforcing"
=== BOOTRESULT SUMMARY ===
BOOTRESULT F3_serialno_flag FAIL after 6s
BOOTRESULT F4_camera_none SUCCESS 30s
BOOTRESULT F5_append_bootimage SUCCESS 30s
BOOTRESULT F6_loose_buildprop SUCCESS 30s
=== BOOTRESULT SUMMARY ===
=== PROBE DONE ===

---
## Run 52757913327 — 2026-12-30T13:25:07Z — sha debd36a
binary ok: emulator=/usr/local/lib/android/sdk/emulator/emulator
binary ok: avdmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/avdmanager
binary ok: adb=/usr/local/lib/android/sdk/platform-tools/adb
=== BOOT PROBE 2026-12-30T13:18:18Z IMG=/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64 sdk=/usr/local/lib/android/sdk
total 2213052
drwxr-xr-x 3 runner runner       4096 Dec 30 13:18 .
drwxr-xr-x 3 runner runner       4096 Dec 30 13:18 ..
-rw-r--r-- 1 runner runner   20019141 Dec 30 13:18 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 30 13:18 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 30 13:18 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 30 13:18 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 30 13:18 data
-rw-r--r-- 1 runner runner   18874368 Dec 30 13:18 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 30 13:18 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 30 13:18 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 30 13:18 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 30 13:18 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 30 13:18 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 30 13:18 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 30 13:18 vendor.img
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
=== ROUND8: bootconfig key forms ===
Loading local repository...                                                     [=========                              ] 25% Loading local repository...       Auto-selecting single ABI x86_64
--- boot_test F5b_direct_bootimage_key avd=probe2 (timeout 240s) ---
BOOTRESULT F5b_direct_bootimage_key SUCCESS 40s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
--- androidboot cmdline (F5b_direct_bootimage_key)
INFO         |   androidboot.boot_devices=pci0000:00/0000:00:03.0 pci0000:00/0000:00:06.0
INFO         |   androidboot.dalvik.vm.heapsize=576m
INFO         |   androidboot.debug.hwui.renderer=skiagl
INFO         |   androidboot.debug.sf.nobootanimation=1
INFO         |   androidboot.hardware=ranchu
INFO         |   androidboot.hardware.gltransport=pipe
INFO         |   androidboot.hardware.vulkan=ranchu
INFO         |   androidboot.logcat=*:V
INFO         |   androidboot.opengles.version=196608
INFO         |   androidboot.qemu=1
INFO         |   androidboot.qemu.adb.pubkey=QAAAAL/2iY/BhmuQWMWuBy5ZvzBVvNXtMfJCkT0plYLPl9QsZu/f7OoVyIHHcKGAs0+n+kDRQRGqsLKRWQTp5UPfbYRlqppwN2+mURa8hcMyiXSXv8Y0HBwLWYmkjzfV5gdSoHJClvI+s5/BjGO+/oI78ORWfWByotCYgZOcTGdIjFJK7dXcuQ6Kpnxy2yaP/oFBO2tucO4GVqgvp/bc+MxuAwRYUYd5POPvq0X1giBlLrDdeGj+l2F4/Zjvgvt7p6eHes8eg0KfIEhFFrO5GUoJ2xsxZBM58wZz2FyEJMIRSME6r3KmRVQmbyqfPjQhj/3wALousoT8FSIPBCKYqiOp3R929NzOSMnnPzPM0xBAER4HpfUkBvioH+lSw5kNx4Eam/B8or4D9kcqcxtrtx7tya6008VExo4aMwOoLxmrfOQ7aWf5tZLfzSfgvDw67+TEy8PtUjiSqVNNHEnCUbkhJFM8JcDMMO6wi/MiY2+78Xm1dy4aZYvqhAPx1Yw8a0jXZCG+/WW7Lq+0yi8zLOxZViPYMDUuhJvvclzUHxcnR/dPmj6vxCme8cmnRLxcyYbqcN24/oTI8w+0qgrEIPWE71fE51/wGRUK/a1CJl1urHWcGJYB0oc00o643qoHN9XbHHz5o16bWScLbE8mefUXYKYNT+8fjpN83JYVGrwre0XEGmQvuAEAAQA= runner@unknown
INFO         |   androidboot.qemu.avd_name=probe2
INFO         |   androidboot.qemu.camera_hq_edge_processing=0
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
INFO         |   androidboot.vbmeta.digest=b3271ba499104f4631ae3723913d5c12574e01715fce5b82d60beed097ead264
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6720
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
F5b ro.boot.serialno=EMULATOR37X3X10X0
F5b ro.serialno=EMULATOR37X3X10X0
F5b ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
F5b ro.boot.bootimage.build.fingerprint=
F5b vendor.qemu.sf.fake_camera=back
F5b ro.kernel.qemu=1
F5b ro.boot.qemu=1
F5b ro.hardware=ranchu
F5b ro.boot.hardware=ranchu
F5b ro.boot.verifiedbootstate=orange
F5b ro.boot.vbmeta.device_state=
--- boot_test F3b_append_serialno avd=probe2 (timeout 240s) ---
BOOTRESULT F3b_append_serialno SUCCESS 40s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=1A2B3C4D5E6F
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
--- androidboot cmdline (F3b_append_serialno)
WARNING      | found new value '1A2B3C4D5E6F' for option 'androidboot.serialno', override previous value 'EMULATOR37X3X10X0'
INFO         |   androidboot.boot_devices=pci0000:00/0000:00:03.0 pci0000:00/0000:00:06.0
INFO         |   androidboot.dalvik.vm.heapsize=576m
INFO         |   androidboot.debug.hwui.renderer=skiagl
INFO         |   androidboot.debug.sf.nobootanimation=1
INFO         |   androidboot.hardware=ranchu
INFO         |   androidboot.hardware.gltransport=pipe
INFO         |   androidboot.hardware.vulkan=ranchu
INFO         |   androidboot.logcat=*:V
INFO         |   androidboot.opengles.version=196608
INFO         |   androidboot.qemu=1
INFO         |   androidboot.qemu.adb.pubkey=QAAAAL/2iY/BhmuQWMWuBy5ZvzBVvNXtMfJCkT0plYLPl9QsZu/f7OoVyIHHcKGAs0+n+kDRQRGqsLKRWQTp5UPfbYRlqppwN2+mURa8hcMyiXSXv8Y0HBwLWYmkjzfV5gdSoHJClvI+s5/BjGO+/oI78ORWfWByotCYgZOcTGdIjFJK7dXcuQ6Kpnxy2yaP/oFBO2tucO4GVqgvp/bc+MxuAwRYUYd5POPvq0X1giBlLrDdeGj+l2F4/Zjvgvt7p6eHes8eg0KfIEhFFrO5GUoJ2xsxZBM58wZz2FyEJMIRSME6r3KmRVQmbyqfPjQhj/3wALousoT8FSIPBCKYqiOp3R929NzOSMnnPzPM0xBAER4HpfUkBvioH+lSw5kNx4Eam/B8or4D9kcqcxtrtx7tya6008VExo4aMwOoLxmrfOQ7aWf5tZLfzSfgvDw67+TEy8PtUjiSqVNNHEnCUbkhJFM8JcDMMO6wi/MiY2+78Xm1dy4aZYvqhAPx1Yw8a0jXZCG+/WW7Lq+0yi8zLOxZViPYMDUuhJvvclzUHxcnR/dPmj6vxCme8cmnRLxcyYbqcN24/oTI8w+0qgrEIPWE71fE51/wGRUK/a1CJl1urHWcGJYB0oc00o643qoHN9XbHHz5o16bWScLbE8mefUXYKYNT+8fjpN83JYVGrwre0XEGmQvuAEAAQA= runner@unknown
INFO         |   androidboot.qemu.avd_name=probe2
INFO         |   androidboot.qemu.camera_hq_edge_processing=0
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
INFO         |   androidboot.serialno=1A2B3C4D5E6F
INFO         |   androidboot.vbmeta.digest=b3271ba499104f4631ae3723913d5c12574e01715fce5b82d60beed097ead264
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6720
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
F3b ro.boot.serialno=1A2B3C4D5E6F
F3b ro.serialno=1A2B3C4D5E6F
F3b ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
F3b ro.boot.bootimage.build.fingerprint=
F3b vendor.qemu.sf.fake_camera=back
F3b ro.kernel.qemu=1
F3b ro.boot.qemu=1
F3b ro.hardware=ranchu
F3b ro.boot.hardware=ranchu
F3b ro.boot.verifiedbootstate=orange
F3b ro.boot.vbmeta.device_state=
--- boot_test F7_qemu0_green avd=probe2 (timeout 240s) ---
BOOTRESULT F7_qemu0_green SUCCESS 41s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
--- androidboot cmdline (F7_qemu0_green)
WARNING      | found new value '0' for option 'androidboot.qemu', override previous value '1'
WARNING      | found new value 'green' for option 'androidboot.verifiedbootstate', override previous value 'orange'
INFO         |   androidboot.boot_devices=pci0000:00/0000:00:03.0 pci0000:00/0000:00:06.0
INFO         |   androidboot.dalvik.vm.heapsize=576m
INFO         |   androidboot.debug.hwui.renderer=skiagl
INFO         |   androidboot.debug.sf.nobootanimation=1
INFO         |   androidboot.hardware=ranchu
INFO         |   androidboot.hardware.gltransport=pipe
INFO         |   androidboot.hardware.vulkan=ranchu
INFO         |   androidboot.logcat=*:V
INFO         |   androidboot.opengles.version=196608
INFO         |   androidboot.qemu=0
INFO         |   androidboot.qemu.adb.pubkey=QAAAAL/2iY/BhmuQWMWuBy5ZvzBVvNXtMfJCkT0plYLPl9QsZu/f7OoVyIHHcKGAs0+n+kDRQRGqsLKRWQTp5UPfbYRlqppwN2+mURa8hcMyiXSXv8Y0HBwLWYmkjzfV5gdSoHJClvI+s5/BjGO+/oI78ORWfWByotCYgZOcTGdIjFJK7dXcuQ6Kpnxy2yaP/oFBO2tucO4GVqgvp/bc+MxuAwRYUYd5POPvq0X1giBlLrDdeGj+l2F4/Zjvgvt7p6eHes8eg0KfIEhFFrO5GUoJ2xsxZBM58wZz2FyEJMIRSME6r3KmRVQmbyqfPjQhj/3wALousoT8FSIPBCKYqiOp3R929NzOSMnnPzPM0xBAER4HpfUkBvioH+lSw5kNx4Eam/B8or4D9kcqcxtrtx7tya6008VExo4aMwOoLxmrfOQ7aWf5tZLfzSfgvDw67+TEy8PtUjiSqVNNHEnCUbkhJFM8JcDMMO6wi/MiY2+78Xm1dy4aZYvqhAPx1Yw8a0jXZCG+/WW7Lq+0yi8zLOxZViPYMDUuhJvvclzUHxcnR/dPmj6vxCme8cmnRLxcyYbqcN24/oTI8w+0qgrEIPWE71fE51/wGRUK/a1CJl1urHWcGJYB0oc00o643qoHN9XbHHz5o16bWScLbE8mefUXYKYNT+8fjpN83JYVGrwre0XEGmQvuAEAAQA= runner@unknown
INFO         |   androidboot.qemu.avd_name=probe2
INFO         |   androidboot.qemu.camera_hq_edge_processing=0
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
INFO         |   androidboot.vbmeta.digest=b3271ba499104f4631ae3723913d5c12574e01715fce5b82d60beed097ead264
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6720
INFO         |   androidboot.verifiedbootstate=green
INFO         |   androidboot.veritymode=enforcing
F7 ro.boot.serialno=EMULATOR37X3X10X0
F7 ro.serialno=EMULATOR37X3X10X0
F7 ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
F7 ro.boot.bootimage.build.fingerprint=
F7 vendor.qemu.sf.fake_camera=back
F7 ro.kernel.qemu=1
F7 ro.boot.qemu=0
F7 ro.hardware=ranchu
F7 ro.boot.hardware=ranchu
F7 ro.boot.verifiedbootstate=green
F7 ro.boot.vbmeta.device_state=
--- boot_test F8_hardware_oriole avd=probe2 (timeout 240s) ---
BOOTRESULT F8_hardware_oriole FAIL after 240s
--- emu log tail F8_hardware_oriole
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
INFO         |   androidboot.vbmeta.digest=b3271ba499104f4631ae3723913d5c12574e01715fce5b82d60beed097ead264
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6720
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
WARNING: cannnot unmap ptr 0x7f8f77401000 as it is in the protected range from 0x7f8ed7400000 to 0x7f8f77600000
INFO         | Monitoring duration of emulator setup.
INFO         | Successfully initialized netsim WiFi
INFO         | Activated packet streamer for bluetooth emulation
INFO         | Setting display: 0 configuration to: 1080x2400, dpi: 420x420 
INFO         | setDisplayActiveConfig: id:0, 1080x2400
INFO         | emulatorSetupEnvironment: Environment scene is not required
USER_INFO    | Emulator is performing a full startup. This may take upto two minutes, or more.
--- logcat probe F8_hardware_oriole
--- dmesg probe F8_hardware_oriole
F8 not booted - skip dumps
=== BOOTRESULT SUMMARY ===
BOOTRESULT F5b_direct_bootimage_key SUCCESS 40s
BOOTRESULT F3b_append_serialno SUCCESS 40s
BOOTRESULT F7_qemu0_green SUCCESS 41s
BOOTRESULT F8_hardware_oriole FAIL after 240s
=== BOOTRESULT SUMMARY ===
=== PROBE DONE ===

---
## Run 52922220556 — 2026-12-31T07:23:49Z — sha 4fe3568
binary ok: emulator=/usr/local/lib/android/sdk/emulator/emulator
binary ok: avdmanager=/usr/local/lib/android/sdk/cmdline-tools/latest/bin/avdmanager
binary ok: adb=/usr/local/lib/android/sdk/platform-tools/adb
=== BOOT PROBE 2026-12-31T07:19:32Z IMG=/usr/local/lib/android/sdk/system-images/android-35/google_apis_playstore/x86_64 sdk=/usr/local/lib/android/sdk
total 2213056
drwxr-xr-x 3 runner runner       4096 Dec 31 07:19 .
drwxr-xr-x 3 runner runner       4096 Dec 31 07:19 ..
-rw-r--r-- 1 runner runner   20019141 Dec 31 07:19 NOTICE.txt
-rw-r--r-- 1 runner runner        356 Dec 31 07:19 VerifiedBootParams.textproto
-rw-r--r-- 1 runner runner        778 Dec 31 07:19 advancedFeatures.ini
-rw-r--r-- 1 runner runner       4905 Dec 31 07:19 build.prop
drwxr-xr-x 3 runner runner       4096 Dec 31 07:19 data
-rw-r--r-- 1 runner runner   18874368 Dec 31 07:19 encryptionkey.img
-rw-r--r-- 1 runner runner   19137536 Dec 31 07:19 kernel-ranchu
-rw-r--r-- 1 runner runner         32 Dec 31 07:19 kernel_cmdline.txt
-rw-r--r-- 1 runner runner      19323 Dec 31 07:19 package.xml
-rw-r--r-- 1 runner runner    1860748 Dec 31 07:19 ramdisk.img
-rw-r--r-- 1 runner runner        366 Dec 31 07:19 source.properties
-rw-r--r-- 1 runner runner 2154823680 Dec 31 07:19 system.img
-rw-r--r-- 1 runner runner   51380224 Dec 31 07:19 vendor.img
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
=== ROUND9: kernel-level tells (qemu empty, cpu model) ===
Loading local repository...                                                     [=========                              ] 25% Loading local repository...       Auto-selecting single ABI x86_64
--- boot_test G0_control avd=probe2 (timeout 240s) ---
BOOTRESULT G0_control SUCCESS 35s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
--- androidboot cmdline (G0_control)
INFO         |   androidboot.boot_devices=pci0000:00/0000:00:03.0 pci0000:00/0000:00:06.0
INFO         |   androidboot.dalvik.vm.heapsize=576m
INFO         |   androidboot.debug.hwui.renderer=skiagl
INFO         |   androidboot.debug.sf.nobootanimation=1
INFO         |   androidboot.hardware=ranchu
INFO         |   androidboot.hardware.gltransport=pipe
INFO         |   androidboot.hardware.vulkan=ranchu
INFO         |   androidboot.logcat=*:V
INFO         |   androidboot.opengles.version=196608
INFO         |   androidboot.qemu=1
INFO         |   androidboot.qemu.adb.pubkey=QAAAANeUWdoZYZ2sKc5dgpCo47xzAHhkdUaRbPShPCBt6MUCspKpnYhwMVyhojoW7YQcHnRjDbIZs3gbH8Bu0+QoRlpZBnTMCTGOmIinUXKq7pf8wQKMoiWGzTvfsA68COiZUDKWCt/lraFErD+tiSMUsov8XSsn5V5XrAh+nrIflowfjAtdGS9E5ycdmcwp1byMWrXlDjknHKl5hoMN36X6exPYfVgUolR7Jistcr89ZiCCYIWVB15OfFrBnIk5OGyf0gLr3Yw/ocZGDSf+/tHyCUpGkjj0MFzVBwTlMkgvcINtaEWJif7bG03rTKJVRTxy4S0jJOh6U39z5FFUf7NwDmNQj87qpLF3txlRVgK2xF0l9O8czHcCJfl6lufodz+QIHt1G/OQcIcvbu0CQ7AsLk0jaT7uIlBVVxwrgWiWiODaWRAW+bLy8hRCl9dZuXDz23U/7hJVbF44Xu/mUu6rqowUg0XJLve6mCPK+w93yt8kPdc88EjUhgY52/LUxCSh46Z4l3XuGpzhBiTEgZLfOnjkUwpcnu2nDTilaMqxBGQW7qobiazXHpnmlsEp4mRPuu4qEQDbCMhdhZUWLzZWTK24hKOn9Pcv4SVcZ3LuCy6ex/oanVossHZqB2O640ka6U/CRs6sDlVtue3Tji62vP8M9iUuhlF3FMNzuMeZa6HCdXTE0QEAAQA= runner@unknown
INFO         |   androidboot.qemu.avd_name=probe2
INFO         |   androidboot.qemu.camera_hq_edge_processing=0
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
INFO         |   androidboot.vbmeta.digest=b3271ba499104f4631ae3723913d5c12574e01715fce5b82d60beed097ead264
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6720
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
G0 ro.kernel.qemu=1
G0 ro.boot.qemu=1
G0 ro.hardware=ranchu
G0 ro.boot.hardware=ranchu
G0 ro.dalvik.vm.native.bridge=libndk_translation.so
G0 ro.boot.verifiedbootstate=orange
G0 uname_a: Linux localhost 6.6.50-android15-8-g8adecb593e9b-ab12525588 #1 SMP PREEMPT Fri Oct 18 23:59:20 UTC 2024 x86_64 Toybox
G0 uname_m: x86_64
G0 cpuinfo_model: model name	: Android virtual processor
G0 cpuinfo_vendor: vendor_id	: GenuineIntel
G0 cpuinfo_head:
processor	: 0
vendor_id	: GenuineIntel
cpu family	: 6
model		: 6
model name	: Android virtual processor
stepping	: 3
microcode	: 0x1
cpu MHz		: 0.001
cache size	: 16384 KB
physical id	: 0
siblings	: 2
core id		: 0
--- boot_test G1_qemu_empty avd=probe2 (timeout 240s) ---
BOOTRESULT G1_qemu_empty SUCCESS 50s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
--- androidboot cmdline (G1_qemu_empty)
WARNING      | found new value '' for option 'androidboot.qemu', override previous value '1'
INFO         |   androidboot.boot_devices=pci0000:00/0000:00:03.0 pci0000:00/0000:00:06.0
INFO         |   androidboot.dalvik.vm.heapsize=576m
INFO         |   androidboot.debug.hwui.renderer=skiagl
INFO         |   androidboot.debug.sf.nobootanimation=1
INFO         |   androidboot.hardware=ranchu
INFO         |   androidboot.hardware.gltransport=pipe
INFO         |   androidboot.hardware.vulkan=ranchu
INFO         |   androidboot.logcat=*:V
INFO         |   androidboot.opengles.version=196608
INFO         |   androidboot.qemu=
INFO         |   androidboot.qemu.adb.pubkey=QAAAANeUWdoZYZ2sKc5dgpCo47xzAHhkdUaRbPShPCBt6MUCspKpnYhwMVyhojoW7YQcHnRjDbIZs3gbH8Bu0+QoRlpZBnTMCTGOmIinUXKq7pf8wQKMoiWGzTvfsA68COiZUDKWCt/lraFErD+tiSMUsov8XSsn5V5XrAh+nrIflowfjAtdGS9E5ycdmcwp1byMWrXlDjknHKl5hoMN36X6exPYfVgUolR7Jistcr89ZiCCYIWVB15OfFrBnIk5OGyf0gLr3Yw/ocZGDSf+/tHyCUpGkjj0MFzVBwTlMkgvcINtaEWJif7bG03rTKJVRTxy4S0jJOh6U39z5FFUf7NwDmNQj87qpLF3txlRVgK2xF0l9O8czHcCJfl6lufodz+QIHt1G/OQcIcvbu0CQ7AsLk0jaT7uIlBVVxwrgWiWiODaWRAW+bLy8hRCl9dZuXDz23U/7hJVbF44Xu/mUu6rqowUg0XJLve6mCPK+w93yt8kPdc88EjUhgY52/LUxCSh46Z4l3XuGpzhBiTEgZLfOnjkUwpcnu2nDTilaMqxBGQW7qobiazXHpnmlsEp4mRPuu4qEQDbCMhdhZUWLzZWTK24hKOn9Pcv4SVcZ3LuCy6ex/oanVossHZqB2O640ka6U/CRs6sDlVtue3Tji62vP8M9iUuhlF3FMNzuMeZa6HCdXTE0QEAAQA= runner@unknown
INFO         |   androidboot.qemu.avd_name=probe2
INFO         |   androidboot.qemu.camera_hq_edge_processing=0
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
INFO         |   androidboot.vbmeta.digest=b3271ba499104f4631ae3723913d5c12574e01715fce5b82d60beed097ead264
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6720
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
G1 ro.kernel.qemu=1
G1 ro.boot.qemu=
G1 ro.hardware=ranchu
G1 ro.boot.hardware=ranchu
G1 ro.dalvik.vm.native.bridge=libndk_translation.so
G1 ro.boot.verifiedbootstate=orange
G1 uname_a: Linux localhost 6.6.50-android15-8-g8adecb593e9b-ab12525588 #1 SMP PREEMPT Fri Oct 18 23:59:20 UTC 2024 x86_64 Toybox
G1 uname_m: x86_64
G1 cpuinfo_model: model name	: Android virtual processor
G1 cpuinfo_vendor: vendor_id	: GenuineIntel
G1 cpuinfo_head:
processor	: 0
vendor_id	: GenuineIntel
cpu family	: 6
model		: 6
model name	: Android virtual processor
stepping	: 3
microcode	: 0x1
cpu MHz		: 0.001
cache size	: 16384 KB
physical id	: 0
siblings	: 2
core id		: 0
--- boot_test G2_cpu_max avd=probe2 (timeout 240s) ---
BOOTRESULT G2_cpu_max SUCCESS 35s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
--- androidboot cmdline (G2_cpu_max)
INFO         |   androidboot.boot_devices=pci0000:00/0000:00:03.0 pci0000:00/0000:00:06.0
INFO         |   androidboot.dalvik.vm.heapsize=576m
INFO         |   androidboot.debug.hwui.renderer=skiagl
INFO         |   androidboot.debug.sf.nobootanimation=1
INFO         |   androidboot.hardware=ranchu
INFO         |   androidboot.hardware.gltransport=pipe
INFO         |   androidboot.hardware.vulkan=ranchu
INFO         |   androidboot.logcat=*:V
INFO         |   androidboot.opengles.version=196608
INFO         |   androidboot.qemu=1
INFO         |   androidboot.qemu.adb.pubkey=QAAAANeUWdoZYZ2sKc5dgpCo47xzAHhkdUaRbPShPCBt6MUCspKpnYhwMVyhojoW7YQcHnRjDbIZs3gbH8Bu0+QoRlpZBnTMCTGOmIinUXKq7pf8wQKMoiWGzTvfsA68COiZUDKWCt/lraFErD+tiSMUsov8XSsn5V5XrAh+nrIflowfjAtdGS9E5ycdmcwp1byMWrXlDjknHKl5hoMN36X6exPYfVgUolR7Jistcr89ZiCCYIWVB15OfFrBnIk5OGyf0gLr3Yw/ocZGDSf+/tHyCUpGkjj0MFzVBwTlMkgvcINtaEWJif7bG03rTKJVRTxy4S0jJOh6U39z5FFUf7NwDmNQj87qpLF3txlRVgK2xF0l9O8czHcCJfl6lufodz+QIHt1G/OQcIcvbu0CQ7AsLk0jaT7uIlBVVxwrgWiWiODaWRAW+bLy8hRCl9dZuXDz23U/7hJVbF44Xu/mUu6rqowUg0XJLve6mCPK+w93yt8kPdc88EjUhgY52/LUxCSh46Z4l3XuGpzhBiTEgZLfOnjkUwpcnu2nDTilaMqxBGQW7qobiazXHpnmlsEp4mRPuu4qEQDbCMhdhZUWLzZWTK24hKOn9Pcv4SVcZ3LuCy6ex/oanVossHZqB2O640ka6U/CRs6sDlVtue3Tji62vP8M9iUuhlF3FMNzuMeZa6HCdXTE0QEAAQA= runner@unknown
INFO         |   androidboot.qemu.avd_name=probe2
INFO         |   androidboot.qemu.camera_hq_edge_processing=0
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
INFO         |   androidboot.vbmeta.digest=b3271ba499104f4631ae3723913d5c12574e01715fce5b82d60beed097ead264
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6720
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
G2 ro.kernel.qemu=1
G2 ro.boot.qemu=1
G2 ro.hardware=ranchu
G2 ro.boot.hardware=ranchu
G2 ro.dalvik.vm.native.bridge=libndk_translation.so
G2 ro.boot.verifiedbootstate=orange
G2 uname_a: Linux localhost 6.6.50-android15-8-g8adecb593e9b-ab12525588 #1 SMP PREEMPT Fri Oct 18 23:59:20 UTC 2024 x86_64 Toybox
G2 uname_m: x86_64
G2 cpuinfo_model: model name	: INTEL(R) XEON(R) PLATINUM 8573C
G2 cpuinfo_vendor: vendor_id	: GenuineIntel
G2 cpuinfo_head:
processor	: 0
vendor_id	: GenuineIntel
cpu family	: 6
model		: 207
model name	: INTEL(R) XEON(R) PLATINUM 8573C
stepping	: 2
microcode	: 0x1
cpu MHz		: 0.001
cache size	: 16384 KB
physical id	: 0
siblings	: 2
core id		: 0
--- boot_test G3_cpu_qemu64 avd=probe2 (timeout 240s) ---
BOOTRESULT G3_cpu_qemu64 SUCCESS 40s
ro.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.vendor.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.bootimage.build.fingerprint=google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys
ro.product.model=sdk_gphone64_x86_64
ro.product.device=emu64xa
ro.product.name=sdk_gphone64_x86_64
ro.boot.serialno=EMULATOR37X3X10X0
qemu.hw.mainkeys=
vendor.qemu.sf.fake_camera=back
ro.kernel.qemu=1
ro.product.cpu.abi=x86_64
ro.product.cpu.abilist=x86_64,arm64-v8a
--- androidboot cmdline (G3_cpu_qemu64)
INFO         |   androidboot.boot_devices=pci0000:00/0000:00:03.0 pci0000:00/0000:00:06.0
INFO         |   androidboot.dalvik.vm.heapsize=576m
INFO         |   androidboot.debug.hwui.renderer=skiagl
INFO         |   androidboot.debug.sf.nobootanimation=1
INFO         |   androidboot.hardware=ranchu
INFO         |   androidboot.hardware.gltransport=pipe
INFO         |   androidboot.hardware.vulkan=ranchu
INFO         |   androidboot.logcat=*:V
INFO         |   androidboot.opengles.version=196608
INFO         |   androidboot.qemu=1
INFO         |   androidboot.qemu.adb.pubkey=QAAAANeUWdoZYZ2sKc5dgpCo47xzAHhkdUaRbPShPCBt6MUCspKpnYhwMVyhojoW7YQcHnRjDbIZs3gbH8Bu0+QoRlpZBnTMCTGOmIinUXKq7pf8wQKMoiWGzTvfsA68COiZUDKWCt/lraFErD+tiSMUsov8XSsn5V5XrAh+nrIflowfjAtdGS9E5ycdmcwp1byMWrXlDjknHKl5hoMN36X6exPYfVgUolR7Jistcr89ZiCCYIWVB15OfFrBnIk5OGyf0gLr3Yw/ocZGDSf+/tHyCUpGkjj0MFzVBwTlMkgvcINtaEWJif7bG03rTKJVRTxy4S0jJOh6U39z5FFUf7NwDmNQj87qpLF3txlRVgK2xF0l9O8czHcCJfl6lufodz+QIHt1G/OQcIcvbu0CQ7AsLk0jaT7uIlBVVxwrgWiWiODaWRAW+bLy8hRCl9dZuXDz23U/7hJVbF44Xu/mUu6rqowUg0XJLve6mCPK+w93yt8kPdc88EjUhgY52/LUxCSh46Z4l3XuGpzhBiTEgZLfOnjkUwpcnu2nDTilaMqxBGQW7qobiazXHpnmlsEp4mRPuu4qEQDbCMhdhZUWLzZWTK24hKOn9Pcv4SVcZ3LuCy6ex/oanVossHZqB2O640ka6U/CRs6sDlVtue3Tji62vP8M9iUuhlF3FMNzuMeZa6HCdXTE0QEAAQA= runner@unknown
INFO         |   androidboot.qemu.avd_name=probe2
INFO         |   androidboot.qemu.camera_hq_edge_processing=0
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
INFO         |   androidboot.vbmeta.digest=b3271ba499104f4631ae3723913d5c12574e01715fce5b82d60beed097ead264
INFO         |   androidboot.vbmeta.hash_alg=sha256
INFO         |   androidboot.vbmeta.size=6720
INFO         |   androidboot.verifiedbootstate=orange
INFO         |   androidboot.veritymode=enforcing
G3 ro.kernel.qemu=1
G3 ro.boot.qemu=1
G3 ro.hardware=ranchu
G3 ro.boot.hardware=ranchu
G3 ro.dalvik.vm.native.bridge=libndk_translation.so
G3 ro.boot.verifiedbootstate=orange
G3 uname_a: Linux localhost 6.6.50-android15-8-g8adecb593e9b-ab12525588 #1 SMP PREEMPT Fri Oct 18 23:59:20 UTC 2024 x86_64 Toybox
G3 uname_m: x86_64
G3 cpuinfo_model: model name	: QEMU Virtual CPU version 2.5+
G3 cpuinfo_vendor: vendor_id	: GenuineIntel
G3 cpuinfo_head:
processor	: 0
vendor_id	: GenuineIntel
cpu family	: 6
model		: 6
model name	: QEMU Virtual CPU version 2.5+
stepping	: 3
microcode	: 0x1
cpu MHz		: 0.001
cache size	: 16384 KB
physical id	: 0
siblings	: 2
core id		: 0
=== BOOTRESULT SUMMARY ===
BOOTRESULT G0_control SUCCESS 35s
BOOTRESULT G1_qemu_empty SUCCESS 50s
BOOTRESULT G2_cpu_max SUCCESS 35s
BOOTRESULT G3_cpu_qemu64 SUCCESS 40s
=== BOOTRESULT SUMMARY ===
=== PROBE DONE ===
