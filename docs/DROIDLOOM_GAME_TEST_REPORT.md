---
## Run 52934148285 — 2026-12-31T09:00:11Z — sha 458d712
DROIDLOOM_REDROID_TEST v1 host_date=2026-12-31T08:49:51Z runner_kernel=7.0.0-1020-azure arch=x86_64
==> --- environment ---
df: /dev/root       145G   42G  103G  29% /
mem: Mem:            15Gi       879Mi        11Gi        44Mi       3.1Gi        14Gi
dri: card1 
binderfs_dir: ls: cannot access '/sys/fs/binderfs': No such file or directory 
kernel_config_binder: CONFIG_ANDROID_BINDERFS=m 
user_session: running runtime_dir=/run/user/1001
game apks: 
FATAL: no game APKs in game-apks-arm64
==> starting attempt 1 (Droidloom)...
==> --- attempt 1: Droidloom ---
modprobe: FATAL: Module ashmem_linux not found in directory /lib/modules/7.0.0-1020-azure
after vkms modprobe dri: card0 card1 
==> run (<=120s): curl -fsSL -o /tmp/denial-repo-key.asc https://denialwm.github.io/denial/denial-repo-key.asc
==> run (<=60s): gpg --show-keys --with-fingerprint /tmp/denial-repo-key.asc
gpg: directory '/home/runner/.gnupg' created
gpg: keybox '/home/runner/.gnupg/pubring.kbx' created
pub   ed25519 2026-07-25 [C] [expires: 2031-07-24]
      AE41 08FA 5E91 E26B E0EE  331E 0F5B 3AD1 6E02 3091
uid                      Doctor Logix (Denial Repository Signing) <doctor.logix@gmail.com>
sub   ed25519 2026-07-25 [S] [expires: 2027-07-25]

repo key fingerprint mismatch - aborting droidloom install
DROIDLOOM_RESULT: ENV_BLOCKED (==> run (<=60s): gpg --show-keys --with-fingerprint /tmp/denial-repo-key.asc)
==> run (<=120s): droidloomctl stop
/usr/bin/timeout: failed to run command ‘droidloomctl’: No such file or directory
==> starting attempt 2 (Redroid)...
==> --- attempt 2: Redroid (Android in Docker) ---
modprobe: FATAL: Module ashmem_linux not found in directory /lib/modules/7.0.0-1020-azure
==> run (<=900s): docker pull redroid/redroid:12.0.0_64only-latest
12.0.0_64only-latest: Pulling from redroid/redroid
5c0109100969: Pulling fs layer
5c0109100969: Download complete
5c0109100969: Pull complete
Digest: sha256:a6c464bbedcf1dcb67dbf91f329fbb19bee5b50631f0ca6bda6ed7c41b0e64e2
Status: Downloaded newer image for redroid/redroid:12.0.0_64only-latest
docker.io/redroid/redroid:12.0.0_64only-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data:/data redroid/redroid:12.0.0_64only-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
9e167d3bb39b9915117ee304a37382726055964784088ae7894efa9958b5d7fe
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
scripts/droidloom_game_test.sh: line 214: adb: command not found
redroid boot_completed=0 after 600s
==> run (<=120s): docker logs --tail 100 redroid-bs
REDROID_RESULT: ENV_BLOCKED (==> run (<=120s): docker logs --tail 100 redroid-bs)
OVERALL: FAILED
==> done. DROIDLOOM=[ENV_BLOCKED (==> run (<=60s): gpg --show-keys --with-fingerprint /tmp/denial-repo-key.asc)] REDROID=[ENV_BLOCKED (==> run (<=120s): docker logs --tail 100 redroid-bs)] OVERALL=FAILED

---
## Run 52935852419 — 2026-12-31T09:05:44Z — sha e9ee557
DROIDLOOM_REDROID_TEST v1 host_date=2026-12-31T09:03:37Z runner_kernel=7.0.0-1020-azure arch=x86_64
==> --- environment ---
df: /dev/root       145G   42G  103G  29% /
mem: Mem:            15Gi       867Mi        11Gi        44Mi       3.1Gi        14Gi
dri: card1 
binderfs_dir: ls: cannot access '/sys/fs/binderfs': No such file or directory 
kernel_config_binder: CONFIG_ANDROID_BINDERFS=m 
user_session: running runtime_dir=/run/user/1001
game dir listing: game-apks-arm64/com.supercell.brawlstars@arm64-v8a.xapk 
unpacked bundle game-apks-arm64/com.supercell.brawlstars@arm64-v8a.xapk -> game-apks-unpacked/config.ja.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/install_time_asset_pack.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.in.apk 
game apks: game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk 
==> run (<=600s): sudo apt-get update -y
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Get:6 https://packages.microsoft.com/ubuntu/24.04/prod noble InRelease [3600 B]
Hit:2 http://azure.archive.ubuntu.com/ubuntu noble InRelease
Get:3 http://azure.archive.ubuntu.com/ubuntu noble-updates InRelease [126 kB]
Get:4 http://azure.archive.ubuntu.com/ubuntu noble-backports InRelease [126 kB]
Get:5 http://azure.archive.ubuntu.com/ubuntu noble-security InRelease [126 kB]
Get:7 https://packages.microsoft.com/ubuntu/24.04/prod noble/main armhf Packages [12.7 kB]
Get:8 https://packages.microsoft.com/ubuntu/24.04/prod noble/main arm64 Packages [962 kB]
Get:9 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 Packages [1597 kB]
Get:17 https://packages.microsoft.com/ubuntu/24.04/prod noble/main amd64 Packages [1040 kB]
Get:10 http://azure.archive.ubuntu.com/ubuntu noble-updates/main Translation-en [336 kB]
Get:11 http://azure.archive.ubuntu.com/ubuntu noble-updates/universe amd64 Packages [1762 kB]
Get:12 http://azure.archive.ubuntu.com/ubuntu noble-updates/universe Translation-en [366 kB]
Get:13 http://azure.archive.ubuntu.com/ubuntu noble-updates/restricted amd64 Packages [2153 kB]
Get:14 http://azure.archive.ubuntu.com/ubuntu noble-updates/restricted Translation-en [488 kB]
Get:15 http://azure.archive.ubuntu.com/ubuntu noble-updates/multiverse amd64 Packages [50.9 kB]
Get:16 http://azure.archive.ubuntu.com/ubuntu noble-updates/multiverse Translation-en [15.2 kB]
Get:18 http://azure.archive.ubuntu.com/ubuntu noble-backports/main amd64 Packages [64.9 kB]
Get:19 http://azure.archive.ubuntu.com/ubuntu noble-backports/universe amd64 Packages [34.8 kB]
Get:20 http://azure.archive.ubuntu.com/ubuntu noble-security/main amd64 Packages [1349 kB]
Get:21 http://azure.archive.ubuntu.com/ubuntu noble-security/main Translation-en [265 kB]
Get:22 http://azure.archive.ubuntu.com/ubuntu noble-security/universe amd64 Packages [1300 kB]
Get:23 http://azure.archive.ubuntu.com/ubuntu noble-security/universe Translation-en [278 kB]
Get:24 http://azure.archive.ubuntu.com/ubuntu noble-security/restricted amd64 Packages [2043 kB]
Get:25 http://azure.archive.ubuntu.com/ubuntu noble-security/restricted Translation-en [467 kB]
Get:26 http://azure.archive.ubuntu.com/ubuntu noble-security/multiverse amd64 Packages [46.0 kB]
Get:27 http://azure.archive.ubuntu.com/ubuntu noble-security/multiverse Translation-en [13.3 kB]
Fetched 15.0 MB in 2s (9988 kB/s)
Reading package lists...
==> run (<=300s): sudo DEBIAN_FRONTEND=noninteractive apt-get install -y adb
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  android-libbase android-libboringssl android-libcutils android-liblog
  android-libziparchive android-sdk-platform-tools-common libprotobuf32t64
The following NEW packages will be installed:
  adb android-libbase android-libboringssl android-libcutils android-liblog
  android-libziparchive android-sdk-platform-tools-common libprotobuf32t64
0 upgraded, 8 newly installed, 0 to remove and 257 not upgraded.
Need to get 2147 kB of archives.
After this operation, 6731 kB of additional disk space will be used.
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Get:2 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-liblog amd64 1:34.0.4-1build3 [35.8 kB]
Get:3 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libbase amd64 1:34.0.4-1build3 [99.0 kB]
Get:4 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libboringssl amd64 14.0.0+r11-4build1 [729 kB]
Get:5 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libcutils amd64 1:34.0.4-1build3 [35.7 kB]
Get:6 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libziparchive amd64 1:34.0.4-1build3 [40.7 kB]
Get:7 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libprotobuf32t64 amd64 3.21.12-8.2ubuntu0.4 [923 kB]
Get:8 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 adb amd64 1:34.0.4-1build3 [278 kB]
Get:9 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-sdk-platform-tools-common all 28.0.2+9 [6402 B]
Fetched 2147 kB in 0s (37.6 MB/s)
Selecting previously unselected package android-liblog:amd64.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 217194 files and directories currently installed.)
Preparing to unpack .../0-android-liblog_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-liblog:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libbase:amd64.
Preparing to unpack .../1-android-libbase_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libbase:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libboringssl:amd64.
Preparing to unpack .../2-android-libboringssl_14.0.0+r11-4build1_amd64.deb ...
Unpacking android-libboringssl:amd64 (14.0.0+r11-4build1) ...
Selecting previously unselected package android-libcutils:amd64.
Preparing to unpack .../3-android-libcutils_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libcutils:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libziparchive:amd64.
Preparing to unpack .../4-android-libziparchive_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libziparchive:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package libprotobuf32t64:amd64.
Preparing to unpack .../5-libprotobuf32t64_3.21.12-8.2ubuntu0.4_amd64.deb ...
Unpacking libprotobuf32t64:amd64 (3.21.12-8.2ubuntu0.4) ...
Selecting previously unselected package adb.
Preparing to unpack .../6-adb_1%3a34.0.4-1build3_amd64.deb ...
Unpacking adb (1:34.0.4-1build3) ...
Selecting previously unselected package android-sdk-platform-tools-common.
Preparing to unpack .../7-android-sdk-platform-tools-common_28.0.2+9_all.deb ...
Unpacking android-sdk-platform-tools-common (28.0.2+9) ...
Setting up libprotobuf32t64:amd64 (3.21.12-8.2ubuntu0.4) ...
Setting up android-sdk-platform-tools-common (28.0.2+9) ...
Setting up android-liblog:amd64 (1:34.0.4-1build3) ...
Setting up android-libboringssl:amd64 (14.0.0+r11-4build1) ...
Setting up android-libbase:amd64 (1:34.0.4-1build3) ...
Setting up android-libziparchive:amd64 (1:34.0.4-1build3) ...
Setting up android-libcutils:amd64 (1:34.0.4-1build3) ...
Setting up adb (1:34.0.4-1build3) ...
Processing triggers for man-db (2.12.0-4build2) ...
Not building database; man-db/auto-update is not 'true'.
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...

Running kernel seems to be up-to-date.

No services need to be restarted.

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
adb: /usr/bin/adb Android Debug Bridge version 1.0.41
mount: /dev/binderfs: unknown filesystem type 'binderfs'.
       dmesg(1) may have more information after failed mount system call.
binderfs after mount: ls: cannot access '/sys/fs/binderfs': No such file or directory  dev: 
==> starting attempt 1 (Droidloom)...
==> --- attempt 1: Droidloom ---
modprobe: FATAL: Module ashmem_linux not found in directory /lib/modules/7.0.0-1020-azure
after vkms modprobe dri: card0 card1 
==> run (<=120s): curl -fsSL -o /tmp/denial-repo-key.asc https://denialwm.github.io/denial/denial-repo-key.asc
==> run (<=60s): gpg --show-keys --with-fingerprint /tmp/denial-repo-key.asc
gpg: directory '/home/runner/.gnupg' created
gpg: keybox '/home/runner/.gnupg/pubring.kbx' created
pub   ed25519 2026-07-25 [C] [expires: 2031-07-24]
      AE41 08FA 5E91 E26B E0EE  331E 0F5B 3AD1 6E02 3091
uid                      Doctor Logix (Denial Repository Signing) <doctor.logix@gmail.com>
sub   ed25519 2026-07-25 [S] [expires: 2027-07-25]

==> run (<=300s): sudo apt-get update -y
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Hit:6 https://packages.microsoft.com/ubuntu/24.04/prod noble InRelease
Hit:2 http://azure.archive.ubuntu.com/ubuntu noble InRelease
Hit:3 http://azure.archive.ubuntu.com/ubuntu noble-updates InRelease
Hit:4 http://azure.archive.ubuntu.com/ubuntu noble-backports InRelease
Hit:5 http://azure.archive.ubuntu.com/ubuntu noble-security InRelease
Get:7 https://github.com/denialwm/droidloom/releases/download/packages ./ InRelease [531 B]
Get:8 https://github.com/denialwm/droidloom/releases/download/packages ./ Packages [2584 B]
Fetched 3115 B in 1s (4161 B/s)
Reading package lists...
==> run (<=1200s): sudo env DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends droidloom-runtime droidloom-image droidloom-gapps sway grim adb
Reading package lists...
Building dependency tree...
Reading state information...
adb is already the newest version (1:34.0.4-1build3).
The following additional packages will be installed:
  droidloom-base glib-networking glib-networking-common
  glib-networking-services gsettings-desktop-schemas libasyncns0
  libdisplay-info1 libegl-mesa0 libegl1 libflac12t64 libgles2 libinput-bin
  libinput10 libliftoff0 libmp3lame0 libmpg123-0t64 libmtdev1t64 libopus0
  libpipewire-0.3-0t64 libpipewire-0.3-modules libproxy1v5 libpulse0 libroc0.3
  libseat1 libsnapd-glib-2-1 libsndfile1 libsoup-3.0-0 libsoup-3.0-common
  libspa-0.2-modules libspeexdsp1 libvorbisenc2 libwacom-common libwacom9
  libwayland-server0 libwebrtc-audio-processing1 libwlroots12t64
  libxcb-composite0 libxcb-ewmh2 libxcb-icccm4 libxcb-render-util0 libxcb-res0
  libxcb-xinput0 pipewire pipewire-bin pkexec session-migration swaybg
Suggested packages:
  opus-tools pulseaudio libwacom-bin swayidle swaylock xdg-desktop-portal-wlr
  xdg-desktop-portal-gtk
Recommended packages:
  wireplumber mesa-vulkan-drivers libpipewire-0.3-common rtkit wmenu
  sway-backgrounds foot
The following NEW packages will be installed:
  droidloom-base droidloom-gapps droidloom-image droidloom-runtime
  glib-networking glib-networking-common glib-networking-services grim
  gsettings-desktop-schemas libasyncns0 libdisplay-info1 libegl-mesa0 libegl1
  libflac12t64 libgles2 libinput-bin libinput10 libliftoff0 libmp3lame0
  libmpg123-0t64 libmtdev1t64 libopus0 libpipewire-0.3-0t64
  libpipewire-0.3-modules libproxy1v5 libpulse0 libroc0.3 libseat1
  libsnapd-glib-2-1 libsndfile1 libsoup-3.0-0 libsoup-3.0-common
  libspa-0.2-modules libspeexdsp1 libvorbisenc2 libwacom-common libwacom9
  libwayland-server0 libwebrtc-audio-processing1 libwlroots12t64
  libxcb-composite0 libxcb-ewmh2 libxcb-icccm4 libxcb-render-util0 libxcb-res0
  libxcb-xinput0 pipewire pipewire-bin pkexec session-migration sway swaybg
0 upgraded, 52 newly installed, 0 to remove and 257 not upgraded.
Need to get 1284 MB of archives.
After this operation, 1811 MB of additional disk space will be used.
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Get:2 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwebrtc-audio-processing1 amd64 0.3.1-0ubuntu6 [290 kB]
Get:3 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libspa-0.2-modules amd64 1.0.5-1ubuntu3.3 [628 kB]
Get:4 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpipewire-0.3-0t64 amd64 1.0.5-1ubuntu3.3 [252 kB]
Get:5 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libopus0 amd64 1.4-1build1 [208 kB]
Get:6 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libasyncns0 amd64 0.8-6build4 [11.3 kB]
Get:7 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libflac12t64 amd64 1.4.3+ds-2.1ubuntu2 [197 kB]
Get:8 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libmp3lame0 amd64 3.100-6build1 [142 kB]
Get:9 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libmpg123-0t64 amd64 1.32.5-1ubuntu1.1 [169 kB]
Get:10 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libvorbisenc2 amd64 1.3.7-1build3 [80.8 kB]
Get:11 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsndfile1 amd64 1.2.2-1ubuntu5.24.04.3 [210 kB]
Get:12 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpulse0 amd64 1:16.1+dfsg1-2ubuntu10.1 [292 kB]
Get:13 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libspeexdsp1 amd64 1.2.1-1ubuntu3 [43.1 kB]
Get:14 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libroc0.3 amd64 0.3.0+dfsg-7ubuntu2 [247 kB]
Get:15 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libproxy1v5 amd64 0.5.4-4build1 [26.5 kB]
Get:16 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking-common all 2.80.0-1build1 [6702 B]
Get:17 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking-services amd64 2.80.0-1build1 [12.8 kB]
Get:18 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 session-migration amd64 0.3.9build1 [9034 B]
Get:19 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 gsettings-desktop-schemas all 46.1-0ubuntu1 [35.6 kB]
Get:20 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking amd64 2.80.0-1build1 [64.1 kB]
Get:21 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsoup-3.0-common all 3.4.4-5ubuntu0.11 [13.0 kB]
Get:22 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsoup-3.0-0 amd64 3.4.4-5ubuntu0.11 [292 kB]
Get:23 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libsnapd-glib-2-1 amd64 1.64-0ubuntu5 [107 kB]
Get:24 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpipewire-0.3-modules amd64 1.0.5-1ubuntu3.3 [815 kB]
Get:25 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 pipewire-bin amd64 1.0.5-1ubuntu3.3 [365 kB]
Get:26 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 pipewire amd64 1.0.5-1ubuntu3.3 [90.1 kB]
Get:27 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 pkexec amd64 124-2ubuntu1.24.04.4 [15.9 kB]
Get:28 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 grim amd64 1.4.0+ds-2build2 [16.0 kB]
Get:29 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libdisplay-info1 amd64 0.1.1-2build1 [77.3 kB]
Get:30 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libegl-mesa0 amd64 25.2.8-0ubuntu0.24.04.5 [117 kB]
Get:31 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwacom-common all 2.10.0-2 [63.4 kB]
Get:32 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwacom9 amd64 2.10.0-2 [23.9 kB]
Get:33 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libinput-bin amd64 1.25.0-1ubuntu3.7 [23.6 kB]
Get:34 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libmtdev1t64 amd64 1.1.6-1.1build1 [14.4 kB]
Get:35 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libinput10 amd64 1.25.0-1ubuntu3.7 [133 kB]
Get:36 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libliftoff0 amd64 0.4.1-1 [14.8 kB]
Get:37 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libseat1 amd64 0.8.0-1 [28.3 kB]
Get:38 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwayland-server0 amd64 1.22.0-2.1build1 [33.9 kB]
Get:39 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libegl1 amd64 1.7.0-1build1 [28.7 kB]
Get:40 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libgles2 amd64 1.7.0-1build1 [17.1 kB]
Get:41 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-composite0 amd64 1.15-1ubuntu2 [5304 B]
Get:42 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-ewmh2 amd64 0.4.1-1.1build3 [18.1 kB]
Get:43 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-icccm4 amd64 0.4.1-1.1build3 [10.8 kB]
Get:44 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-render-util0 amd64 0.3.9-1build4 [9608 B]
Get:45 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-res0 amd64 1.15-1ubuntu2 [6682 B]
Get:46 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-xinput0 amd64 1.15-1ubuntu2 [33.2 kB]
Get:47 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libwlroots12t64 amd64 0.17.1-2.1build1 [392 kB]
Get:48 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 swaybg amd64 1.2.0-2build2 [15.8 kB]
Get:49 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 sway amd64 1.9-1build2 [352 kB]
Get:50 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-base 0.1.0-75 [1068 MB]
Get:51 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-image 0.1.0-75 [73.9 MB]
Get:52 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-runtime 0.1.0-75 [11.6 MB]
Get:53 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-gapps 4.9.20260513-75 [124 MB]
Fetched 1284 MB in 36s (35.4 MB/s)
Selecting previously unselected package droidloom-base.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 217255 files and directories currently installed.)
Preparing to unpack .../00-droidloom-base_0.1.0-75_amd64.deb ...
Unpacking droidloom-base (0.1.0-75) ...
Selecting previously unselected package droidloom-image.
Preparing to unpack .../01-droidloom-image_0.1.0-75_amd64.deb ...
Unpacking droidloom-image (0.1.0-75) ...
Selecting previously unselected package libwebrtc-audio-processing1:amd64.
Preparing to unpack .../02-libwebrtc-audio-processing1_0.3.1-0ubuntu6_amd64.deb ...
Unpacking libwebrtc-audio-processing1:amd64 (0.3.1-0ubuntu6) ...
Selecting previously unselected package libspa-0.2-modules:amd64.
Preparing to unpack .../03-libspa-0.2-modules_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libspa-0.2-modules:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package libpipewire-0.3-0t64:amd64.
Preparing to unpack .../04-libpipewire-0.3-0t64_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libpipewire-0.3-0t64:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package libopus0:amd64.
Preparing to unpack .../05-libopus0_1.4-1build1_amd64.deb ...
Unpacking libopus0:amd64 (1.4-1build1) ...
Selecting previously unselected package libasyncns0:amd64.
Preparing to unpack .../06-libasyncns0_0.8-6build4_amd64.deb ...
Unpacking libasyncns0:amd64 (0.8-6build4) ...
Selecting previously unselected package libflac12t64:amd64.
Preparing to unpack .../07-libflac12t64_1.4.3+ds-2.1ubuntu2_amd64.deb ...
Unpacking libflac12t64:amd64 (1.4.3+ds-2.1ubuntu2) ...
Selecting previously unselected package libmp3lame0:amd64.
Preparing to unpack .../08-libmp3lame0_3.100-6build1_amd64.deb ...
Unpacking libmp3lame0:amd64 (3.100-6build1) ...
Selecting previously unselected package libmpg123-0t64:amd64.
Preparing to unpack .../09-libmpg123-0t64_1.32.5-1ubuntu1.1_amd64.deb ...
Unpacking libmpg123-0t64:amd64 (1.32.5-1ubuntu1.1) ...
Selecting previously unselected package libvorbisenc2:amd64.
Preparing to unpack .../10-libvorbisenc2_1.3.7-1build3_amd64.deb ...
Unpacking libvorbisenc2:amd64 (1.3.7-1build3) ...
Selecting previously unselected package libsndfile1:amd64.
Preparing to unpack .../11-libsndfile1_1.2.2-1ubuntu5.24.04.3_amd64.deb ...
Unpacking libsndfile1:amd64 (1.2.2-1ubuntu5.24.04.3) ...
Selecting previously unselected package libpulse0:amd64.
Preparing to unpack .../12-libpulse0_1%3a16.1+dfsg1-2ubuntu10.1_amd64.deb ...
Unpacking libpulse0:amd64 (1:16.1+dfsg1-2ubuntu10.1) ...
Selecting previously unselected package libspeexdsp1:amd64.
Preparing to unpack .../13-libspeexdsp1_1.2.1-1ubuntu3_amd64.deb ...
Unpacking libspeexdsp1:amd64 (1.2.1-1ubuntu3) ...
Selecting previously unselected package libroc0.3:amd64.
Preparing to unpack .../14-libroc0.3_0.3.0+dfsg-7ubuntu2_amd64.deb ...
Unpacking libroc0.3:amd64 (0.3.0+dfsg-7ubuntu2) ...
Selecting previously unselected package libproxy1v5:amd64.
Preparing to unpack .../15-libproxy1v5_0.5.4-4build1_amd64.deb ...
Unpacking libproxy1v5:amd64 (0.5.4-4build1) ...
Selecting previously unselected package glib-networking-common.
Preparing to unpack .../16-glib-networking-common_2.80.0-1build1_all.deb ...
Unpacking glib-networking-common (2.80.0-1build1) ...
Selecting previously unselected package glib-networking-services.
Preparing to unpack .../17-glib-networking-services_2.80.0-1build1_amd64.deb ...
Unpacking glib-networking-services (2.80.0-1build1) ...
Selecting previously unselected package session-migration.
Preparing to unpack .../18-session-migration_0.3.9build1_amd64.deb ...
Unpacking session-migration (0.3.9build1) ...
Selecting previously unselected package gsettings-desktop-schemas.
Preparing to unpack .../19-gsettings-desktop-schemas_46.1-0ubuntu1_all.deb ...
Unpacking gsettings-desktop-schemas (46.1-0ubuntu1) ...
Selecting previously unselected package glib-networking:amd64.
Preparing to unpack .../20-glib-networking_2.80.0-1build1_amd64.deb ...
Unpacking glib-networking:amd64 (2.80.0-1build1) ...
Selecting previously unselected package libsoup-3.0-common.
Preparing to unpack .../21-libsoup-3.0-common_3.4.4-5ubuntu0.11_all.deb ...
Unpacking libsoup-3.0-common (3.4.4-5ubuntu0.11) ...
Selecting previously unselected package libsoup-3.0-0:amd64.
Preparing to unpack .../22-libsoup-3.0-0_3.4.4-5ubuntu0.11_amd64.deb ...
Unpacking libsoup-3.0-0:amd64 (3.4.4-5ubuntu0.11) ...
Selecting previously unselected package libsnapd-glib-2-1:amd64.
Preparing to unpack .../23-libsnapd-glib-2-1_1.64-0ubuntu5_amd64.deb ...
Unpacking libsnapd-glib-2-1:amd64 (1.64-0ubuntu5) ...
Selecting previously unselected package libpipewire-0.3-modules:amd64.
Preparing to unpack .../24-libpipewire-0.3-modules_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libpipewire-0.3-modules:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pipewire-bin.
Preparing to unpack .../25-pipewire-bin_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking pipewire-bin (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pipewire:amd64.
Preparing to unpack .../26-pipewire_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking pipewire:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pkexec.
Preparing to unpack .../27-pkexec_124-2ubuntu1.24.04.4_amd64.deb ...
Unpacking pkexec (124-2ubuntu1.24.04.4) ...
Selecting previously unselected package droidloom-runtime.
Preparing to unpack .../28-droidloom-runtime_0.1.0-75_amd64.deb ...
Unpacking droidloom-runtime (0.1.0-75) ...
Selecting previously unselected package droidloom-gapps.
Preparing to unpack .../29-droidloom-gapps_4.9.20260513-75_amd64.deb ...
Unpacking droidloom-gapps (4.9.20260513-75) ...
Selecting previously unselected package grim.
Preparing to unpack .../30-grim_1.4.0+ds-2build2_amd64.deb ...
Unpacking grim (1.4.0+ds-2build2) ...
Selecting previously unselected package libdisplay-info1:amd64.
Preparing to unpack .../31-libdisplay-info1_0.1.1-2build1_amd64.deb ...
Unpacking libdisplay-info1:amd64 (0.1.1-2build1) ...
Selecting previously unselected package libegl-mesa0:amd64.
Preparing to unpack .../32-libegl-mesa0_25.2.8-0ubuntu0.24.04.5_amd64.deb ...
Unpacking libegl-mesa0:amd64 (25.2.8-0ubuntu0.24.04.5) ...
Selecting previously unselected package libwacom-common.
Preparing to unpack .../33-libwacom-common_2.10.0-2_all.deb ...
Unpacking libwacom-common (2.10.0-2) ...
Selecting previously unselected package libwacom9:amd64.
Preparing to unpack .../34-libwacom9_2.10.0-2_amd64.deb ...
Unpacking libwacom9:amd64 (2.10.0-2) ...
Selecting previously unselected package libinput-bin.
Preparing to unpack .../35-libinput-bin_1.25.0-1ubuntu3.7_amd64.deb ...
Unpacking libinput-bin (1.25.0-1ubuntu3.7) ...
Selecting previously unselected package libmtdev1t64:amd64.
Preparing to unpack .../36-libmtdev1t64_1.1.6-1.1build1_amd64.deb ...
Unpacking libmtdev1t64:amd64 (1.1.6-1.1build1) ...
Selecting previously unselected package libinput10:amd64.
Preparing to unpack .../37-libinput10_1.25.0-1ubuntu3.7_amd64.deb ...
Unpacking libinput10:amd64 (1.25.0-1ubuntu3.7) ...
Selecting previously unselected package libliftoff0:amd64.
Preparing to unpack .../38-libliftoff0_0.4.1-1_amd64.deb ...
Unpacking libliftoff0:amd64 (0.4.1-1) ...
Selecting previously unselected package libseat1:amd64.
Preparing to unpack .../39-libseat1_0.8.0-1_amd64.deb ...
Unpacking libseat1:amd64 (0.8.0-1) ...
Selecting previously unselected package libwayland-server0:amd64.
Preparing to unpack .../40-libwayland-server0_1.22.0-2.1build1_amd64.deb ...
Unpacking libwayland-server0:amd64 (1.22.0-2.1build1) ...
Selecting previously unselected package libegl1:amd64.
Preparing to unpack .../41-libegl1_1.7.0-1build1_amd64.deb ...
Unpacking libegl1:amd64 (1.7.0-1build1) ...
Selecting previously unselected package libgles2:amd64.
Preparing to unpack .../42-libgles2_1.7.0-1build1_amd64.deb ...
Unpacking libgles2:amd64 (1.7.0-1build1) ...
Selecting previously unselected package libxcb-composite0:amd64.
Preparing to unpack .../43-libxcb-composite0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-composite0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libxcb-ewmh2:amd64.
Preparing to unpack .../44-libxcb-ewmh2_0.4.1-1.1build3_amd64.deb ...
Unpacking libxcb-ewmh2:amd64 (0.4.1-1.1build3) ...
Selecting previously unselected package libxcb-icccm4:amd64.
Preparing to unpack .../45-libxcb-icccm4_0.4.1-1.1build3_amd64.deb ...
Unpacking libxcb-icccm4:amd64 (0.4.1-1.1build3) ...
Selecting previously unselected package libxcb-render-util0:amd64.
Preparing to unpack .../46-libxcb-render-util0_0.3.9-1build4_amd64.deb ...
Unpacking libxcb-render-util0:amd64 (0.3.9-1build4) ...
Selecting previously unselected package libxcb-res0:amd64.
Preparing to unpack .../47-libxcb-res0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-res0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libxcb-xinput0:amd64.
Preparing to unpack .../48-libxcb-xinput0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-xinput0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libwlroots12t64:amd64.
Preparing to unpack .../49-libwlroots12t64_0.17.1-2.1build1_amd64.deb ...
Unpacking libwlroots12t64:amd64 (0.17.1-2.1build1) ...
Selecting previously unselected package swaybg.
Preparing to unpack .../50-swaybg_1.2.0-2build2_amd64.deb ...
Unpacking swaybg (1.2.0-2build2) ...
Selecting previously unselected package sway.
Preparing to unpack .../51-sway_1.9-1build2_amd64.deb ...
Unpacking sway (1.9-1build2) ...
Setting up libliftoff0:amd64 (0.4.1-1) ...
Setting up libwayland-server0:amd64 (1.22.0-2.1build1) ...
Setting up libxcb-res0:amd64 (1.15-1ubuntu2) ...
Setting up session-migration (0.3.9build1) ...
Created symlink /etc/systemd/user/graphical-session-pre.target.wants/session-migration.service → /usr/lib/systemd/user/session-migration.service.
Setting up libproxy1v5:amd64 (0.5.4-4build1) ...
Setting up libdisplay-info1:amd64 (0.1.1-2build1) ...
Setting up libxcb-xinput0:amd64 (1.15-1ubuntu2) ...
Setting up libwebrtc-audio-processing1:amd64 (0.3.1-0ubuntu6) ...
Setting up pkexec (124-2ubuntu1.24.04.4) ...
Setting up libxcb-render-util0:amd64 (0.3.9-1build4) ...
Setting up libxcb-icccm4:amd64 (0.4.1-1.1build3) ...
Setting up libsoup-3.0-common (3.4.4-5ubuntu0.11) ...
Setting up libmpg123-0t64:amd64 (1.32.5-1ubuntu1.1) ...
Setting up libegl-mesa0:amd64 (25.2.8-0ubuntu0.24.04.5) ...
Setting up libgles2:amd64 (1.7.0-1build1) ...
Setting up libspa-0.2-modules:amd64 (1.0.5-1ubuntu3.3) ...
Setting up libopus0:amd64 (1.4-1build1) ...
Setting up swaybg (1.2.0-2build2) ...
Setting up droidloom-base (0.1.0-75) ...
Setting up libxcb-composite0:amd64 (1.15-1ubuntu2) ...
Setting up libmtdev1t64:amd64 (1.1.6-1.1build1) ...
Setting up libasyncns0:amd64 (0.8-6build4) ...
Setting up droidloom-image (0.1.0-75) ...
Setting up libspeexdsp1:amd64 (1.2.1-1ubuntu3) ...
Setting up libegl1:amd64 (1.7.0-1build1) ...
Setting up grim (1.4.0+ds-2build2) ...
Setting up libxcb-ewmh2:amd64 (0.4.1-1.1build3) ...
Setting up libflac12t64:amd64 (1.4.3+ds-2.1ubuntu2) ...
Setting up libseat1:amd64 (0.8.0-1) ...
Setting up glib-networking-common (2.80.0-1build1) ...
Setting up libpipewire-0.3-0t64:amd64 (1.0.5-1ubuntu3.3) ...
Setting up libmp3lame0:amd64 (3.100-6build1) ...
Setting up libvorbisenc2:amd64 (1.3.7-1build3) ...
Setting up libwacom-common (2.10.0-2) ...
Setting up gsettings-desktop-schemas (46.1-0ubuntu1) ...
Setting up glib-networking-services (2.80.0-1build1) ...
Setting up libwacom9:amd64 (2.10.0-2) ...
Setting up libroc0.3:amd64 (0.3.0+dfsg-7ubuntu2) ...
Setting up libinput-bin (1.25.0-1ubuntu3.7) ...
Setting up libsndfile1:amd64 (1.2.2-1ubuntu5.24.04.3) ...
Setting up libinput10:amd64 (1.25.0-1ubuntu3.7) ...
Setting up libpulse0:amd64 (1:16.1+dfsg1-2ubuntu10.1) ...
Setting up libwlroots12t64:amd64 (0.17.1-2.1build1) ...
Setting up sway (1.9-1build2) ...
Processing triggers for man-db (2.12.0-4build2) ...
Not building database; man-db/auto-update is not 'true'.
Processing triggers for libglib2.0-0t64:amd64 (2.80.0-6ubuntu3.10) ...
Processing triggers for udev (255.4-1ubuntu8.19) ...
Setting up glib-networking:amd64 (2.80.0-1build1) ...
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...
Setting up libsoup-3.0-0:amd64 (3.4.4-5ubuntu0.11) ...
Setting up libsnapd-glib-2-1:amd64 (1.64-0ubuntu5) ...
Setting up libpipewire-0.3-modules:amd64 (1.0.5-1ubuntu3.3) ...
Setting up pipewire-bin (1.0.5-1ubuntu3.3) ...
Setting up pipewire:amd64 (1.0.5-1ubuntu3.3) ...
Created symlink /etc/systemd/user/default.target.wants/filter-chain.service → /usr/lib/systemd/user/filter-chain.service.
Created symlink /etc/systemd/user/sockets.target.wants/pipewire.socket → /usr/lib/systemd/user/pipewire.socket.
Created symlink /etc/systemd/user/default.target.wants/pipewire.service → /usr/lib/systemd/user/pipewire.service.
Setting up droidloom-runtime (0.1.0-75) ...
Droidloom is installed and stopped. Run droidloomctl start as your desktop user.
First start may request administrator authentication to create /etc/droidloom configuration, the service authorization rule, and Android data files under /var/lib/droidloom. Builds and subsequent starts do not need sudo.
Setting up droidloom-gapps (4.9.20260513-75) ...
Droidloom is installed and stopped. Run droidloomctl start as your desktop user.
First start may request administrator authentication to create /etc/droidloom configuration, the service authorization rule, and Android data files under /var/lib/droidloom. Builds and subsequent starts do not need sudo.
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...

Running kernel seems to be up-to-date.

No services need to be restarted.

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
==> run (<=120s): droidloomctl --version
droidloomctl 0.1.0
==> run (<=60s): systemctl --user status --no-pager -n 5
● runnervmdxvd2
    State: running
    Units: 177 loaded (incl. loaded aliases)
     Jobs: 0 queued
   Failed: 0 units
    Since: Thu 2026-12-31 09:00:35 UTC; 4min 18s ago
  systemd: 255.4-1ubuntu8.19
   CGroup: /user.slice/user-1001.slice/user@1001.service
           ├─init.scope
           │ ├─ 993 /usr/lib/systemd/systemd --user
           │ └─1008 "(sd-pam)"
           └─session.slice
             └─dbus.service
               └─3816 /usr/bin/dbus-daemon --session --address=systemd: --nofork --nopidfile --systemd-activation --syslog-only
sway socket: /run/user/1001/wayland-1
==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state
Droidloom package setup failed: Droidloom needs an AMD, Intel, NVIDIA, Qualcomm Adreno or Arm Mali GPU: no GPU matches auto; found: none. Configuration was not changed.
DROIDLOOM_RESULT: ENV_BLOCKED (==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state)
==> run (<=120s): droidloomctl stop
Waiting for Droidloom services to stop (up to 160 seconds)...
Droidloom is stopped
==> starting attempt 2 (Redroid)...
==> --- attempt 2: Redroid (Android in Docker) ---
modprobe: FATAL: Module ashmem_linux not found in directory /lib/modules/7.0.0-1020-azure
==> run (<=900s): docker pull redroid/redroid:12.0.0_64only-latest
12.0.0_64only-latest: Pulling from redroid/redroid
5c0109100969: Pulling fs layer
5c0109100969: Verifying Checksum
5c0109100969: Download complete
5c0109100969: Pull complete
Digest: sha256:a6c464bbedcf1dcb67dbf91f329fbb19bee5b50631f0ca6bda6ed7c41b0e64e2
Status: Downloaded newer image for redroid/redroid:12.0.0_64only-latest
docker.io/redroid/redroid:12.0.0_64only-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data:/data redroid/redroid:12.0.0_64only-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
87366db4b06342542961099f82a0e51d962153fd4e4662cbf1097eccf5a1e7db
* daemon not running; starting now at tcp:5037
* daemon started successfully
connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid boot_completed=1 after 50s
==> redroid props (detection evidence):
prop ro.kernel.qemu=
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,arm64-v8a
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.build.fingerprint=redroid/redroid_x86_64_only/redroid_x86_64_only:12/SP1A.210812.016.C2/eng.frank.20240527.145941:userdebug/test-keys
prop ro.product.model=redroid12_x86_64_only
uname_m=x86_64
==> run (<=600s): adb -s 127.0.0.1:5555 install-multiple -r game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
adb: failed to finalize session
Failure [INSTALL_FAILED_NO_MATCHING_ABIS: Failed to extract native libraries, res=-113]
REDROID_RESULT: ENV_BLOCKED (==> run (<=600s): adb -s 127.0.0.1:5555 install-multiple -r game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk)
OVERALL: FAILED
==> done. DROIDLOOM=[ENV_BLOCKED (==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state)] REDROID=[ENV_BLOCKED (==> run (<=600s): adb -s 127.0.0.1:5555 install-multiple -r game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk)] OVERALL=FAILED

---
## Run 52936651510 — 2026-12-31T09:13:05Z — sha f32e99f
DROIDLOOM_REDROID_TEST v2 host_date=2026-12-31T09:09:27Z runner_kernel=7.0.0-1020-azure arch=x86_64
==> --- environment ---
df: /dev/root       145G   42G  103G  29% /
mem: Mem:            15Gi       882Mi        11Gi        44Mi       3.1Gi        14Gi
dri: card1 
binderfs_dir: ls: cannot access '/sys/fs/binderfs': No such file or directory 
kernel_config_binder: CONFIG_ANDROID_BINDERFS=m 
user_session: running runtime_dir=/run/user/1001
game dir listing: game-apks-arm64/com.supercell.brawlstars@arm64-v8a.xapk 
unpacked bundle game-apks-arm64/com.supercell.brawlstars@arm64-v8a.xapk -> game-apks-unpacked/config.ja.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/install_time_asset_pack.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.in.apk 
game apks: game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk 
==> run (<=600s): sudo apt-get update -y
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Get:6 https://packages.microsoft.com/ubuntu/24.04/prod noble InRelease [3600 B]
Hit:2 http://azure.archive.ubuntu.com/ubuntu noble InRelease
Get:3 http://azure.archive.ubuntu.com/ubuntu noble-updates InRelease [126 kB]
Get:4 http://azure.archive.ubuntu.com/ubuntu noble-backports InRelease [126 kB]
Get:5 http://azure.archive.ubuntu.com/ubuntu noble-security InRelease [126 kB]
Get:7 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 Packages [1597 kB]
Get:15 https://packages.microsoft.com/ubuntu/24.04/prod noble/main arm64 Packages [962 kB]
Get:8 http://azure.archive.ubuntu.com/ubuntu noble-updates/main Translation-en [336 kB]
Get:18 https://packages.microsoft.com/ubuntu/24.04/prod noble/main armhf Packages [12.7 kB]
Get:9 http://azure.archive.ubuntu.com/ubuntu noble-updates/universe amd64 Packages [1762 kB]
Get:27 https://packages.microsoft.com/ubuntu/24.04/prod noble/main amd64 Packages [1040 kB]
Get:10 http://azure.archive.ubuntu.com/ubuntu noble-updates/universe Translation-en [366 kB]
Get:11 http://azure.archive.ubuntu.com/ubuntu noble-updates/restricted amd64 Packages [2153 kB]
Get:12 http://azure.archive.ubuntu.com/ubuntu noble-updates/restricted Translation-en [488 kB]
Get:13 http://azure.archive.ubuntu.com/ubuntu noble-updates/multiverse amd64 Packages [50.9 kB]
Get:14 http://azure.archive.ubuntu.com/ubuntu noble-updates/multiverse Translation-en [15.2 kB]
Get:16 http://azure.archive.ubuntu.com/ubuntu noble-backports/main amd64 Packages [64.9 kB]
Get:17 http://azure.archive.ubuntu.com/ubuntu noble-backports/universe amd64 Packages [34.8 kB]
Get:19 http://azure.archive.ubuntu.com/ubuntu noble-security/main amd64 Packages [1349 kB]
Get:20 http://azure.archive.ubuntu.com/ubuntu noble-security/main Translation-en [265 kB]
Get:21 http://azure.archive.ubuntu.com/ubuntu noble-security/universe amd64 Packages [1300 kB]
Get:22 http://azure.archive.ubuntu.com/ubuntu noble-security/universe Translation-en [278 kB]
Get:23 http://azure.archive.ubuntu.com/ubuntu noble-security/restricted amd64 Packages [2043 kB]
Get:24 http://azure.archive.ubuntu.com/ubuntu noble-security/restricted Translation-en [467 kB]
Get:25 http://azure.archive.ubuntu.com/ubuntu noble-security/multiverse amd64 Packages [46.0 kB]
Get:26 http://azure.archive.ubuntu.com/ubuntu noble-security/multiverse Translation-en [13.3 kB]
Fetched 15.0 MB in 2s (10000 kB/s)
Reading package lists...
==> run (<=300s): sudo DEBIAN_FRONTEND=noninteractive apt-get install -y adb
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  android-libbase android-libboringssl android-libcutils android-liblog
  android-libziparchive android-sdk-platform-tools-common libprotobuf32t64
The following NEW packages will be installed:
  adb android-libbase android-libboringssl android-libcutils android-liblog
  android-libziparchive android-sdk-platform-tools-common libprotobuf32t64
0 upgraded, 8 newly installed, 0 to remove and 257 not upgraded.
Need to get 2147 kB of archives.
After this operation, 6731 kB of additional disk space will be used.
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Get:2 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-liblog amd64 1:34.0.4-1build3 [35.8 kB]
Get:3 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libbase amd64 1:34.0.4-1build3 [99.0 kB]
Get:4 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libboringssl amd64 14.0.0+r11-4build1 [729 kB]
Get:5 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libcutils amd64 1:34.0.4-1build3 [35.7 kB]
Get:6 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libziparchive amd64 1:34.0.4-1build3 [40.7 kB]
Get:7 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libprotobuf32t64 amd64 3.21.12-8.2ubuntu0.4 [923 kB]
Get:8 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 adb amd64 1:34.0.4-1build3 [278 kB]
Get:9 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-sdk-platform-tools-common all 28.0.2+9 [6402 B]
Fetched 2147 kB in 0s (27.4 MB/s)
Selecting previously unselected package android-liblog:amd64.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 217194 files and directories currently installed.)
Preparing to unpack .../0-android-liblog_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-liblog:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libbase:amd64.
Preparing to unpack .../1-android-libbase_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libbase:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libboringssl:amd64.
Preparing to unpack .../2-android-libboringssl_14.0.0+r11-4build1_amd64.deb ...
Unpacking android-libboringssl:amd64 (14.0.0+r11-4build1) ...
Selecting previously unselected package android-libcutils:amd64.
Preparing to unpack .../3-android-libcutils_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libcutils:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libziparchive:amd64.
Preparing to unpack .../4-android-libziparchive_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libziparchive:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package libprotobuf32t64:amd64.
Preparing to unpack .../5-libprotobuf32t64_3.21.12-8.2ubuntu0.4_amd64.deb ...
Unpacking libprotobuf32t64:amd64 (3.21.12-8.2ubuntu0.4) ...
Selecting previously unselected package adb.
Preparing to unpack .../6-adb_1%3a34.0.4-1build3_amd64.deb ...
Unpacking adb (1:34.0.4-1build3) ...
Selecting previously unselected package android-sdk-platform-tools-common.
Preparing to unpack .../7-android-sdk-platform-tools-common_28.0.2+9_all.deb ...
Unpacking android-sdk-platform-tools-common (28.0.2+9) ...
Setting up libprotobuf32t64:amd64 (3.21.12-8.2ubuntu0.4) ...
Setting up android-sdk-platform-tools-common (28.0.2+9) ...
Setting up android-liblog:amd64 (1:34.0.4-1build3) ...
Setting up android-libboringssl:amd64 (14.0.0+r11-4build1) ...
Setting up android-libbase:amd64 (1:34.0.4-1build3) ...
Setting up android-libziparchive:amd64 (1:34.0.4-1build3) ...
Setting up android-libcutils:amd64 (1:34.0.4-1build3) ...
Setting up adb (1:34.0.4-1build3) ...
Processing triggers for man-db (2.12.0-4build2) ...
Not building database; man-db/auto-update is not 'true'.
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...

Running kernel seems to be up-to-date.

No services need to be restarted.

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
adb: /usr/bin/adb Android Debug Bridge version 1.0.41
mount: /dev/binderfs: unknown filesystem type 'binderfs'.
       dmesg(1) may have more information after failed mount system call.
binderfs after mount: ls: cannot access '/sys/fs/binderfs': No such file or directory  dev: 
==> starting attempt 1 (Droidloom)...
==> --- attempt 1: Droidloom ---
modprobe: FATAL: Module ashmem_linux not found in directory /lib/modules/7.0.0-1020-azure
after vkms modprobe dri: card0 card1 
==> run (<=120s): curl -fsSL -o /tmp/denial-repo-key.asc https://denialwm.github.io/denial/denial-repo-key.asc
==> run (<=60s): gpg --show-keys --with-fingerprint /tmp/denial-repo-key.asc
gpg: directory '/home/runner/.gnupg' created
gpg: keybox '/home/runner/.gnupg/pubring.kbx' created
pub   ed25519 2026-07-25 [C] [expires: 2031-07-24]
      AE41 08FA 5E91 E26B E0EE  331E 0F5B 3AD1 6E02 3091
uid                      Doctor Logix (Denial Repository Signing) <doctor.logix@gmail.com>
sub   ed25519 2026-07-25 [S] [expires: 2027-07-25]

==> run (<=300s): sudo apt-get update -y
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Hit:2 http://azure.archive.ubuntu.com/ubuntu noble InRelease
Hit:3 http://azure.archive.ubuntu.com/ubuntu noble-updates InRelease
Hit:4 http://azure.archive.ubuntu.com/ubuntu noble-backports InRelease
Hit:6 https://packages.microsoft.com/ubuntu/24.04/prod noble InRelease
Hit:5 http://azure.archive.ubuntu.com/ubuntu noble-security InRelease
Get:7 https://github.com/denialwm/droidloom/releases/download/packages ./ InRelease [531 B]
Get:8 https://github.com/denialwm/droidloom/releases/download/packages ./ Packages [2584 B]
Fetched 3115 B in 1s (5643 B/s)
Reading package lists...
==> run (<=1200s): sudo env DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends droidloom-runtime droidloom-image droidloom-gapps sway grim adb
Reading package lists...
Building dependency tree...
Reading state information...
adb is already the newest version (1:34.0.4-1build3).
The following additional packages will be installed:
  droidloom-base glib-networking glib-networking-common
  glib-networking-services gsettings-desktop-schemas libasyncns0
  libdisplay-info1 libegl-mesa0 libegl1 libflac12t64 libgles2 libinput-bin
  libinput10 libliftoff0 libmp3lame0 libmpg123-0t64 libmtdev1t64 libopus0
  libpipewire-0.3-0t64 libpipewire-0.3-modules libproxy1v5 libpulse0 libroc0.3
  libseat1 libsnapd-glib-2-1 libsndfile1 libsoup-3.0-0 libsoup-3.0-common
  libspa-0.2-modules libspeexdsp1 libvorbisenc2 libwacom-common libwacom9
  libwayland-server0 libwebrtc-audio-processing1 libwlroots12t64
  libxcb-composite0 libxcb-ewmh2 libxcb-icccm4 libxcb-render-util0 libxcb-res0
  libxcb-xinput0 pipewire pipewire-bin pkexec session-migration swaybg
Suggested packages:
  opus-tools pulseaudio libwacom-bin swayidle swaylock xdg-desktop-portal-wlr
  xdg-desktop-portal-gtk
Recommended packages:
  wireplumber mesa-vulkan-drivers libpipewire-0.3-common rtkit wmenu
  sway-backgrounds foot
The following NEW packages will be installed:
  droidloom-base droidloom-gapps droidloom-image droidloom-runtime
  glib-networking glib-networking-common glib-networking-services grim
  gsettings-desktop-schemas libasyncns0 libdisplay-info1 libegl-mesa0 libegl1
  libflac12t64 libgles2 libinput-bin libinput10 libliftoff0 libmp3lame0
  libmpg123-0t64 libmtdev1t64 libopus0 libpipewire-0.3-0t64
  libpipewire-0.3-modules libproxy1v5 libpulse0 libroc0.3 libseat1
  libsnapd-glib-2-1 libsndfile1 libsoup-3.0-0 libsoup-3.0-common
  libspa-0.2-modules libspeexdsp1 libvorbisenc2 libwacom-common libwacom9
  libwayland-server0 libwebrtc-audio-processing1 libwlroots12t64
  libxcb-composite0 libxcb-ewmh2 libxcb-icccm4 libxcb-render-util0 libxcb-res0
  libxcb-xinput0 pipewire pipewire-bin pkexec session-migration sway swaybg
0 upgraded, 52 newly installed, 0 to remove and 257 not upgraded.
Need to get 1284 MB of archives.
After this operation, 1811 MB of additional disk space will be used.
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Get:2 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwebrtc-audio-processing1 amd64 0.3.1-0ubuntu6 [290 kB]
Get:3 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libspa-0.2-modules amd64 1.0.5-1ubuntu3.3 [628 kB]
Get:4 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpipewire-0.3-0t64 amd64 1.0.5-1ubuntu3.3 [252 kB]
Get:5 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libopus0 amd64 1.4-1build1 [208 kB]
Get:6 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libasyncns0 amd64 0.8-6build4 [11.3 kB]
Get:7 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libflac12t64 amd64 1.4.3+ds-2.1ubuntu2 [197 kB]
Get:8 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libmp3lame0 amd64 3.100-6build1 [142 kB]
Get:9 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libmpg123-0t64 amd64 1.32.5-1ubuntu1.1 [169 kB]
Get:10 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libvorbisenc2 amd64 1.3.7-1build3 [80.8 kB]
Get:11 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsndfile1 amd64 1.2.2-1ubuntu5.24.04.3 [210 kB]
Get:12 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpulse0 amd64 1:16.1+dfsg1-2ubuntu10.1 [292 kB]
Get:13 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libspeexdsp1 amd64 1.2.1-1ubuntu3 [43.1 kB]
Get:14 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libroc0.3 amd64 0.3.0+dfsg-7ubuntu2 [247 kB]
Get:15 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libproxy1v5 amd64 0.5.4-4build1 [26.5 kB]
Get:16 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking-common all 2.80.0-1build1 [6702 B]
Get:17 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking-services amd64 2.80.0-1build1 [12.8 kB]
Get:18 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 session-migration amd64 0.3.9build1 [9034 B]
Get:19 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 gsettings-desktop-schemas all 46.1-0ubuntu1 [35.6 kB]
Get:20 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking amd64 2.80.0-1build1 [64.1 kB]
Get:21 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsoup-3.0-common all 3.4.4-5ubuntu0.11 [13.0 kB]
Get:22 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsoup-3.0-0 amd64 3.4.4-5ubuntu0.11 [292 kB]
Get:23 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libsnapd-glib-2-1 amd64 1.64-0ubuntu5 [107 kB]
Get:24 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpipewire-0.3-modules amd64 1.0.5-1ubuntu3.3 [815 kB]
Get:25 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 pipewire-bin amd64 1.0.5-1ubuntu3.3 [365 kB]
Get:26 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 pipewire amd64 1.0.5-1ubuntu3.3 [90.1 kB]
Get:27 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 pkexec amd64 124-2ubuntu1.24.04.4 [15.9 kB]
Get:28 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 grim amd64 1.4.0+ds-2build2 [16.0 kB]
Get:29 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libdisplay-info1 amd64 0.1.1-2build1 [77.3 kB]
Get:30 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libegl-mesa0 amd64 25.2.8-0ubuntu0.24.04.5 [117 kB]
Get:31 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwacom-common all 2.10.0-2 [63.4 kB]
Get:32 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwacom9 amd64 2.10.0-2 [23.9 kB]
Get:33 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libinput-bin amd64 1.25.0-1ubuntu3.7 [23.6 kB]
Get:34 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libmtdev1t64 amd64 1.1.6-1.1build1 [14.4 kB]
Get:35 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libinput10 amd64 1.25.0-1ubuntu3.7 [133 kB]
Get:36 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libliftoff0 amd64 0.4.1-1 [14.8 kB]
Get:37 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libseat1 amd64 0.8.0-1 [28.3 kB]
Get:38 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwayland-server0 amd64 1.22.0-2.1build1 [33.9 kB]
Get:39 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libegl1 amd64 1.7.0-1build1 [28.7 kB]
Get:40 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libgles2 amd64 1.7.0-1build1 [17.1 kB]
Get:41 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-composite0 amd64 1.15-1ubuntu2 [5304 B]
Get:42 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-ewmh2 amd64 0.4.1-1.1build3 [18.1 kB]
Get:43 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-icccm4 amd64 0.4.1-1.1build3 [10.8 kB]
Get:44 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-render-util0 amd64 0.3.9-1build4 [9608 B]
Get:45 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-res0 amd64 1.15-1ubuntu2 [6682 B]
Get:46 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-xinput0 amd64 1.15-1ubuntu2 [33.2 kB]
Get:47 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libwlroots12t64 amd64 0.17.1-2.1build1 [392 kB]
Get:48 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 swaybg amd64 1.2.0-2build2 [15.8 kB]
Get:49 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 sway amd64 1.9-1build2 [352 kB]
Get:50 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-base 0.1.0-75 [1068 MB]
Get:51 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-image 0.1.0-75 [73.9 MB]
Get:52 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-runtime 0.1.0-75 [11.6 MB]
Get:53 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-gapps 4.9.20260513-75 [124 MB]
Fetched 1284 MB in 10s (126 MB/s)
Selecting previously unselected package droidloom-base.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 217255 files and directories currently installed.)
Preparing to unpack .../00-droidloom-base_0.1.0-75_amd64.deb ...
Unpacking droidloom-base (0.1.0-75) ...
Selecting previously unselected package droidloom-image.
Preparing to unpack .../01-droidloom-image_0.1.0-75_amd64.deb ...
Unpacking droidloom-image (0.1.0-75) ...
Selecting previously unselected package libwebrtc-audio-processing1:amd64.
Preparing to unpack .../02-libwebrtc-audio-processing1_0.3.1-0ubuntu6_amd64.deb ...
Unpacking libwebrtc-audio-processing1:amd64 (0.3.1-0ubuntu6) ...
Selecting previously unselected package libspa-0.2-modules:amd64.
Preparing to unpack .../03-libspa-0.2-modules_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libspa-0.2-modules:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package libpipewire-0.3-0t64:amd64.
Preparing to unpack .../04-libpipewire-0.3-0t64_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libpipewire-0.3-0t64:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package libopus0:amd64.
Preparing to unpack .../05-libopus0_1.4-1build1_amd64.deb ...
Unpacking libopus0:amd64 (1.4-1build1) ...
Selecting previously unselected package libasyncns0:amd64.
Preparing to unpack .../06-libasyncns0_0.8-6build4_amd64.deb ...
Unpacking libasyncns0:amd64 (0.8-6build4) ...
Selecting previously unselected package libflac12t64:amd64.
Preparing to unpack .../07-libflac12t64_1.4.3+ds-2.1ubuntu2_amd64.deb ...
Unpacking libflac12t64:amd64 (1.4.3+ds-2.1ubuntu2) ...
Selecting previously unselected package libmp3lame0:amd64.
Preparing to unpack .../08-libmp3lame0_3.100-6build1_amd64.deb ...
Unpacking libmp3lame0:amd64 (3.100-6build1) ...
Selecting previously unselected package libmpg123-0t64:amd64.
Preparing to unpack .../09-libmpg123-0t64_1.32.5-1ubuntu1.1_amd64.deb ...
Unpacking libmpg123-0t64:amd64 (1.32.5-1ubuntu1.1) ...
Selecting previously unselected package libvorbisenc2:amd64.
Preparing to unpack .../10-libvorbisenc2_1.3.7-1build3_amd64.deb ...
Unpacking libvorbisenc2:amd64 (1.3.7-1build3) ...
Selecting previously unselected package libsndfile1:amd64.
Preparing to unpack .../11-libsndfile1_1.2.2-1ubuntu5.24.04.3_amd64.deb ...
Unpacking libsndfile1:amd64 (1.2.2-1ubuntu5.24.04.3) ...
Selecting previously unselected package libpulse0:amd64.
Preparing to unpack .../12-libpulse0_1%3a16.1+dfsg1-2ubuntu10.1_amd64.deb ...
Unpacking libpulse0:amd64 (1:16.1+dfsg1-2ubuntu10.1) ...
Selecting previously unselected package libspeexdsp1:amd64.
Preparing to unpack .../13-libspeexdsp1_1.2.1-1ubuntu3_amd64.deb ...
Unpacking libspeexdsp1:amd64 (1.2.1-1ubuntu3) ...
Selecting previously unselected package libroc0.3:amd64.
Preparing to unpack .../14-libroc0.3_0.3.0+dfsg-7ubuntu2_amd64.deb ...
Unpacking libroc0.3:amd64 (0.3.0+dfsg-7ubuntu2) ...
Selecting previously unselected package libproxy1v5:amd64.
Preparing to unpack .../15-libproxy1v5_0.5.4-4build1_amd64.deb ...
Unpacking libproxy1v5:amd64 (0.5.4-4build1) ...
Selecting previously unselected package glib-networking-common.
Preparing to unpack .../16-glib-networking-common_2.80.0-1build1_all.deb ...
Unpacking glib-networking-common (2.80.0-1build1) ...
Selecting previously unselected package glib-networking-services.
Preparing to unpack .../17-glib-networking-services_2.80.0-1build1_amd64.deb ...
Unpacking glib-networking-services (2.80.0-1build1) ...
Selecting previously unselected package session-migration.
Preparing to unpack .../18-session-migration_0.3.9build1_amd64.deb ...
Unpacking session-migration (0.3.9build1) ...
Selecting previously unselected package gsettings-desktop-schemas.
Preparing to unpack .../19-gsettings-desktop-schemas_46.1-0ubuntu1_all.deb ...
Unpacking gsettings-desktop-schemas (46.1-0ubuntu1) ...
Selecting previously unselected package glib-networking:amd64.
Preparing to unpack .../20-glib-networking_2.80.0-1build1_amd64.deb ...
Unpacking glib-networking:amd64 (2.80.0-1build1) ...
Selecting previously unselected package libsoup-3.0-common.
Preparing to unpack .../21-libsoup-3.0-common_3.4.4-5ubuntu0.11_all.deb ...
Unpacking libsoup-3.0-common (3.4.4-5ubuntu0.11) ...
Selecting previously unselected package libsoup-3.0-0:amd64.
Preparing to unpack .../22-libsoup-3.0-0_3.4.4-5ubuntu0.11_amd64.deb ...
Unpacking libsoup-3.0-0:amd64 (3.4.4-5ubuntu0.11) ...
Selecting previously unselected package libsnapd-glib-2-1:amd64.
Preparing to unpack .../23-libsnapd-glib-2-1_1.64-0ubuntu5_amd64.deb ...
Unpacking libsnapd-glib-2-1:amd64 (1.64-0ubuntu5) ...
Selecting previously unselected package libpipewire-0.3-modules:amd64.
Preparing to unpack .../24-libpipewire-0.3-modules_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libpipewire-0.3-modules:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pipewire-bin.
Preparing to unpack .../25-pipewire-bin_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking pipewire-bin (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pipewire:amd64.
Preparing to unpack .../26-pipewire_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking pipewire:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pkexec.
Preparing to unpack .../27-pkexec_124-2ubuntu1.24.04.4_amd64.deb ...
Unpacking pkexec (124-2ubuntu1.24.04.4) ...
Selecting previously unselected package droidloom-runtime.
Preparing to unpack .../28-droidloom-runtime_0.1.0-75_amd64.deb ...
Unpacking droidloom-runtime (0.1.0-75) ...
Selecting previously unselected package droidloom-gapps.
Preparing to unpack .../29-droidloom-gapps_4.9.20260513-75_amd64.deb ...
Unpacking droidloom-gapps (4.9.20260513-75) ...
Selecting previously unselected package grim.
Preparing to unpack .../30-grim_1.4.0+ds-2build2_amd64.deb ...
Unpacking grim (1.4.0+ds-2build2) ...
Selecting previously unselected package libdisplay-info1:amd64.
Preparing to unpack .../31-libdisplay-info1_0.1.1-2build1_amd64.deb ...
Unpacking libdisplay-info1:amd64 (0.1.1-2build1) ...
Selecting previously unselected package libegl-mesa0:amd64.
Preparing to unpack .../32-libegl-mesa0_25.2.8-0ubuntu0.24.04.5_amd64.deb ...
Unpacking libegl-mesa0:amd64 (25.2.8-0ubuntu0.24.04.5) ...
Selecting previously unselected package libwacom-common.
Preparing to unpack .../33-libwacom-common_2.10.0-2_all.deb ...
Unpacking libwacom-common (2.10.0-2) ...
Selecting previously unselected package libwacom9:amd64.
Preparing to unpack .../34-libwacom9_2.10.0-2_amd64.deb ...
Unpacking libwacom9:amd64 (2.10.0-2) ...
Selecting previously unselected package libinput-bin.
Preparing to unpack .../35-libinput-bin_1.25.0-1ubuntu3.7_amd64.deb ...
Unpacking libinput-bin (1.25.0-1ubuntu3.7) ...
Selecting previously unselected package libmtdev1t64:amd64.
Preparing to unpack .../36-libmtdev1t64_1.1.6-1.1build1_amd64.deb ...
Unpacking libmtdev1t64:amd64 (1.1.6-1.1build1) ...
Selecting previously unselected package libinput10:amd64.
Preparing to unpack .../37-libinput10_1.25.0-1ubuntu3.7_amd64.deb ...
Unpacking libinput10:amd64 (1.25.0-1ubuntu3.7) ...
Selecting previously unselected package libliftoff0:amd64.
Preparing to unpack .../38-libliftoff0_0.4.1-1_amd64.deb ...
Unpacking libliftoff0:amd64 (0.4.1-1) ...
Selecting previously unselected package libseat1:amd64.
Preparing to unpack .../39-libseat1_0.8.0-1_amd64.deb ...
Unpacking libseat1:amd64 (0.8.0-1) ...
Selecting previously unselected package libwayland-server0:amd64.
Preparing to unpack .../40-libwayland-server0_1.22.0-2.1build1_amd64.deb ...
Unpacking libwayland-server0:amd64 (1.22.0-2.1build1) ...
Selecting previously unselected package libegl1:amd64.
Preparing to unpack .../41-libegl1_1.7.0-1build1_amd64.deb ...
Unpacking libegl1:amd64 (1.7.0-1build1) ...
Selecting previously unselected package libgles2:amd64.
Preparing to unpack .../42-libgles2_1.7.0-1build1_amd64.deb ...
Unpacking libgles2:amd64 (1.7.0-1build1) ...
Selecting previously unselected package libxcb-composite0:amd64.
Preparing to unpack .../43-libxcb-composite0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-composite0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libxcb-ewmh2:amd64.
Preparing to unpack .../44-libxcb-ewmh2_0.4.1-1.1build3_amd64.deb ...
Unpacking libxcb-ewmh2:amd64 (0.4.1-1.1build3) ...
Selecting previously unselected package libxcb-icccm4:amd64.
Preparing to unpack .../45-libxcb-icccm4_0.4.1-1.1build3_amd64.deb ...
Unpacking libxcb-icccm4:amd64 (0.4.1-1.1build3) ...
Selecting previously unselected package libxcb-render-util0:amd64.
Preparing to unpack .../46-libxcb-render-util0_0.3.9-1build4_amd64.deb ...
Unpacking libxcb-render-util0:amd64 (0.3.9-1build4) ...
Selecting previously unselected package libxcb-res0:amd64.
Preparing to unpack .../47-libxcb-res0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-res0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libxcb-xinput0:amd64.
Preparing to unpack .../48-libxcb-xinput0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-xinput0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libwlroots12t64:amd64.
Preparing to unpack .../49-libwlroots12t64_0.17.1-2.1build1_amd64.deb ...
Unpacking libwlroots12t64:amd64 (0.17.1-2.1build1) ...
Selecting previously unselected package swaybg.
Preparing to unpack .../50-swaybg_1.2.0-2build2_amd64.deb ...
Unpacking swaybg (1.2.0-2build2) ...
Selecting previously unselected package sway.
Preparing to unpack .../51-sway_1.9-1build2_amd64.deb ...
Unpacking sway (1.9-1build2) ...
Setting up libliftoff0:amd64 (0.4.1-1) ...
Setting up libwayland-server0:amd64 (1.22.0-2.1build1) ...
Setting up libxcb-res0:amd64 (1.15-1ubuntu2) ...
Setting up session-migration (0.3.9build1) ...
Created symlink /etc/systemd/user/graphical-session-pre.target.wants/session-migration.service → /usr/lib/systemd/user/session-migration.service.
Setting up libproxy1v5:amd64 (0.5.4-4build1) ...
Setting up libdisplay-info1:amd64 (0.1.1-2build1) ...
Setting up libxcb-xinput0:amd64 (1.15-1ubuntu2) ...
Setting up libwebrtc-audio-processing1:amd64 (0.3.1-0ubuntu6) ...
Setting up pkexec (124-2ubuntu1.24.04.4) ...
Setting up libxcb-render-util0:amd64 (0.3.9-1build4) ...
Setting up libxcb-icccm4:amd64 (0.4.1-1.1build3) ...
Setting up libsoup-3.0-common (3.4.4-5ubuntu0.11) ...
Setting up libmpg123-0t64:amd64 (1.32.5-1ubuntu1.1) ...
Setting up libegl-mesa0:amd64 (25.2.8-0ubuntu0.24.04.5) ...
Setting up libgles2:amd64 (1.7.0-1build1) ...
Setting up libspa-0.2-modules:amd64 (1.0.5-1ubuntu3.3) ...
Setting up libopus0:amd64 (1.4-1build1) ...
Setting up swaybg (1.2.0-2build2) ...
Setting up droidloom-base (0.1.0-75) ...
Setting up libxcb-composite0:amd64 (1.15-1ubuntu2) ...
Setting up libmtdev1t64:amd64 (1.1.6-1.1build1) ...
Setting up libasyncns0:amd64 (0.8-6build4) ...
Setting up droidloom-image (0.1.0-75) ...
Setting up libspeexdsp1:amd64 (1.2.1-1ubuntu3) ...
Setting up libegl1:amd64 (1.7.0-1build1) ...
Setting up grim (1.4.0+ds-2build2) ...
Setting up libxcb-ewmh2:amd64 (0.4.1-1.1build3) ...
Setting up libflac12t64:amd64 (1.4.3+ds-2.1ubuntu2) ...
Setting up libseat1:amd64 (0.8.0-1) ...
Setting up glib-networking-common (2.80.0-1build1) ...
Setting up libpipewire-0.3-0t64:amd64 (1.0.5-1ubuntu3.3) ...
Setting up libmp3lame0:amd64 (3.100-6build1) ...
Setting up libvorbisenc2:amd64 (1.3.7-1build3) ...
Setting up libwacom-common (2.10.0-2) ...
Setting up gsettings-desktop-schemas (46.1-0ubuntu1) ...
Setting up glib-networking-services (2.80.0-1build1) ...
Setting up libwacom9:amd64 (2.10.0-2) ...
Setting up libroc0.3:amd64 (0.3.0+dfsg-7ubuntu2) ...
Setting up libinput-bin (1.25.0-1ubuntu3.7) ...
Setting up libsndfile1:amd64 (1.2.2-1ubuntu5.24.04.3) ...
Setting up libinput10:amd64 (1.25.0-1ubuntu3.7) ...
Setting up libpulse0:amd64 (1:16.1+dfsg1-2ubuntu10.1) ...
Setting up libwlroots12t64:amd64 (0.17.1-2.1build1) ...
Setting up sway (1.9-1build2) ...
Processing triggers for man-db (2.12.0-4build2) ...
Not building database; man-db/auto-update is not 'true'.
Processing triggers for libglib2.0-0t64:amd64 (2.80.0-6ubuntu3.10) ...
Processing triggers for udev (255.4-1ubuntu8.19) ...
Setting up glib-networking:amd64 (2.80.0-1build1) ...
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...
Setting up libsoup-3.0-0:amd64 (3.4.4-5ubuntu0.11) ...
Setting up libsnapd-glib-2-1:amd64 (1.64-0ubuntu5) ...
Setting up libpipewire-0.3-modules:amd64 (1.0.5-1ubuntu3.3) ...
Setting up pipewire-bin (1.0.5-1ubuntu3.3) ...
Setting up pipewire:amd64 (1.0.5-1ubuntu3.3) ...
Created symlink /etc/systemd/user/default.target.wants/filter-chain.service → /usr/lib/systemd/user/filter-chain.service.
Created symlink /etc/systemd/user/sockets.target.wants/pipewire.socket → /usr/lib/systemd/user/pipewire.socket.
Created symlink /etc/systemd/user/default.target.wants/pipewire.service → /usr/lib/systemd/user/pipewire.service.
Setting up droidloom-runtime (0.1.0-75) ...
Droidloom is installed and stopped. Run droidloomctl start as your desktop user.
First start may request administrator authentication to create /etc/droidloom configuration, the service authorization rule, and Android data files under /var/lib/droidloom. Builds and subsequent starts do not need sudo.
Setting up droidloom-gapps (4.9.20260513-75) ...
Droidloom is installed and stopped. Run droidloomctl start as your desktop user.
First start may request administrator authentication to create /etc/droidloom configuration, the service authorization rule, and Android data files under /var/lib/droidloom. Builds and subsequent starts do not need sudo.
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...

Running kernel seems to be up-to-date.

No services need to be restarted.

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
==> run (<=120s): droidloomctl --version
droidloomctl 0.1.0
==> run (<=60s): systemctl --user status --no-pager -n 5
● runnervmdxvd2
    State: running
    Units: 177 loaded (incl. loaded aliases)
     Jobs: 0 queued
   Failed: 0 units
    Since: Thu 2026-12-31 09:06:14 UTC; 4min 1s ago
  systemd: 255.4-1ubuntu8.19
   CGroup: /user.slice/user-1001.slice/user@1001.service
           ├─init.scope
           │ ├─ 988 /usr/lib/systemd/systemd --user
           │ └─1034 "(sd-pam)"
           └─session.slice
             └─dbus.service
               └─3883 /usr/bin/dbus-daemon --session --address=systemd: --nofork --nopidfile --systemd-activation --syslog-only
sway socket: /run/user/1001/wayland-1
==> run (<=60s): droidloomctl gpu
GPU choice auto: Droidloom needs an AMD, Intel, NVIDIA, Qualcomm Adreno or Arm Mali GPU: no GPU matches auto; found: none. Configuration was not changed.
Choose with: droidloomctl gpu auto|amd|intel|nvidia|qualcomm|mali|PCI-ADDRESS
==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state
Droidloom package setup failed: Droidloom needs an AMD, Intel, NVIDIA, Qualcomm Adreno or Arm Mali GPU: no GPU matches auto; found: none. Configuration was not changed.
DROIDLOOM_RESULT: ENV_BLOCKED (==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state)
==> run (<=120s): droidloomctl stop
Waiting for Droidloom services to stop (up to 160 seconds)...
Droidloom is stopped
==> starting attempt 2 (Redroid)...
==> --- attempt 2: Redroid (Android in Docker) ---
modprobe: FATAL: Module ashmem_linux not found in directory /lib/modules/7.0.0-1020-azure
==> run (<=900s): docker pull redroid/redroid:12.0.0_64only-latest
12.0.0_64only-latest: Pulling from redroid/redroid
5c0109100969: Pulling fs layer
5c0109100969: Verifying Checksum
5c0109100969: Download complete
5c0109100969: Pull complete
Digest: sha256:a6c464bbedcf1dcb67dbf91f329fbb19bee5b50631f0ca6bda6ed7c41b0e64e2
Status: Downloaded newer image for redroid/redroid:12.0.0_64only-latest
docker.io/redroid/redroid:12.0.0_64only-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data:/data redroid/redroid:12.0.0_64only-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
641871adac6da565ee58f9aac1b9d9997a9aed42ac858149aa6963a41782b09c
* daemon not running; starting now at tcp:5037
* daemon started successfully
connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid boot_completed=1 after 50s
==> redroid props (detection evidence):
prop ro.kernel.qemu=
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,arm64-v8a
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.build.fingerprint=redroid/redroid_x86_64_only/redroid_x86_64_only:12/SP1A.210812.016.C2/eng.frank.20240527.145941:userdebug/test-keys
prop ro.product.model=redroid12_x86_64_only
uname_m=x86_64
install filtered apks: game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk  
Success
redroid install ok=1
==> run (<=120s): adb -s 127.0.0.1:5555 shell dumpsys package com.supercell.brawlstars
Activity Resolver Table:
  Schemes:
      http:
        a74e78d com.supercell.brawlstars/.GameApp filter 5906a90
          Action: "android.intent.action.VIEW"
          Category: "android.intent.category.DEFAULT"
          Category: "android.intent.category.BROWSABLE"
          Scheme: "http"
          Scheme: "https"
          Authority: "link.brawlstars.com": -1
          Authority: "link.brawlstars.com": -1
          Authority: "link-staging.brawlstars.com": -1
          Authority: "link-staging.brawlstars.com": -1
          AutoVerify=true
      https:
        a74e78d com.supercell.brawlstars/.GameApp filter 5906a90
          Action: "android.intent.action.VIEW"
          Category: "android.intent.category.DEFAULT"
          Category: "android.intent.category.BROWSABLE"
          Scheme: "http"
          Scheme: "https"
          Authority: "link.brawlstars.com": -1
          Authority: "link.brawlstars.com": -1
          Authority: "link-staging.brawlstars.com": -1
          Authority: "link-staging.brawlstars.com": -1
          AutoVerify=true
        a74e78d com.supercell.brawlstars/.GameApp filter a556f89
          Action: "android.intent.action.VIEW"
          Category: "android.intent.category.DEFAULT"
          Category: "android.intent.category.BROWSABLE"
          Scheme: "https"
          Authority: "brawlstars.onelink.me": -1
          Authority: "play.brawlstars.com": -1
          Path: "PatternMatcher{PREFIX: /XKTM}"
          Path: "PatternMatcher{PREFIX: /XKTM}"
          AutoVerify=true
      kakaogame241121:
        a74e78d com.supercell.brawlstars/.GameApp filter b526b8e
          Action: "android.intent.action.VIEW"
          Category: "android.intent.category.DEFAULT"
          Category: "android.intent.category.BROWSABLE"
          Scheme: "kakaogame241121"
      brawlstars:
        a74e78d com.supercell.brawlstars/.GameApp filter 253e153
          Action: "android.intent.action.VIEW"
          Category: "android.intent.category.DEFAULT"
          Category: "android.intent.category.BROWSABLE"
          Scheme: "brawlstars"
      kakaod509a010c29a8768bcc216071a43fa9b:
        a74e78d com.supercell.brawlstars/.GameApp filter cb13faf
          Action: "android.intent.action.VIEW"
          Category: "android.intent.category.DEFAULT"
          Category: "android.intent.category.BROWSABLE"
          Scheme: "kakaod509a010c29a8768bcc216071a43fa9b"
        a74e78d com.supercell.brawlstars/.GameApp filter 9399fbc
          Action: "android.intent.action.VIEW"
          Category: "android.intent.category.DEFAULT"
          Category: "android.intent.category.BROWSABLE"
          Scheme: "kakaod509a010c29a8768bcc216071a43fa9b"
          Authority: "kakaolink": -1
        a74e78d com.supercell.brawlstars/.GameApp filter 39c7b45
          Action: "android.intent.action.VIEW"
          Category: "android.intent.category.DEFAULT"
          Category: "android.intent.category.BROWSABLE"
          Scheme: "kakaod509a010c29a8768bcc216071a43fa9b"
          Authority: "kakaostory": -1

  Non-Data Actions:
      android.intent.action.MAIN:
        a74e78d com.supercell.brawlstars/.GameApp filter 661bd42
          Action: "android.intent.action.MAIN"
          Category: "android.intent.category.LAUNCHER"

Receiver Resolver Table:
  Non-Data Actions:
      androidx.profileinstaller.action.SAVE_PROFILE:
        a045e66 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 93bcdfd
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      EXTRA_CHOSEN_COMPONENT:
        38db29a com.supercell.brawlstars/dev.fluttercommunity.plus.share.SharePlusPendingIntent filter cdc27cb
          Action: "EXTRA_CHOSEN_COMPONENT"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        a045e66 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 18375a7
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      com.google.android.c2dm.intent.RECEIVE:
        fdefba8 com.supercell.brawlstars/com.google.firebase.iid.FirebaseInstanceIdReceiver filter e8e86c1
          Action: "com.google.android.c2dm.intent.RECEIVE"
      androidx.profileinstaller.action.SKIP_FILE:
        a045e66 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 8fc2a54
          Action: "androidx.profileinstaller.action.SKIP_FILE"
      androidx.profileinstaller.action.BENCHMARK_OPERATION:
        a045e66 com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 5e7faf2
          Action: "androidx.profileinstaller.action.BENCHMARK_OPERATION"

Service Resolver Table:
  Non-Data Actions:
      com.google.firebase.MESSAGING_EVENT:
        b67c543 com.supercell.brawlstars/com.supercell.titan.PushMessageService filter e1b97c0
          Action: "com.google.firebase.MESSAGING_EVENT"
        87c4cf9 com.supercell.brawlstars/com.google.firebase.messaging.FirebaseMessagingService filter df6d43e
          Action: "com.google.firebase.MESSAGING_EVENT"
          mPriority=-500, mOrder=0, mHasStaticPartialTypes=false, mHasDynamicPartialTypes=false

Domain verification status:
  com.supercell.brawlstars:
    ID: 113a4da9-ab3e-4a51-9980-bd1d98fee5cf
    Signatures: [73:1A:29:E8:0B:7C:A8:9C:7E:9B:39:D3:81:82:1E:E8:DC:CD:1B:04:56:78:2F:78:86:50:94:5E:7D:60:D8:D3]
    Domain verification state:
      play.brawlstars.com: none
      link.brawlstars.com: none
      brawlstars.onelink.me: none
      link-staging.brawlstars.com: none
    User all:
      Verification link handling allowed: true
      Selection state:
        Disabled:
          play.brawlstars.com
          link.brawlstars.com
          brawlstars.onelink.me
          link-staging.brawlstars.com

Permissions:
  Permission [com.supercell.brawlstars.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION] (b78ea86):
    sourcePackage=com.supercell.brawlstars
    uid=10070 gids=[] type=0 prot=signature
    perm=PermissionInfo{394df47 com.supercell.brawlstars.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION}

Registered ContentProviders:
  com.supercell.brawlstars/com.google.mlkit.common.internal.MlKitInitProvider:
    Provider{a54e374 com.supercell.brawlstars/com.google.mlkit.common.internal.MlKitInitProvider}
  com.supercell.brawlstars/com.google.firebase.provider.FirebaseInitProvider:
    Provider{8e92912 com.supercell.brawlstars/com.google.firebase.provider.FirebaseInitProvider}
  com.supercell.brawlstars/com.google.android.gms.games.provider.PlayGamesInitProvider:
    Provider{bb628e3 com.supercell.brawlstars/com.google.android.gms.games.provider.PlayGamesInitProvider}
  com.supercell.brawlstars/com.supercell.titan.NativeSharingFileProvider:
    Provider{f96c2e0 com.supercell.brawlstars/com.supercell.titan.NativeSharingFileProvider}
  com.supercell.brawlstars/androidx.startup.InitializationProvider:
    Provider{bd16999 com.supercell.brawlstars/androidx.startup.InitializationProvider}
  com.supercell.brawlstars/dev.fluttercommunity.plus.share.ShareFileProvider:
    Provider{bacc45e com.supercell.brawlstars/dev.fluttercommunity.plus.share.ShareFileProvider}
  com.supercell.brawlstars/io.sentry.android.core.SentryPerformanceProvider:
    Provider{b18703f com.supercell.brawlstars/io.sentry.android.core.SentryPerformanceProvider}
  com.supercell.brawlstars/io.sentry.android.core.SentryInitProvider:
    Provider{b552d0c com.supercell.brawlstars/io.sentry.android.core.SentryInitProvider}
  com.supercell.brawlstars/zendesk.messaging.android.internal.ZendeskFileProvider:
    Provider{a460655 com.supercell.brawlstars/zendesk.messaging.android.internal.ZendeskFileProvider}
  com.supercell.brawlstars/com.supercell.id.scid_plugin.platform_interface.SharedDataContentProvider:
    Provider{7cc86a com.supercell.brawlstars/com.supercell.id.scid_plugin.platform_interface.SharedDataContentProvider}
  com.supercell.brawlstars/io.sentry.ndk.SentryNdkPreloadProvider:
    Provider{62dd15b com.supercell.brawlstars/io.sentry.ndk.SentryNdkPreloadProvider}

ContentProvider Authorities:
  [com.supercell.brawlstars.id.shareddata]:
    Provider{7cc86a com.supercell.brawlstars/com.supercell.id.scid_plugin.platform_interface.SharedDataContentProvider}
      applicationInfo=ApplicationInfo{e2db2d1 com.supercell.brawlstars}
  [com.supercell.brawlstars.zendesk.messaging.provider]:
    Provider{a460655 com.supercell.brawlstars/zendesk.messaging.android.internal.ZendeskFileProvider}
      applicationInfo=ApplicationInfo{4970136 com.supercell.brawlstars}
  [com.supercell.brawlstars.SentryPerformanceProvider]:
    Provider{b18703f com.supercell.brawlstars/io.sentry.android.core.SentryPerformanceProvider}
      applicationInfo=ApplicationInfo{c6e2837 com.supercell.brawlstars}
  [com.supercell.brawlstars.SentryInitProvider]:
    Provider{b552d0c com.supercell.brawlstars/io.sentry.android.core.SentryInitProvider}
      applicationInfo=ApplicationInfo{cb211a4 com.supercell.brawlstars}
  [com.supercell.brawlstars.SentryNdkPreloadProvider]:
    Provider{62dd15b com.supercell.brawlstars/io.sentry.ndk.SentryNdkPreloadProvider}
      applicationInfo=ApplicationInfo{209ab0d com.supercell.brawlstars}
  [com.supercell.brawlstars.nativesharing.fileprovider]:
    Provider{f96c2e0 com.supercell.brawlstars/com.supercell.titan.NativeSharingFileProvider}
      applicationInfo=ApplicationInfo{949fac2 com.supercell.brawlstars}
  [com.supercell.brawlstars.flutter.share_provider]:
    Provider{bacc45e com.supercell.brawlstars/dev.fluttercommunity.plus.share.ShareFileProvider}
      applicationInfo=ApplicationInfo{2f310d3 com.supercell.brawlstars}
  [com.supercell.brawlstars.playgamesinitprovider]:
    Provider{bb628e3 com.supercell.brawlstars/com.google.android.gms.games.provider.PlayGamesInitProvider}
      applicationInfo=ApplicationInfo{6d0a410 com.supercell.brawlstars}
  [com.supercell.brawlstars.mlkitinitprovider]:
    Provider{a54e374 com.supercell.brawlstars/com.google.mlkit.common.internal.MlKitInitProvider}
      applicationInfo=ApplicationInfo{441010e com.supercell.brawlstars}
  [com.supercell.brawlstars.androidx-startup]:
    Provider{bd16999 com.supercell.brawlstars/androidx.startup.InitializationProvider}
      applicationInfo=ApplicationInfo{cd3e72f com.supercell.brawlstars}
  [com.supercell.brawlstars.firebaseinitprovider]:
    Provider{8e92912 com.supercell.brawlstars/com.google.firebase.provider.FirebaseInitProvider}
      applicationInfo=ApplicationInfo{403f13c com.supercell.brawlstars}

Key Set Manager:
  [com.supercell.brawlstars]
      Signing KeySets: 9

Packages:
  Package [com.supercell.brawlstars] (9962ec5):
    userId=10070
    pkg=Package{890201a com.supercell.brawlstars}
    codePath=/data/app/~~o2O64Em9cBFFfsN7bt5UEw==/com.supercell.brawlstars-JPbIOIxS1nu5rIZ6upYepA==
    resourcePath=/data/app/~~o2O64Em9cBFFfsN7bt5UEw==/com.supercell.brawlstars-JPbIOIxS1nu5rIZ6upYepA==
    legacyNativeLibraryDir=/data/app/~~o2O64Em9cBFFfsN7bt5UEw==/com.supercell.brawlstars-JPbIOIxS1nu5rIZ6upYepA==/lib
    extractNativeLibs=true
    primaryCpuAbi=null
    secondaryCpuAbi=null
    cpuAbiOverride=null
    versionCode=70888 minSdk=24 targetSdk=36
    minExtensionVersions=[]
    versionName=70.888
    usesNonSdkApi=false
    splits=[base, config.ar, config.de, config.en, config.es, config.fr, config.hi, config.in, config.it, config.ja, config.ko, config.my, config.pt, config.ru, config.th, config.tr, config.tvdpi, config.vi, config.zh]
    apkSigningVersion=3
    applicationInfo=PackageImpl{890201a com.supercell.brawlstars}
    flags=[ HAS_CODE ALLOW_CLEAR_USER_DATA ALLOW_BACKUP KILL_AFTER_RESTORE ]
    privateFlags=[ PRIVATE_FLAG_ACTIVITIES_RESIZE_MODE_RESIZEABLE_VIA_SDK_VERSION ALLOW_AUDIO_PLAYBACK_CAPTURE HAS_DOMAIN_URLS PARTIALLY_DIRECT_BOOT_AWARE PRIVATE_FLAG_ALLOW_NATIVE_HEAP_POINTER_TAGGING ]
    forceQueryable=false
    queriesIntents=[Intent { act=android.media.action.IMAGE_CAPTURE }, Intent { act=android.intent.action.GET_CONTENT dat=content://*/* typ=*/* }, Intent { act=android.intent.action.VIEW dat=mailto:xx }, Intent { act=android.intent.action.VIEW dat=tel:xx }, Intent { act=android.intent.action.VIEW dat=http:///... }, Intent { act=android.intent.action.VIEW dat=https:///... }, Intent { act=android.support.customtabs.action.CustomTabsService }, Intent { act=com.android.vending.billing.InAppBillingService.BIND }, Intent { act=com.google.android.apps.play.billingtestcompanion.BillingOverrideService.BIND }, Intent { act=com.appsflyer.referrer.INSTALL_PROVIDER }, Intent { act=android.accessibilityservice.AccessibilityService }]
    dataDir=/data/user/0/com.supercell.brawlstars
    supportsScreens=[medium, large, xlarge, resizeable, anyDensity]
    usesOptionalLibraries:
      app-inputmapping
      androidx.window.extensions
      androidx.window.sidecar
      android.ext.adservices
    timeStamp=2026-12-31 09:11:00
    firstInstallTime=2026-12-31 09:11:01
    lastUpdateTime=2026-12-31 09:11:01
    signatures=PackageSignatures{d41c74b version:3, signatures:[5099cf75], past signatures:[]}
    installPermissionsFixed=false
    pkgFlags=[ HAS_CODE ALLOW_CLEAR_USER_DATA ALLOW_BACKUP KILL_AFTER_RESTORE ]
    declared permissions:
      com.supercell.brawlstars.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION: prot=signature, INSTALLED
    requested permissions:
      android.permission.INTERNET
      android.permission.ACCESS_NETWORK_STATE
      android.permission.WAKE_LOCK
      android.permission.CHANGE_WIFI_STATE
      android.permission.ACCESS_WIFI_STATE
      com.android.vending.BILLING
      android.permission.VIBRATE
      android.permission.POST_NOTIFICATIONS
      android.permission.READ_BASIC_PHONE_STATE
      com.google.android.gms.permission.AD_ID
      android.permission.DOWNLOAD_WITHOUT_NOTIFICATION
      android.permission.READ_EXTERNAL_STORAGE
      android.permission.USE_BIOMETRIC
      android.permission.USE_FINGERPRINT
      com.google.android.providers.gsf.permission.READ_GSERVICES
      com.supercell.id.SHARED_DATA_ACCESS
      android.permission.CAMERA
      com.google.android.finsky.permission.BIND_GET_INSTALL_REFERRER_SERVICE
      com.google.android.c2dm.permission.RECEIVE
      android.permission.ACCESS_ADSERVICES_ATTRIBUTION
      android.permission.ACCESS_ADSERVICES_AD_ID
      com.samsung.android.mapsagent.permission.READ_APP_INFO
      com.huawei.appmarket.service.commondata.permission.GET_COMMON_DATA
      com.supercell.brawlstars.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION
      com.android.vending.CHECK_LICENSE
    install permissions:
      android.permission.DOWNLOAD_WITHOUT_NOTIFICATION: granted=true
      com.supercell.brawlstars.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION: granted=true
      android.permission.INTERNET: granted=true
      android.permission.CHANGE_WIFI_STATE: granted=true
      android.permission.ACCESS_NETWORK_STATE: granted=true
      android.permission.USE_FINGERPRINT: granted=true
      android.permission.VIBRATE: granted=true
      android.permission.ACCESS_WIFI_STATE: granted=true
      android.permission.USE_BIOMETRIC: granted=true
      android.permission.WAKE_LOCK: granted=true
    User 0: ceDataInode=2640562 installed=true hidden=false suspended=false distractionFlags=0 stopped=true notLaunched=true enabled=0 instant=false virtual=false
      gids=[3003]
      runtime permissions:
        android.permission.READ_EXTERNAL_STORAGE: granted=false, flags=[ USER_SENSITIVE_WHEN_GRANTED|USER_SENSITIVE_WHEN_DENIED|RESTRICTION_INSTALLER_EXEMPT]
        android.permission.CAMERA: granted=false, flags=[ USER_SENSITIVE_WHEN_GRANTED|USER_SENSITIVE_WHEN_DENIED]

Queries:
  system apps queryable: false
  queries via package name:
  queries via intent:
    com.supercell.brawlstars:
      com.android.contacts
      com.android.camera2
      org.chromium.webview_shell
      com.android.gallery3d
      com.android.music
  queryable via interaction:
    User 0:
  queryable via uses-library:

Package Changes:
  Sequence number=17
  User 0:
    seq=0, package=com.android.permissioncontroller
    seq=1, package=com.android.systemui
    seq=3, package=com.android.bluetooth
    seq=4, package=com.android.provision
    seq=5, package=com.android.settings
    seq=7, package=com.android.traceur
    seq=8, package=com.android.calendar
    seq=9, package=com.android.camera2
    seq=11, package=com.android.gallery3d
    seq=12, package=com.android.inputmethod.latin
    seq=13, package=com.android.nfc
    seq=15, package=com.android.statementservice
    seq=16, package=com.supercell.brawlstars


Dexopt state:
  [com.supercell.brawlstars]
    path: /data/app/~~o2O64Em9cBFFfsN7bt5UEw==/com.supercell.brawlstars-JPbIOIxS1nu5rIZ6upYepA==/base.apk
      x86_64: [status=run-from-apk] [reason=unknown]


Compiler stats:
  [com.supercell.brawlstars]
    (No recorded stats)
Snapshot statistics
   Unrecorded-hits: 616  Cork-level: 0
   Summary stats               TotBlds     TotUsed     TotCork     BigBlds    ShortLvd     TotTime     MaxTime
          0:24         now         275       40312           0           0          48           6           0
          0:24         now         275       40312           0           0          48           6           0

   Build times                  <= 1ms      <= 2ms      <= 5ms     <= 10ms     <= 20ms     <= 50ms    <= 100ms     > 100ms
          0:24         now         275           0           0           0           0           0           0           0
          0:24         now         275           0           0           0           0           0           0           0

   Use counters                   <= 1        <= 2        <= 5       <= 10       <= 20       <= 50      <= 100       > 100
          0:24         now          24           6          17         124          37          21          13          32
          0:24         now          24           6          17         124          37          21          13          32
==> launching game on redroid...
==> run (<=120s): adb -s 127.0.0.1:5555 shell monkey -p com.supercell.brawlstars -c android.intent.category.LAUNCHER 1
  bash arg: -p
  bash arg: com.supercell.brawlstars
  bash arg: -c
  bash arg: android.intent.category.LAUNCHER
  bash arg: 1
args: [-p, com.supercell.brawlstars, -c, android.intent.category.LAUNCHER, 1]
 arg: "-p"
 arg: "com.supercell.brawlstars"
 arg: "-c"
 arg: "android.intent.category.LAUNCHER"
 arg: "1"
data="com.supercell.brawlstars"
data="android.intent.category.LAUNCHER"
** SYS_KEYS has no physical keys but with factor 2.0%.
observe[redroid] t=+10s pid=none alive_polls=0
observe[redroid] t=+20s pid=none alive_polls=0
observe[redroid] t=+30s pid=none alive_polls=0
observe[redroid] t=+40s pid=none alive_polls=0
observe[redroid] t=+50s pid=none alive_polls=0
observe[redroid] t=+60s pid=none alive_polls=0
==> run (<=120s): adb -s 127.0.0.1:5555 logcat -d
--------- beginning of main
12-31 09:11:01.250   130  1868 D resolv  : reading response
12-31 09:11:01.250   130  1868 D resolv  : Recording session
12-31 09:11:01.250   130  1868 D resolv  : Recording session
12-31 09:11:01.250   130  1868 D resolv  : 983140 Expecting response of size 468
12-31 09:11:01.250   130  1868 D resolv  : 983140 SSL_read complete
12-31 09:11:01.250   130  1868 D resolv  : Sending result to dispatcher
12-31 09:11:01.250   130  1859 D resolv  : Got response successfully
12-31 09:11:01.250   130  1859 I resolv  : res_tls_send: TLS query result: 0
12-31 09:11:01.250   130  1859 D resolv  : res_nsend: got answer from DoT
12-31 09:11:01.250   130  1859 I resolv  : answer_getTTL: TTL = 60
12-31 09:11:01.250   130  1859 I resolv  : _cache_add_p: entry 4 added (count=4)
12-31 09:11:01.250   130  1859 I resolv  : cache_dump_mru_locked: MRU LIST ( 4):  4 2 1 3
12-31 09:11:01.250   130  1859 D resolv  : doQuery: rcode=0, ancount=4
12-31 09:11:01.250   130  1858 I ResolverController: No valid NAT64 prefix (100, <unspecified>/0)
12-31 09:11:01.267   130  1868 D resolv  : reading response
12-31 09:11:01.267   130  1868 D resolv  : 983140 Expecting response of size 468
12-31 09:11:01.267   130  1868 D resolv  : 983140 SSL_read complete
12-31 09:11:01.267   130  1868 D resolv  : Sending result to dispatcher
12-31 09:11:01.267   130  1862 D resolv  : Got response successfully
12-31 09:11:01.267   130  1862 I resolv  : res_tls_send: TLS query result: 0
12-31 09:11:01.267   130  1862 D resolv  : res_nsend: got answer from DoT
12-31 09:11:01.267   130  1862 I resolv  : answer_getTTL: TTL = 60
12-31 09:11:01.267   130  1862 I resolv  : _cache_add_p: entry 5 added (count=5)
12-31 09:11:01.267   130  1862 I resolv  : cache_dump_mru_locked: MRU LIST ( 5):  5 4 2 1 3
12-31 09:11:01.267   130  1862 D resolv  : doQuery: rcode=0, ancount=4
12-31 09:11:01.267   130  1861 I ResolverController: No valid NAT64 prefix (100, <unspecified>/0)
12-31 09:11:01.270   130  1868 D resolv  : reading response
12-31 09:11:01.270   130  1868 D resolv  : 983140 Expecting response of size 468
12-31 09:11:01.270   130  1868 D resolv  : 983140 SSL_read complete
12-31 09:11:01.270   130  1868 D resolv  : Sending result to dispatcher
12-31 09:11:01.270   130  1864 D resolv  : Got response successfully
12-31 09:11:01.270   130  1864 I resolv  : res_tls_send: TLS query result: 0
12-31 09:11:01.270   130  1864 D resolv  : res_nsend: got answer from DoT
12-31 09:11:01.270   130  1864 I resolv  : answer_getTTL: TTL = 60
12-31 09:11:01.270   130  1864 I resolv  : _cache_add_p: entry 6 added (count=6)
12-31 09:11:01.270   130  1864 I resolv  : cache_dump_mru_locked: MRU LIST ( 6):  6 5 4 2 1 3
12-31 09:11:01.270   130  1864 D resolv  : doQuery: rcode=0, ancount=4
12-31 09:11:01.270   130  1863 I ResolverController: No valid NAT64 prefix (100, <unspecified>/0)
12-31 09:11:01.285  1671  1691 I WM-WorkerWrapper: Worker result SUCCESS for Work [ id=9d38747a-7838-491f-b81e-726740f86583, tags={ com.android.statementservice.domain.worker.SingleV1RequestWorker } ]
12-31 09:11:01.293  1671  1690 I WM-WorkerWrapper: Worker result SUCCESS for Work [ id=b392cdda-f830-4afd-87fd-91b1859d1249, tags={ com.android.statementservice.domain.worker.SingleV1RequestWorker } ]
12-31 09:11:01.297  1871  1871 D AndroidRuntime: >>>>>> START com.android.internal.os.RuntimeInit uid 2000 <<<<<<
12-31 09:11:01.300  1871  1871 I AndroidRuntime: Using default boot image
12-31 09:11:01.300  1871  1871 I AndroidRuntime: Leaving lock profiling enabled
12-31 09:11:01.301  1871  1871 W app_process: ART APEX data files are untrusted.
12-31 09:11:01.301  1871  1871 I app_process: Core platform API reporting enabled, enforcing=false
12-31 09:11:01.314   130  1868 D resolv  : reading response
12-31 09:11:01.314   130  1868 D resolv  : 983140 Expecting response of size 468
12-31 09:11:01.314   130  1868 D resolv  : 983140 SSL_read complete
12-31 09:11:01.314   130  1868 D resolv  : Sending result to dispatcher
12-31 09:11:01.314   130  1857 D resolv  : Got response successfully
12-31 09:11:01.314   130  1857 I resolv  : res_tls_send: TLS query result: 0
12-31 09:11:01.314   130  1857 D resolv  : res_nsend: got answer from DoT
12-31 09:11:01.314   130  1857 I resolv  : answer_getTTL: TTL = 300
12-31 09:11:01.314   130  1857 I resolv  : _cache_add_p: entry 7 added (count=7)
12-31 09:11:01.314   130  1857 I resolv  : cache_dump_mru_locked: MRU LIST ( 7):  7 6 5 4 2 1 3
12-31 09:11:01.314   130  1857 D resolv  : doQuery: rcode=0, ancount=5
12-31 09:11:01.314   130  1856 D resolv  : getanswer: asked for "play.brawlstars.com IN A", got type "RRSIG"
12-31 09:11:01.314   130  1856 I ResolverController: No valid NAT64 prefix (100, <unspecified>/0)
12-31 09:11:01.352  1871  1871 D app_process: Time zone APEX ICU file found: /apex/com.android.tzdata/etc/icu/icu_tzdata.dat
12-31 09:11:01.352  1871  1871 D app_process: I18n APEX ICU file found: /apex/com.android.i18n/etc/icu/icudt68l.dat
12-31 09:11:01.357  1871  1871 W app_process: Unexpected CPU variant for X86 using defaults: x86_64
12-31 09:11:01.366  1871  1871 D AndroidRuntime: Calling main entry com.android.commands.monkey.Monkey
12-31 09:11:01.366  1871  1871 W Monkey  : args: [-p, com.supercell.brawlstars, -c, android.intent.category.LAUNCHER, 1]
12-31 09:11:01.366  1871  1871 W Monkey  :  arg: "-p"
12-31 09:11:01.366  1871  1871 W Monkey  :  arg: "com.supercell.brawlstars"
12-31 09:11:01.366  1871  1871 W Monkey  :  arg: "-c"
12-31 09:11:01.366  1871  1871 W Monkey  :  arg: "android.intent.category.LAUNCHER"
12-31 09:11:01.366  1871  1871 W Monkey  :  arg: "1"
12-31 09:11:01.366  1871  1871 W Monkey  : data="com.supercell.brawlstars"
12-31 09:11:01.366  1871  1871 W Monkey  : data="android.intent.category.LAUNCHER"
--------- beginning of system
12-31 09:11:01.371   386   417 W BroadcastQueue: Skipping deliver [background] BroadcastRecord{ff1d4c3 u-1 android.net.conn.CONNECTIVITY_CHANGE} to ReceiverList{a9d3140 1871 (unknown name)/2000/u-1 remote:748717d}: process gone or crashing
12-31 09:11:01.374  1871  1871 W Monkey  : ** SYS_KEYS has no physical keys but with factor 2.0%.
12-31 09:11:01.374  1871  1871 I app_process: System.exit called, status: -5
12-31 09:11:01.374  1871  1871 I AndroidRuntime: VM exiting with result code -5.
12-31 09:11:01.394    82    82 D hwcomposer: VSYNC event status:0
12-31 09:11:01.487  1671  1688 I WM-WorkerWrapper: Worker result SUCCESS for Work [ id=de1165dc-b77c-49ad-93d1-46e9cc514856, tags={ com.android.statementservice.domain.worker.SingleV1RequestWorker } ]
12-31 09:11:01.525  1671  1690 I WM-WorkerWrapper: Worker result SUCCESS for Work [ id=f2bf9e18-5b7a-4470-ac53-ed87ea866a89, tags={ com.android.statementservice.domain.worker.SingleV1RequestWorker } ]
12-31 09:11:01.525  1671  1690 I WM-WorkerWrapper: Setting status to enqueued for 84074c74-e2b9-40c2-bcf5-e3ee03b1714d
12-31 09:11:01.526   386   523 I EthernetNetworkFactory: networkForRequest, request: NetworkRequest [ REQUEST id=37, [ Capabilities: INTERNET&NOT_RESTRICTED&TRUSTED&NOT_VCN_MANAGED Uid: 10017 RequestorUid: 10017 RequestorPkg: com.android.statementservice] ], network: NetworkInterfaceState{ refCount: 10, iface: eth0, up: true, hwAddress: a2:24:93:e3:6e:26, networkCapabilities: [ Transports: ETHERNET Capabilities: NOT_METERED&INTERNET&NOT_RESTRICTED&TRUSTED&NOT_VPN&NOT_ROAMING&NOT_CONGESTED&NOT_SUSPENDED&NOT_VCN_MANAGED LinkUpBandwidth>=100000Kbps LinkDnBandwidth>=100000Kbps], networkAgent: com.android.server.ethernet.EthernetNetworkFactory$NetworkInterfaceState$1@2d5c350, score: 70, ipClient: android.net.ip.IIpClient$Stub$Proxy@98588ef,linkProperties: {InterfaceName: eth0 LinkAddresses: [ fe80::cf48:d521:3893:5845/64,172.17.0.2/16 ] DnsAddresses: [ /8.8.8.8 ] Domains: null MTU: 0 TcpBufferSizes: 524288,1048576,3145728,524288,1048576,2097152 Routes: [ fe80::/64 -> :: eth0 mtu 0,172.17.0.0/16 -> 0.0.0.0 eth0 mtu 0,0.0.0.0/0 -> 172.17.0.1 eth0 mtu 0 ]}}
12-31 09:11:01.528  1671  1688 I WM-WorkerWrapper: Worker result SUCCESS for Work [ id=84074c74-e2b9-40c2-bcf5-e3ee03b1714d, tags={ com.android.statementservice.domain.worker.CollectV1Worker } ]
12-31 09:11:05.623    89    99 E GpuMem  : Failed to attach bpf program to gpu_mem/gpu_mem_total tracepoint [2(No such file or directory)]
12-31 09:11:05.624    89    99 E GpuMemTracer: Cannot initialize GpuMemTracer before GpuMem
12-31 09:11:07.258   547   842 I vol.Events: writeEvent level_changed STREAM_MUSIC 3
12-31 09:11:07.259    82    82 D hwcomposer: VSYNC event status:1
12-31 09:11:07.428    82    82 D hwcomposer: VSYNC event status:0
12-31 09:11:07.838   130   162 E Netd    : Failed to dump IPv4 sockets struct tcp_info: No such file or directory
12-31 09:11:07.838   130   162 E TcpSocketMonitor: Failed to poll TCP socket info: No such file or directory
12-31 09:11:11.198   386   446 I ActivityManager: Killing 1519:com.android.dynsystem/1000 (adj 985): empty #17
12-31 09:11:11.198   386   446 I ActivityManager: Killing 1084:com.android.deskclock/u0a48 (adj 985): empty #18
12-31 09:11:11.204   121   121 I Zygote  : Process 1519 exited due to signal 9 (Killed)
12-31 09:11:11.205   121   121 I Zygote  : Process 1084 exited due to signal 9 (Killed)
12-31 09:11:11.572   386   434 E SELinuxJNI: fileSelabelLookup => SELinux is disabled
12-31 09:11:11.572   386   434 E PackageSettings: Failed to get SELinux context for /data/system/packages.list
12-31 09:11:11.572   386   434 E PackageSettings: Failed to set packages.list SELinux context
12-31 09:11:11.572   386   417 I DropBoxManagerService: add tag=system_server_wtf isTagEnabled=true flags=0x2
12-31 09:11:11.573   386   417 I DropBoxManagerService: add tag=system_server_wtf isTagEnabled=true flags=0x2
12-31 09:11:16.215   386   681 I ActivityManager: Killing 1542:com.android.dynsystem:dynsystem/1000 (adj 975): empty #17
12-31 09:11:16.220   121   121 I Zygote  : Process 1542 exited due to signal 9 (Killed)
12-31 09:11:18.014   743   943 E TcpSocketTracker: Expect to get family 10 SOCK_DIAG_BY_FAMILY message but get 2
12-31 09:11:18.014   743   943 E TcpSocketTracker: Expect to get family 2 SOCK_DIAG_BY_FAMILY message but get 2
12-31 09:11:21.330   130  1868 D resolv  : Idle timeout
12-31 09:11:21.330   130  1868 D resolv  : Disconnecting
12-31 09:11:21.330   130  1868 D resolv  : Calling onClosed
12-31 09:11:21.330   130  1868 D resolv  : Ending loop
12-31 09:11:21.330   130  1896 D resolv  : No pending queries.  Going idle.
12-31 09:11:21.330   130  1896 D resolv  : Destructor
12-31 09:11:21.330   130  1896 D resolv  : Waiting for loop thread to terminate
12-31 09:11:21.330   130  1896 D resolv  : Destructor completed
12-31 09:11:22.187   130   320 E BpfUtils: create PF_KEY socket failed: Address family not supported by protocol
12-31 09:11:22.187   130   320 E TrafficController: map swap synchronize_rcu() ended with failure: Address family not supported by protocol
12-31 09:11:22.187   130   320 I netd    : trafficSwapActiveStatsMap() <0.08ms>
12-31 09:11:22.193   130   320 W IptablesRestoreController: iptables-restore process 1899 terminated status=512
12-31 09:11:22.193   130   320 E IptablesRestoreController: iptables error:
12-31 09:11:22.193   130   320 E IptablesRestoreController: ------- COMMAND -------
12-31 09:11:22.193   130   320 E IptablesRestoreController: *filter
12-31 09:11:22.193   130   320 E IptablesRestoreController: -nvx -L tetherctrl_counters
12-31 09:11:22.193   130   320 E IptablesRestoreController: COMMIT
12-31 09:11:22.193   130   320 E IptablesRestoreController: 
12-31 09:11:22.193   130   320 E IptablesRestoreController: -------  ERROR -------
12-31 09:11:22.193   130   320 E IptablesRestoreController: iptables-restore v1.8.7 (legacy): iptables-restore: unable to initialize table 'filter'
12-31 09:11:22.193   130   320 E IptablesRestoreController: 
12-31 09:11:22.193   130   320 E IptablesRestoreController: Error occurred at line: 1
12-31 09:11:22.193   130   320 E IptablesRestoreController: Try `iptables-restore -h' or 'iptables-restore --help' for more information.
12-31 09:11:22.193   130   320 E IptablesRestoreController: ----------------------
12-31 09:11:22.193   130   320 I netd    : tetherGetStats() -> ServiceSpecificException(121, "[Remote I/O error] : failed to parse IPv4 tether stats:\n"){[]} <5.54ms>
12-31 09:11:22.193   386   479 E NetworkStats: problem reading network stats
12-31 09:11:22.193   386   479 E NetworkStats: java.lang.IllegalStateException: problem parsing tethering stats: 
12-31 09:11:22.193   386   479 E NetworkStats: 	at com.android.server.NetworkManagementService$NetdTetheringStatsProvider.getTetherStats(NetworkManagementService.java:1316)
12-31 09:11:22.193   386   479 E NetworkStats: 	at com.android.server.NetworkManagementService.getNetworkStatsTethering(NetworkManagementService.java:1356)
12-31 09:11:22.193   386   479 E NetworkStats: 	at com.android.server.net.NetworkStatsService.getNetworkStatsTethering(NetworkStatsService.java:1962)
12-31 09:11:22.193   386   479 E NetworkStats: 	at com.android.server.net.NetworkStatsService.getNetworkStatsUidDetail(NetworkStatsService.java:1936)
12-31 09:11:22.193   386   479 E NetworkStats: 	at com.android.server.net.NetworkStatsService.recordSnapshotLocked(NetworkStatsService.java:1440)
12-31 09:11:22.193   386   479 E NetworkStats: 	at com.android.server.net.NetworkStatsService.performPollLocked(NetworkStatsService.java:1529)
12-31 09:11:22.193   386   479 E NetworkStats: 	at com.android.server.net.NetworkStatsService.performPoll(NetworkStatsService.java:1502)
12-31 09:11:22.193   386   479 E NetworkStats: 	at com.android.server.net.NetworkStatsService.access$100(NetworkStatsService.java:175)
12-31 09:11:22.193   386   479 E NetworkStats: 	at com.android.server.net.NetworkStatsService$3.onReceive(NetworkStatsService.java:1173)
12-31 09:11:22.193   386   479 E NetworkStats: 	at android.app.LoadedApk$ReceiverDispatcher$Args.lambda$getRunnable$0$LoadedApk$ReceiverDispatcher$Args(LoadedApk.java:1679)
12-31 09:11:22.193   386   479 E NetworkStats: 	at android.app.LoadedApk$ReceiverDispatcher$Args$$ExternalSyntheticLambda0.run(Unknown Source:2)
12-31 09:11:22.193   386   479 E NetworkStats: 	at android.os.Handler.handleCallback(Handler.java:938)
12-31 09:11:22.193   386   479 E NetworkStats: 	at android.os.Handler.dispatchMessage(Handler.java:99)
12-31 09:11:22.193   386   479 E NetworkStats: 	at android.os.Looper.loopOnce(Looper.java:201)
12-31 09:11:22.193   386   479 E NetworkStats: 	at android.os.Looper.loop(Looper.java:288)
12-31 09:11:22.193   386   479 E NetworkStats: 	at android.os.HandlerThread.run(HandlerThread.java:67)
12-31 09:11:22.193   386   479 E NetworkStats: Caused by: android.os.ServiceSpecificException: [Remote I/O error] : failed to parse IPv4 tether stats:
12-31 09:11:22.193   386   479 E NetworkStats:  (code 121)
12-31 09:11:22.193   386   479 E NetworkStats: 	at android.os.Parcel.createExceptionOrNull(Parcel.java:2439)
12-31 09:11:22.193   386   479 E NetworkStats: 	at android.os.Parcel.createException(Parcel.java:2409)
12-31 09:11:22.193   386   479 E NetworkStats: 	at android.os.Parcel.readException(Parcel.java:2392)
12-31 09:11:22.193   386   479 E NetworkStats: 	at android.os.Parcel.readException(Parcel.java:2334)
12-31 09:11:22.193   386   479 E NetworkStats: 	at android.net.INetd$Stub$Proxy.tetherGetStats(INetd.java:2118)
12-31 09:11:22.193   386   479 E NetworkStats: 	at com.android.server.NetworkManagementService$NetdTetheringStatsProvider.getTetherStats(NetworkManagementService.java:1314)
12-31 09:11:22.193   386   479 E NetworkStats: 	... 15 more
12-31 09:11:22.195   386   417 I DropBoxManagerService: add tag=system_server_wtf isTagEnabled=true flags=0x2
12-31 09:11:22.195   130   320 E BandwidthController: Updating quota globalAlert failed (Status[code: 2, msg: "[No such file or directory] : fopen("/proc/net/xt_quota/globalAlert", "we") failed"])
12-31 09:11:22.195   130   320 I netd    : bandwidthSetGlobalAlert(2097152) -> ServiceSpecificException(2, "No such file or directory") <0.04ms>
12-31 09:11:22.195   386   479 W NetworkStats: problem registering for global alert: java.lang.IllegalStateException: android.os.ServiceSpecificException: No such file or directory (code 2)
12-31 09:11:37.186   560   597 I PermissionControllerServiceImpl: Updating user sensitive for user 0
12-31 09:11:37.838   130   162 E Netd    : Failed to dump IPv4 sockets struct tcp_info: No such file or directory
12-31 09:11:37.838   130   162 E TcpSocketMonitor: Failed to poll TCP socket info: No such file or directory
12-31 09:11:38.034   743   943 E TcpSocketTracker: Expect to get family 10 SOCK_DIAG_BY_FAMILY message but get 2
12-31 09:11:38.034   743   943 E TcpSocketTracker: Expect to get family 2 SOCK_DIAG_BY_FAMILY message but get 2
12-31 09:11:58.055   743   943 E TcpSocketTracker: Expect to get family 10 SOCK_DIAG_BY_FAMILY message but get 2
12-31 09:11:58.055   743   943 E TcpSocketTracker: Expect to get family 2 SOCK_DIAG_BY_FAMILY message but get 2
12-31 09:12:00.002    82    82 D hwcomposer: VSYNC event status:1
12-31 09:12:00.028    82    96 D hwcomposer: hw_composer sent 36 syncs in 84s
12-31 09:12:00.194    82    82 D hwcomposer: VSYNC event status:0
screenshot: game-test-artifacts/redroid-game.png
redroid round1 alive=0 qoG=0
==> redroid round2: spoof product identity props and relaunch
==> run (<=120s): adb -s 127.0.0.1:5555 root
restarting adbd as root
already connected to 127.0.0.1:5555
usage: setprop NAME VALUE

Sets an Android system property.
Failed to set property 'ro.product.device' to 'oriole'.
See dmesg for error reason.
Failed to set property 'ro.product.name' to 'oriole'.
See dmesg for error reason.
Failed to set property 'ro.product.brand' to 'google'.
See dmesg for error reason.
Failed to set property 'ro.product.manufacturer' to 'Google'.
See dmesg for error reason.
Failed to set property 'ro.build.product' to 'oriole'.
See dmesg for error reason.
Failed to set property 'ro.build.fingerprint' to 'google/oriole/oriole:12/SP1A.210812.016.C2/9985184:user/release-keys'.
See dmesg for error reason.
Failed to set property 'ro.build.type' to 'user'.
See dmesg for error reason.
Failed to set property 'ro.build.tags' to 'release-keys'.
See dmesg for error reason.
Failed to set property 'ro.hardware' to 'qcom'.
See dmesg for error reason.
usage: setprop NAME VALUE

Sets an Android system property.
after-spoof prop ro.product.model=redroid12_x86_64_only
after-spoof prop ro.product.device=redroid_x86_64_only
after-spoof prop ro.build.fingerprint=redroid/redroid_x86_64_only/redroid_x86_64_only:12/SP1A.210812.016.C2/eng.frank.20240527.145941:userdebug/test-keys
after-spoof prop ro.hardware=redroid
after-spoof prop ro.dalvik.vm.native.bridge=libnb.so
==> run (<=120s): adb -s 127.0.0.1:5555 shell monkey -p com.supercell.brawlstars -c android.intent.category.LAUNCHER 1
  bash arg: -p
  bash arg: com.supercell.brawlstars
  bash arg: -c
  bash arg: android.intent.category.LAUNCHER
  bash arg: 1
args: [-p, com.supercell.brawlstars, -c, android.intent.category.LAUNCHER, 1]
 arg: "-p"
 arg: "com.supercell.brawlstars"
 arg: "-c"
 arg: "android.intent.category.LAUNCHER"
 arg: "1"
data="com.supercell.brawlstars"
data="android.intent.category.LAUNCHER"
** SYS_KEYS has no physical keys but with factor 2.0%.
observe[redroid] t=+10s pid=none alive_polls=0
observe[redroid] t=+20s pid=none alive_polls=0
observe[redroid] t=+30s pid=none alive_polls=0
observe[redroid] t=+40s pid=none alive_polls=0
observe[redroid] t=+50s pid=none alive_polls=0
observe[redroid] t=+60s pid=none alive_polls=0
==> run (<=120s): adb -s 127.0.0.1:5555 logcat -d
--------- beginning of main
12-31 09:12:05.156  1972  1972 D AndroidRuntime: >>>>>> START com.android.internal.os.RuntimeInit uid 0 <<<<<<
12-31 09:12:05.158  1972  1972 I AndroidRuntime: Using default boot image
12-31 09:12:05.158  1972  1972 I AndroidRuntime: Leaving lock profiling enabled
12-31 09:12:05.160  1972  1972 W app_process: ART APEX data files are untrusted.
12-31 09:12:05.160  1972  1972 I app_process: Core platform API reporting enabled, enforcing=false
12-31 09:12:05.210  1972  1972 D app_process: Time zone APEX ICU file found: /apex/com.android.tzdata/etc/icu/icu_tzdata.dat
12-31 09:12:05.210  1972  1972 D app_process: I18n APEX ICU file found: /apex/com.android.i18n/etc/icu/icudt68l.dat
12-31 09:12:05.214  1972  1972 W app_process: Unexpected CPU variant for X86 using defaults: x86_64
12-31 09:12:05.223  1972  1972 D AndroidRuntime: Calling main entry com.android.commands.monkey.Monkey
12-31 09:12:05.223  1972  1972 W Monkey  : args: [-p, com.supercell.brawlstars, -c, android.intent.category.LAUNCHER, 1]
12-31 09:12:05.223  1972  1972 W Monkey  :  arg: "-p"
12-31 09:12:05.223  1972  1972 W Monkey  :  arg: "com.supercell.brawlstars"
12-31 09:12:05.223  1972  1972 W Monkey  :  arg: "-c"
12-31 09:12:05.223  1972  1972 W Monkey  :  arg: "android.intent.category.LAUNCHER"
12-31 09:12:05.223  1972  1972 W Monkey  :  arg: "1"
12-31 09:12:05.223  1972  1972 W Monkey  : data="com.supercell.brawlstars"
12-31 09:12:05.223  1972  1972 W Monkey  : data="android.intent.category.LAUNCHER"
--------- beginning of system
12-31 09:12:05.228   386   417 W BroadcastQueue: Skipping deliver [background] BroadcastRecord{2f4cf1c u-1 android.net.conn.CONNECTIVITY_CHANGE} to ReceiverList{4fee725 1972 (unknown name)/0/u-1 remote:a1073ee}: process gone or crashing
12-31 09:12:05.230  1972  1972 W Monkey  : ** SYS_KEYS has no physical keys but with factor 2.0%.
12-31 09:12:05.230  1972  1972 I app_process: System.exit called, status: -5
12-31 09:12:05.230  1972  1972 I AndroidRuntime: VM exiting with result code -5.
12-31 09:12:07.838   130   162 E Netd    : Failed to dump IPv4 sockets struct tcp_info: No such file or directory
12-31 09:12:07.838   130   162 E TcpSocketMonitor: Failed to poll TCP socket info: No such file or directory
12-31 09:12:18.061   743   943 E TcpSocketTracker: Expect to get family 10 SOCK_DIAG_BY_FAMILY message but get 2
12-31 09:12:18.061   743   943 E TcpSocketTracker: Expect to get family 2 SOCK_DIAG_BY_FAMILY message but get 2
12-31 09:12:37.838   130   162 E Netd    : Failed to dump IPv4 sockets struct tcp_info: No such file or directory
12-31 09:12:37.838   130   162 E TcpSocketMonitor: Failed to poll TCP socket info: No such file or directory
12-31 09:12:38.064   743   943 E TcpSocketTracker: Expect to get family 10 SOCK_DIAG_BY_FAMILY message but get 2
12-31 09:12:38.065   743   943 E TcpSocketTracker: Expect to get family 2 SOCK_DIAG_BY_FAMILY message but get 2
12-31 09:12:58.079   743   943 E TcpSocketTracker: Expect to get family 10 SOCK_DIAG_BY_FAMILY message but get 2
12-31 09:12:58.079   743   943 E TcpSocketTracker: Expect to get family 2 SOCK_DIAG_BY_FAMILY message but get 2
12-31 09:13:00.002    82    82 D hwcomposer: VSYNC event status:1
12-31 09:13:00.194    82    82 D hwcomposer: VSYNC event status:0
screenshot: game-test-artifacts/redroid-game-r2.png
redroid round2 alive=0 qoG=0
REDROID_RESULT: CRASHED_EARLY alive_polls=0 qoG=0 (round1 alive=0 qoG=0)
OVERALL: FAILED
==> done. DROIDLOOM=[ENV_BLOCKED (==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state)] REDROID=[CRASHED_EARLY alive_polls=0 qoG=0 (round1 alive=0 qoG=0)] OVERALL=FAILED

---
## Run 52937788199 — 2026-12-31T09:23:15Z — sha bde206d
DROIDLOOM_REDROID_TEST v3 host_date=2026-12-31T09:17:21Z runner_kernel=7.0.0-1020-azure arch=x86_64
==> --- environment ---
df: /dev/root       145G   42G  103G  29% /
mem: Mem:            15Gi       863Mi        11Gi        44Mi       3.1Gi        14Gi
dri: card1 
binderfs_dir: ls: cannot access '/sys/fs/binderfs': No such file or directory 
kernel_config_binder: CONFIG_ANDROID_BINDERFS=m 
user_session: running runtime_dir=/run/user/1001
game dir listing: game-apks-arm64/com.supercell.brawlstars@arm64-v8a.xapk 
unpacked bundle game-apks-arm64/com.supercell.brawlstars@arm64-v8a.xapk -> game-apks-unpacked/config.ja.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/install_time_asset_pack.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.in.apk 
game apks: game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk 
==> run (<=600s): sudo apt-get update -y
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Hit:2 http://azure.archive.ubuntu.com/ubuntu noble InRelease
Get:6 https://packages.microsoft.com/ubuntu/24.04/prod noble InRelease [3600 B]
Get:3 http://azure.archive.ubuntu.com/ubuntu noble-updates InRelease [126 kB]
Get:4 http://azure.archive.ubuntu.com/ubuntu noble-backports InRelease [126 kB]
Get:5 http://azure.archive.ubuntu.com/ubuntu noble-security InRelease [126 kB]
Get:7 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 Packages [1597 kB]
Get:8 http://azure.archive.ubuntu.com/ubuntu noble-updates/main Translation-en [336 kB]
Get:15 https://packages.microsoft.com/ubuntu/24.04/prod noble/main amd64 Packages [1040 kB]
Get:18 https://packages.microsoft.com/ubuntu/24.04/prod noble/main armhf Packages [12.7 kB]
Get:9 http://azure.archive.ubuntu.com/ubuntu noble-updates/universe amd64 Packages [1762 kB]
Get:27 https://packages.microsoft.com/ubuntu/24.04/prod noble/main arm64 Packages [962 kB]
Get:10 http://azure.archive.ubuntu.com/ubuntu noble-updates/universe Translation-en [366 kB]
Get:11 http://azure.archive.ubuntu.com/ubuntu noble-updates/restricted amd64 Packages [2153 kB]
Get:12 http://azure.archive.ubuntu.com/ubuntu noble-updates/restricted Translation-en [488 kB]
Get:13 http://azure.archive.ubuntu.com/ubuntu noble-updates/multiverse amd64 Packages [50.9 kB]
Get:14 http://azure.archive.ubuntu.com/ubuntu noble-updates/multiverse Translation-en [15.2 kB]
Get:16 http://azure.archive.ubuntu.com/ubuntu noble-backports/main amd64 Packages [64.9 kB]
Get:17 http://azure.archive.ubuntu.com/ubuntu noble-backports/universe amd64 Packages [34.8 kB]
Get:19 http://azure.archive.ubuntu.com/ubuntu noble-security/main amd64 Packages [1349 kB]
Get:20 http://azure.archive.ubuntu.com/ubuntu noble-security/main Translation-en [265 kB]
Get:21 http://azure.archive.ubuntu.com/ubuntu noble-security/universe amd64 Packages [1300 kB]
Get:22 http://azure.archive.ubuntu.com/ubuntu noble-security/universe Translation-en [278 kB]
Get:23 http://azure.archive.ubuntu.com/ubuntu noble-security/restricted amd64 Packages [2043 kB]
Get:24 http://azure.archive.ubuntu.com/ubuntu noble-security/restricted Translation-en [467 kB]
Get:25 http://azure.archive.ubuntu.com/ubuntu noble-security/multiverse amd64 Packages [46.0 kB]
Get:26 http://azure.archive.ubuntu.com/ubuntu noble-security/multiverse Translation-en [13.3 kB]
Fetched 15.0 MB in 1s (12.5 MB/s)
Reading package lists...
==> run (<=300s): sudo DEBIAN_FRONTEND=noninteractive apt-get install -y adb
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  android-libbase android-libboringssl android-libcutils android-liblog
  android-libziparchive android-sdk-platform-tools-common libprotobuf32t64
The following NEW packages will be installed:
  adb android-libbase android-libboringssl android-libcutils android-liblog
  android-libziparchive android-sdk-platform-tools-common libprotobuf32t64
0 upgraded, 8 newly installed, 0 to remove and 257 not upgraded.
Need to get 2147 kB of archives.
After this operation, 6731 kB of additional disk space will be used.
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Get:2 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-liblog amd64 1:34.0.4-1build3 [35.8 kB]
Get:3 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libbase amd64 1:34.0.4-1build3 [99.0 kB]
Get:4 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libboringssl amd64 14.0.0+r11-4build1 [729 kB]
Get:5 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libcutils amd64 1:34.0.4-1build3 [35.7 kB]
Get:6 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libziparchive amd64 1:34.0.4-1build3 [40.7 kB]
Get:7 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libprotobuf32t64 amd64 3.21.12-8.2ubuntu0.4 [923 kB]
Get:8 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 adb amd64 1:34.0.4-1build3 [278 kB]
Get:9 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-sdk-platform-tools-common all 28.0.2+9 [6402 B]
Fetched 2147 kB in 0s (26.5 MB/s)
Selecting previously unselected package android-liblog:amd64.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 217194 files and directories currently installed.)
Preparing to unpack .../0-android-liblog_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-liblog:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libbase:amd64.
Preparing to unpack .../1-android-libbase_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libbase:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libboringssl:amd64.
Preparing to unpack .../2-android-libboringssl_14.0.0+r11-4build1_amd64.deb ...
Unpacking android-libboringssl:amd64 (14.0.0+r11-4build1) ...
Selecting previously unselected package android-libcutils:amd64.
Preparing to unpack .../3-android-libcutils_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libcutils:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libziparchive:amd64.
Preparing to unpack .../4-android-libziparchive_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libziparchive:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package libprotobuf32t64:amd64.
Preparing to unpack .../5-libprotobuf32t64_3.21.12-8.2ubuntu0.4_amd64.deb ...
Unpacking libprotobuf32t64:amd64 (3.21.12-8.2ubuntu0.4) ...
Selecting previously unselected package adb.
Preparing to unpack .../6-adb_1%3a34.0.4-1build3_amd64.deb ...
Unpacking adb (1:34.0.4-1build3) ...
Selecting previously unselected package android-sdk-platform-tools-common.
Preparing to unpack .../7-android-sdk-platform-tools-common_28.0.2+9_all.deb ...
Unpacking android-sdk-platform-tools-common (28.0.2+9) ...
Setting up libprotobuf32t64:amd64 (3.21.12-8.2ubuntu0.4) ...
Setting up android-sdk-platform-tools-common (28.0.2+9) ...
Setting up android-liblog:amd64 (1:34.0.4-1build3) ...
Setting up android-libboringssl:amd64 (14.0.0+r11-4build1) ...
Setting up android-libbase:amd64 (1:34.0.4-1build3) ...
Setting up android-libziparchive:amd64 (1:34.0.4-1build3) ...
Setting up android-libcutils:amd64 (1:34.0.4-1build3) ...
Setting up adb (1:34.0.4-1build3) ...
Processing triggers for man-db (2.12.0-4build2) ...
Not building database; man-db/auto-update is not 'true'.
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...

Running kernel seems to be up-to-date.

No services need to be restarted.

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
adb: /usr/bin/adb Android Debug Bridge version 1.0.41
mount: /dev/binderfs: unknown filesystem type 'binderfs'.
       dmesg(1) may have more information after failed mount system call.
binderfs after mount: ls: cannot access '/sys/fs/binderfs': No such file or directory  dev: 
==> starting attempt 1 (Droidloom)...
==> --- attempt 1: Droidloom ---
modprobe: FATAL: Module ashmem_linux not found in directory /lib/modules/7.0.0-1020-azure
after vkms modprobe dri: card0 card1 
==> run (<=120s): curl -fsSL -o /tmp/denial-repo-key.asc https://denialwm.github.io/denial/denial-repo-key.asc
==> run (<=60s): gpg --show-keys --with-fingerprint /tmp/denial-repo-key.asc
gpg: directory '/home/runner/.gnupg' created
gpg: keybox '/home/runner/.gnupg/pubring.kbx' created
pub   ed25519 2026-07-25 [C] [expires: 2031-07-24]
      AE41 08FA 5E91 E26B E0EE  331E 0F5B 3AD1 6E02 3091
uid                      Doctor Logix (Denial Repository Signing) <doctor.logix@gmail.com>
sub   ed25519 2026-07-25 [S] [expires: 2027-07-25]

==> run (<=300s): sudo apt-get update -y
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Hit:6 https://packages.microsoft.com/ubuntu/24.04/prod noble InRelease
Hit:2 http://azure.archive.ubuntu.com/ubuntu noble InRelease
Hit:3 http://azure.archive.ubuntu.com/ubuntu noble-updates InRelease
Hit:4 http://azure.archive.ubuntu.com/ubuntu noble-backports InRelease
Hit:5 http://azure.archive.ubuntu.com/ubuntu noble-security InRelease
Get:7 https://github.com/denialwm/droidloom/releases/download/packages ./ InRelease [531 B]
Get:8 https://github.com/denialwm/droidloom/releases/download/packages ./ Packages [2584 B]
Fetched 3115 B in 1s (5636 B/s)
Reading package lists...
==> run (<=1200s): sudo env DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends droidloom-runtime droidloom-image droidloom-gapps sway grim adb
Reading package lists...
Building dependency tree...
Reading state information...
adb is already the newest version (1:34.0.4-1build3).
The following additional packages will be installed:
  droidloom-base glib-networking glib-networking-common
  glib-networking-services gsettings-desktop-schemas libasyncns0
  libdisplay-info1 libegl-mesa0 libegl1 libflac12t64 libgles2 libinput-bin
  libinput10 libliftoff0 libmp3lame0 libmpg123-0t64 libmtdev1t64 libopus0
  libpipewire-0.3-0t64 libpipewire-0.3-modules libproxy1v5 libpulse0 libroc0.3
  libseat1 libsnapd-glib-2-1 libsndfile1 libsoup-3.0-0 libsoup-3.0-common
  libspa-0.2-modules libspeexdsp1 libvorbisenc2 libwacom-common libwacom9
  libwayland-server0 libwebrtc-audio-processing1 libwlroots12t64
  libxcb-composite0 libxcb-ewmh2 libxcb-icccm4 libxcb-render-util0 libxcb-res0
  libxcb-xinput0 pipewire pipewire-bin pkexec session-migration swaybg
Suggested packages:
  opus-tools pulseaudio libwacom-bin swayidle swaylock xdg-desktop-portal-wlr
  xdg-desktop-portal-gtk
Recommended packages:
  wireplumber mesa-vulkan-drivers libpipewire-0.3-common rtkit wmenu
  sway-backgrounds foot
The following NEW packages will be installed:
  droidloom-base droidloom-gapps droidloom-image droidloom-runtime
  glib-networking glib-networking-common glib-networking-services grim
  gsettings-desktop-schemas libasyncns0 libdisplay-info1 libegl-mesa0 libegl1
  libflac12t64 libgles2 libinput-bin libinput10 libliftoff0 libmp3lame0
  libmpg123-0t64 libmtdev1t64 libopus0 libpipewire-0.3-0t64
  libpipewire-0.3-modules libproxy1v5 libpulse0 libroc0.3 libseat1
  libsnapd-glib-2-1 libsndfile1 libsoup-3.0-0 libsoup-3.0-common
  libspa-0.2-modules libspeexdsp1 libvorbisenc2 libwacom-common libwacom9
  libwayland-server0 libwebrtc-audio-processing1 libwlroots12t64
  libxcb-composite0 libxcb-ewmh2 libxcb-icccm4 libxcb-render-util0 libxcb-res0
  libxcb-xinput0 pipewire pipewire-bin pkexec session-migration sway swaybg
0 upgraded, 52 newly installed, 0 to remove and 257 not upgraded.
Need to get 1284 MB of archives.
After this operation, 1811 MB of additional disk space will be used.
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Get:2 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwebrtc-audio-processing1 amd64 0.3.1-0ubuntu6 [290 kB]
Get:3 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libspa-0.2-modules amd64 1.0.5-1ubuntu3.3 [628 kB]
Get:4 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpipewire-0.3-0t64 amd64 1.0.5-1ubuntu3.3 [252 kB]
Get:5 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libopus0 amd64 1.4-1build1 [208 kB]
Get:6 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libasyncns0 amd64 0.8-6build4 [11.3 kB]
Get:7 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libflac12t64 amd64 1.4.3+ds-2.1ubuntu2 [197 kB]
Get:8 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libmp3lame0 amd64 3.100-6build1 [142 kB]
Get:9 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libmpg123-0t64 amd64 1.32.5-1ubuntu1.1 [169 kB]
Get:10 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libvorbisenc2 amd64 1.3.7-1build3 [80.8 kB]
Get:11 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsndfile1 amd64 1.2.2-1ubuntu5.24.04.3 [210 kB]
Get:12 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpulse0 amd64 1:16.1+dfsg1-2ubuntu10.1 [292 kB]
Get:13 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libspeexdsp1 amd64 1.2.1-1ubuntu3 [43.1 kB]
Get:14 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libroc0.3 amd64 0.3.0+dfsg-7ubuntu2 [247 kB]
Get:15 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libproxy1v5 amd64 0.5.4-4build1 [26.5 kB]
Get:16 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking-common all 2.80.0-1build1 [6702 B]
Get:17 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking-services amd64 2.80.0-1build1 [12.8 kB]
Get:18 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 session-migration amd64 0.3.9build1 [9034 B]
Get:19 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 gsettings-desktop-schemas all 46.1-0ubuntu1 [35.6 kB]
Get:20 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking amd64 2.80.0-1build1 [64.1 kB]
Get:21 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsoup-3.0-common all 3.4.4-5ubuntu0.11 [13.0 kB]
Get:22 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsoup-3.0-0 amd64 3.4.4-5ubuntu0.11 [292 kB]
Get:23 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libsnapd-glib-2-1 amd64 1.64-0ubuntu5 [107 kB]
Get:24 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpipewire-0.3-modules amd64 1.0.5-1ubuntu3.3 [815 kB]
Get:25 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 pipewire-bin amd64 1.0.5-1ubuntu3.3 [365 kB]
Get:26 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 pipewire amd64 1.0.5-1ubuntu3.3 [90.1 kB]
Get:27 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 pkexec amd64 124-2ubuntu1.24.04.4 [15.9 kB]
Get:28 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 grim amd64 1.4.0+ds-2build2 [16.0 kB]
Get:29 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libdisplay-info1 amd64 0.1.1-2build1 [77.3 kB]
Get:30 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libegl-mesa0 amd64 25.2.8-0ubuntu0.24.04.5 [117 kB]
Get:31 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwacom-common all 2.10.0-2 [63.4 kB]
Get:50 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-base 0.1.0-75 [1068 MB]
Get:32 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwacom9 amd64 2.10.0-2 [23.9 kB]
Get:33 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libinput-bin amd64 1.25.0-1ubuntu3.7 [23.6 kB]
Get:34 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libmtdev1t64 amd64 1.1.6-1.1build1 [14.4 kB]
Get:35 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libinput10 amd64 1.25.0-1ubuntu3.7 [133 kB]
Get:36 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libliftoff0 amd64 0.4.1-1 [14.8 kB]
Get:37 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libseat1 amd64 0.8.0-1 [28.3 kB]
Get:38 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwayland-server0 amd64 1.22.0-2.1build1 [33.9 kB]
Get:39 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libegl1 amd64 1.7.0-1build1 [28.7 kB]
Get:40 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libgles2 amd64 1.7.0-1build1 [17.1 kB]
Get:41 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-composite0 amd64 1.15-1ubuntu2 [5304 B]
Get:42 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-ewmh2 amd64 0.4.1-1.1build3 [18.1 kB]
Get:43 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-icccm4 amd64 0.4.1-1.1build3 [10.8 kB]
Get:44 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-render-util0 amd64 0.3.9-1build4 [9608 B]
Get:45 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-res0 amd64 1.15-1ubuntu2 [6682 B]
Get:46 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-xinput0 amd64 1.15-1ubuntu2 [33.2 kB]
Get:47 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libwlroots12t64 amd64 0.17.1-2.1build1 [392 kB]
Get:48 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 swaybg amd64 1.2.0-2build2 [15.8 kB]
Get:49 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 sway amd64 1.9-1build2 [352 kB]
Get:51 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-image 0.1.0-75 [73.9 MB]
Get:52 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-runtime 0.1.0-75 [11.6 MB]
Get:53 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-gapps 4.9.20260513-75 [124 MB]
Fetched 1284 MB in 12s (106 MB/s)
Selecting previously unselected package droidloom-base.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 217255 files and directories currently installed.)
Preparing to unpack .../00-droidloom-base_0.1.0-75_amd64.deb ...
Unpacking droidloom-base (0.1.0-75) ...
Selecting previously unselected package droidloom-image.
Preparing to unpack .../01-droidloom-image_0.1.0-75_amd64.deb ...
Unpacking droidloom-image (0.1.0-75) ...
Selecting previously unselected package libwebrtc-audio-processing1:amd64.
Preparing to unpack .../02-libwebrtc-audio-processing1_0.3.1-0ubuntu6_amd64.deb ...
Unpacking libwebrtc-audio-processing1:amd64 (0.3.1-0ubuntu6) ...
Selecting previously unselected package libspa-0.2-modules:amd64.
Preparing to unpack .../03-libspa-0.2-modules_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libspa-0.2-modules:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package libpipewire-0.3-0t64:amd64.
Preparing to unpack .../04-libpipewire-0.3-0t64_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libpipewire-0.3-0t64:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package libopus0:amd64.
Preparing to unpack .../05-libopus0_1.4-1build1_amd64.deb ...
Unpacking libopus0:amd64 (1.4-1build1) ...
Selecting previously unselected package libasyncns0:amd64.
Preparing to unpack .../06-libasyncns0_0.8-6build4_amd64.deb ...
Unpacking libasyncns0:amd64 (0.8-6build4) ...
Selecting previously unselected package libflac12t64:amd64.
Preparing to unpack .../07-libflac12t64_1.4.3+ds-2.1ubuntu2_amd64.deb ...
Unpacking libflac12t64:amd64 (1.4.3+ds-2.1ubuntu2) ...
Selecting previously unselected package libmp3lame0:amd64.
Preparing to unpack .../08-libmp3lame0_3.100-6build1_amd64.deb ...
Unpacking libmp3lame0:amd64 (3.100-6build1) ...
Selecting previously unselected package libmpg123-0t64:amd64.
Preparing to unpack .../09-libmpg123-0t64_1.32.5-1ubuntu1.1_amd64.deb ...
Unpacking libmpg123-0t64:amd64 (1.32.5-1ubuntu1.1) ...
Selecting previously unselected package libvorbisenc2:amd64.
Preparing to unpack .../10-libvorbisenc2_1.3.7-1build3_amd64.deb ...
Unpacking libvorbisenc2:amd64 (1.3.7-1build3) ...
Selecting previously unselected package libsndfile1:amd64.
Preparing to unpack .../11-libsndfile1_1.2.2-1ubuntu5.24.04.3_amd64.deb ...
Unpacking libsndfile1:amd64 (1.2.2-1ubuntu5.24.04.3) ...
Selecting previously unselected package libpulse0:amd64.
Preparing to unpack .../12-libpulse0_1%3a16.1+dfsg1-2ubuntu10.1_amd64.deb ...
Unpacking libpulse0:amd64 (1:16.1+dfsg1-2ubuntu10.1) ...
Selecting previously unselected package libspeexdsp1:amd64.
Preparing to unpack .../13-libspeexdsp1_1.2.1-1ubuntu3_amd64.deb ...
Unpacking libspeexdsp1:amd64 (1.2.1-1ubuntu3) ...
Selecting previously unselected package libroc0.3:amd64.
Preparing to unpack .../14-libroc0.3_0.3.0+dfsg-7ubuntu2_amd64.deb ...
Unpacking libroc0.3:amd64 (0.3.0+dfsg-7ubuntu2) ...
Selecting previously unselected package libproxy1v5:amd64.
Preparing to unpack .../15-libproxy1v5_0.5.4-4build1_amd64.deb ...
Unpacking libproxy1v5:amd64 (0.5.4-4build1) ...
Selecting previously unselected package glib-networking-common.
Preparing to unpack .../16-glib-networking-common_2.80.0-1build1_all.deb ...
Unpacking glib-networking-common (2.80.0-1build1) ...
Selecting previously unselected package glib-networking-services.
Preparing to unpack .../17-glib-networking-services_2.80.0-1build1_amd64.deb ...
Unpacking glib-networking-services (2.80.0-1build1) ...
Selecting previously unselected package session-migration.
Preparing to unpack .../18-session-migration_0.3.9build1_amd64.deb ...
Unpacking session-migration (0.3.9build1) ...
Selecting previously unselected package gsettings-desktop-schemas.
Preparing to unpack .../19-gsettings-desktop-schemas_46.1-0ubuntu1_all.deb ...
Unpacking gsettings-desktop-schemas (46.1-0ubuntu1) ...
Selecting previously unselected package glib-networking:amd64.
Preparing to unpack .../20-glib-networking_2.80.0-1build1_amd64.deb ...
Unpacking glib-networking:amd64 (2.80.0-1build1) ...
Selecting previously unselected package libsoup-3.0-common.
Preparing to unpack .../21-libsoup-3.0-common_3.4.4-5ubuntu0.11_all.deb ...
Unpacking libsoup-3.0-common (3.4.4-5ubuntu0.11) ...
Selecting previously unselected package libsoup-3.0-0:amd64.
Preparing to unpack .../22-libsoup-3.0-0_3.4.4-5ubuntu0.11_amd64.deb ...
Unpacking libsoup-3.0-0:amd64 (3.4.4-5ubuntu0.11) ...
Selecting previously unselected package libsnapd-glib-2-1:amd64.
Preparing to unpack .../23-libsnapd-glib-2-1_1.64-0ubuntu5_amd64.deb ...
Unpacking libsnapd-glib-2-1:amd64 (1.64-0ubuntu5) ...
Selecting previously unselected package libpipewire-0.3-modules:amd64.
Preparing to unpack .../24-libpipewire-0.3-modules_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libpipewire-0.3-modules:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pipewire-bin.
Preparing to unpack .../25-pipewire-bin_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking pipewire-bin (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pipewire:amd64.
Preparing to unpack .../26-pipewire_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking pipewire:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pkexec.
Preparing to unpack .../27-pkexec_124-2ubuntu1.24.04.4_amd64.deb ...
Unpacking pkexec (124-2ubuntu1.24.04.4) ...
Selecting previously unselected package droidloom-runtime.
Preparing to unpack .../28-droidloom-runtime_0.1.0-75_amd64.deb ...
Unpacking droidloom-runtime (0.1.0-75) ...
Selecting previously unselected package droidloom-gapps.
Preparing to unpack .../29-droidloom-gapps_4.9.20260513-75_amd64.deb ...
Unpacking droidloom-gapps (4.9.20260513-75) ...
Selecting previously unselected package grim.
Preparing to unpack .../30-grim_1.4.0+ds-2build2_amd64.deb ...
Unpacking grim (1.4.0+ds-2build2) ...
Selecting previously unselected package libdisplay-info1:amd64.
Preparing to unpack .../31-libdisplay-info1_0.1.1-2build1_amd64.deb ...
Unpacking libdisplay-info1:amd64 (0.1.1-2build1) ...
Selecting previously unselected package libegl-mesa0:amd64.
Preparing to unpack .../32-libegl-mesa0_25.2.8-0ubuntu0.24.04.5_amd64.deb ...
Unpacking libegl-mesa0:amd64 (25.2.8-0ubuntu0.24.04.5) ...
Selecting previously unselected package libwacom-common.
Preparing to unpack .../33-libwacom-common_2.10.0-2_all.deb ...
Unpacking libwacom-common (2.10.0-2) ...
Selecting previously unselected package libwacom9:amd64.
Preparing to unpack .../34-libwacom9_2.10.0-2_amd64.deb ...
Unpacking libwacom9:amd64 (2.10.0-2) ...
Selecting previously unselected package libinput-bin.
Preparing to unpack .../35-libinput-bin_1.25.0-1ubuntu3.7_amd64.deb ...
Unpacking libinput-bin (1.25.0-1ubuntu3.7) ...
Selecting previously unselected package libmtdev1t64:amd64.
Preparing to unpack .../36-libmtdev1t64_1.1.6-1.1build1_amd64.deb ...
Unpacking libmtdev1t64:amd64 (1.1.6-1.1build1) ...
Selecting previously unselected package libinput10:amd64.
Preparing to unpack .../37-libinput10_1.25.0-1ubuntu3.7_amd64.deb ...
Unpacking libinput10:amd64 (1.25.0-1ubuntu3.7) ...
Selecting previously unselected package libliftoff0:amd64.
Preparing to unpack .../38-libliftoff0_0.4.1-1_amd64.deb ...
Unpacking libliftoff0:amd64 (0.4.1-1) ...
Selecting previously unselected package libseat1:amd64.
Preparing to unpack .../39-libseat1_0.8.0-1_amd64.deb ...
Unpacking libseat1:amd64 (0.8.0-1) ...
Selecting previously unselected package libwayland-server0:amd64.
Preparing to unpack .../40-libwayland-server0_1.22.0-2.1build1_amd64.deb ...
Unpacking libwayland-server0:amd64 (1.22.0-2.1build1) ...
Selecting previously unselected package libegl1:amd64.
Preparing to unpack .../41-libegl1_1.7.0-1build1_amd64.deb ...
Unpacking libegl1:amd64 (1.7.0-1build1) ...
Selecting previously unselected package libgles2:amd64.
Preparing to unpack .../42-libgles2_1.7.0-1build1_amd64.deb ...
Unpacking libgles2:amd64 (1.7.0-1build1) ...
Selecting previously unselected package libxcb-composite0:amd64.
Preparing to unpack .../43-libxcb-composite0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-composite0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libxcb-ewmh2:amd64.
Preparing to unpack .../44-libxcb-ewmh2_0.4.1-1.1build3_amd64.deb ...
Unpacking libxcb-ewmh2:amd64 (0.4.1-1.1build3) ...
Selecting previously unselected package libxcb-icccm4:amd64.
Preparing to unpack .../45-libxcb-icccm4_0.4.1-1.1build3_amd64.deb ...
Unpacking libxcb-icccm4:amd64 (0.4.1-1.1build3) ...
Selecting previously unselected package libxcb-render-util0:amd64.
Preparing to unpack .../46-libxcb-render-util0_0.3.9-1build4_amd64.deb ...
Unpacking libxcb-render-util0:amd64 (0.3.9-1build4) ...
Selecting previously unselected package libxcb-res0:amd64.
Preparing to unpack .../47-libxcb-res0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-res0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libxcb-xinput0:amd64.
Preparing to unpack .../48-libxcb-xinput0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-xinput0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libwlroots12t64:amd64.
Preparing to unpack .../49-libwlroots12t64_0.17.1-2.1build1_amd64.deb ...
Unpacking libwlroots12t64:amd64 (0.17.1-2.1build1) ...
Selecting previously unselected package swaybg.
Preparing to unpack .../50-swaybg_1.2.0-2build2_amd64.deb ...
Unpacking swaybg (1.2.0-2build2) ...
Selecting previously unselected package sway.
Preparing to unpack .../51-sway_1.9-1build2_amd64.deb ...
Unpacking sway (1.9-1build2) ...
Setting up libliftoff0:amd64 (0.4.1-1) ...
Setting up libwayland-server0:amd64 (1.22.0-2.1build1) ...
Setting up libxcb-res0:amd64 (1.15-1ubuntu2) ...
Setting up session-migration (0.3.9build1) ...
Created symlink /etc/systemd/user/graphical-session-pre.target.wants/session-migration.service → /usr/lib/systemd/user/session-migration.service.
Setting up libproxy1v5:amd64 (0.5.4-4build1) ...
Setting up libdisplay-info1:amd64 (0.1.1-2build1) ...
Setting up libxcb-xinput0:amd64 (1.15-1ubuntu2) ...
Setting up libwebrtc-audio-processing1:amd64 (0.3.1-0ubuntu6) ...
Setting up pkexec (124-2ubuntu1.24.04.4) ...
Setting up libxcb-render-util0:amd64 (0.3.9-1build4) ...
Setting up libxcb-icccm4:amd64 (0.4.1-1.1build3) ...
Setting up libsoup-3.0-common (3.4.4-5ubuntu0.11) ...
Setting up libmpg123-0t64:amd64 (1.32.5-1ubuntu1.1) ...
Setting up libegl-mesa0:amd64 (25.2.8-0ubuntu0.24.04.5) ...
Setting up libgles2:amd64 (1.7.0-1build1) ...
Setting up libspa-0.2-modules:amd64 (1.0.5-1ubuntu3.3) ...
Setting up libopus0:amd64 (1.4-1build1) ...
Setting up swaybg (1.2.0-2build2) ...
Setting up droidloom-base (0.1.0-75) ...
Setting up libxcb-composite0:amd64 (1.15-1ubuntu2) ...
Setting up libmtdev1t64:amd64 (1.1.6-1.1build1) ...
Setting up libasyncns0:amd64 (0.8-6build4) ...
Setting up droidloom-image (0.1.0-75) ...
Setting up libspeexdsp1:amd64 (1.2.1-1ubuntu3) ...
Setting up libegl1:amd64 (1.7.0-1build1) ...
Setting up grim (1.4.0+ds-2build2) ...
Setting up libxcb-ewmh2:amd64 (0.4.1-1.1build3) ...
Setting up libflac12t64:amd64 (1.4.3+ds-2.1ubuntu2) ...
Setting up libseat1:amd64 (0.8.0-1) ...
Setting up glib-networking-common (2.80.0-1build1) ...
Setting up libpipewire-0.3-0t64:amd64 (1.0.5-1ubuntu3.3) ...
Setting up libmp3lame0:amd64 (3.100-6build1) ...
Setting up libvorbisenc2:amd64 (1.3.7-1build3) ...
Setting up libwacom-common (2.10.0-2) ...
Setting up gsettings-desktop-schemas (46.1-0ubuntu1) ...
Setting up glib-networking-services (2.80.0-1build1) ...
Setting up libwacom9:amd64 (2.10.0-2) ...
Setting up libroc0.3:amd64 (0.3.0+dfsg-7ubuntu2) ...
Setting up libinput-bin (1.25.0-1ubuntu3.7) ...
Setting up libsndfile1:amd64 (1.2.2-1ubuntu5.24.04.3) ...
Setting up libinput10:amd64 (1.25.0-1ubuntu3.7) ...
Setting up libpulse0:amd64 (1:16.1+dfsg1-2ubuntu10.1) ...
Setting up libwlroots12t64:amd64 (0.17.1-2.1build1) ...
Setting up sway (1.9-1build2) ...
Processing triggers for man-db (2.12.0-4build2) ...
Not building database; man-db/auto-update is not 'true'.
Processing triggers for libglib2.0-0t64:amd64 (2.80.0-6ubuntu3.10) ...
Processing triggers for udev (255.4-1ubuntu8.19) ...
Setting up glib-networking:amd64 (2.80.0-1build1) ...
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...
Setting up libsoup-3.0-0:amd64 (3.4.4-5ubuntu0.11) ...
Setting up libsnapd-glib-2-1:amd64 (1.64-0ubuntu5) ...
Setting up libpipewire-0.3-modules:amd64 (1.0.5-1ubuntu3.3) ...
Setting up pipewire-bin (1.0.5-1ubuntu3.3) ...
Setting up pipewire:amd64 (1.0.5-1ubuntu3.3) ...
Created symlink /etc/systemd/user/default.target.wants/filter-chain.service → /usr/lib/systemd/user/filter-chain.service.
Created symlink /etc/systemd/user/sockets.target.wants/pipewire.socket → /usr/lib/systemd/user/pipewire.socket.
Created symlink /etc/systemd/user/default.target.wants/pipewire.service → /usr/lib/systemd/user/pipewire.service.
Setting up droidloom-runtime (0.1.0-75) ...
Droidloom is installed and stopped. Run droidloomctl start as your desktop user.
First start may request administrator authentication to create /etc/droidloom configuration, the service authorization rule, and Android data files under /var/lib/droidloom. Builds and subsequent starts do not need sudo.
Setting up droidloom-gapps (4.9.20260513-75) ...
Droidloom is installed and stopped. Run droidloomctl start as your desktop user.
First start may request administrator authentication to create /etc/droidloom configuration, the service authorization rule, and Android data files under /var/lib/droidloom. Builds and subsequent starts do not need sudo.
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...

Running kernel seems to be up-to-date.

No services need to be restarted.

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
==> run (<=120s): droidloomctl --version
droidloomctl 0.1.0
==> run (<=60s): systemctl --user status --no-pager -n 5
● runnervmdxvd2
    State: running
    Units: 177 loaded (incl. loaded aliases)
     Jobs: 0 queued
   Failed: 0 units
    Since: Thu 2026-12-31 09:05:06 UTC; 13min ago
  systemd: 255.4-1ubuntu8.19
   CGroup: /user.slice/user-1001.slice/user@1001.service
           ├─init.scope
           │ ├─ 989 /usr/lib/systemd/systemd --user
           │ └─1029 "(sd-pam)"
           └─session.slice
             └─dbus.service
               └─3944 /usr/bin/dbus-daemon --session --address=systemd: --nofork --nopidfile --systemd-activation --syslog-only
sway socket: /run/user/1001/wayland-1
==> run (<=60s): droidloomctl gpu
GPU choice auto: Droidloom needs an AMD, Intel, NVIDIA, Qualcomm Adreno or Arm Mali GPU: no GPU matches auto; found: none. Configuration was not changed.
Choose with: droidloomctl gpu auto|amd|intel|nvidia|qualcomm|mali|PCI-ADDRESS
==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state
Droidloom package setup failed: Droidloom needs an AMD, Intel, NVIDIA, Qualcomm Adreno or Arm Mali GPU: no GPU matches auto; found: none. Configuration was not changed.
DROIDLOOM_RESULT: ENV_BLOCKED (==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state)
==> run (<=120s): droidloomctl stop
Waiting for Droidloom services to stop (up to 160 seconds)...
Droidloom is stopped
==> starting attempt 2 (Redroid)...
==> --- attempt 2: Redroid (Android in Docker) ---
modprobe: FATAL: Module ashmem_linux not found in directory /lib/modules/7.0.0-1020-azure
==> run (<=900s): docker pull redroid/redroid:12.0.0_64only-latest
12.0.0_64only-latest: Pulling from redroid/redroid
5c0109100969: Pulling fs layer
5c0109100969: Verifying Checksum
5c0109100969: Download complete
5c0109100969: Pull complete
Digest: sha256:a6c464bbedcf1dcb67dbf91f329fbb19bee5b50631f0ca6bda6ed7c41b0e64e2
Status: Downloaded newer image for redroid/redroid:12.0.0_64only-latest
docker.io/redroid/redroid:12.0.0_64only-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data:/data redroid/redroid:12.0.0_64only-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
f3f4305c5019220a9b9a2e85479a040efa6b0617e544d7eeb290f61255d42379
* daemon not running; starting now at tcp:5037
* daemon started successfully
connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid boot_completed=1 after 50s
==> redroid props (detection evidence):
prop ro.kernel.qemu=
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,arm64-v8a
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.build.fingerprint=redroid/redroid_x86_64_only/redroid_x86_64_only:12/SP1A.210812.016.C2/eng.frank.20240527.145941:userdebug/test-keys
prop ro.product.model=redroid12_x86_64_only
uname_m=x86_64
install filtered apks: game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk  
Success
redroid install ok=1
==> run (<=120s): adb -s 127.0.0.1:5555 shell dumpsys package com.supercell.brawlstars
Activity Resolver Table:
  Schemes:
      http:
        efc4626 com.supercell.brawlstars/.GameApp filter 373a8bd
          Action: "android.intent.action.VIEW"
          Category: "android.intent.category.DEFAULT"
          Category: "android.intent.category.BROWSABLE"
          Scheme: "http"
          Scheme: "https"
          Authority: "link.brawlstars.com": -1
          Authority: "link.brawlstars.com": -1
          Authority: "link-staging.brawlstars.com": -1
          Authority: "link-staging.brawlstars.com": -1
          AutoVerify=true
      https:
        efc4626 com.supercell.brawlstars/.GameApp filter 373a8bd
          Action: "android.intent.action.VIEW"
          Category: "android.intent.category.DEFAULT"
          Category: "android.intent.category.BROWSABLE"
          Scheme: "http"
          Scheme: "https"
          Authority: "link.brawlstars.com": -1
          Authority: "link.brawlstars.com": -1
          Authority: "link-staging.brawlstars.com": -1
          Authority: "link-staging.brawlstars.com": -1
          AutoVerify=true
        efc4626 com.supercell.brawlstars/.GameApp filter 4d69eb2
          Action: "android.intent.action.VIEW"
          Category: "android.intent.category.DEFAULT"
          Category: "android.intent.category.BROWSABLE"
          Scheme: "https"
          Authority: "brawlstars.onelink.me": -1
          Authority: "play.brawlstars.com": -1
          Path: "PatternMatcher{PREFIX: /XKTM}"
          Path: "PatternMatcher{PREFIX: /XKTM}"
          AutoVerify=true
      kakaogame241121:
        efc4626 com.supercell.brawlstars/.GameApp filter 367fe03
          Action: "android.intent.action.VIEW"
          Category: "android.intent.category.DEFAULT"
          Category: "android.intent.category.BROWSABLE"
          Scheme: "kakaogame241121"
      brawlstars:
        efc4626 com.supercell.brawlstars/.GameApp filter b93b814
          Action: "android.intent.action.VIEW"
          Category: "android.intent.category.DEFAULT"
          Category: "android.intent.category.BROWSABLE"
          Scheme: "brawlstars"
      kakaod509a010c29a8768bcc216071a43fa9b:
        efc4626 com.supercell.brawlstars/.GameApp filter bfe4180
          Action: "android.intent.action.VIEW"
          Category: "android.intent.category.DEFAULT"
          Category: "android.intent.category.BROWSABLE"
          Scheme: "kakaod509a010c29a8768bcc216071a43fa9b"
        efc4626 com.supercell.brawlstars/.GameApp filter c3713b9
          Action: "android.intent.action.VIEW"
          Category: "android.intent.category.DEFAULT"
          Category: "android.intent.category.BROWSABLE"
          Scheme: "kakaod509a010c29a8768bcc216071a43fa9b"
          Authority: "kakaolink": -1
        efc4626 com.supercell.brawlstars/.GameApp filter 58bf3fe
          Action: "android.intent.action.VIEW"
          Category: "android.intent.category.DEFAULT"
          Category: "android.intent.category.BROWSABLE"
          Scheme: "kakaod509a010c29a8768bcc216071a43fa9b"
          Authority: "kakaostory": -1

  Non-Data Actions:
      android.intent.action.MAIN:
        efc4626 com.supercell.brawlstars/.GameApp filter 62da267
          Action: "android.intent.action.MAIN"
          Category: "android.intent.category.LAUNCHER"

Receiver Resolver Table:
  Non-Data Actions:
      androidx.profileinstaller.action.SAVE_PROFILE:
        9612a7b com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 1f884d6
          Action: "androidx.profileinstaller.action.SAVE_PROFILE"
      EXTRA_CHOSEN_COMPONENT:
        562775f com.supercell.brawlstars/dev.fluttercommunity.plus.share.SharePlusPendingIntent filter dc5f5ac
          Action: "EXTRA_CHOSEN_COMPONENT"
      androidx.profileinstaller.action.INSTALL_PROFILE:
        9612a7b com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter f72c098
          Action: "androidx.profileinstaller.action.INSTALL_PROFILE"
      com.google.android.c2dm.intent.RECEIVE:
        d2c3275 com.supercell.brawlstars/com.google.firebase.iid.FirebaseInstanceIdReceiver filter eaf520a
          Action: "com.google.android.c2dm.intent.RECEIVE"
      androidx.profileinstaller.action.SKIP_FILE:
        9612a7b com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 81a80f1
          Action: "androidx.profileinstaller.action.SKIP_FILE"
      androidx.profileinstaller.action.BENCHMARK_OPERATION:
        9612a7b com.supercell.brawlstars/androidx.profileinstaller.ProfileInstallReceiver filter 2cdf357
          Action: "androidx.profileinstaller.action.BENCHMARK_OPERATION"

Service Resolver Table:
  Non-Data Actions:
      com.google.firebase.MESSAGING_EVENT:
        e1f4e44 com.supercell.brawlstars/com.supercell.titan.PushMessageService filter 9c53b2d
          Action: "com.google.firebase.MESSAGING_EVENT"
        2d01862 com.supercell.brawlstars/com.google.firebase.messaging.FirebaseMessagingService filter 7d46df3
          Action: "com.google.firebase.MESSAGING_EVENT"
          mPriority=-500, mOrder=0, mHasStaticPartialTypes=false, mHasDynamicPartialTypes=false

Domain verification status:
  com.supercell.brawlstars:
    ID: a4c73511-2ef7-45e9-b6e2-a58e4236b4e8
    Signatures: [73:1A:29:E8:0B:7C:A8:9C:7E:9B:39:D3:81:82:1E:E8:DC:CD:1B:04:56:78:2F:78:86:50:94:5E:7D:60:D8:D3]
    Domain verification state:
      play.brawlstars.com: none
      link.brawlstars.com: none
      brawlstars.onelink.me: none
      link-staging.brawlstars.com: none
    User all:
      Verification link handling allowed: true
      Selection state:
        Disabled:
          play.brawlstars.com
          link.brawlstars.com
          brawlstars.onelink.me
          link-staging.brawlstars.com

Permissions:
  Permission [com.supercell.brawlstars.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION] (de57cb):
    sourcePackage=com.supercell.brawlstars
    uid=10070 gids=[] type=0 prot=signature
    perm=PermissionInfo{f6d6ba8 com.supercell.brawlstars.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION}

Registered ContentProviders:
  com.supercell.brawlstars/com.google.mlkit.common.internal.MlKitInitProvider:
    Provider{ad04e66 com.supercell.brawlstars/com.google.mlkit.common.internal.MlKitInitProvider}
  com.supercell.brawlstars/com.google.firebase.provider.FirebaseInitProvider:
    Provider{b78a5a7 com.supercell.brawlstars/com.google.firebase.provider.FirebaseInitProvider}
  com.supercell.brawlstars/com.google.android.gms.games.provider.PlayGamesInitProvider:
    Provider{b019a54 com.supercell.brawlstars/com.google.android.gms.games.provider.PlayGamesInitProvider}
  com.supercell.brawlstars/com.supercell.titan.NativeSharingFileProvider:
    Provider{dac7dfd com.supercell.brawlstars/com.supercell.titan.NativeSharingFileProvider}
  com.supercell.brawlstars/androidx.startup.InitializationProvider:
    Provider{f82eaf2 com.supercell.brawlstars/androidx.startup.InitializationProvider}
  com.supercell.brawlstars/dev.fluttercommunity.plus.share.ShareFileProvider:
    Provider{77ff543 com.supercell.brawlstars/dev.fluttercommunity.plus.share.ShareFileProvider}
  com.supercell.brawlstars/io.sentry.android.core.SentryPerformanceProvider:
    Provider{30807c0 com.supercell.brawlstars/io.sentry.android.core.SentryPerformanceProvider}
  com.supercell.brawlstars/io.sentry.android.core.SentryInitProvider:
    Provider{b47fcf9 com.supercell.brawlstars/io.sentry.android.core.SentryInitProvider}
  com.supercell.brawlstars/zendesk.messaging.android.internal.ZendeskFileProvider:
    Provider{e50c43e com.supercell.brawlstars/zendesk.messaging.android.internal.ZendeskFileProvider}
  com.supercell.brawlstars/com.supercell.id.scid_plugin.platform_interface.SharedDataContentProvider:
    Provider{a22a29f com.supercell.brawlstars/com.supercell.id.scid_plugin.platform_interface.SharedDataContentProvider}
  com.supercell.brawlstars/io.sentry.ndk.SentryNdkPreloadProvider:
    Provider{445dfec com.supercell.brawlstars/io.sentry.ndk.SentryNdkPreloadProvider}

ContentProvider Authorities:
  [com.supercell.brawlstars.id.shareddata]:
    Provider{a22a29f com.supercell.brawlstars/com.supercell.id.scid_plugin.platform_interface.SharedDataContentProvider}
      applicationInfo=ApplicationInfo{8826fb5 com.supercell.brawlstars}
  [com.supercell.brawlstars.zendesk.messaging.provider]:
    Provider{e50c43e com.supercell.brawlstars/zendesk.messaging.android.internal.ZendeskFileProvider}
      applicationInfo=ApplicationInfo{890e64a com.supercell.brawlstars}
  [com.supercell.brawlstars.SentryPerformanceProvider]:
    Provider{30807c0 com.supercell.brawlstars/io.sentry.android.core.SentryPerformanceProvider}
      applicationInfo=ApplicationInfo{318c9bb com.supercell.brawlstars}
  [com.supercell.brawlstars.SentryInitProvider]:
    Provider{b47fcf9 com.supercell.brawlstars/io.sentry.android.core.SentryInitProvider}
      applicationInfo=ApplicationInfo{a70ed8 com.supercell.brawlstars}
  [com.supercell.brawlstars.SentryNdkPreloadProvider]:
    Provider{445dfec com.supercell.brawlstars/io.sentry.ndk.SentryNdkPreloadProvider}
      applicationInfo=ApplicationInfo{b75231 com.supercell.brawlstars}
  [com.supercell.brawlstars.nativesharing.fileprovider]:
    Provider{dac7dfd com.supercell.brawlstars/com.supercell.titan.NativeSharingFileProvider}
      applicationInfo=ApplicationInfo{bff1d16 com.supercell.brawlstars}
  [com.supercell.brawlstars.flutter.share_provider]:
    Provider{77ff543 com.supercell.brawlstars/dev.fluttercommunity.plus.share.ShareFileProvider}
      applicationInfo=ApplicationInfo{b804697 com.supercell.brawlstars}
  [com.supercell.brawlstars.playgamesinitprovider]:
    Provider{b019a54 com.supercell.brawlstars/com.google.android.gms.games.provider.PlayGamesInitProvider}
      applicationInfo=ApplicationInfo{aea4084 com.supercell.brawlstars}
  [com.supercell.brawlstars.mlkitinitprovider]:
    Provider{ad04e66 com.supercell.brawlstars/com.google.mlkit.common.internal.MlKitInitProvider}
      applicationInfo=ApplicationInfo{f7de06d com.supercell.brawlstars}
  [com.supercell.brawlstars.androidx-startup]:
    Provider{f82eaf2 com.supercell.brawlstars/androidx.startup.InitializationProvider}
      applicationInfo=ApplicationInfo{447f4a2 com.supercell.brawlstars}
  [com.supercell.brawlstars.firebaseinitprovider]:
    Provider{b78a5a7 com.supercell.brawlstars/com.google.firebase.provider.FirebaseInitProvider}
      applicationInfo=ApplicationInfo{678b533 com.supercell.brawlstars}

Key Set Manager:
  [com.supercell.brawlstars]
      Signing KeySets: 9

Packages:
  Package [com.supercell.brawlstars] (10ce0f0):
    userId=10070
    pkg=Package{8a51669 com.supercell.brawlstars}
    codePath=/data/app/~~16Vr51mL8Ca1SG8PvHvZVg==/com.supercell.brawlstars-BwUPo9OgSshtsgS4tZ7vqA==
    resourcePath=/data/app/~~16Vr51mL8Ca1SG8PvHvZVg==/com.supercell.brawlstars-BwUPo9OgSshtsgS4tZ7vqA==
    legacyNativeLibraryDir=/data/app/~~16Vr51mL8Ca1SG8PvHvZVg==/com.supercell.brawlstars-BwUPo9OgSshtsgS4tZ7vqA==/lib
    extractNativeLibs=true
    primaryCpuAbi=null
    secondaryCpuAbi=null
    cpuAbiOverride=null
    versionCode=70888 minSdk=24 targetSdk=36
    minExtensionVersions=[]
    versionName=70.888
    usesNonSdkApi=false
    splits=[base, config.ar, config.de, config.en, config.es, config.fr, config.hi, config.in, config.it, config.ja, config.ko, config.my, config.pt, config.ru, config.th, config.tr, config.tvdpi, config.vi, config.zh]
    apkSigningVersion=3
    applicationInfo=PackageImpl{8a51669 com.supercell.brawlstars}
    flags=[ HAS_CODE ALLOW_CLEAR_USER_DATA ALLOW_BACKUP KILL_AFTER_RESTORE ]
    privateFlags=[ PRIVATE_FLAG_ACTIVITIES_RESIZE_MODE_RESIZEABLE_VIA_SDK_VERSION ALLOW_AUDIO_PLAYBACK_CAPTURE HAS_DOMAIN_URLS PARTIALLY_DIRECT_BOOT_AWARE PRIVATE_FLAG_ALLOW_NATIVE_HEAP_POINTER_TAGGING ]
    forceQueryable=false
    queriesIntents=[Intent { act=android.media.action.IMAGE_CAPTURE }, Intent { act=android.intent.action.GET_CONTENT dat=content://*/* typ=*/* }, Intent { act=android.intent.action.VIEW dat=mailto:xx }, Intent { act=android.intent.action.VIEW dat=tel:xx }, Intent { act=android.intent.action.VIEW dat=http:///... }, Intent { act=android.intent.action.VIEW dat=https:///... }, Intent { act=android.support.customtabs.action.CustomTabsService }, Intent { act=com.android.vending.billing.InAppBillingService.BIND }, Intent { act=com.google.android.apps.play.billingtestcompanion.BillingOverrideService.BIND }, Intent { act=com.appsflyer.referrer.INSTALL_PROVIDER }, Intent { act=android.accessibilityservice.AccessibilityService }]
    dataDir=/data/user/0/com.supercell.brawlstars
    supportsScreens=[medium, large, xlarge, resizeable, anyDensity]
    usesOptionalLibraries:
      app-inputmapping
      androidx.window.extensions
      androidx.window.sidecar
      android.ext.adservices
    timeStamp=2026-12-31 09:18:53
    firstInstallTime=2026-12-31 09:18:53
    lastUpdateTime=2026-12-31 09:18:53
    signatures=PackageSignatures{954b8ee version:3, signatures:[5099cf75], past signatures:[]}
    installPermissionsFixed=false
    pkgFlags=[ HAS_CODE ALLOW_CLEAR_USER_DATA ALLOW_BACKUP KILL_AFTER_RESTORE ]
    declared permissions:
      com.supercell.brawlstars.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION: prot=signature, INSTALLED
    requested permissions:
      android.permission.INTERNET
      android.permission.ACCESS_NETWORK_STATE
      android.permission.WAKE_LOCK
      android.permission.CHANGE_WIFI_STATE
      android.permission.ACCESS_WIFI_STATE
      com.android.vending.BILLING
      android.permission.VIBRATE
      android.permission.POST_NOTIFICATIONS
      android.permission.READ_BASIC_PHONE_STATE
      com.google.android.gms.permission.AD_ID
      android.permission.DOWNLOAD_WITHOUT_NOTIFICATION
      android.permission.READ_EXTERNAL_STORAGE
      android.permission.USE_BIOMETRIC
      android.permission.USE_FINGERPRINT
      com.google.android.providers.gsf.permission.READ_GSERVICES
      com.supercell.id.SHARED_DATA_ACCESS
      android.permission.CAMERA
      com.google.android.finsky.permission.BIND_GET_INSTALL_REFERRER_SERVICE
      com.google.android.c2dm.permission.RECEIVE
      android.permission.ACCESS_ADSERVICES_ATTRIBUTION
      android.permission.ACCESS_ADSERVICES_AD_ID
      com.samsung.android.mapsagent.permission.READ_APP_INFO
      com.huawei.appmarket.service.commondata.permission.GET_COMMON_DATA
      com.supercell.brawlstars.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION
      com.android.vending.CHECK_LICENSE
    install permissions:
      android.permission.DOWNLOAD_WITHOUT_NOTIFICATION: granted=true
      com.supercell.brawlstars.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION: granted=true
      android.permission.INTERNET: granted=true
      android.permission.CHANGE_WIFI_STATE: granted=true
      android.permission.ACCESS_NETWORK_STATE: granted=true
      android.permission.USE_FINGERPRINT: granted=true
      android.permission.VIBRATE: granted=true
      android.permission.ACCESS_WIFI_STATE: granted=true
      android.permission.USE_BIOMETRIC: granted=true
      android.permission.WAKE_LOCK: granted=true
    User 0: ceDataInode=2640562 installed=true hidden=false suspended=false distractionFlags=0 stopped=true notLaunched=true enabled=0 instant=false virtual=false
      gids=[3003]
      runtime permissions:
        android.permission.READ_EXTERNAL_STORAGE: granted=false, flags=[ USER_SENSITIVE_WHEN_GRANTED|USER_SENSITIVE_WHEN_DENIED|RESTRICTION_INSTALLER_EXEMPT]
        android.permission.CAMERA: granted=false, flags=[ USER_SENSITIVE_WHEN_GRANTED|USER_SENSITIVE_WHEN_DENIED]

Queries:
  system apps queryable: false
  queries via package name:
  queries via intent:
    com.supercell.brawlstars:
      com.android.contacts
      com.android.camera2
      com.android.gallery3d
      org.chromium.webview_shell
      com.android.music
  queryable via interaction:
    User 0:
  queryable via uses-library:

Package Changes:
  Sequence number=17
  User 0:
    seq=0, package=com.android.permissioncontroller
    seq=1, package=com.android.systemui
    seq=3, package=com.android.bluetooth
    seq=4, package=com.android.provision
    seq=5, package=com.android.settings
    seq=7, package=com.android.traceur
    seq=8, package=com.android.calendar
    seq=9, package=com.android.camera2
    seq=11, package=com.android.gallery3d
    seq=12, package=com.android.inputmethod.latin
    seq=13, package=com.android.nfc
    seq=15, package=com.android.statementservice
    seq=16, package=com.supercell.brawlstars


Dexopt state:
  [com.supercell.brawlstars]
    path: /data/app/~~16Vr51mL8Ca1SG8PvHvZVg==/com.supercell.brawlstars-BwUPo9OgSshtsgS4tZ7vqA==/base.apk
      x86_64: [status=run-from-apk] [reason=unknown]


Compiler stats:
  [com.supercell.brawlstars]
    (No recorded stats)
Snapshot statistics
   Unrecorded-hits: 626  Cork-level: 0
   Summary stats               TotBlds     TotUsed     TotCork     BigBlds    ShortLvd     TotTime     MaxTime
          0:24         now         259       40841           0           0          31           7           2
          0:24         now         259       40841           0           0          31           7           2

   Build times                  <= 1ms      <= 2ms      <= 5ms     <= 10ms     <= 20ms     <= 50ms    <= 100ms     > 100ms
          0:24         now         258           1           0           0           0           0           0           0
          0:24         now         258           1           0           0           0           0           0           0

   Use counters                   <= 1        <= 2        <= 5       <= 10       <= 20       <= 50      <= 100       > 100
          0:24         now          17           2          11         124          36          20          11          37
          0:24         now          17           2          11         124          36          20          11          37
==> launching game on redroid...
launcher component: com.supercell.brawlstars/.GameApp
==> run (<=120s): adb -s 127.0.0.1:5555 shell am start -W -n com.supercell.brawlstars/.GameApp
Starting: Intent { cmp=com.supercell.brawlstars/.GameApp }
Status: ok
LaunchState: UNKNOWN (0)
Activity: com.supercell.brawlstars/.GameApp
WaitTime: 66
Complete
fastpoll t=+2s pid=none
fastpoll t=+4s pid=none
fastpoll t=+6s pid=none
fastpoll t=+8s pid=none
fastpoll t=+10s pid=none
observe[redroid] t=+10s pid=none alive_polls=0
observe[redroid] t=+20s pid=none alive_polls=0
observe[redroid] t=+30s pid=none alive_polls=0
observe[redroid] t=+40s pid=none alive_polls=0
observe[redroid] t=+50s pid=none alive_polls=0
observe[redroid] t=+60s pid=none alive_polls=0
12-31 09:18:31.174   362   411 I dvm_lock_sample: [system_server,1,android.display,96,ActivityManagerService.java,15944,void com.android.server.am.ActivityManagerService$LocalService.broadcastGlobalConfigurationChanged(int, boolean),-,11992,int com.android.server.am.ActivityManagerService.bindIsolatedService(android.app.IApplicationThread, android.os.IBinder, android.content.Intent, java.lang.String, android.app.IServiceConnection, int, java.lang.String, java.lang.String, int),19]
12-31 09:18:31.174   362   907 I dvm_lock_sample: [system_server,1,Binder:362_A,96,ContentProviderHelper.java,622,void com.android.server.am.ContentProviderHelper.publishContentProviders(android.app.IApplicationThread, java.util.List),ActivityManagerService.java,11992,int com.android.server.am.ActivityManagerService.bindIsolatedService(android.app.IApplicationThread, android.os.IBinder, android.content.Intent, java.lang.String, android.app.IServiceConnection, int, java.lang.String, java.lang.String, int),19]
12-31 09:18:54.015   362   362 I notification_cancel_all: [1000,362,com.supercell.brawlstars,0,0,0,5,NULL]
12-31 09:18:54.096   362   390 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-31 09:18:54.101   362   390 I wm_create_activity: [0,108614058,11,com.supercell.brawlstars/.GameApp,NULL,NULL,NULL,268435456]
12-31 09:18:54.103   549   615 D StartingSurfaceDrawer: addSplashScreen com.supercell.brawlstars theme=7f120256 task=11 suggestType=3
12-31 09:18:54.113   362   418 I am_proc_start: [0,1907,10070,com.supercell.brawlstars,pre-top-activity,{com.supercell.brawlstars/com.supercell.brawlstars.GameApp}]
12-31 09:18:54.113   362   418 I ActivityManager: Start proc 1907:com.supercell.brawlstars/u0a70 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:18:54.124   362   532 I am_proc_bound: [0,1907,com.supercell.brawlstars]
12-31 09:18:54.125   362   532 I wm_restart_activity: [0,108614058,11,com.supercell.brawlstars/.GameApp]
12-31 09:18:54.125   362   532 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 09:18:54.160  1907  1907 D AndroidRuntime: Shutting down VM
12-31 09:18:54.160  1907  1907 E AndroidRuntime: FATAL EXCEPTION: main
12-31 09:18:54.160  1907  1907 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 1907
12-31 09:18:54.160  1907  1907 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: library "libsupercell_brawlstars.so" not found
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1656)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at tlb.A.a(Unknown Source:2)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at tlb.A.b(Unknown Source:3)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at tlb.A.a(Unknown Source:29)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at tlb.A.d(Unknown Source:10)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at tlb.A.<clinit>(Unknown Source:2)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at tlb.A.d(Unknown Source:0)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:262)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:975)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1062)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1310)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3011)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3003)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at android.app.ActivityThread.handleBindApplication(ActivityThread.java:6626)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at android.app.ActivityThread.access$1500(ActivityThread.java:247)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at android.app.ActivityThread$H.handleMessage(ActivityThread.java:2057)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at android.os.Handler.dispatchMessage(Handler.java:106)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at android.os.Looper.loopOnce(Looper.java:201)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at android.os.Looper.loop(Looper.java:288)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at android.app.ActivityThread.main(ActivityThread.java:7842)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at java.lang.reflect.Method.invoke(Native Method)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:548)
12-31 09:18:54.160  1907  1907 E AndroidRuntime: 	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:1003)
12-31 09:18:54.160   362   532 I am_crash: [1907,0,com.supercell.brawlstars,954842180,java.lang.UnsatisfiedLinkError,dlopen failed: library "libsupercell_brawlstars.so" not found,Runtime.java,1077]
12-31 09:18:54.161   362   532 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-31 09:18:54.161   362   532 I wm_finish_activity: [0,108614058,11,com.supercell.brawlstars/.GameApp,force-crash]
12-31 09:18:54.161   362   532 I wm_pause_activity: [0,108614058,com.supercell.brawlstars/.GameApp,userLeaving=false,finish]
12-31 09:18:54.162  1907  1907 I Process : Sending signal. PID: 1907 SIG: 9
12-31 09:18:54.162   362   411 I sysui_multi_action: [757,1144,758,7,806,com.supercell.brawlstars,871,com.supercell.brawlstars.GameApp]
12-31 09:18:54.168   362   532 I ActivityManager: Process com.supercell.brawlstars (pid 1907) has died: fg  TOP 
12-31 09:18:54.168   362   532 I am_proc_died: [0,1907,com.supercell.brawlstars,0,2]
12-31 09:18:54.168   112   112 I Zygote  : Process 1907 exited due to signal 9 (Killed)
12-31 09:18:54.434   362   412 W InputManager-JNI: Input channel object 'ab8194d Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-31 09:18:54.467   362   412 I wm_task_removed: [11,removeChild:removeChild last r=ActivityRecord{67951aa u0 com.supercell.brawlstars/.GameApp t-1 f}} in t=Task{e16478b #11 type=standard A=10070:com.supercell.brawlstars U=0 visible=false mode=fullscreen translucent=true sz=0}]
12-31 09:18:54.601    93    93 I sf_frame_dur: [Splash Screen com.supercell.brawlstars#0,4,2,0,0,0,0,0]
12-31 09:18:54.661   362   411 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{67951aa u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-31 09:19:04.014   362   452 I ActivityManager: Killing 1527:com.android.dynsystem/1000 (adj 985): empty #17
12-31 09:19:04.015   362   452 I ActivityManager: Killing 1116:com.android.deskclock/u0a49 (adj 985): empty #18
12-31 09:19:04.020   112   112 I Zygote  : Process 1527 exited due to signal 9 (Killed)
12-31 09:19:04.021   112   112 I Zygote  : Process 1116 exited due to signal 9 (Killed)
12-31 09:19:09.043   362   390 I ActivityManager: Killing 1544:com.android.dynsystem:dynsystem/1000 (adj 975): empty #17
12-31 09:19:09.048   112   112 I Zygote  : Process 1544 exited due to signal 9 (Killed)
screenshot: game-test-artifacts/redroid-game.png
redroid round1 alive=0 qoG=1
==> redroid round2: patch build.prop in-container (setprop ro.* is rejected), bind-mount, soft-reboot
==> run (<=300s): docker exec redroid-bs sh -c 
    id
    mkdir -p /data/local/tmp/props
    for d in system vendor product system_ext odm; do
      if [ -f /$d/build.prop ]; then cp /$d/build.prop /data/local/tmp/props/$d.build.prop; fi
    done
    ls -la /data/local/tmp/props
    for f in /data/local/tmp/props/*.build.prop; do
      sed -i "s/^ro.product.model=.*/ro.product.model=Pixel 6/" "$f"
      sed -i "s/^ro.product.device=.*/ro.product.device=oriole/" "$f"
      sed -i "s/^ro.product.name=.*/ro.product.name=oriole/" "$f"
      sed -i "s/^ro.product.brand=.*/ro.product.brand=google/" "$f"
      sed -i "s/^ro.product.manufacturer=.*/ro.product.manufacturer=Google/" "$f"
      sed -i "s/^ro.build.product=.*/ro.build.product=oriole/" "$f"
      sed -i "s|^ro.build.fingerprint=.*|ro.build.fingerprint=google/oriole/oriole:12/SP1A.210812.016.C2/9985184:user/release-keys|" "$f"
      sed -i "s/^ro.build.type=.*/ro.build.type=user/" "$f"
      sed -i "s/^ro.build.tags=.*/ro.build.tags=release-keys/" "$f"
      sed -i "s/^ro.hardware=.*/ro.hardware=qcom/" "$f"
      sed -i "s/^ro.dalvik.vm.native.bridge=.*/ro.dalvik.vm.native.bridge=/" "$f"
    done
    grep -E "ro.product.model|ro.build.fingerprint" /data/local/tmp/props/*.build.prop
    for d in system vendor product system_ext odm; do
      if [ -f /data/local/tmp/props/$d.build.prop ]; then mount --bind /data/local/tmp/props/$d.build.prop /$d/build.prop; fi
    done
    echo bind-mounted-ok
    grep -E "ro.product.model" /system/build.prop /vendor/build.prop 2>/dev/null
  
uid=0(root) gid=0(root) groups=0(root)
total 20
drwxr-xr-x 2 root  root  4096 2026-12-31 09:20 .
drwxrwx--x 3 shell shell 4096 2026-12-31 09:20 ..
-rw------- 1 root  root  4459 2026-12-31 09:20 system.build.prop
-rw------- 1 root  root  3361 2026-12-31 09:20 vendor.build.prop
bind-mounted-ok
==> run (<=120s): adb -s 127.0.0.1:5555 shell reboot
already connected to 127.0.0.1:5555
redroid round2 soft-reboot boot_completed=1 after 10s
already connected to 127.0.0.1:5555
after-spoof prop ro.product.model=redroid12_x86_64_only
after-spoof prop ro.product.device=redroid_x86_64_only
after-spoof prop ro.build.fingerprint=redroid/redroid_x86_64_only/redroid_x86_64_only:12/SP1A.210812.016.C2/eng.frank.20240527.145941:userdebug/test-keys
after-spoof prop ro.hardware=redroid
after-spoof prop ro.dalvik.vm.native.bridge=libnb.so
launcher component: com.supercell.brawlstars/.GameApp
==> run (<=120s): adb -s 127.0.0.1:5555 shell am start -W -n com.supercell.brawlstars/.GameApp
Starting: Intent { cmp=com.supercell.brawlstars/.GameApp }
Status: ok
LaunchState: UNKNOWN (0)
Activity: com.supercell.brawlstars/.GameApp
WaitTime: 57
Complete
fastpoll t=+2s pid=none
fastpoll t=+4s pid=none
fastpoll t=+6s pid=none
fastpoll t=+8s pid=none
fastpoll t=+10s pid=none
observe[redroid] t=+10s pid=none alive_polls=0
observe[redroid] t=+20s pid=none alive_polls=0
observe[redroid] t=+30s pid=none alive_polls=0
observe[redroid] t=+40s pid=none alive_polls=0
observe[redroid] t=+50s pid=none alive_polls=0
observe[redroid] t=+60s pid=none alive_polls=0
12-31 09:18:31.174   362   411 I dvm_lock_sample: [system_server,1,android.display,96,ActivityManagerService.java,15944,void com.android.server.am.ActivityManagerService$LocalService.broadcastGlobalConfigurationChanged(int, boolean),-,11992,int com.android.server.am.ActivityManagerService.bindIsolatedService(android.app.IApplicationThread, android.os.IBinder, android.content.Intent, java.lang.String, android.app.IServiceConnection, int, java.lang.String, java.lang.String, int),19]
12-31 09:18:31.174   362   907 I dvm_lock_sample: [system_server,1,Binder:362_A,96,ContentProviderHelper.java,622,void com.android.server.am.ContentProviderHelper.publishContentProviders(android.app.IApplicationThread, java.util.List),ActivityManagerService.java,11992,int com.android.server.am.ActivityManagerService.bindIsolatedService(android.app.IApplicationThread, android.os.IBinder, android.content.Intent, java.lang.String, android.app.IServiceConnection, int, java.lang.String, java.lang.String, int),19]
12-31 09:18:54.015   362   362 I notification_cancel_all: [1000,362,com.supercell.brawlstars,0,0,0,5,NULL]
12-31 09:18:54.101   362   390 I wm_create_activity: [0,108614058,11,com.supercell.brawlstars/.GameApp,NULL,NULL,NULL,268435456]
12-31 09:18:54.113   362   418 I am_proc_start: [0,1907,10070,com.supercell.brawlstars,pre-top-activity,{com.supercell.brawlstars/com.supercell.brawlstars.GameApp}]
12-31 09:18:54.124   362   532 I am_proc_bound: [0,1907,com.supercell.brawlstars]
12-31 09:18:54.125   362   532 I wm_restart_activity: [0,108614058,11,com.supercell.brawlstars/.GameApp]
12-31 09:18:54.125   362   532 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 09:18:54.160   362   532 I am_crash: [1907,0,com.supercell.brawlstars,954842180,java.lang.UnsatisfiedLinkError,dlopen failed: library "libsupercell_brawlstars.so" not found,Runtime.java,1077]
12-31 09:18:54.161   362   532 I wm_finish_activity: [0,108614058,11,com.supercell.brawlstars/.GameApp,force-crash]
12-31 09:18:54.161   362   532 I wm_pause_activity: [0,108614058,com.supercell.brawlstars/.GameApp,userLeaving=false,finish]
12-31 09:18:54.162   362   411 I sysui_multi_action: [757,1144,758,7,806,com.supercell.brawlstars,871,com.supercell.brawlstars.GameApp]
12-31 09:18:54.168   362   532 I am_proc_died: [0,1907,com.supercell.brawlstars,0,2]
12-31 09:18:54.467   362   412 I wm_task_removed: [11,removeChild:removeChild last r=ActivityRecord{67951aa u0 com.supercell.brawlstars/.GameApp t-1 f}} in t=Task{e16478b #11 type=standard A=10070:com.supercell.brawlstars U=0 visible=false mode=fullscreen translucent=true sz=0}]
12-31 09:18:54.601    93    93 I sf_frame_dur: [Splash Screen com.supercell.brawlstars#0,4,2,0,0,0,0,0]
12-31 09:22:05.054   362   362 I notification_cancel_all: [1000,362,com.supercell.brawlstars,0,0,0,5,NULL]
12-31 09:22:05.101   362   659 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-31 09:22:05.104   362   659 I wm_create_activity: [0,213898407,12,com.supercell.brawlstars/.GameApp,NULL,NULL,NULL,268435456]
12-31 09:22:05.105   549   615 D StartingSurfaceDrawer: addSplashScreen com.supercell.brawlstars theme=7f120256 task=12 suggestType=3
12-31 09:22:05.115   362   418 I am_proc_start: [0,2045,10070,com.supercell.brawlstars,pre-top-activity,{com.supercell.brawlstars/com.supercell.brawlstars.GameApp}]
12-31 09:22:05.115   362   418 I ActivityManager: Start proc 2045:com.supercell.brawlstars/u0a70 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:22:05.122   362   481 I am_proc_bound: [0,2045,com.supercell.brawlstars]
12-31 09:22:05.123   362   481 I wm_restart_activity: [0,213898407,12,com.supercell.brawlstars/.GameApp]
12-31 09:22:05.123   362   481 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 09:22:05.155  2045  2045 D AndroidRuntime: Shutting down VM
12-31 09:22:05.155  2045  2045 E AndroidRuntime: FATAL EXCEPTION: main
12-31 09:22:05.155  2045  2045 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 2045
12-31 09:22:05.155  2045  2045 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: library "libsupercell_brawlstars.so" not found
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1656)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at tlb.A.a(Unknown Source:2)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at tlb.A.b(Unknown Source:3)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at tlb.A.a(Unknown Source:29)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at tlb.A.d(Unknown Source:10)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at tlb.A.<clinit>(Unknown Source:2)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at tlb.A.d(Unknown Source:0)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:262)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:975)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1062)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1310)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3011)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3003)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at android.app.ActivityThread.handleBindApplication(ActivityThread.java:6626)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at android.app.ActivityThread.access$1500(ActivityThread.java:247)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at android.app.ActivityThread$H.handleMessage(ActivityThread.java:2057)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at android.os.Handler.dispatchMessage(Handler.java:106)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at android.os.Looper.loopOnce(Looper.java:201)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at android.os.Looper.loop(Looper.java:288)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at android.app.ActivityThread.main(ActivityThread.java:7842)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at java.lang.reflect.Method.invoke(Native Method)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:548)
12-31 09:22:05.155  2045  2045 E AndroidRuntime: 	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:1003)
12-31 09:22:05.155   362   481 I am_crash: [2045,0,com.supercell.brawlstars,954842180,java.lang.UnsatisfiedLinkError,dlopen failed: library "libsupercell_brawlstars.so" not found,Runtime.java,1077]
12-31 09:22:05.156   362   481 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-31 09:22:05.156   362   481 I wm_finish_activity: [0,213898407,12,com.supercell.brawlstars/.GameApp,force-crash]
12-31 09:22:05.156   362   481 I wm_pause_activity: [0,213898407,com.supercell.brawlstars/.GameApp,userLeaving=false,finish]
12-31 09:22:05.157  2045  2045 I Process : Sending signal. PID: 2045 SIG: 9
12-31 09:22:05.157   362   411 I sysui_multi_action: [757,1144,758,7,806,com.supercell.brawlstars,871,com.supercell.brawlstars.GameApp]
12-31 09:22:05.163   362   659 I ActivityManager: Process com.supercell.brawlstars (pid 2045) has died: fg  TOP 
12-31 09:22:05.163   362   659 I am_proc_died: [0,2045,com.supercell.brawlstars,0,2]
12-31 09:22:05.163   112   112 I Zygote  : Process 2045 exited due to signal 9 (Killed)
12-31 09:22:05.434   362   412 W InputManager-JNI: Input channel object '424c4fd Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-31 09:22:05.467   362   412 I wm_task_removed: [12,removeChild:removeChild last r=ActivityRecord{cbfd4a7 u0 com.supercell.brawlstars/.GameApp t-1 f}} in t=Task{788c8bb #12 type=standard A=10070:com.supercell.brawlstars U=0 visible=false mode=fullscreen translucent=true sz=0}]
12-31 09:22:05.536    93    93 I sf_frame_dur: [Splash Screen com.supercell.brawlstars#0,6,1,0,0,0,0,0]
12-31 09:22:05.657   362   411 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{cbfd4a7 u0 com.supercell.brawlstars/.GameApp t-1 f}}
screenshot: game-test-artifacts/redroid-game-r2.png
redroid round2 alive=0 qoG=1
REDROID_RESULT: CRASHED_EARLY alive_polls=0 qoG=1 (round1 alive=0 qoG=1)
OVERALL: FAILED
==> done. DROIDLOOM=[ENV_BLOCKED (==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state)] REDROID=[CRASHED_EARLY alive_polls=0 qoG=1 (round1 alive=0 qoG=1)] OVERALL=FAILED

---
## Run 52939188495 — 2026-12-31T09:30:35Z — sha c218d13
DROIDLOOM_REDROID_TEST v4 host_date=2026-12-31T09:26:38Z runner_kernel=7.0.0-1018-aws arch=x86_64
==> --- environment ---
df: /dev/mapper/cow-root  145G   39G  107G  27% /
mem: Mem:            15Gi       895Mi        11Gi        46Mi       3.1Gi        14Gi
dri: by-path card0 
binderfs_dir: ls: cannot access '/sys/fs/binderfs': No such file or directory 
kernel_config_binder: CONFIG_ANDROID_BINDERFS=m 
user_session: running runtime_dir=/run/user/1001
game dir listing: game-apks-arm64/com.supercell.brawlstars@arm64-v8a.xapk 
unpacked bundle game-apks-arm64/com.supercell.brawlstars@arm64-v8a.xapk -> game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.my.apk game-apks-unpacked/install_time_asset_pack.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.vi.apk 
game apks: game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk 
==> run (<=600s): sudo apt-get update -y
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [152 B]
Hit:2 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble InRelease
Get:3 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates InRelease [126 kB]
Get:4 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-backports InRelease [126 kB]
Get:5 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-security InRelease [126 kB]
Get:6 https://packages.microsoft.com/ubuntu/24.04/prod noble InRelease [3600 B]
Get:7 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/main amd64 Packages [1597 kB]
Get:8 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/main Translation-en [336 kB]
Get:25 https://packages.microsoft.com/ubuntu/24.04/prod noble/main armhf Packages [12.7 kB]
Get:26 https://packages.microsoft.com/ubuntu/24.04/prod noble/main amd64 Packages [1040 kB]
Get:27 https://packages.microsoft.com/ubuntu/24.04/prod noble/main arm64 Packages [962 kB]
Get:9 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/universe amd64 Packages [1762 kB]
Get:10 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/universe Translation-en [366 kB]
Get:11 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/restricted amd64 Packages [2153 kB]
Get:12 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/restricted Translation-en [488 kB]
Get:13 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/multiverse amd64 Packages [50.9 kB]
Get:14 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/multiverse Translation-en [15.2 kB]
Get:15 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-backports/main amd64 Packages [64.9 kB]
Get:16 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-backports/universe amd64 Packages [34.8 kB]
Get:17 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-security/main amd64 Packages [1349 kB]
Get:18 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-security/main Translation-en [265 kB]
Get:19 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-security/universe amd64 Packages [1300 kB]
Get:20 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-security/universe Translation-en [278 kB]
Get:21 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-security/restricted amd64 Packages [2043 kB]
Get:22 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-security/restricted Translation-en [467 kB]
Get:23 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-security/multiverse amd64 Packages [46.0 kB]
Get:24 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-security/multiverse Translation-en [13.3 kB]
Fetched 15.0 MB in 1s (10.8 MB/s)
Reading package lists...
==> run (<=300s): sudo DEBIAN_FRONTEND=noninteractive apt-get install -y adb
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  android-libbase android-libboringssl android-libcutils android-liblog
  android-libziparchive android-sdk-platform-tools-common libprotobuf32t64
The following NEW packages will be installed:
  adb android-libbase android-libboringssl android-libcutils android-liblog
  android-libziparchive android-sdk-platform-tools-common libprotobuf32t64
0 upgraded, 8 newly installed, 0 to remove and 254 not upgraded.
Need to get 2147 kB of archives.
After this operation, 6731 kB of additional disk space will be used.
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [152 B]
Get:2 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/universe amd64 android-liblog amd64 1:34.0.4-1build3 [35.8 kB]
Get:3 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/universe amd64 android-libbase amd64 1:34.0.4-1build3 [99.0 kB]
Get:4 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/universe amd64 android-libboringssl amd64 14.0.0+r11-4build1 [729 kB]
Get:5 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/universe amd64 android-libcutils amd64 1:34.0.4-1build3 [35.7 kB]
Get:6 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/universe amd64 android-libziparchive amd64 1:34.0.4-1build3 [40.7 kB]
Get:7 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/main amd64 libprotobuf32t64 amd64 3.21.12-8.2ubuntu0.4 [923 kB]
Get:8 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/universe amd64 adb amd64 1:34.0.4-1build3 [278 kB]
Get:9 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/universe amd64 android-sdk-platform-tools-common all 28.0.2+9 [6402 B]
Fetched 2147 kB in 0s (17.4 MB/s)
Selecting previously unselected package android-liblog:amd64.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 216822 files and directories currently installed.)
Preparing to unpack .../0-android-liblog_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-liblog:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libbase:amd64.
Preparing to unpack .../1-android-libbase_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libbase:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libboringssl:amd64.
Preparing to unpack .../2-android-libboringssl_14.0.0+r11-4build1_amd64.deb ...
Unpacking android-libboringssl:amd64 (14.0.0+r11-4build1) ...
Selecting previously unselected package android-libcutils:amd64.
Preparing to unpack .../3-android-libcutils_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libcutils:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libziparchive:amd64.
Preparing to unpack .../4-android-libziparchive_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libziparchive:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package libprotobuf32t64:amd64.
Preparing to unpack .../5-libprotobuf32t64_3.21.12-8.2ubuntu0.4_amd64.deb ...
Unpacking libprotobuf32t64:amd64 (3.21.12-8.2ubuntu0.4) ...
Selecting previously unselected package adb.
Preparing to unpack .../6-adb_1%3a34.0.4-1build3_amd64.deb ...
Unpacking adb (1:34.0.4-1build3) ...
Selecting previously unselected package android-sdk-platform-tools-common.
Preparing to unpack .../7-android-sdk-platform-tools-common_28.0.2+9_all.deb ...
Unpacking android-sdk-platform-tools-common (28.0.2+9) ...
Setting up libprotobuf32t64:amd64 (3.21.12-8.2ubuntu0.4) ...
Setting up android-sdk-platform-tools-common (28.0.2+9) ...
Setting up android-liblog:amd64 (1:34.0.4-1build3) ...
Setting up android-libboringssl:amd64 (14.0.0+r11-4build1) ...
Setting up android-libbase:amd64 (1:34.0.4-1build3) ...
Setting up android-libziparchive:amd64 (1:34.0.4-1build3) ...
Setting up android-libcutils:amd64 (1:34.0.4-1build3) ...
Setting up adb (1:34.0.4-1build3) ...
Processing triggers for man-db (2.12.0-4build2) ...
Not building database; man-db/auto-update is not 'true'.
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...

Running kernel seems to be up-to-date.

No services need to be restarted.

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
adb: /usr/bin/adb Android Debug Bridge version 1.0.41
mount: /dev/binderfs: unknown filesystem type 'binderfs'.
       dmesg(1) may have more information after failed mount system call.
binderfs after mount: ls: cannot access '/sys/fs/binderfs': No such file or directory  dev: 
==> starting attempt 1 (Droidloom)...
==> --- attempt 1: Droidloom ---
modprobe: FATAL: Module ashmem_linux not found in directory /lib/modules/7.0.0-1018-aws
after vkms modprobe dri: by-path card0 card1 
==> run (<=120s): curl -fsSL -o /tmp/denial-repo-key.asc https://denialwm.github.io/denial/denial-repo-key.asc
==> run (<=60s): gpg --show-keys --with-fingerprint /tmp/denial-repo-key.asc
gpg: directory '/home/runner/.gnupg' created
gpg: keybox '/home/runner/.gnupg/pubring.kbx' created
pub   ed25519 2026-07-25 [C] [expires: 2031-07-24]
      AE41 08FA 5E91 E26B E0EE  331E 0F5B 3AD1 6E02 3091
uid                      Doctor Logix (Denial Repository Signing) <doctor.logix@gmail.com>
sub   ed25519 2026-07-25 [S] [expires: 2027-07-25]

==> run (<=300s): sudo apt-get update -y
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [152 B]
Hit:2 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble InRelease
Hit:3 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates InRelease
Hit:6 https://packages.microsoft.com/ubuntu/24.04/prod noble InRelease
Hit:4 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-backports InRelease
Hit:5 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-security InRelease
Get:7 https://github.com/denialwm/droidloom/releases/download/packages ./ InRelease [531 B]
Get:8 https://github.com/denialwm/droidloom/releases/download/packages ./ Packages [2584 B]
Fetched 3115 B in 0s (8665 B/s)
Reading package lists...
==> run (<=1200s): sudo env DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends droidloom-runtime droidloom-image droidloom-gapps sway grim adb
Reading package lists...
Building dependency tree...
Reading state information...
adb is already the newest version (1:34.0.4-1build3).
The following additional packages will be installed:
  droidloom-base glib-networking glib-networking-common
  glib-networking-services gsettings-desktop-schemas libasyncns0
  libdisplay-info1 libegl-mesa0 libegl1 libflac12t64 libgles2 libinput-bin
  libinput10 libliftoff0 libmp3lame0 libmpg123-0t64 libmtdev1t64 libopus0
  libpipewire-0.3-0t64 libpipewire-0.3-modules libproxy1v5 libpulse0 libroc0.3
  libseat1 libsnapd-glib-2-1 libsndfile1 libsoup-3.0-0 libsoup-3.0-common
  libspa-0.2-modules libspeexdsp1 libvorbisenc2 libwacom-common libwacom9
  libwayland-server0 libwebrtc-audio-processing1 libwlroots12t64
  libxcb-composite0 libxcb-ewmh2 libxcb-icccm4 libxcb-render-util0 libxcb-res0
  libxcb-xinput0 pipewire pipewire-bin pkexec session-migration swaybg
Suggested packages:
  opus-tools pulseaudio libwacom-bin swayidle swaylock xdg-desktop-portal-wlr
  xdg-desktop-portal-gtk
Recommended packages:
  wireplumber mesa-vulkan-drivers libpipewire-0.3-common rtkit wmenu
  sway-backgrounds foot
The following NEW packages will be installed:
  droidloom-base droidloom-gapps droidloom-image droidloom-runtime
  glib-networking glib-networking-common glib-networking-services grim
  gsettings-desktop-schemas libasyncns0 libdisplay-info1 libegl-mesa0 libegl1
  libflac12t64 libgles2 libinput-bin libinput10 libliftoff0 libmp3lame0
  libmpg123-0t64 libmtdev1t64 libopus0 libpipewire-0.3-0t64
  libpipewire-0.3-modules libproxy1v5 libpulse0 libroc0.3 libseat1
  libsnapd-glib-2-1 libsndfile1 libsoup-3.0-0 libsoup-3.0-common
  libspa-0.2-modules libspeexdsp1 libvorbisenc2 libwacom-common libwacom9
  libwayland-server0 libwebrtc-audio-processing1 libwlroots12t64
  libxcb-composite0 libxcb-ewmh2 libxcb-icccm4 libxcb-render-util0 libxcb-res0
  libxcb-xinput0 pipewire pipewire-bin pkexec session-migration sway swaybg
0 upgraded, 52 newly installed, 0 to remove and 254 not upgraded.
Need to get 1284 MB of archives.
After this operation, 1811 MB of additional disk space will be used.
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [152 B]
Get:2 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libwebrtc-audio-processing1 amd64 0.3.1-0ubuntu6 [290 kB]
Get:3 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/main amd64 libspa-0.2-modules amd64 1.0.5-1ubuntu3.3 [628 kB]
Get:4 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpipewire-0.3-0t64 amd64 1.0.5-1ubuntu3.3 [252 kB]
Get:5 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libopus0 amd64 1.4-1build1 [208 kB]
Get:6 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libasyncns0 amd64 0.8-6build4 [11.3 kB]
Get:7 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libflac12t64 amd64 1.4.3+ds-2.1ubuntu2 [197 kB]
Get:8 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libmp3lame0 amd64 3.100-6build1 [142 kB]
Get:9 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/main amd64 libmpg123-0t64 amd64 1.32.5-1ubuntu1.1 [169 kB]
Get:10 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libvorbisenc2 amd64 1.3.7-1build3 [80.8 kB]
Get:11 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsndfile1 amd64 1.2.2-1ubuntu5.24.04.3 [210 kB]
Get:12 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpulse0 amd64 1:16.1+dfsg1-2ubuntu10.1 [292 kB]
Get:13 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libspeexdsp1 amd64 1.2.1-1ubuntu3 [43.1 kB]
Get:14 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libroc0.3 amd64 0.3.0+dfsg-7ubuntu2 [247 kB]
Get:15 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libproxy1v5 amd64 0.5.4-4build1 [26.5 kB]
Get:16 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking-common all 2.80.0-1build1 [6702 B]
Get:17 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking-services amd64 2.80.0-1build1 [12.8 kB]
Get:18 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 session-migration amd64 0.3.9build1 [9034 B]
Get:19 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/main amd64 gsettings-desktop-schemas all 46.1-0ubuntu1 [35.6 kB]
Get:20 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking amd64 2.80.0-1build1 [64.1 kB]
Get:21 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsoup-3.0-common all 3.4.4-5ubuntu0.11 [13.0 kB]
Get:22 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsoup-3.0-0 amd64 3.4.4-5ubuntu0.11 [292 kB]
Get:23 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libsnapd-glib-2-1 amd64 1.64-0ubuntu5 [107 kB]
Get:24 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpipewire-0.3-modules amd64 1.0.5-1ubuntu3.3 [815 kB]
Get:25 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/main amd64 pipewire-bin amd64 1.0.5-1ubuntu3.3 [365 kB]
Get:26 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/main amd64 pipewire amd64 1.0.5-1ubuntu3.3 [90.1 kB]
Get:27 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/main amd64 pkexec amd64 124-2ubuntu1.24.04.4 [15.9 kB]
Get:28 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/universe amd64 grim amd64 1.4.0+ds-2build2 [16.0 kB]
Get:29 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/universe amd64 libdisplay-info1 amd64 0.1.1-2build1 [77.3 kB]
Get:30 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/main amd64 libegl-mesa0 amd64 25.2.8-0ubuntu0.24.04.5 [117 kB]
Get:31 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libwacom-common all 2.10.0-2 [63.4 kB]
Get:32 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libwacom9 amd64 2.10.0-2 [23.9 kB]
Get:33 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/main amd64 libinput-bin amd64 1.25.0-1ubuntu3.7 [23.6 kB]
Get:34 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libmtdev1t64 amd64 1.1.6-1.1build1 [14.4 kB]
Get:35 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble-updates/main amd64 libinput10 amd64 1.25.0-1ubuntu3.7 [133 kB]
Get:36 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/universe amd64 libliftoff0 amd64 0.4.1-1 [14.8 kB]
Get:37 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/universe amd64 libseat1 amd64 0.8.0-1 [28.3 kB]
Get:38 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libwayland-server0 amd64 1.22.0-2.1build1 [33.9 kB]
Get:39 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libegl1 amd64 1.7.0-1build1 [28.7 kB]
Get:40 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libgles2 amd64 1.7.0-1build1 [17.1 kB]
Get:41 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-composite0 amd64 1.15-1ubuntu2 [5304 B]
Get:50 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-base 0.1.0-75 [1068 MB]
Get:42 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-ewmh2 amd64 0.4.1-1.1build3 [18.1 kB]
Get:43 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-icccm4 amd64 0.4.1-1.1build3 [10.8 kB]
Get:44 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-render-util0 amd64 0.3.9-1build4 [9608 B]
Get:45 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-res0 amd64 1.15-1ubuntu2 [6682 B]
Get:46 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-xinput0 amd64 1.15-1ubuntu2 [33.2 kB]
Get:47 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/universe amd64 libwlroots12t64 amd64 0.17.1-2.1build1 [392 kB]
Get:48 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/universe amd64 swaybg amd64 1.2.0-2build2 [15.8 kB]
Get:49 http://us-east-1.ec2.archive.ubuntu.com/ubuntu noble/universe amd64 sway amd64 1.9-1build2 [352 kB]
Get:51 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-image 0.1.0-75 [73.9 MB]
Get:52 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-runtime 0.1.0-75 [11.6 MB]
Get:53 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-gapps 4.9.20260513-75 [124 MB]
Fetched 1284 MB in 10s (128 MB/s)
Selecting previously unselected package droidloom-base.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 216883 files and directories currently installed.)
Preparing to unpack .../00-droidloom-base_0.1.0-75_amd64.deb ...
Unpacking droidloom-base (0.1.0-75) ...
Selecting previously unselected package droidloom-image.
Preparing to unpack .../01-droidloom-image_0.1.0-75_amd64.deb ...
Unpacking droidloom-image (0.1.0-75) ...
Selecting previously unselected package libwebrtc-audio-processing1:amd64.
Preparing to unpack .../02-libwebrtc-audio-processing1_0.3.1-0ubuntu6_amd64.deb ...
Unpacking libwebrtc-audio-processing1:amd64 (0.3.1-0ubuntu6) ...
Selecting previously unselected package libspa-0.2-modules:amd64.
Preparing to unpack .../03-libspa-0.2-modules_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libspa-0.2-modules:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package libpipewire-0.3-0t64:amd64.
Preparing to unpack .../04-libpipewire-0.3-0t64_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libpipewire-0.3-0t64:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package libopus0:amd64.
Preparing to unpack .../05-libopus0_1.4-1build1_amd64.deb ...
Unpacking libopus0:amd64 (1.4-1build1) ...
Selecting previously unselected package libasyncns0:amd64.
Preparing to unpack .../06-libasyncns0_0.8-6build4_amd64.deb ...
Unpacking libasyncns0:amd64 (0.8-6build4) ...
Selecting previously unselected package libflac12t64:amd64.
Preparing to unpack .../07-libflac12t64_1.4.3+ds-2.1ubuntu2_amd64.deb ...
Unpacking libflac12t64:amd64 (1.4.3+ds-2.1ubuntu2) ...
Selecting previously unselected package libmp3lame0:amd64.
Preparing to unpack .../08-libmp3lame0_3.100-6build1_amd64.deb ...
Unpacking libmp3lame0:amd64 (3.100-6build1) ...
Selecting previously unselected package libmpg123-0t64:amd64.
Preparing to unpack .../09-libmpg123-0t64_1.32.5-1ubuntu1.1_amd64.deb ...
Unpacking libmpg123-0t64:amd64 (1.32.5-1ubuntu1.1) ...
Selecting previously unselected package libvorbisenc2:amd64.
Preparing to unpack .../10-libvorbisenc2_1.3.7-1build3_amd64.deb ...
Unpacking libvorbisenc2:amd64 (1.3.7-1build3) ...
Selecting previously unselected package libsndfile1:amd64.
Preparing to unpack .../11-libsndfile1_1.2.2-1ubuntu5.24.04.3_amd64.deb ...
Unpacking libsndfile1:amd64 (1.2.2-1ubuntu5.24.04.3) ...
Selecting previously unselected package libpulse0:amd64.
Preparing to unpack .../12-libpulse0_1%3a16.1+dfsg1-2ubuntu10.1_amd64.deb ...
Unpacking libpulse0:amd64 (1:16.1+dfsg1-2ubuntu10.1) ...
Selecting previously unselected package libspeexdsp1:amd64.
Preparing to unpack .../13-libspeexdsp1_1.2.1-1ubuntu3_amd64.deb ...
Unpacking libspeexdsp1:amd64 (1.2.1-1ubuntu3) ...
Selecting previously unselected package libroc0.3:amd64.
Preparing to unpack .../14-libroc0.3_0.3.0+dfsg-7ubuntu2_amd64.deb ...
Unpacking libroc0.3:amd64 (0.3.0+dfsg-7ubuntu2) ...
Selecting previously unselected package libproxy1v5:amd64.
Preparing to unpack .../15-libproxy1v5_0.5.4-4build1_amd64.deb ...
Unpacking libproxy1v5:amd64 (0.5.4-4build1) ...
Selecting previously unselected package glib-networking-common.
Preparing to unpack .../16-glib-networking-common_2.80.0-1build1_all.deb ...
Unpacking glib-networking-common (2.80.0-1build1) ...
Selecting previously unselected package glib-networking-services.
Preparing to unpack .../17-glib-networking-services_2.80.0-1build1_amd64.deb ...
Unpacking glib-networking-services (2.80.0-1build1) ...
Selecting previously unselected package session-migration.
Preparing to unpack .../18-session-migration_0.3.9build1_amd64.deb ...
Unpacking session-migration (0.3.9build1) ...
Selecting previously unselected package gsettings-desktop-schemas.
Preparing to unpack .../19-gsettings-desktop-schemas_46.1-0ubuntu1_all.deb ...
Unpacking gsettings-desktop-schemas (46.1-0ubuntu1) ...
Selecting previously unselected package glib-networking:amd64.
Preparing to unpack .../20-glib-networking_2.80.0-1build1_amd64.deb ...
Unpacking glib-networking:amd64 (2.80.0-1build1) ...
Selecting previously unselected package libsoup-3.0-common.
Preparing to unpack .../21-libsoup-3.0-common_3.4.4-5ubuntu0.11_all.deb ...
Unpacking libsoup-3.0-common (3.4.4-5ubuntu0.11) ...
Selecting previously unselected package libsoup-3.0-0:amd64.
Preparing to unpack .../22-libsoup-3.0-0_3.4.4-5ubuntu0.11_amd64.deb ...
Unpacking libsoup-3.0-0:amd64 (3.4.4-5ubuntu0.11) ...
Selecting previously unselected package libsnapd-glib-2-1:amd64.
Preparing to unpack .../23-libsnapd-glib-2-1_1.64-0ubuntu5_amd64.deb ...
Unpacking libsnapd-glib-2-1:amd64 (1.64-0ubuntu5) ...
Selecting previously unselected package libpipewire-0.3-modules:amd64.
Preparing to unpack .../24-libpipewire-0.3-modules_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libpipewire-0.3-modules:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pipewire-bin.
Preparing to unpack .../25-pipewire-bin_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking pipewire-bin (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pipewire:amd64.
Preparing to unpack .../26-pipewire_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking pipewire:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pkexec.
Preparing to unpack .../27-pkexec_124-2ubuntu1.24.04.4_amd64.deb ...
Unpacking pkexec (124-2ubuntu1.24.04.4) ...
Selecting previously unselected package droidloom-runtime.
Preparing to unpack .../28-droidloom-runtime_0.1.0-75_amd64.deb ...
Unpacking droidloom-runtime (0.1.0-75) ...
Selecting previously unselected package droidloom-gapps.
Preparing to unpack .../29-droidloom-gapps_4.9.20260513-75_amd64.deb ...
Unpacking droidloom-gapps (4.9.20260513-75) ...
Selecting previously unselected package grim.
Preparing to unpack .../30-grim_1.4.0+ds-2build2_amd64.deb ...
Unpacking grim (1.4.0+ds-2build2) ...
Selecting previously unselected package libdisplay-info1:amd64.
Preparing to unpack .../31-libdisplay-info1_0.1.1-2build1_amd64.deb ...
Unpacking libdisplay-info1:amd64 (0.1.1-2build1) ...
Selecting previously unselected package libegl-mesa0:amd64.
Preparing to unpack .../32-libegl-mesa0_25.2.8-0ubuntu0.24.04.5_amd64.deb ...
Unpacking libegl-mesa0:amd64 (25.2.8-0ubuntu0.24.04.5) ...
Selecting previously unselected package libwacom-common.
Preparing to unpack .../33-libwacom-common_2.10.0-2_all.deb ...
Unpacking libwacom-common (2.10.0-2) ...
Selecting previously unselected package libwacom9:amd64.
Preparing to unpack .../34-libwacom9_2.10.0-2_amd64.deb ...
Unpacking libwacom9:amd64 (2.10.0-2) ...
Selecting previously unselected package libinput-bin.
Preparing to unpack .../35-libinput-bin_1.25.0-1ubuntu3.7_amd64.deb ...
Unpacking libinput-bin (1.25.0-1ubuntu3.7) ...
Selecting previously unselected package libmtdev1t64:amd64.
Preparing to unpack .../36-libmtdev1t64_1.1.6-1.1build1_amd64.deb ...
Unpacking libmtdev1t64:amd64 (1.1.6-1.1build1) ...
Selecting previously unselected package libinput10:amd64.
Preparing to unpack .../37-libinput10_1.25.0-1ubuntu3.7_amd64.deb ...
Unpacking libinput10:amd64 (1.25.0-1ubuntu3.7) ...
Selecting previously unselected package libliftoff0:amd64.
Preparing to unpack .../38-libliftoff0_0.4.1-1_amd64.deb ...
Unpacking libliftoff0:amd64 (0.4.1-1) ...
Selecting previously unselected package libseat1:amd64.
Preparing to unpack .../39-libseat1_0.8.0-1_amd64.deb ...
Unpacking libseat1:amd64 (0.8.0-1) ...
Selecting previously unselected package libwayland-server0:amd64.
Preparing to unpack .../40-libwayland-server0_1.22.0-2.1build1_amd64.deb ...
Unpacking libwayland-server0:amd64 (1.22.0-2.1build1) ...
Selecting previously unselected package libegl1:amd64.
Preparing to unpack .../41-libegl1_1.7.0-1build1_amd64.deb ...
Unpacking libegl1:amd64 (1.7.0-1build1) ...
Selecting previously unselected package libgles2:amd64.
Preparing to unpack .../42-libgles2_1.7.0-1build1_amd64.deb ...
Unpacking libgles2:amd64 (1.7.0-1build1) ...
Selecting previously unselected package libxcb-composite0:amd64.
Preparing to unpack .../43-libxcb-composite0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-composite0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libxcb-ewmh2:amd64.
Preparing to unpack .../44-libxcb-ewmh2_0.4.1-1.1build3_amd64.deb ...
Unpacking libxcb-ewmh2:amd64 (0.4.1-1.1build3) ...
Selecting previously unselected package libxcb-icccm4:amd64.
Preparing to unpack .../45-libxcb-icccm4_0.4.1-1.1build3_amd64.deb ...
Unpacking libxcb-icccm4:amd64 (0.4.1-1.1build3) ...
Selecting previously unselected package libxcb-render-util0:amd64.
Preparing to unpack .../46-libxcb-render-util0_0.3.9-1build4_amd64.deb ...
Unpacking libxcb-render-util0:amd64 (0.3.9-1build4) ...
Selecting previously unselected package libxcb-res0:amd64.
Preparing to unpack .../47-libxcb-res0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-res0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libxcb-xinput0:amd64.
Preparing to unpack .../48-libxcb-xinput0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-xinput0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libwlroots12t64:amd64.
Preparing to unpack .../49-libwlroots12t64_0.17.1-2.1build1_amd64.deb ...
Unpacking libwlroots12t64:amd64 (0.17.1-2.1build1) ...
Selecting previously unselected package swaybg.
Preparing to unpack .../50-swaybg_1.2.0-2build2_amd64.deb ...
Unpacking swaybg (1.2.0-2build2) ...
Selecting previously unselected package sway.
Preparing to unpack .../51-sway_1.9-1build2_amd64.deb ...
Unpacking sway (1.9-1build2) ...
Setting up libliftoff0:amd64 (0.4.1-1) ...
Setting up libwayland-server0:amd64 (1.22.0-2.1build1) ...
Setting up libxcb-res0:amd64 (1.15-1ubuntu2) ...
Setting up session-migration (0.3.9build1) ...
Created symlink /etc/systemd/user/graphical-session-pre.target.wants/session-migration.service → /usr/lib/systemd/user/session-migration.service.
Setting up libproxy1v5:amd64 (0.5.4-4build1) ...
Setting up libdisplay-info1:amd64 (0.1.1-2build1) ...
Setting up libxcb-xinput0:amd64 (1.15-1ubuntu2) ...
Setting up libwebrtc-audio-processing1:amd64 (0.3.1-0ubuntu6) ...
Setting up pkexec (124-2ubuntu1.24.04.4) ...
Setting up libxcb-render-util0:amd64 (0.3.9-1build4) ...
Setting up libxcb-icccm4:amd64 (0.4.1-1.1build3) ...
Setting up libsoup-3.0-common (3.4.4-5ubuntu0.11) ...
Setting up libmpg123-0t64:amd64 (1.32.5-1ubuntu1.1) ...
Setting up libegl-mesa0:amd64 (25.2.8-0ubuntu0.24.04.5) ...
Setting up libgles2:amd64 (1.7.0-1build1) ...
Setting up libspa-0.2-modules:amd64 (1.0.5-1ubuntu3.3) ...
Setting up libopus0:amd64 (1.4-1build1) ...
Setting up swaybg (1.2.0-2build2) ...
Setting up droidloom-base (0.1.0-75) ...
Setting up libxcb-composite0:amd64 (1.15-1ubuntu2) ...
Setting up libmtdev1t64:amd64 (1.1.6-1.1build1) ...
Setting up libasyncns0:amd64 (0.8-6build4) ...
Setting up droidloom-image (0.1.0-75) ...
Setting up libspeexdsp1:amd64 (1.2.1-1ubuntu3) ...
Setting up libegl1:amd64 (1.7.0-1build1) ...
Setting up grim (1.4.0+ds-2build2) ...
Setting up libxcb-ewmh2:amd64 (0.4.1-1.1build3) ...
Setting up libflac12t64:amd64 (1.4.3+ds-2.1ubuntu2) ...
Setting up libseat1:amd64 (0.8.0-1) ...
Setting up glib-networking-common (2.80.0-1build1) ...
Setting up libpipewire-0.3-0t64:amd64 (1.0.5-1ubuntu3.3) ...
Setting up libmp3lame0:amd64 (3.100-6build1) ...
Setting up libvorbisenc2:amd64 (1.3.7-1build3) ...
Setting up libwacom-common (2.10.0-2) ...
Setting up gsettings-desktop-schemas (46.1-0ubuntu1) ...
Setting up glib-networking-services (2.80.0-1build1) ...
Setting up libwacom9:amd64 (2.10.0-2) ...
Setting up libroc0.3:amd64 (0.3.0+dfsg-7ubuntu2) ...
Setting up libinput-bin (1.25.0-1ubuntu3.7) ...
Setting up libsndfile1:amd64 (1.2.2-1ubuntu5.24.04.3) ...
Setting up libinput10:amd64 (1.25.0-1ubuntu3.7) ...
Setting up libpulse0:amd64 (1:16.1+dfsg1-2ubuntu10.1) ...
Setting up libwlroots12t64:amd64 (0.17.1-2.1build1) ...
Setting up sway (1.9-1build2) ...
Processing triggers for man-db (2.12.0-4build2) ...
Not building database; man-db/auto-update is not 'true'.
Processing triggers for libglib2.0-0t64:amd64 (2.80.0-6ubuntu3.10) ...
Processing triggers for udev (255.4-1ubuntu8.19) ...
Setting up glib-networking:amd64 (2.80.0-1build1) ...
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...
Setting up libsoup-3.0-0:amd64 (3.4.4-5ubuntu0.11) ...
Setting up libsnapd-glib-2-1:amd64 (1.64-0ubuntu5) ...
Setting up libpipewire-0.3-modules:amd64 (1.0.5-1ubuntu3.3) ...
Setting up pipewire-bin (1.0.5-1ubuntu3.3) ...
Setting up pipewire:amd64 (1.0.5-1ubuntu3.3) ...
Created symlink /etc/systemd/user/default.target.wants/filter-chain.service → /usr/lib/systemd/user/filter-chain.service.
Created symlink /etc/systemd/user/sockets.target.wants/pipewire.socket → /usr/lib/systemd/user/pipewire.socket.
Created symlink /etc/systemd/user/default.target.wants/pipewire.service → /usr/lib/systemd/user/pipewire.service.
Setting up droidloom-runtime (0.1.0-75) ...
Droidloom is installed and stopped. Run droidloomctl start as your desktop user.
First start may request administrator authentication to create /etc/droidloom configuration, the service authorization rule, and Android data files under /var/lib/droidloom. Builds and subsequent starts do not need sudo.
Setting up droidloom-gapps (4.9.20260513-75) ...
Droidloom is installed and stopped. Run droidloomctl start as your desktop user.
First start may request administrator authentication to create /etc/droidloom configuration, the service authorization rule, and Android data files under /var/lib/droidloom. Builds and subsequent starts do not need sudo.
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...

Running kernel seems to be up-to-date.

No services need to be restarted.

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
==> run (<=120s): droidloomctl --version
droidloomctl 0.1.0
==> run (<=60s): systemctl --user status --no-pager -n 5
● ip-10-0-133-152
    State: running
    Units: 136 loaded (incl. loaded aliases)
     Jobs: 0 queued
   Failed: 0 units
    Since: Thu 2026-12-31 09:23:54 UTC; 3min 50s ago
  systemd: 255.4-1ubuntu8.19
   CGroup: /user.slice/user-1001.slice/user@1001.service
           ├─init.scope
           │ ├─1126 /usr/lib/systemd/systemd --user
           │ └─1153 "(sd-pam)"
           └─session.slice
             └─dbus.service
               └─3839 /usr/bin/dbus-daemon --session --address=systemd: --nofork --nopidfile --systemd-activation --syslog-only
sway socket: /run/user/1001/wayland-1
==> run (<=60s): droidloomctl gpu
GPU choice auto: Droidloom needs an AMD, Intel, NVIDIA, Qualcomm Adreno or Arm Mali GPU: no GPU matches auto; found: none. Configuration was not changed.
Choose with: droidloomctl gpu auto|amd|intel|nvidia|qualcomm|mali|PCI-ADDRESS
==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state
Droidloom package setup failed: Droidloom needs an AMD, Intel, NVIDIA, Qualcomm Adreno or Arm Mali GPU: no GPU matches auto; found: none. Configuration was not changed.
DROIDLOOM_RESULT: ENV_BLOCKED (==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state)
==> run (<=120s): droidloomctl stop
Waiting for Droidloom services to stop (up to 160 seconds)...
Droidloom is stopped
==> starting attempt 2 (Redroid)...
==> --- redroid attempt image=redroid/redroid:12.0.0_64only-latest label=r12 ---
==> run (<=900s): docker pull redroid/redroid:12.0.0_64only-latest
12.0.0_64only-latest: Pulling from redroid/redroid
5c0109100969: Pulling fs layer
5c0109100969: Verifying Checksum
5c0109100969: Download complete
5c0109100969: Pull complete
Digest: sha256:a6c464bbedcf1dcb67dbf91f329fbb19bee5b50631f0ca6bda6ed7c41b0e64e2
Status: Downloaded newer image for redroid/redroid:12.0.0_64only-latest
docker.io/redroid/redroid:12.0.0_64only-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data-r12:/data redroid/redroid:12.0.0_64only-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
a3480a931631c6abe5b17d7aaf8bfbcd61da356e50f219edbc90157fe1854124
* daemon not running; starting now at tcp:5037
* daemon started successfully
connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid[r12] boot_completed=1 after 50s
==> redroid[r12] props (detection evidence):
prop ro.kernel.qemu=
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,arm64-v8a
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.dalvik.vm.isa.arm64=x86_64
prop ro.build.fingerprint=redroid/redroid_x86_64_only/redroid_x86_64_only:12/SP1A.210812.016.C2/eng.frank.20240527.145941:userdebug/test-keys
prop ro.product.model=redroid12_x86_64_only
uname_m=x86_64
==> run (<=120s): python3 -c import zipfile,sys
for a in sys.argv[1:]:
    try:
        hits=[n for n in zipfile.ZipFile(a).namelist() if n.endswith('libsupercell_brawlstars.so')]
        print('libscan', a, hits)
    except Exception as e:
        print('libscan', a, 'ERR', e) game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
libscan game-apks-unpacked/com.supercell.brawlstars.apk []
libscan game-apks-unpacked/config.ar.apk []
libscan game-apks-unpacked/config.armeabi_v7a.apk ['lib/armeabi-v7a/libsupercell_brawlstars.so']
libscan game-apks-unpacked/config.de.apk []
libscan game-apks-unpacked/config.en.apk []
libscan game-apks-unpacked/config.es.apk []
libscan game-apks-unpacked/config.fr.apk []
libscan game-apks-unpacked/config.hi.apk []
libscan game-apks-unpacked/config.in.apk []
libscan game-apks-unpacked/config.it.apk []
libscan game-apks-unpacked/config.ja.apk []
libscan game-apks-unpacked/config.ko.apk []
libscan game-apks-unpacked/config.my.apk []
libscan game-apks-unpacked/config.pt.apk []
libscan game-apks-unpacked/config.ru.apk []
libscan game-apks-unpacked/config.th.apk []
libscan game-apks-unpacked/config.tr.apk []
libscan game-apks-unpacked/config.tvdpi.apk []
libscan game-apks-unpacked/config.vi.apk []
libscan game-apks-unpacked/config.zh.apk []
libscan game-apks-unpacked/install_time_asset_pack.apk []
install full-minus-abi apks: game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk  
Success
redroid[r12] install ok=1
    codePath=/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==
    legacyNativeLibraryDir=/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/lib
    primaryCpuAbi=null
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/base.apk
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/split_config.ar.apk
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/split_config.de.apk
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/split_config.en.apk
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/split_config.es.apk
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/split_config.fr.apk
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/split_config.hi.apk
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/split_config.in.apk
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/split_config.it.apk
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/split_config.ja.apk
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/split_config.ko.apk
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/split_config.my.apk
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/split_config.pt.apk
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/split_config.ru.apk
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/split_config.th.apk
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/split_config.tr.apk
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/split_config.tvdpi.apk
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/split_config.vi.apk
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/split_config.zh.apk
package:/data/app/~~gJ5q2wjVS9YAppSEWdMG-w==/com.supercell.brawlstars-zp-XD0M6JIKMUJHmLd1RQg==/split_install_time_asset_pack.apk
==> launching game on redroid[r12]...
launcher component: com.supercell.brawlstars/.GameApp
==> run (<=120s): adb -s 127.0.0.1:5555 shell am start -W -n com.supercell.brawlstars/.GameApp
Starting: Intent { cmp=com.supercell.brawlstars/.GameApp }
Status: ok
LaunchState: UNKNOWN (0)
Activity: com.supercell.brawlstars/.GameApp
WaitTime: 68
Complete
fastpoll t=+2s pid=none fast_alive=0
fastpoll t=+4s pid=none fast_alive=0
fastpoll t=+6s pid=none fast_alive=0
fastpoll t=+8s pid=none fast_alive=0
fastpoll t=+10s pid=none fast_alive=0
observe[redroid] t=+10s pid=none alive_polls=0
observe[redroid] t=+20s pid=none alive_polls=0
observe[redroid] t=+30s pid=none alive_polls=0
observe[redroid] t=+40s pid=none alive_polls=0
observe[redroid] t=+50s pid=none alive_polls=0
observe[redroid] t=+60s pid=none alive_polls=0
12-31 09:28:38.484   390   390 I notification_cancel_all: [1000,390,com.supercell.brawlstars,0,0,0,5,NULL]
12-31 09:28:38.586   390  1774 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-31 09:28:38.592   390  1774 I wm_create_activity: [0,114236117,11,com.supercell.brawlstars/.GameApp,NULL,NULL,NULL,268435456]
12-31 09:28:38.593   548   662 D StartingSurfaceDrawer: addSplashScreen com.supercell.brawlstars theme=7f120256 task=11 suggestType=3
12-31 09:28:38.603   390   422 I am_proc_start: [0,1896,10070,com.supercell.brawlstars,pre-top-activity,{com.supercell.brawlstars/com.supercell.brawlstars.GameApp}]
12-31 09:28:38.603   390   422 I ActivityManager: Start proc 1896:com.supercell.brawlstars/u0a70 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:28:38.609   390  1236 I am_proc_bound: [0,1896,com.supercell.brawlstars]
12-31 09:28:38.609   390  1236 I wm_restart_activity: [0,114236117,11,com.supercell.brawlstars/.GameApp]
12-31 09:28:38.610   390  1236 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 09:28:38.649  1896  1896 D AndroidRuntime: Shutting down VM
12-31 09:28:38.649  1896  1896 E AndroidRuntime: FATAL EXCEPTION: main
12-31 09:28:38.649  1896  1896 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 1896
12-31 09:28:38.649  1896  1896 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: library "libsupercell_brawlstars.so" not found
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1656)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at tlb.A.a(Unknown Source:2)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at tlb.A.b(Unknown Source:3)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at tlb.A.a(Unknown Source:29)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at tlb.A.d(Unknown Source:10)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at tlb.A.<clinit>(Unknown Source:2)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at tlb.A.d(Unknown Source:0)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:262)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:975)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1062)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1310)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3011)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3003)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at android.app.ActivityThread.handleBindApplication(ActivityThread.java:6626)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at android.app.ActivityThread.access$1500(ActivityThread.java:247)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at android.app.ActivityThread$H.handleMessage(ActivityThread.java:2057)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at android.os.Handler.dispatchMessage(Handler.java:106)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at android.os.Looper.loopOnce(Looper.java:201)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at android.os.Looper.loop(Looper.java:288)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at android.app.ActivityThread.main(ActivityThread.java:7842)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at java.lang.reflect.Method.invoke(Native Method)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:548)
12-31 09:28:38.649  1896  1896 E AndroidRuntime: 	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:1003)
12-31 09:28:38.649   390  1236 I am_crash: [1896,0,com.supercell.brawlstars,954842180,java.lang.UnsatisfiedLinkError,dlopen failed: library "libsupercell_brawlstars.so" not found,Runtime.java,1077]
12-31 09:28:38.650   390  1236 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-31 09:28:38.650   390  1236 I wm_finish_activity: [0,114236117,11,com.supercell.brawlstars/.GameApp,force-crash]
12-31 09:28:38.651   390  1236 I wm_pause_activity: [0,114236117,com.supercell.brawlstars/.GameApp,userLeaving=false,finish]
12-31 09:28:38.652  1896  1896 I Process : Sending signal. PID: 1896 SIG: 9
12-31 09:28:38.652   390   415 I sysui_multi_action: [757,1144,758,7,806,com.supercell.brawlstars,871,com.supercell.brawlstars.GameApp]
12-31 09:28:38.656   390  1774 I ActivityManager: Process com.supercell.brawlstars (pid 1896) has died: fg  TOP 
12-31 09:28:38.656   390  1774 I am_proc_died: [0,1896,com.supercell.brawlstars,0,2]
12-31 09:28:38.657   116   116 I Zygote  : Process 1896 exited due to signal 9 (Killed)
12-31 09:28:38.662   390   416 W InputManager-JNI: Input channel object 'b84f824 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-31 09:28:38.663   390   416 I wm_task_removed: [11,removeChild:removeChild last r=ActivityRecord{6cf1ad5 u0 com.supercell.brawlstars/.GameApp t-1 f}} in t=Task{2ed1da7 #11 type=standard A=10070:com.supercell.brawlstars U=0 visible=false mode=fullscreen translucent=true sz=0}]
12-31 09:28:39.151   390   415 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{6cf1ad5 u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-31 09:28:53.506   390  1236 I ActivityManager: Killing 1527:com.android.dynsystem:dynsystem/1000 (adj 975): empty #17
12-31 09:28:53.509   116   116 I Zygote  : Process 1527 exited due to signal 9 (Killed)
screenshot: game-test-artifacts/redroid-r12.png
redroid[r12] alive=0 qoG=1 fast_alive=0
redroid r12 verdict: CRASHED_EARLY alive=0 qoG=1 fast=0 img=redroid/redroid:12.0.0_64only-latest fast_alive=0
==> --- redroid attempt image=redroid/redroid:13.0.0_64only-latest label=r13 ---
==> run (<=900s): docker pull redroid/redroid:13.0.0_64only-latest
13.0.0_64only-latest: Pulling from redroid/redroid
2824b019a4a8: Pulling fs layer
2824b019a4a8: Verifying Checksum
2824b019a4a8: Download complete
2824b019a4a8: Pull complete
Digest: sha256:5a42a569ee1d7c71796c0385e906cbaa4c3e0a162a56d9f26b29bdb1befac13b
Status: Downloaded newer image for redroid/redroid:13.0.0_64only-latest
docker.io/redroid/redroid:13.0.0_64only-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data-r13:/data redroid/redroid:13.0.0_64only-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
93455517284d9aadedf22bbff186750b9b1bf86d20b4277f0ebc03fcbc9bc6df
already connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid[r13] boot_completed=1 after 50s
==> redroid[r13] props (detection evidence):
prop ro.kernel.qemu=
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,arm64-v8a
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.dalvik.vm.isa.arm64=x86_64
prop ro.build.fingerprint=redroid/redroid_x86_64_only/redroid_x86_64_only:13/TQ3A.230805.001.S1/eng.frank.20240527.135352:userdebug/test-keys
prop ro.product.model=redroid13_x86_64_only
uname_m=x86_64
==> run (<=120s): python3 -c import zipfile,sys
for a in sys.argv[1:]:
    try:
        hits=[n for n in zipfile.ZipFile(a).namelist() if n.endswith('libsupercell_brawlstars.so')]
        print('libscan', a, hits)
    except Exception as e:
        print('libscan', a, 'ERR', e) game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
libscan game-apks-unpacked/com.supercell.brawlstars.apk []
libscan game-apks-unpacked/config.ar.apk []
libscan game-apks-unpacked/config.armeabi_v7a.apk ['lib/armeabi-v7a/libsupercell_brawlstars.so']
libscan game-apks-unpacked/config.de.apk []
libscan game-apks-unpacked/config.en.apk []
libscan game-apks-unpacked/config.es.apk []
libscan game-apks-unpacked/config.fr.apk []
libscan game-apks-unpacked/config.hi.apk []
libscan game-apks-unpacked/config.in.apk []
libscan game-apks-unpacked/config.it.apk []
libscan game-apks-unpacked/config.ja.apk []
libscan game-apks-unpacked/config.ko.apk []
libscan game-apks-unpacked/config.my.apk []
libscan game-apks-unpacked/config.pt.apk []
libscan game-apks-unpacked/config.ru.apk []
libscan game-apks-unpacked/config.th.apk []
libscan game-apks-unpacked/config.tr.apk []
libscan game-apks-unpacked/config.tvdpi.apk []
libscan game-apks-unpacked/config.vi.apk []
libscan game-apks-unpacked/config.zh.apk []
libscan game-apks-unpacked/install_time_asset_pack.apk []
install full-minus-abi apks: game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk  
adb: failed to finalize session
Failure [INSTALL_FAILED_MISSING_SPLIT: Missing split for com.supercell.brawlstars]
retry install filtered (no asset pack): game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk  
adb: failed to finalize session
Failure [INSTALL_FAILED_MISSING_SPLIT: Missing split for com.supercell.brawlstars]
redroid[r13] install ok=0
redroid r13 verdict: ENV_BLOCKED install redroid/redroid:13.0.0_64only-latest fast_alive=0
REDROID_RESULT: CRASHED_EARLY native-load failed on r12+r13 (spoof round not applicable)
OVERALL: FAILED
==> done. DROIDLOOM=[ENV_BLOCKED (==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state)] REDROID=[CRASHED_EARLY native-load failed on r12+r13 (spoof round not applicable)] OVERALL=FAILED

---
## Run 52940268107 — 2026-12-31T09:46:35Z — sha 2b83060
DROIDLOOM_REDROID_TEST v5 host_date=2026-12-31T09:34:32Z runner_kernel=7.0.0-1020-azure arch=x86_64
==> --- environment ---
df: /dev/root       145G   42G  103G  29% /
mem: Mem:            15Gi       886Mi        11Gi        46Mi       3.1Gi        14Gi
dri: card1 
binderfs_dir: ls: cannot access '/sys/fs/binderfs': No such file or directory 
kernel_config_binder: CONFIG_ANDROID_BINDERFS=m 
user_session: running runtime_dir=/run/user/1001
game dir listing: game-apks-arm64/com.supercell.brawlstars@arm64-v8a.xapk 
unpacked bundle game-apks-arm64/com.supercell.brawlstars@arm64-v8a.xapk -> game-apks-unpacked/config.ja.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/install_time_asset_pack.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.in.apk 
game apks: game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk 
==> run (<=600s): sudo apt-get update -y
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Hit:2 http://azure.archive.ubuntu.com/ubuntu noble InRelease
Get:6 https://packages.microsoft.com/ubuntu/24.04/prod noble InRelease [3600 B]
Get:3 http://azure.archive.ubuntu.com/ubuntu noble-updates InRelease [126 kB]
Get:4 http://azure.archive.ubuntu.com/ubuntu noble-backports InRelease [126 kB]
Get:5 http://azure.archive.ubuntu.com/ubuntu noble-security InRelease [126 kB]
Get:7 https://packages.microsoft.com/ubuntu/24.04/prod noble/main amd64 Packages [1040 kB]
Get:8 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 Packages [1597 kB]
Get:26 https://packages.microsoft.com/ubuntu/24.04/prod noble/main armhf Packages [12.7 kB]
Get:9 http://azure.archive.ubuntu.com/ubuntu noble-updates/main Translation-en [336 kB]
Get:27 https://packages.microsoft.com/ubuntu/24.04/prod noble/main arm64 Packages [962 kB]
Get:10 http://azure.archive.ubuntu.com/ubuntu noble-updates/universe amd64 Packages [1762 kB]
Get:11 http://azure.archive.ubuntu.com/ubuntu noble-updates/universe Translation-en [366 kB]
Get:12 http://azure.archive.ubuntu.com/ubuntu noble-updates/restricted amd64 Packages [2153 kB]
Get:13 http://azure.archive.ubuntu.com/ubuntu noble-updates/restricted Translation-en [488 kB]
Get:14 http://azure.archive.ubuntu.com/ubuntu noble-updates/multiverse amd64 Packages [50.9 kB]
Get:15 http://azure.archive.ubuntu.com/ubuntu noble-updates/multiverse Translation-en [15.2 kB]
Get:16 http://azure.archive.ubuntu.com/ubuntu noble-backports/main amd64 Packages [64.9 kB]
Get:17 http://azure.archive.ubuntu.com/ubuntu noble-backports/universe amd64 Packages [34.8 kB]
Get:18 http://azure.archive.ubuntu.com/ubuntu noble-security/main amd64 Packages [1349 kB]
Get:19 http://azure.archive.ubuntu.com/ubuntu noble-security/main Translation-en [265 kB]
Get:20 http://azure.archive.ubuntu.com/ubuntu noble-security/universe amd64 Packages [1300 kB]
Get:21 http://azure.archive.ubuntu.com/ubuntu noble-security/universe Translation-en [278 kB]
Get:22 http://azure.archive.ubuntu.com/ubuntu noble-security/restricted amd64 Packages [2043 kB]
Get:23 http://azure.archive.ubuntu.com/ubuntu noble-security/restricted Translation-en [467 kB]
Get:24 http://azure.archive.ubuntu.com/ubuntu noble-security/multiverse amd64 Packages [46.0 kB]
Get:25 http://azure.archive.ubuntu.com/ubuntu noble-security/multiverse Translation-en [13.3 kB]
Fetched 15.0 MB in 2s (9253 kB/s)
Reading package lists...
==> run (<=300s): sudo DEBIAN_FRONTEND=noninteractive apt-get install -y adb
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  android-libbase android-libboringssl android-libcutils android-liblog
  android-libziparchive android-sdk-platform-tools-common libprotobuf32t64
The following NEW packages will be installed:
  adb android-libbase android-libboringssl android-libcutils android-liblog
  android-libziparchive android-sdk-platform-tools-common libprotobuf32t64
0 upgraded, 8 newly installed, 0 to remove and 257 not upgraded.
Need to get 2147 kB of archives.
After this operation, 6731 kB of additional disk space will be used.
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Get:2 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-liblog amd64 1:34.0.4-1build3 [35.8 kB]
Get:3 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libbase amd64 1:34.0.4-1build3 [99.0 kB]
Get:4 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libboringssl amd64 14.0.0+r11-4build1 [729 kB]
Get:5 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libcutils amd64 1:34.0.4-1build3 [35.7 kB]
Get:6 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libziparchive amd64 1:34.0.4-1build3 [40.7 kB]
Get:7 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libprotobuf32t64 amd64 3.21.12-8.2ubuntu0.4 [923 kB]
Get:8 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 adb amd64 1:34.0.4-1build3 [278 kB]
Get:9 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-sdk-platform-tools-common all 28.0.2+9 [6402 B]
Fetched 2147 kB in 0s (17.3 MB/s)
Selecting previously unselected package android-liblog:amd64.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 217194 files and directories currently installed.)
Preparing to unpack .../0-android-liblog_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-liblog:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libbase:amd64.
Preparing to unpack .../1-android-libbase_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libbase:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libboringssl:amd64.
Preparing to unpack .../2-android-libboringssl_14.0.0+r11-4build1_amd64.deb ...
Unpacking android-libboringssl:amd64 (14.0.0+r11-4build1) ...
Selecting previously unselected package android-libcutils:amd64.
Preparing to unpack .../3-android-libcutils_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libcutils:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libziparchive:amd64.
Preparing to unpack .../4-android-libziparchive_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libziparchive:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package libprotobuf32t64:amd64.
Preparing to unpack .../5-libprotobuf32t64_3.21.12-8.2ubuntu0.4_amd64.deb ...
Unpacking libprotobuf32t64:amd64 (3.21.12-8.2ubuntu0.4) ...
Selecting previously unselected package adb.
Preparing to unpack .../6-adb_1%3a34.0.4-1build3_amd64.deb ...
Unpacking adb (1:34.0.4-1build3) ...
Selecting previously unselected package android-sdk-platform-tools-common.
Preparing to unpack .../7-android-sdk-platform-tools-common_28.0.2+9_all.deb ...
Unpacking android-sdk-platform-tools-common (28.0.2+9) ...
Setting up libprotobuf32t64:amd64 (3.21.12-8.2ubuntu0.4) ...
Setting up android-sdk-platform-tools-common (28.0.2+9) ...
Setting up android-liblog:amd64 (1:34.0.4-1build3) ...
Setting up android-libboringssl:amd64 (14.0.0+r11-4build1) ...
Setting up android-libbase:amd64 (1:34.0.4-1build3) ...
Setting up android-libziparchive:amd64 (1:34.0.4-1build3) ...
Setting up android-libcutils:amd64 (1:34.0.4-1build3) ...
Setting up adb (1:34.0.4-1build3) ...
Processing triggers for man-db (2.12.0-4build2) ...
Not building database; man-db/auto-update is not 'true'.
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...

Running kernel seems to be up-to-date.

No services need to be restarted.

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
adb: /usr/bin/adb Android Debug Bridge version 1.0.41
mount: /dev/binderfs: unknown filesystem type 'binderfs'.
       dmesg(1) may have more information after failed mount system call.
binderfs after mount: ls: cannot access '/sys/fs/binderfs': No such file or directory  dev: 
==> starting attempt 1 (Droidloom)...
==> --- attempt 1: Droidloom ---
modprobe: FATAL: Module ashmem_linux not found in directory /lib/modules/7.0.0-1020-azure
after vkms modprobe dri: card0 card1 
==> run (<=120s): curl -fsSL -o /tmp/denial-repo-key.asc https://denialwm.github.io/denial/denial-repo-key.asc
==> run (<=60s): gpg --show-keys --with-fingerprint /tmp/denial-repo-key.asc
gpg: directory '/home/runner/.gnupg' created
gpg: keybox '/home/runner/.gnupg/pubring.kbx' created
pub   ed25519 2026-07-25 [C] [expires: 2031-07-24]
      AE41 08FA 5E91 E26B E0EE  331E 0F5B 3AD1 6E02 3091
uid                      Doctor Logix (Denial Repository Signing) <doctor.logix@gmail.com>
sub   ed25519 2026-07-25 [S] [expires: 2027-07-25]

==> run (<=300s): sudo apt-get update -y
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Hit:2 http://azure.archive.ubuntu.com/ubuntu noble InRelease
Hit:6 https://packages.microsoft.com/ubuntu/24.04/prod noble InRelease
Hit:3 http://azure.archive.ubuntu.com/ubuntu noble-updates InRelease
Hit:4 http://azure.archive.ubuntu.com/ubuntu noble-backports InRelease
Hit:5 http://azure.archive.ubuntu.com/ubuntu noble-security InRelease
Get:7 https://github.com/denialwm/droidloom/releases/download/packages ./ InRelease [531 B]
Get:8 https://github.com/denialwm/droidloom/releases/download/packages ./ Packages [2584 B]
Fetched 3115 B in 1s (6038 B/s)
Reading package lists...
==> run (<=1200s): sudo env DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends droidloom-runtime droidloom-image droidloom-gapps sway grim adb
Reading package lists...
Building dependency tree...
Reading state information...
adb is already the newest version (1:34.0.4-1build3).
The following additional packages will be installed:
  droidloom-base glib-networking glib-networking-common
  glib-networking-services gsettings-desktop-schemas libasyncns0
  libdisplay-info1 libegl-mesa0 libegl1 libflac12t64 libgles2 libinput-bin
  libinput10 libliftoff0 libmp3lame0 libmpg123-0t64 libmtdev1t64 libopus0
  libpipewire-0.3-0t64 libpipewire-0.3-modules libproxy1v5 libpulse0 libroc0.3
  libseat1 libsnapd-glib-2-1 libsndfile1 libsoup-3.0-0 libsoup-3.0-common
  libspa-0.2-modules libspeexdsp1 libvorbisenc2 libwacom-common libwacom9
  libwayland-server0 libwebrtc-audio-processing1 libwlroots12t64
  libxcb-composite0 libxcb-ewmh2 libxcb-icccm4 libxcb-render-util0 libxcb-res0
  libxcb-xinput0 pipewire pipewire-bin pkexec session-migration swaybg
Suggested packages:
  opus-tools pulseaudio libwacom-bin swayidle swaylock xdg-desktop-portal-wlr
  xdg-desktop-portal-gtk
Recommended packages:
  wireplumber mesa-vulkan-drivers libpipewire-0.3-common rtkit wmenu
  sway-backgrounds foot
The following NEW packages will be installed:
  droidloom-base droidloom-gapps droidloom-image droidloom-runtime
  glib-networking glib-networking-common glib-networking-services grim
  gsettings-desktop-schemas libasyncns0 libdisplay-info1 libegl-mesa0 libegl1
  libflac12t64 libgles2 libinput-bin libinput10 libliftoff0 libmp3lame0
  libmpg123-0t64 libmtdev1t64 libopus0 libpipewire-0.3-0t64
  libpipewire-0.3-modules libproxy1v5 libpulse0 libroc0.3 libseat1
  libsnapd-glib-2-1 libsndfile1 libsoup-3.0-0 libsoup-3.0-common
  libspa-0.2-modules libspeexdsp1 libvorbisenc2 libwacom-common libwacom9
  libwayland-server0 libwebrtc-audio-processing1 libwlroots12t64
  libxcb-composite0 libxcb-ewmh2 libxcb-icccm4 libxcb-render-util0 libxcb-res0
  libxcb-xinput0 pipewire pipewire-bin pkexec session-migration sway swaybg
0 upgraded, 52 newly installed, 0 to remove and 257 not upgraded.
Need to get 1284 MB of archives.
After this operation, 1811 MB of additional disk space will be used.
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Get:2 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwebrtc-audio-processing1 amd64 0.3.1-0ubuntu6 [290 kB]
Get:3 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libspa-0.2-modules amd64 1.0.5-1ubuntu3.3 [628 kB]
Get:4 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpipewire-0.3-0t64 amd64 1.0.5-1ubuntu3.3 [252 kB]
Get:5 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libopus0 amd64 1.4-1build1 [208 kB]
Get:6 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libasyncns0 amd64 0.8-6build4 [11.3 kB]
Get:7 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libflac12t64 amd64 1.4.3+ds-2.1ubuntu2 [197 kB]
Get:8 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libmp3lame0 amd64 3.100-6build1 [142 kB]
Get:9 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libmpg123-0t64 amd64 1.32.5-1ubuntu1.1 [169 kB]
Get:10 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libvorbisenc2 amd64 1.3.7-1build3 [80.8 kB]
Get:11 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsndfile1 amd64 1.2.2-1ubuntu5.24.04.3 [210 kB]
Get:12 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpulse0 amd64 1:16.1+dfsg1-2ubuntu10.1 [292 kB]
Get:13 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libspeexdsp1 amd64 1.2.1-1ubuntu3 [43.1 kB]
Get:14 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libroc0.3 amd64 0.3.0+dfsg-7ubuntu2 [247 kB]
Get:15 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libproxy1v5 amd64 0.5.4-4build1 [26.5 kB]
Get:50 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-base 0.1.0-75 [1068 MB]
Get:16 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking-common all 2.80.0-1build1 [6702 B]
Get:17 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking-services amd64 2.80.0-1build1 [12.8 kB]
Get:18 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 session-migration amd64 0.3.9build1 [9034 B]
Get:19 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 gsettings-desktop-schemas all 46.1-0ubuntu1 [35.6 kB]
Get:20 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking amd64 2.80.0-1build1 [64.1 kB]
Get:21 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsoup-3.0-common all 3.4.4-5ubuntu0.11 [13.0 kB]
Get:22 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsoup-3.0-0 amd64 3.4.4-5ubuntu0.11 [292 kB]
Get:23 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libsnapd-glib-2-1 amd64 1.64-0ubuntu5 [107 kB]
Get:24 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpipewire-0.3-modules amd64 1.0.5-1ubuntu3.3 [815 kB]
Get:25 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 pipewire-bin amd64 1.0.5-1ubuntu3.3 [365 kB]
Get:26 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 pipewire amd64 1.0.5-1ubuntu3.3 [90.1 kB]
Get:27 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 pkexec amd64 124-2ubuntu1.24.04.4 [15.9 kB]
Get:28 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 grim amd64 1.4.0+ds-2build2 [16.0 kB]
Get:29 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libdisplay-info1 amd64 0.1.1-2build1 [77.3 kB]
Get:30 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libegl-mesa0 amd64 25.2.8-0ubuntu0.24.04.5 [117 kB]
Get:31 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwacom-common all 2.10.0-2 [63.4 kB]
Get:32 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwacom9 amd64 2.10.0-2 [23.9 kB]
Get:33 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libinput-bin amd64 1.25.0-1ubuntu3.7 [23.6 kB]
Get:34 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libmtdev1t64 amd64 1.1.6-1.1build1 [14.4 kB]
Get:35 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libinput10 amd64 1.25.0-1ubuntu3.7 [133 kB]
Get:36 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libliftoff0 amd64 0.4.1-1 [14.8 kB]
Get:37 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libseat1 amd64 0.8.0-1 [28.3 kB]
Get:38 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwayland-server0 amd64 1.22.0-2.1build1 [33.9 kB]
Get:39 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libegl1 amd64 1.7.0-1build1 [28.7 kB]
Get:40 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libgles2 amd64 1.7.0-1build1 [17.1 kB]
Get:41 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-composite0 amd64 1.15-1ubuntu2 [5304 B]
Get:42 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-ewmh2 amd64 0.4.1-1.1build3 [18.1 kB]
Get:43 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-icccm4 amd64 0.4.1-1.1build3 [10.8 kB]
Get:44 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-render-util0 amd64 0.3.9-1build4 [9608 B]
Get:45 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-res0 amd64 1.15-1ubuntu2 [6682 B]
Get:46 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-xinput0 amd64 1.15-1ubuntu2 [33.2 kB]
Get:47 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libwlroots12t64 amd64 0.17.1-2.1build1 [392 kB]
Get:48 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 swaybg amd64 1.2.0-2build2 [15.8 kB]
Get:49 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 sway amd64 1.9-1build2 [352 kB]
Get:51 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-image 0.1.0-75 [73.9 MB]
Get:52 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-runtime 0.1.0-75 [11.6 MB]
Get:53 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-gapps 4.9.20260513-75 [124 MB]
Fetched 1284 MB in 20s (64.9 MB/s)
Selecting previously unselected package droidloom-base.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 217255 files and directories currently installed.)
Preparing to unpack .../00-droidloom-base_0.1.0-75_amd64.deb ...
Unpacking droidloom-base (0.1.0-75) ...
Selecting previously unselected package droidloom-image.
Preparing to unpack .../01-droidloom-image_0.1.0-75_amd64.deb ...
Unpacking droidloom-image (0.1.0-75) ...
Selecting previously unselected package libwebrtc-audio-processing1:amd64.
Preparing to unpack .../02-libwebrtc-audio-processing1_0.3.1-0ubuntu6_amd64.deb ...
Unpacking libwebrtc-audio-processing1:amd64 (0.3.1-0ubuntu6) ...
Selecting previously unselected package libspa-0.2-modules:amd64.
Preparing to unpack .../03-libspa-0.2-modules_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libspa-0.2-modules:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package libpipewire-0.3-0t64:amd64.
Preparing to unpack .../04-libpipewire-0.3-0t64_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libpipewire-0.3-0t64:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package libopus0:amd64.
Preparing to unpack .../05-libopus0_1.4-1build1_amd64.deb ...
Unpacking libopus0:amd64 (1.4-1build1) ...
Selecting previously unselected package libasyncns0:amd64.
Preparing to unpack .../06-libasyncns0_0.8-6build4_amd64.deb ...
Unpacking libasyncns0:amd64 (0.8-6build4) ...
Selecting previously unselected package libflac12t64:amd64.
Preparing to unpack .../07-libflac12t64_1.4.3+ds-2.1ubuntu2_amd64.deb ...
Unpacking libflac12t64:amd64 (1.4.3+ds-2.1ubuntu2) ...
Selecting previously unselected package libmp3lame0:amd64.
Preparing to unpack .../08-libmp3lame0_3.100-6build1_amd64.deb ...
Unpacking libmp3lame0:amd64 (3.100-6build1) ...
Selecting previously unselected package libmpg123-0t64:amd64.
Preparing to unpack .../09-libmpg123-0t64_1.32.5-1ubuntu1.1_amd64.deb ...
Unpacking libmpg123-0t64:amd64 (1.32.5-1ubuntu1.1) ...
Selecting previously unselected package libvorbisenc2:amd64.
Preparing to unpack .../10-libvorbisenc2_1.3.7-1build3_amd64.deb ...
Unpacking libvorbisenc2:amd64 (1.3.7-1build3) ...
Selecting previously unselected package libsndfile1:amd64.
Preparing to unpack .../11-libsndfile1_1.2.2-1ubuntu5.24.04.3_amd64.deb ...
Unpacking libsndfile1:amd64 (1.2.2-1ubuntu5.24.04.3) ...
Selecting previously unselected package libpulse0:amd64.
Preparing to unpack .../12-libpulse0_1%3a16.1+dfsg1-2ubuntu10.1_amd64.deb ...
Unpacking libpulse0:amd64 (1:16.1+dfsg1-2ubuntu10.1) ...
Selecting previously unselected package libspeexdsp1:amd64.
Preparing to unpack .../13-libspeexdsp1_1.2.1-1ubuntu3_amd64.deb ...
Unpacking libspeexdsp1:amd64 (1.2.1-1ubuntu3) ...
Selecting previously unselected package libroc0.3:amd64.
Preparing to unpack .../14-libroc0.3_0.3.0+dfsg-7ubuntu2_amd64.deb ...
Unpacking libroc0.3:amd64 (0.3.0+dfsg-7ubuntu2) ...
Selecting previously unselected package libproxy1v5:amd64.
Preparing to unpack .../15-libproxy1v5_0.5.4-4build1_amd64.deb ...
Unpacking libproxy1v5:amd64 (0.5.4-4build1) ...
Selecting previously unselected package glib-networking-common.
Preparing to unpack .../16-glib-networking-common_2.80.0-1build1_all.deb ...
Unpacking glib-networking-common (2.80.0-1build1) ...
Selecting previously unselected package glib-networking-services.
Preparing to unpack .../17-glib-networking-services_2.80.0-1build1_amd64.deb ...
Unpacking glib-networking-services (2.80.0-1build1) ...
Selecting previously unselected package session-migration.
Preparing to unpack .../18-session-migration_0.3.9build1_amd64.deb ...
Unpacking session-migration (0.3.9build1) ...
Selecting previously unselected package gsettings-desktop-schemas.
Preparing to unpack .../19-gsettings-desktop-schemas_46.1-0ubuntu1_all.deb ...
Unpacking gsettings-desktop-schemas (46.1-0ubuntu1) ...
Selecting previously unselected package glib-networking:amd64.
Preparing to unpack .../20-glib-networking_2.80.0-1build1_amd64.deb ...
Unpacking glib-networking:amd64 (2.80.0-1build1) ...
Selecting previously unselected package libsoup-3.0-common.
Preparing to unpack .../21-libsoup-3.0-common_3.4.4-5ubuntu0.11_all.deb ...
Unpacking libsoup-3.0-common (3.4.4-5ubuntu0.11) ...
Selecting previously unselected package libsoup-3.0-0:amd64.
Preparing to unpack .../22-libsoup-3.0-0_3.4.4-5ubuntu0.11_amd64.deb ...
Unpacking libsoup-3.0-0:amd64 (3.4.4-5ubuntu0.11) ...
Selecting previously unselected package libsnapd-glib-2-1:amd64.
Preparing to unpack .../23-libsnapd-glib-2-1_1.64-0ubuntu5_amd64.deb ...
Unpacking libsnapd-glib-2-1:amd64 (1.64-0ubuntu5) ...
Selecting previously unselected package libpipewire-0.3-modules:amd64.
Preparing to unpack .../24-libpipewire-0.3-modules_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libpipewire-0.3-modules:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pipewire-bin.
Preparing to unpack .../25-pipewire-bin_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking pipewire-bin (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pipewire:amd64.
Preparing to unpack .../26-pipewire_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking pipewire:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pkexec.
Preparing to unpack .../27-pkexec_124-2ubuntu1.24.04.4_amd64.deb ...
Unpacking pkexec (124-2ubuntu1.24.04.4) ...
Selecting previously unselected package droidloom-runtime.
Preparing to unpack .../28-droidloom-runtime_0.1.0-75_amd64.deb ...
Unpacking droidloom-runtime (0.1.0-75) ...
Selecting previously unselected package droidloom-gapps.
Preparing to unpack .../29-droidloom-gapps_4.9.20260513-75_amd64.deb ...
Unpacking droidloom-gapps (4.9.20260513-75) ...
Selecting previously unselected package grim.
Preparing to unpack .../30-grim_1.4.0+ds-2build2_amd64.deb ...
Unpacking grim (1.4.0+ds-2build2) ...
Selecting previously unselected package libdisplay-info1:amd64.
Preparing to unpack .../31-libdisplay-info1_0.1.1-2build1_amd64.deb ...
Unpacking libdisplay-info1:amd64 (0.1.1-2build1) ...
Selecting previously unselected package libegl-mesa0:amd64.
Preparing to unpack .../32-libegl-mesa0_25.2.8-0ubuntu0.24.04.5_amd64.deb ...
Unpacking libegl-mesa0:amd64 (25.2.8-0ubuntu0.24.04.5) ...
Selecting previously unselected package libwacom-common.
Preparing to unpack .../33-libwacom-common_2.10.0-2_all.deb ...
Unpacking libwacom-common (2.10.0-2) ...
Selecting previously unselected package libwacom9:amd64.
Preparing to unpack .../34-libwacom9_2.10.0-2_amd64.deb ...
Unpacking libwacom9:amd64 (2.10.0-2) ...
Selecting previously unselected package libinput-bin.
Preparing to unpack .../35-libinput-bin_1.25.0-1ubuntu3.7_amd64.deb ...
Unpacking libinput-bin (1.25.0-1ubuntu3.7) ...
Selecting previously unselected package libmtdev1t64:amd64.
Preparing to unpack .../36-libmtdev1t64_1.1.6-1.1build1_amd64.deb ...
Unpacking libmtdev1t64:amd64 (1.1.6-1.1build1) ...
Selecting previously unselected package libinput10:amd64.
Preparing to unpack .../37-libinput10_1.25.0-1ubuntu3.7_amd64.deb ...
Unpacking libinput10:amd64 (1.25.0-1ubuntu3.7) ...
Selecting previously unselected package libliftoff0:amd64.
Preparing to unpack .../38-libliftoff0_0.4.1-1_amd64.deb ...
Unpacking libliftoff0:amd64 (0.4.1-1) ...
Selecting previously unselected package libseat1:amd64.
Preparing to unpack .../39-libseat1_0.8.0-1_amd64.deb ...
Unpacking libseat1:amd64 (0.8.0-1) ...
Selecting previously unselected package libwayland-server0:amd64.
Preparing to unpack .../40-libwayland-server0_1.22.0-2.1build1_amd64.deb ...
Unpacking libwayland-server0:amd64 (1.22.0-2.1build1) ...
Selecting previously unselected package libegl1:amd64.
Preparing to unpack .../41-libegl1_1.7.0-1build1_amd64.deb ...
Unpacking libegl1:amd64 (1.7.0-1build1) ...
Selecting previously unselected package libgles2:amd64.
Preparing to unpack .../42-libgles2_1.7.0-1build1_amd64.deb ...
Unpacking libgles2:amd64 (1.7.0-1build1) ...
Selecting previously unselected package libxcb-composite0:amd64.
Preparing to unpack .../43-libxcb-composite0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-composite0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libxcb-ewmh2:amd64.
Preparing to unpack .../44-libxcb-ewmh2_0.4.1-1.1build3_amd64.deb ...
Unpacking libxcb-ewmh2:amd64 (0.4.1-1.1build3) ...
Selecting previously unselected package libxcb-icccm4:amd64.
Preparing to unpack .../45-libxcb-icccm4_0.4.1-1.1build3_amd64.deb ...
Unpacking libxcb-icccm4:amd64 (0.4.1-1.1build3) ...
Selecting previously unselected package libxcb-render-util0:amd64.
Preparing to unpack .../46-libxcb-render-util0_0.3.9-1build4_amd64.deb ...
Unpacking libxcb-render-util0:amd64 (0.3.9-1build4) ...
Selecting previously unselected package libxcb-res0:amd64.
Preparing to unpack .../47-libxcb-res0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-res0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libxcb-xinput0:amd64.
Preparing to unpack .../48-libxcb-xinput0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-xinput0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libwlroots12t64:amd64.
Preparing to unpack .../49-libwlroots12t64_0.17.1-2.1build1_amd64.deb ...
Unpacking libwlroots12t64:amd64 (0.17.1-2.1build1) ...
Selecting previously unselected package swaybg.
Preparing to unpack .../50-swaybg_1.2.0-2build2_amd64.deb ...
Unpacking swaybg (1.2.0-2build2) ...
Selecting previously unselected package sway.
Preparing to unpack .../51-sway_1.9-1build2_amd64.deb ...
Unpacking sway (1.9-1build2) ...
Setting up libliftoff0:amd64 (0.4.1-1) ...
Setting up libwayland-server0:amd64 (1.22.0-2.1build1) ...
Setting up libxcb-res0:amd64 (1.15-1ubuntu2) ...
Setting up session-migration (0.3.9build1) ...
Created symlink /etc/systemd/user/graphical-session-pre.target.wants/session-migration.service → /usr/lib/systemd/user/session-migration.service.
Setting up libproxy1v5:amd64 (0.5.4-4build1) ...
Setting up libdisplay-info1:amd64 (0.1.1-2build1) ...
Setting up libxcb-xinput0:amd64 (1.15-1ubuntu2) ...
Setting up libwebrtc-audio-processing1:amd64 (0.3.1-0ubuntu6) ...
Setting up pkexec (124-2ubuntu1.24.04.4) ...
Setting up libxcb-render-util0:amd64 (0.3.9-1build4) ...
Setting up libxcb-icccm4:amd64 (0.4.1-1.1build3) ...
Setting up libsoup-3.0-common (3.4.4-5ubuntu0.11) ...
Setting up libmpg123-0t64:amd64 (1.32.5-1ubuntu1.1) ...
Setting up libegl-mesa0:amd64 (25.2.8-0ubuntu0.24.04.5) ...
Setting up libgles2:amd64 (1.7.0-1build1) ...
Setting up libspa-0.2-modules:amd64 (1.0.5-1ubuntu3.3) ...
Setting up libopus0:amd64 (1.4-1build1) ...
Setting up swaybg (1.2.0-2build2) ...
Setting up droidloom-base (0.1.0-75) ...
Setting up libxcb-composite0:amd64 (1.15-1ubuntu2) ...
Setting up libmtdev1t64:amd64 (1.1.6-1.1build1) ...
Setting up libasyncns0:amd64 (0.8-6build4) ...
Setting up droidloom-image (0.1.0-75) ...
Setting up libspeexdsp1:amd64 (1.2.1-1ubuntu3) ...
Setting up libegl1:amd64 (1.7.0-1build1) ...
Setting up grim (1.4.0+ds-2build2) ...
Setting up libxcb-ewmh2:amd64 (0.4.1-1.1build3) ...
Setting up libflac12t64:amd64 (1.4.3+ds-2.1ubuntu2) ...
Setting up libseat1:amd64 (0.8.0-1) ...
Setting up glib-networking-common (2.80.0-1build1) ...
Setting up libpipewire-0.3-0t64:amd64 (1.0.5-1ubuntu3.3) ...
Setting up libmp3lame0:amd64 (3.100-6build1) ...
Setting up libvorbisenc2:amd64 (1.3.7-1build3) ...
Setting up libwacom-common (2.10.0-2) ...
Setting up gsettings-desktop-schemas (46.1-0ubuntu1) ...
Setting up glib-networking-services (2.80.0-1build1) ...
Setting up libwacom9:amd64 (2.10.0-2) ...
Setting up libroc0.3:amd64 (0.3.0+dfsg-7ubuntu2) ...
Setting up libinput-bin (1.25.0-1ubuntu3.7) ...
Setting up libsndfile1:amd64 (1.2.2-1ubuntu5.24.04.3) ...
Setting up libinput10:amd64 (1.25.0-1ubuntu3.7) ...
Setting up libpulse0:amd64 (1:16.1+dfsg1-2ubuntu10.1) ...
Setting up libwlroots12t64:amd64 (0.17.1-2.1build1) ...
Setting up sway (1.9-1build2) ...
Processing triggers for man-db (2.12.0-4build2) ...
Not building database; man-db/auto-update is not 'true'.
Processing triggers for libglib2.0-0t64:amd64 (2.80.0-6ubuntu3.10) ...
Processing triggers for udev (255.4-1ubuntu8.19) ...
Setting up glib-networking:amd64 (2.80.0-1build1) ...
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...
Setting up libsoup-3.0-0:amd64 (3.4.4-5ubuntu0.11) ...
Setting up libsnapd-glib-2-1:amd64 (1.64-0ubuntu5) ...
Setting up libpipewire-0.3-modules:amd64 (1.0.5-1ubuntu3.3) ...
Setting up pipewire-bin (1.0.5-1ubuntu3.3) ...
Setting up pipewire:amd64 (1.0.5-1ubuntu3.3) ...
Created symlink /etc/systemd/user/default.target.wants/filter-chain.service → /usr/lib/systemd/user/filter-chain.service.
Created symlink /etc/systemd/user/sockets.target.wants/pipewire.socket → /usr/lib/systemd/user/pipewire.socket.
Created symlink /etc/systemd/user/default.target.wants/pipewire.service → /usr/lib/systemd/user/pipewire.service.
Setting up droidloom-runtime (0.1.0-75) ...
Droidloom is installed and stopped. Run droidloomctl start as your desktop user.
First start may request administrator authentication to create /etc/droidloom configuration, the service authorization rule, and Android data files under /var/lib/droidloom. Builds and subsequent starts do not need sudo.
Setting up droidloom-gapps (4.9.20260513-75) ...
Droidloom is installed and stopped. Run droidloomctl start as your desktop user.
First start may request administrator authentication to create /etc/droidloom configuration, the service authorization rule, and Android data files under /var/lib/droidloom. Builds and subsequent starts do not need sudo.
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...

Running kernel seems to be up-to-date.

No services need to be restarted.

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
==> run (<=120s): droidloomctl --version
droidloomctl 0.1.0
==> run (<=60s): systemctl --user status --no-pager -n 5
● runnervmdxvd2
    State: running
    Units: 179 loaded (incl. loaded aliases)
     Jobs: 0 queued
   Failed: 0 units
    Since: Thu 2026-12-31 09:31:08 UTC; 4min 28s ago
  systemd: 255.4-1ubuntu8.19
   CGroup: /user.slice/user-1001.slice/user@1001.service
           ├─init.scope
           │ ├─1129 /usr/lib/systemd/systemd --user
           │ └─1141 "(sd-pam)"
           └─session.slice
             └─dbus.service
               └─3831 /usr/bin/dbus-daemon --session --address=systemd: --nofork --nopidfile --systemd-activation --syslog-only
sway socket: /run/user/1001/wayland-1
==> run (<=60s): droidloomctl gpu
GPU choice auto: Droidloom needs an AMD, Intel, NVIDIA, Qualcomm Adreno or Arm Mali GPU: no GPU matches auto; found: none. Configuration was not changed.
Choose with: droidloomctl gpu auto|amd|intel|nvidia|qualcomm|mali|PCI-ADDRESS
==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state
Droidloom package setup failed: Droidloom needs an AMD, Intel, NVIDIA, Qualcomm Adreno or Arm Mali GPU: no GPU matches auto; found: none. Configuration was not changed.
DROIDLOOM_RESULT: ENV_BLOCKED (==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state)
==> run (<=120s): droidloomctl stop
Waiting for Droidloom services to stop (up to 160 seconds)...
Droidloom is stopped
==> starting attempt 2 (Redroid)...
==> --- redroid attempt image=redroid/redroid:12.0.0_64only-latest label=r12 ---
==> run (<=900s): docker pull redroid/redroid:12.0.0_64only-latest
12.0.0_64only-latest: Pulling from redroid/redroid
5c0109100969: Pulling fs layer
5c0109100969: Verifying Checksum
5c0109100969: Download complete
5c0109100969: Pull complete
Digest: sha256:a6c464bbedcf1dcb67dbf91f329fbb19bee5b50631f0ca6bda6ed7c41b0e64e2
Status: Downloaded newer image for redroid/redroid:12.0.0_64only-latest
docker.io/redroid/redroid:12.0.0_64only-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data-r12:/data redroid/redroid:12.0.0_64only-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
4574e44a8cf3824942c0820f91b3d58e3c64054e7b10355f0575c467ed779eef
* daemon not running; starting now at tcp:5037
* daemon started successfully
connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid[r12] boot_completed=1 after 50s
==> redroid[r12] props (detection evidence):
prop ro.kernel.qemu=
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,arm64-v8a
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.dalvik.vm.isa.arm64=x86_64
prop ro.build.fingerprint=redroid/redroid_x86_64_only/redroid_x86_64_only:12/SP1A.210812.016.C2/eng.frank.20240527.145941:userdebug/test-keys
prop ro.product.model=redroid12_x86_64_only
uname_m=x86_64
==> run (<=120s): python3 -c import zipfile,sys
for a in sys.argv[1:]:
    try:
        hits=[n for n in zipfile.ZipFile(a).namelist() if n.endswith('libsupercell_brawlstars.so')]
        print('libscan', a, hits)
    except Exception as e:
        print('libscan', a, 'ERR', e) game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
libscan game-apks-unpacked/com.supercell.brawlstars.apk []
libscan game-apks-unpacked/config.ar.apk []
libscan game-apks-unpacked/config.armeabi_v7a.apk ['lib/armeabi-v7a/libsupercell_brawlstars.so']
libscan game-apks-unpacked/config.de.apk []
libscan game-apks-unpacked/config.en.apk []
libscan game-apks-unpacked/config.es.apk []
libscan game-apks-unpacked/config.fr.apk []
libscan game-apks-unpacked/config.hi.apk []
libscan game-apks-unpacked/config.in.apk []
libscan game-apks-unpacked/config.it.apk []
libscan game-apks-unpacked/config.ja.apk []
libscan game-apks-unpacked/config.ko.apk []
libscan game-apks-unpacked/config.my.apk []
libscan game-apks-unpacked/config.pt.apk []
libscan game-apks-unpacked/config.ru.apk []
libscan game-apks-unpacked/config.th.apk []
libscan game-apks-unpacked/config.tr.apk []
libscan game-apks-unpacked/config.tvdpi.apk []
libscan game-apks-unpacked/config.vi.apk []
libscan game-apks-unpacked/config.zh.apk []
libscan game-apks-unpacked/install_time_asset_pack.apk []
install full-minus-abi apks: game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk  
Success
redroid[r12] install ok=1
    codePath=/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==
    legacyNativeLibraryDir=/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/lib
    primaryCpuAbi=null
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/base.apk
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/split_config.ar.apk
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/split_config.de.apk
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/split_config.en.apk
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/split_config.es.apk
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/split_config.fr.apk
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/split_config.hi.apk
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/split_config.in.apk
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/split_config.it.apk
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/split_config.ja.apk
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/split_config.ko.apk
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/split_config.my.apk
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/split_config.pt.apk
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/split_config.ru.apk
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/split_config.th.apk
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/split_config.tr.apk
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/split_config.tvdpi.apk
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/split_config.vi.apk
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/split_config.zh.apk
package:/data/app/~~mYXNDfZ8CEgzF4o5J8W2Rg==/com.supercell.brawlstars-bApXT47nqjnCZZMoFjXaaA==/split_install_time_asset_pack.apk
==> launching game on redroid[r12]...
launcher component: com.supercell.brawlstars/.GameApp
==> run (<=120s): adb -s 127.0.0.1:5555 shell am start -W -n com.supercell.brawlstars/.GameApp
Starting: Intent { cmp=com.supercell.brawlstars/.GameApp }
Status: ok
LaunchState: UNKNOWN (0)
Activity: com.supercell.brawlstars/.GameApp
WaitTime: 89
Complete
fastpoll t=+2s pid=none fast_alive=0
fastpoll t=+4s pid=none fast_alive=0
fastpoll t=+6s pid=none fast_alive=0
fastpoll t=+8s pid=none fast_alive=0
fastpoll t=+10s pid=none fast_alive=0
observe[redroid] t=+10s pid=none alive_polls=0
observe[redroid] t=+20s pid=none alive_polls=0
observe[redroid] t=+30s pid=none alive_polls=0
observe[redroid] t=+40s pid=none alive_polls=0
observe[redroid] t=+50s pid=none alive_polls=0
observe[redroid] t=+60s pid=none alive_polls=0
12-31 09:35:57.011   390   390 I dvm_lock_sample: [system_server,0,main,136,ActivityManagerService.java,13578,int com.android.server.am.ActivityManagerService.broadcastIntentWithFeature(android.app.IApplicationThread, java.lang.String, android.content.Intent, java.lang.String, android.content.IIntentReceiver, int, java.lang.String, android.os.Bundle, java.lang.String[], java.lang.String[], int, android.os.Bundle, boolean, boolean, int),-,11992,int com.android.server.am.ActivityManagerService.bindIsolatedService(android.app.IApplicationThread, android.os.IBinder, android.content.Intent, java.lang.String, android.app.IServiceConnection, int, java.lang.String, java.lang.String, int),27]
12-31 09:35:57.992   390  1179 I dvm_lock_sample: [system_server,0,Binder:390_A,111,ActivityManagerService.java,1436,void com.android.server.am.ActivityManagerService$AppDeathRecipient.binderDied(),-,1438,void com.android.server.am.ActivityManagerService$AppDeathRecipient.binderDied(),22]
12-31 09:36:25.445   390   390 I notification_cancel_all: [1000,390,com.supercell.brawlstars,0,0,0,5,NULL]
12-31 09:36:25.601   390   409 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-31 09:36:25.608   390   409 I wm_create_activity: [0,123244882,11,com.supercell.brawlstars/.GameApp,NULL,NULL,NULL,268435456]
12-31 09:36:25.609   553   634 D StartingSurfaceDrawer: addSplashScreen com.supercell.brawlstars theme=7f120256 task=11 suggestType=3
12-31 09:36:25.620   390   421 I am_proc_start: [0,1925,10070,com.supercell.brawlstars,pre-top-activity,{com.supercell.brawlstars/com.supercell.brawlstars.GameApp}]
12-31 09:36:25.620   390   421 I ActivityManager: Start proc 1925:com.supercell.brawlstars/u0a70 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:36:25.631   390   447 I am_proc_bound: [0,1925,com.supercell.brawlstars]
12-31 09:36:25.632   390   447 I wm_restart_activity: [0,123244882,11,com.supercell.brawlstars/.GameApp]
12-31 09:36:25.632   390   447 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 09:36:25.685  1925  1925 D AndroidRuntime: Shutting down VM
12-31 09:36:25.686  1925  1925 E AndroidRuntime: FATAL EXCEPTION: main
12-31 09:36:25.686  1925  1925 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 1925
12-31 09:36:25.686  1925  1925 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: library "libsupercell_brawlstars.so" not found
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1656)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at tlb.A.a(Unknown Source:2)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at tlb.A.b(Unknown Source:3)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at tlb.A.a(Unknown Source:29)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at tlb.A.d(Unknown Source:10)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at tlb.A.<clinit>(Unknown Source:2)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at tlb.A.d(Unknown Source:0)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:262)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:975)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1062)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1310)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3011)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3003)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at android.app.ActivityThread.handleBindApplication(ActivityThread.java:6626)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at android.app.ActivityThread.access$1500(ActivityThread.java:247)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at android.app.ActivityThread$H.handleMessage(ActivityThread.java:2057)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at android.os.Handler.dispatchMessage(Handler.java:106)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at android.os.Looper.loopOnce(Looper.java:201)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at android.os.Looper.loop(Looper.java:288)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at android.app.ActivityThread.main(ActivityThread.java:7842)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at java.lang.reflect.Method.invoke(Native Method)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:548)
12-31 09:36:25.686  1925  1925 E AndroidRuntime: 	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:1003)
12-31 09:36:25.686   390  1630 I am_crash: [1925,0,com.supercell.brawlstars,954842180,java.lang.UnsatisfiedLinkError,dlopen failed: library "libsupercell_brawlstars.so" not found,Runtime.java,1077]
12-31 09:36:25.687   390  1630 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-31 09:36:25.688   390  1630 I wm_finish_activity: [0,123244882,11,com.supercell.brawlstars/.GameApp,force-crash]
12-31 09:36:25.688   390  1630 I wm_pause_activity: [0,123244882,com.supercell.brawlstars/.GameApp,userLeaving=false,finish]
12-31 09:36:25.689  1925  1925 I Process : Sending signal. PID: 1925 SIG: 9
12-31 09:36:25.689   390   414 I sysui_multi_action: [757,1144,758,7,806,com.supercell.brawlstars,871,com.supercell.brawlstars.GameApp]
12-31 09:36:25.695   390   409 I ActivityManager: Process com.supercell.brawlstars (pid 1925) has died: fg  TOP 
12-31 09:36:25.695   390   409 I am_proc_died: [0,1925,com.supercell.brawlstars,0,2]
12-31 09:36:25.695   121   121 I Zygote  : Process 1925 exited due to signal 9 (Killed)
12-31 09:36:25.944   390   415 W InputManager-JNI: Input channel object '67fcf95 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-31 09:36:25.977   390   415 I wm_task_removed: [11,removeChild:removeChild last r=ActivityRecord{7589152 u0 com.supercell.brawlstars/.GameApp t-1 f}} in t=Task{6df650 #11 type=standard A=10070:com.supercell.brawlstars U=0 visible=false mode=fullscreen translucent=true sz=0}]
12-31 09:36:26.111    98    98 I sf_frame_dur: [Splash Screen com.supercell.brawlstars#0,3,2,0,0,0,0,0]
12-31 09:36:26.188   390   414 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{7589152 u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-31 09:36:40.479   390   447 I ActivityManager: Killing 1547:com.android.dynsystem:dynsystem/1000 (adj 975): empty #17
12-31 09:36:40.486   121   121 I Zygote  : Process 1547 exited due to signal 9 (Killed)
screenshot: game-test-artifacts/redroid-r12.png
redroid[r12] alive=0 qoG=1 fast_alive=0
redroid r12 verdict: CRASHED_EARLY alive=0 qoG=1 fast=0 img=redroid/redroid:12.0.0_64only-latest fast_alive=0
==> --- redroid attempt image=redroid/redroid:13.0.0_64only-latest label=r13 ---
==> run (<=900s): docker pull redroid/redroid:13.0.0_64only-latest
13.0.0_64only-latest: Pulling from redroid/redroid
2824b019a4a8: Pulling fs layer
2824b019a4a8: Verifying Checksum
2824b019a4a8: Download complete
2824b019a4a8: Pull complete
Digest: sha256:5a42a569ee1d7c71796c0385e906cbaa4c3e0a162a56d9f26b29bdb1befac13b
Status: Downloaded newer image for redroid/redroid:13.0.0_64only-latest
docker.io/redroid/redroid:13.0.0_64only-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data-r13:/data redroid/redroid:13.0.0_64only-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
5bedcfbd697fae8a52461d31ae976a93bf5ed4ba39f2f7f6a2fa15e577b18723
already connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid[r13] boot_completed=1 after 50s
==> redroid[r13] props (detection evidence):
prop ro.kernel.qemu=
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,arm64-v8a
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.dalvik.vm.isa.arm64=x86_64
prop ro.build.fingerprint=redroid/redroid_x86_64_only/redroid_x86_64_only:13/TQ3A.230805.001.S1/eng.frank.20240527.135352:userdebug/test-keys
prop ro.product.model=redroid13_x86_64_only
uname_m=x86_64
==> run (<=120s): python3 -c import zipfile,sys
for a in sys.argv[1:]:
    try:
        hits=[n for n in zipfile.ZipFile(a).namelist() if n.endswith('libsupercell_brawlstars.so')]
        print('libscan', a, hits)
    except Exception as e:
        print('libscan', a, 'ERR', e) game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
libscan game-apks-unpacked/com.supercell.brawlstars.apk []
libscan game-apks-unpacked/config.ar.apk []
libscan game-apks-unpacked/config.armeabi_v7a.apk ['lib/armeabi-v7a/libsupercell_brawlstars.so']
libscan game-apks-unpacked/config.de.apk []
libscan game-apks-unpacked/config.en.apk []
libscan game-apks-unpacked/config.es.apk []
libscan game-apks-unpacked/config.fr.apk []
libscan game-apks-unpacked/config.hi.apk []
libscan game-apks-unpacked/config.in.apk []
libscan game-apks-unpacked/config.it.apk []
libscan game-apks-unpacked/config.ja.apk []
libscan game-apks-unpacked/config.ko.apk []
libscan game-apks-unpacked/config.my.apk []
libscan game-apks-unpacked/config.pt.apk []
libscan game-apks-unpacked/config.ru.apk []
libscan game-apks-unpacked/config.th.apk []
libscan game-apks-unpacked/config.tr.apk []
libscan game-apks-unpacked/config.tvdpi.apk []
libscan game-apks-unpacked/config.vi.apk []
libscan game-apks-unpacked/config.zh.apk []
libscan game-apks-unpacked/install_time_asset_pack.apk []
install full-minus-abi apks: game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk  
adb: failed to finalize session
Failure [INSTALL_FAILED_MISSING_SPLIT: Missing split for com.supercell.brawlstars]
retry install filtered (no asset pack): game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk  
adb: failed to finalize session
Failure [INSTALL_FAILED_MISSING_SPLIT: Missing split for com.supercell.brawlstars]
redroid[r13] install ok=0
redroid r13 verdict: ENV_BLOCKED install redroid/redroid:13.0.0_64only-latest fast_alive=0
==> --- redroid attempt image=redroid/redroid:13.0.0-latest label=r13std ---
==> run (<=900s): docker pull redroid/redroid:13.0.0-latest
13.0.0-latest: Pulling from redroid/redroid
934d98bf3e54: Pulling fs layer
934d98bf3e54: Verifying Checksum
934d98bf3e54: Download complete
934d98bf3e54: Pull complete
Digest: sha256:41e5f0c1ff27a4a474c474e5595168cedf6c40fc5dd102c5617f48c80f511e9e
Status: Downloaded newer image for redroid/redroid:13.0.0-latest
docker.io/redroid/redroid:13.0.0-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data-r13std:/data redroid/redroid:13.0.0-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
0c3422682aa589867b8ad2d73e621b05919c1bdfd1f99f1da399698c6db2a96f
already connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid[r13std] boot_completed=1 after 50s
==> redroid[r13std] props (detection evidence):
prop ro.kernel.qemu=
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,arm64-v8a,x86,armeabi-v7a,armeabi
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.dalvik.vm.isa.arm64=x86_64
prop ro.build.fingerprint=redroid/redroid_x86_64/redroid_x86_64:13/TQ3A.230805.001.S1/eng.frank.20240527.133549:userdebug/test-keys
prop ro.product.model=redroid13_x86_64
uname_m=x86_64
==> run (<=120s): python3 -c import zipfile,sys
for a in sys.argv[1:]:
    try:
        hits=[n for n in zipfile.ZipFile(a).namelist() if n.endswith('libsupercell_brawlstars.so')]
        print('libscan', a, hits)
    except Exception as e:
        print('libscan', a, 'ERR', e) game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
libscan game-apks-unpacked/com.supercell.brawlstars.apk []
libscan game-apks-unpacked/config.ar.apk []
libscan game-apks-unpacked/config.armeabi_v7a.apk ['lib/armeabi-v7a/libsupercell_brawlstars.so']
libscan game-apks-unpacked/config.de.apk []
libscan game-apks-unpacked/config.en.apk []
libscan game-apks-unpacked/config.es.apk []
libscan game-apks-unpacked/config.fr.apk []
libscan game-apks-unpacked/config.hi.apk []
libscan game-apks-unpacked/config.in.apk []
libscan game-apks-unpacked/config.it.apk []
libscan game-apks-unpacked/config.ja.apk []
libscan game-apks-unpacked/config.ko.apk []
libscan game-apks-unpacked/config.my.apk []
libscan game-apks-unpacked/config.pt.apk []
libscan game-apks-unpacked/config.ru.apk []
libscan game-apks-unpacked/config.th.apk []
libscan game-apks-unpacked/config.tr.apk []
libscan game-apks-unpacked/config.tvdpi.apk []
libscan game-apks-unpacked/config.vi.apk []
libscan game-apks-unpacked/config.zh.apk []
libscan game-apks-unpacked/install_time_asset_pack.apk []
install FULL apks (incl. armeabi-v7a split): game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk 
Success
redroid[r13std] install ok=1
    codePath=/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==
    legacyNativeLibraryDir=/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/lib
    primaryCpuAbi=armeabi-v7a
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/base.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.ar.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.armeabi_v7a.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.de.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.en.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.es.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.fr.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.hi.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.in.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.it.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.ja.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.ko.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.my.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.pt.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.ru.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.th.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.tr.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.tvdpi.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.vi.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.zh.apk
package:/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_install_time_asset_pack.apk
==> launching game on redroid[r13std]...
launcher component: com.supercell.brawlstars/.GameApp
==> run (<=120s): adb -s 127.0.0.1:5555 shell am start -W -n com.supercell.brawlstars/.GameApp
Starting: Intent { cmp=com.supercell.brawlstars/.GameApp }
Status: ok
LaunchState: UNKNOWN (0)
Activity: com.supercell.brawlstars/.GameApp
WaitTime: 66
Complete
fastpoll t=+2s pid=none fast_alive=0
fastpoll t=+4s pid=none fast_alive=0
fastpoll t=+6s pid=none fast_alive=0
fastpoll t=+8s pid=none fast_alive=0
fastpoll t=+10s pid=none fast_alive=0
observe[redroid] t=+10s pid=none alive_polls=0
observe[redroid] t=+20s pid=none alive_polls=0
observe[redroid] t=+30s pid=none alive_polls=0
observe[redroid] t=+40s pid=none alive_polls=0
observe[redroid] t=+50s pid=none alive_polls=0
observe[redroid] t=+60s pid=none alive_polls=0
12-31 09:38:47.960   239   267 I am_wtf  : [0,239,system_server,-1,ActivityManager,Sending non-protected broadcast com.android.systemui.STARTED from system 548:com.android.systemui/u0a62 pkg com.android.systemui]
12-31 09:39:15.432   239   239 I notification_cancel_all: [1000,239,com.supercell.brawlstars,0,0,0,5,NULL]
12-31 09:39:15.605   826   826 D CarrierSvcBindHelper: onPackageModified: com.supercell.brawlstars
12-31 09:39:15.764   239  1992 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-31 09:39:15.772   239  1992 I wm_create_activity: [0,72739882,8,com.supercell.brawlstars/.GameApp,NULL,NULL,NULL,268435456]
12-31 09:39:15.781   239   253 D CoreBackPreview: Window{4f9acf7 u0 Splash Screen com.supercell.brawlstars}: Setting back callback OnBackInvokedCallbackInfo{mCallback=android.window.IOnBackInvokedCallback$Stub$Proxy@c0449c9, mPriority=0}
12-31 09:39:15.789   239   268 I am_proc_start: [0,2354,10077,com.supercell.brawlstars,next-top-activity,{com.supercell.brawlstars/com.supercell.brawlstars.GameApp}]
12-31 09:39:15.789   239   268 I ActivityManager: Start proc 2354:com.supercell.brawlstars/u0a77 for next-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:39:15.793   239  1238 W BackupTransportManager: Package com.supercell.brawlstars enabled setting: 0
12-31 09:39:15.805   239   253 I am_proc_bound: [0,2354,com.supercell.brawlstars]
12-31 09:39:15.807   239   253 I wm_restart_activity: [0,72739882,8,com.supercell.brawlstars/.GameApp]
12-31 09:39:15.807   239   253 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked - onActivityStateChanged]
12-31 09:39:15.814  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.ar.dm': No such file or directory
12-31 09:39:15.814  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.ar.dm': No such file or directory
12-31 09:39:15.814  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.armeabi_v7a.dm': No such file or directory
12-31 09:39:15.814  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.armeabi_v7a.dm': No such file or directory
12-31 09:39:15.814  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.de.dm': No such file or directory
12-31 09:39:15.814  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.de.dm': No such file or directory
12-31 09:39:15.815  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.en.dm': No such file or directory
12-31 09:39:15.815  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.en.dm': No such file or directory
12-31 09:39:15.815  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.es.dm': No such file or directory
12-31 09:39:15.815  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.es.dm': No such file or directory
12-31 09:39:15.815  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.fr.dm': No such file or directory
12-31 09:39:15.815  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.fr.dm': No such file or directory
12-31 09:39:15.815  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.hi.dm': No such file or directory
12-31 09:39:15.815  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.hi.dm': No such file or directory
12-31 09:39:15.815  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.in.dm': No such file or directory
12-31 09:39:15.815  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.in.dm': No such file or directory
12-31 09:39:15.815  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.it.dm': No such file or directory
12-31 09:39:15.815  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.it.dm': No such file or directory
12-31 09:39:15.815  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.ja.dm': No such file or directory
12-31 09:39:15.815  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.ja.dm': No such file or directory
12-31 09:39:15.815  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.ko.dm': No such file or directory
12-31 09:39:15.815  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.ko.dm': No such file or directory
12-31 09:39:15.816  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.my.dm': No such file or directory
12-31 09:39:15.816  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.my.dm': No such file or directory
12-31 09:39:15.816  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.pt.dm': No such file or directory
12-31 09:39:15.816  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.pt.dm': No such file or directory
12-31 09:39:15.816  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.ru.dm': No such file or directory
12-31 09:39:15.816  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.ru.dm': No such file or directory
12-31 09:39:15.816  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.th.dm': No such file or directory
12-31 09:39:15.816  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.th.dm': No such file or directory
12-31 09:39:15.816  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.tr.dm': No such file or directory
12-31 09:39:15.816  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.tr.dm': No such file or directory
12-31 09:39:15.816  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.tvdpi.dm': No such file or directory
12-31 09:39:15.816  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.tvdpi.dm': No such file or directory
12-31 09:39:15.816  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.vi.dm': No such file or directory
12-31 09:39:15.816  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.vi.dm': No such file or directory
12-31 09:39:15.816  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.zh.dm': No such file or directory
12-31 09:39:15.816  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_config.zh.dm': No such file or directory
12-31 09:39:15.817  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_install_time_asset_pack.dm': No such file or directory
12-31 09:39:15.817  2354  2354 W ziparchive: Unable to open '/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/split_install_time_asset_pack.dm': No such file or directory
12-31 09:39:15.825  2354  2354 D AndroidRuntime: Shutting down VM
12-31 09:39:15.825  2354  2354 E AndroidRuntime: FATAL EXCEPTION: main
12-31 09:39:15.825  2354  2354 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 2354
12-31 09:39:15.825  2354  2354 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: "/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/lib/arm/libsupercell_brawlstars.so" is for EM_ARM (40) instead of EM_386 (3)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1661)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at tlb.A.a(Unknown Source:2)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at tlb.A.b(Unknown Source:3)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at tlb.A.a(Unknown Source:29)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at tlb.A.d(Unknown Source:10)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at tlb.A.<clinit>(Unknown Source:2)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at tlb.A.d(Unknown Source:0)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:273)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:1039)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1126)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1374)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3090)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3082)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at android.app.ActivityThread.handleBindApplication(ActivityThread.java:6696)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at android.app.ActivityThread.-$$Nest$mhandleBindApplication(Unknown Source:0)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at android.app.ActivityThread$H.handleMessage(ActivityThread.java:2132)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at android.os.Handler.dispatchMessage(Handler.java:106)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at android.os.Looper.loopOnce(Looper.java:201)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at android.os.Looper.loop(Looper.java:288)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at android.app.ActivityThread.main(ActivityThread.java:7918)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at java.lang.reflect.Method.invoke(Native Method)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:548)
12-31 09:39:15.825  2354  2354 E AndroidRuntime: 	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:936)
12-31 09:39:15.826   239   253 I am_crash: [2354,0,com.supercell.brawlstars,954842180,java.lang.UnsatisfiedLinkError,dlopen failed: "/data/app/~~qqFn9ExZuifkOM82TIwSlw==/com.supercell.brawlstars-Xu2lSPsoc1ZXLCrcNU39Qw==/lib/arm/libsupercell_brawlstars.so" is for EM_ARM (40) instead of EM_386 (3),Runtime.java,1077]
12-31 09:39:15.828   239   253 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-31 09:39:15.828   239   253 I wm_finish_activity: [0,72739882,8,com.supercell.brawlstars/.GameApp,force-crash]
12-31 09:39:15.829   239   253 I wm_pause_activity: [0,72739882,com.supercell.brawlstars/.GameApp,userLeaving=false,finish]
12-31 09:39:15.830   239   261 I sysui_multi_action: [757,1144,758,7,806,com.supercell.brawlstars,871,com.supercell.brawlstars.GameApp]
12-31 09:39:15.834  2354  2354 I Process : Sending signal. PID: 2354 SIG: 9
12-31 09:39:15.841   239  1915 I ActivityManager: Process com.supercell.brawlstars (pid 2354) has died: fg  TOP 
12-31 09:39:15.841   239  1915 I am_proc_died: [0,2354,com.supercell.brawlstars,0,2]
12-31 09:39:15.841   152   152 I Zygote  : Process 2354 exited due to signal 9 (Killed)
12-31 09:39:15.861   239   262 W InputManager-JNI: Input channel object '4f9acf7 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-31 09:39:15.863   239   262 I wm_task_removed: [8,removeChild:removeChild last r=ActivityRecord{455ec2a u0 com.supercell.brawlstars/.GameApp} t-1 f}} in t=Task{5333acc #8 type=standard A=10077:com.supercell.brawlstars}]
12-31 09:39:16.329   239   261 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{455ec2a u0 com.supercell.brawlstars/.GameApp} t-1 f}}
12-31 09:39:25.418   239   239 I ActivityManager: PendingStartActivityUids startActivity to updateOomAdj delay:9088ms, uid:10060
screenshot: game-test-artifacts/redroid-r13std.png
redroid[r13std] alive=0 qoG=1 fast_alive=0
redroid r13std verdict: CRASHED_EARLY alive=0 qoG=1 fast=0 img=redroid/redroid:13.0.0-latest fast_alive=0
==> --- redroid attempt image=redroid/redroid:12.0.0-latest label=r12std ---
==> run (<=900s): docker pull redroid/redroid:12.0.0-latest
12.0.0-latest: Pulling from redroid/redroid
0a61690c96e7: Pulling fs layer
0a61690c96e7: Verifying Checksum
0a61690c96e7: Download complete
0a61690c96e7: Pull complete
Digest: sha256:52332b2d74f337982d5ac281a8020ec297fb1ea05cbdcdaaa9c19a2065ae1adc
Status: Downloaded newer image for redroid/redroid:12.0.0-latest
docker.io/redroid/redroid:12.0.0-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data-r12std:/data redroid/redroid:12.0.0-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
45af554eea130f2344d932d553504e2dedc8eba8bc9f4a2597213b1dc5e85f9b
already connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid[r12std] boot_completed=1 after 50s
==> redroid[r12std] props (detection evidence):
prop ro.kernel.qemu=
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,arm64-v8a,x86,armeabi-v7a,armeabi
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.dalvik.vm.isa.arm64=x86_64
prop ro.build.fingerprint=redroid/redroid_x86_64/redroid_x86_64:12/SP1A.210812.016.C2/eng.frank.20240527.144937:userdebug/test-keys
prop ro.product.model=redroid12_x86_64
uname_m=x86_64
==> run (<=120s): python3 -c import zipfile,sys
for a in sys.argv[1:]:
    try:
        hits=[n for n in zipfile.ZipFile(a).namelist() if n.endswith('libsupercell_brawlstars.so')]
        print('libscan', a, hits)
    except Exception as e:
        print('libscan', a, 'ERR', e) game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
libscan game-apks-unpacked/com.supercell.brawlstars.apk []
libscan game-apks-unpacked/config.ar.apk []
libscan game-apks-unpacked/config.armeabi_v7a.apk ['lib/armeabi-v7a/libsupercell_brawlstars.so']
libscan game-apks-unpacked/config.de.apk []
libscan game-apks-unpacked/config.en.apk []
libscan game-apks-unpacked/config.es.apk []
libscan game-apks-unpacked/config.fr.apk []
libscan game-apks-unpacked/config.hi.apk []
libscan game-apks-unpacked/config.in.apk []
libscan game-apks-unpacked/config.it.apk []
libscan game-apks-unpacked/config.ja.apk []
libscan game-apks-unpacked/config.ko.apk []
libscan game-apks-unpacked/config.my.apk []
libscan game-apks-unpacked/config.pt.apk []
libscan game-apks-unpacked/config.ru.apk []
libscan game-apks-unpacked/config.th.apk []
libscan game-apks-unpacked/config.tr.apk []
libscan game-apks-unpacked/config.tvdpi.apk []
libscan game-apks-unpacked/config.vi.apk []
libscan game-apks-unpacked/config.zh.apk []
libscan game-apks-unpacked/install_time_asset_pack.apk []
install FULL apks (incl. armeabi-v7a split): game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk 
Success
redroid[r12std] install ok=1
    codePath=/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==
    legacyNativeLibraryDir=/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/lib
    primaryCpuAbi=armeabi-v7a
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/base.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_config.ar.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_config.armeabi_v7a.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_config.de.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_config.en.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_config.es.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_config.fr.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_config.hi.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_config.in.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_config.it.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_config.ja.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_config.ko.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_config.my.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_config.pt.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_config.ru.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_config.th.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_config.tr.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_config.tvdpi.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_config.vi.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_config.zh.apk
package:/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/split_install_time_asset_pack.apk
==> launching game on redroid[r12std]...
launcher component: com.supercell.brawlstars/.GameApp
==> run (<=120s): adb -s 127.0.0.1:5555 shell am start -W -n com.supercell.brawlstars/.GameApp
Starting: Intent { cmp=com.supercell.brawlstars/.GameApp }
Status: ok
LaunchState: UNKNOWN (0)
Activity: com.supercell.brawlstars/.GameApp
WaitTime: 57
Complete
fastpoll t=+2s pid=none fast_alive=0
fastpoll t=+4s pid=none fast_alive=0
fastpoll t=+6s pid=none fast_alive=0
fastpoll t=+8s pid=none fast_alive=0
fastpoll t=+10s pid=none fast_alive=0
observe[redroid] t=+10s pid=none alive_polls=0
observe[redroid] t=+20s pid=none alive_polls=0
observe[redroid] t=+30s pid=none alive_polls=0
observe[redroid] t=+40s pid=none alive_polls=0
observe[redroid] t=+50s pid=none alive_polls=0
observe[redroid] t=+60s pid=none alive_polls=0
12-31 09:41:20.054   401   401 I notification_cancel_all: [1000,401,com.supercell.brawlstars,0,0,0,5,NULL]
12-31 09:41:20.207   401   436 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-31 09:41:20.216   401   436 I wm_create_activity: [0,229283352,11,com.supercell.brawlstars/.GameApp,NULL,NULL,NULL,268435456]
12-31 09:41:20.218   615   723 D StartingSurfaceDrawer: addSplashScreen com.supercell.brawlstars theme=7f120256 task=11 suggestType=3
12-31 09:41:20.234   401   448 I am_proc_start: [0,2040,10070,com.supercell.brawlstars,pre-top-activity,{com.supercell.brawlstars/com.supercell.brawlstars.GameApp}]
12-31 09:41:20.234   401   448 I ActivityManager: Start proc 2040:com.supercell.brawlstars/u0a70 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:41:20.245   401  2002 I am_proc_bound: [0,2040,com.supercell.brawlstars]
12-31 09:41:20.247   401  2002 I wm_restart_activity: [0,229283352,11,com.supercell.brawlstars/.GameApp]
12-31 09:41:20.247   401  2002 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 09:41:20.261  2040  2040 D AndroidRuntime: Shutting down VM
12-31 09:41:20.262  2040  2040 E AndroidRuntime: FATAL EXCEPTION: main
12-31 09:41:20.262  2040  2040 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 2040
12-31 09:41:20.262  2040  2040 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: "/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/lib/arm/libsupercell_brawlstars.so" is for EM_ARM (40) instead of EM_386 (3)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1656)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at tlb.A.a(Unknown Source:2)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at tlb.A.b(Unknown Source:3)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at tlb.A.a(Unknown Source:29)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at tlb.A.d(Unknown Source:10)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at tlb.A.<clinit>(Unknown Source:2)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at tlb.A.d(Unknown Source:0)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:262)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:975)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1062)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1310)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3011)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3003)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at android.app.ActivityThread.handleBindApplication(ActivityThread.java:6626)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at android.app.ActivityThread.access$1500(ActivityThread.java:247)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at android.app.ActivityThread$H.handleMessage(ActivityThread.java:2057)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at android.os.Handler.dispatchMessage(Handler.java:106)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at android.os.Looper.loopOnce(Looper.java:201)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at android.os.Looper.loop(Looper.java:288)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at android.app.ActivityThread.main(ActivityThread.java:7842)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at java.lang.reflect.Method.invoke(Native Method)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:548)
12-31 09:41:20.262  2040  2040 E AndroidRuntime: 	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:1003)
12-31 09:41:20.262   401   721 I am_crash: [2040,0,com.supercell.brawlstars,954842180,java.lang.UnsatisfiedLinkError,dlopen failed: "/data/app/~~6sC2Z1BtBpbgVP6CjxUtuw==/com.supercell.brawlstars-QDZEDhZoxgTYG_oKUDzWhw==/lib/arm/libsupercell_brawlstars.so" is for EM_ARM (40) instead of EM_386 (3),Runtime.java,1077]
12-31 09:41:20.263   401   721 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-31 09:41:20.263   401   721 I wm_finish_activity: [0,229283352,11,com.supercell.brawlstars/.GameApp,force-crash]
12-31 09:41:20.263   401   721 I wm_pause_activity: [0,229283352,com.supercell.brawlstars/.GameApp,userLeaving=false,finish]
12-31 09:41:20.264  2040  2040 I Process : Sending signal. PID: 2040 SIG: 9
12-31 09:41:20.264   401   441 I sysui_multi_action: [757,1144,758,7,806,com.supercell.brawlstars,871,com.supercell.brawlstars.GameApp]
12-31 09:41:20.271   401   436 I ActivityManager: Process com.supercell.brawlstars (pid 2040) has died: fg  TOP 
12-31 09:41:20.271   401   436 I am_proc_died: [0,2040,com.supercell.brawlstars,0,2]
12-31 09:41:20.271   130   130 I Zygote  : Process 2040 exited due to signal 9 (Killed)
12-31 09:41:20.535   401   442 W InputManager-JNI: Input channel object 'ca41973 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-31 09:41:20.567   401   442 I wm_task_removed: [11,removeChild:removeChild last r=ActivityRecord{daa9618 u0 com.supercell.brawlstars/.GameApp t-1 f}} in t=Task{b984fe1 #11 type=standard A=10070:com.supercell.brawlstars U=0 visible=false mode=fullscreen translucent=true sz=0}]
12-31 09:41:20.702    97    97 I sf_frame_dur: [Splash Screen com.supercell.brawlstars#0,3,1,0,0,0,0,0]
12-31 09:41:20.763   401   441 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{daa9618 u0 com.supercell.brawlstars/.GameApp t-1 f}}
screenshot: game-test-artifacts/redroid-r12std.png
redroid[r12std] alive=0 qoG=1 fast_alive=0
redroid r12std verdict: CRASHED_EARLY alive=0 qoG=1 fast=0 img=redroid/redroid:12.0.0-latest fast_alive=0
==> --- redroid attempt image=redroid/redroid:11.0.0-latest label=r11std ---
==> run (<=900s): docker pull redroid/redroid:11.0.0-latest
11.0.0-latest: Pulling from redroid/redroid
86659c33c84d: Pulling fs layer
86659c33c84d: Verifying Checksum
86659c33c84d: Download complete
86659c33c84d: Pull complete
Digest: sha256:60b0810684be4578733a847be3314c50b70f73bc92405b5a627ebe9b633ebb5e
Status: Downloaded newer image for redroid/redroid:11.0.0-latest
docker.io/redroid/redroid:11.0.0-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data-r11std:/data redroid/redroid:11.0.0-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
de9925b49615aee5e7578205cb5bbe60bf9b90c57dce23c7480960d253b3face
already connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid[r11std] boot_completed=1 after 50s
==> redroid[r11std] props (detection evidence):
prop ro.kernel.qemu=1
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,x86,arm64-v8a,armeabi-v7a,armeabi
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.dalvik.vm.isa.arm64=x86_64
prop ro.build.fingerprint=redroid/redroid_x86_64/redroid_x86_64:11/RD2A.211001.002/eng.frank.20240527.144006:userdebug/test-keys
prop ro.product.model=redroid11_x86_64
uname_m=x86_64
==> run (<=120s): python3 -c import zipfile,sys
for a in sys.argv[1:]:
    try:
        hits=[n for n in zipfile.ZipFile(a).namelist() if n.endswith('libsupercell_brawlstars.so')]
        print('libscan', a, hits)
    except Exception as e:
        print('libscan', a, 'ERR', e) game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
libscan game-apks-unpacked/com.supercell.brawlstars.apk []
libscan game-apks-unpacked/config.ar.apk []
libscan game-apks-unpacked/config.armeabi_v7a.apk ['lib/armeabi-v7a/libsupercell_brawlstars.so']
libscan game-apks-unpacked/config.de.apk []
libscan game-apks-unpacked/config.en.apk []
libscan game-apks-unpacked/config.es.apk []
libscan game-apks-unpacked/config.fr.apk []
libscan game-apks-unpacked/config.hi.apk []
libscan game-apks-unpacked/config.in.apk []
libscan game-apks-unpacked/config.it.apk []
libscan game-apks-unpacked/config.ja.apk []
libscan game-apks-unpacked/config.ko.apk []
libscan game-apks-unpacked/config.my.apk []
libscan game-apks-unpacked/config.pt.apk []
libscan game-apks-unpacked/config.ru.apk []
libscan game-apks-unpacked/config.th.apk []
libscan game-apks-unpacked/config.tr.apk []
libscan game-apks-unpacked/config.tvdpi.apk []
libscan game-apks-unpacked/config.vi.apk []
libscan game-apks-unpacked/config.zh.apk []
libscan game-apks-unpacked/install_time_asset_pack.apk []
install FULL apks (incl. armeabi-v7a split): game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk 
Success
redroid[r11std] install ok=1
    codePath=/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==
    legacyNativeLibraryDir=/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/lib
    primaryCpuAbi=armeabi-v7a
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/base.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_config.ar.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_config.armeabi_v7a.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_config.de.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_config.en.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_config.es.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_config.fr.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_config.hi.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_config.in.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_config.it.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_config.ja.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_config.ko.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_config.my.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_config.pt.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_config.ru.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_config.th.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_config.tr.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_config.tvdpi.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_config.vi.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_config.zh.apk
package:/data/app/~~8Og9C8unwAabtOFphn4Cfg==/com.supercell.brawlstars-IF62Xs1-lbSSmLsEdRft_Q==/split_install_time_asset_pack.apk
==> launching game on redroid[r11std]...
launcher component: com.supercell.brawlstars/.GameApp
==> run (<=120s): adb -s 127.0.0.1:5555 shell am start -W -n com.supercell.brawlstars/.GameApp
Starting: Intent { cmp=com.supercell.brawlstars/.GameApp }
fastpoll t=+2s pid=10464 fast_alive=1
fastpoll t=+4s pid=10616 fast_alive=2
fastpoll t=+6s pid=none fast_alive=2
fastpoll t=+8s pid=10894 fast_alive=3
fastpoll t=+10s pid=none fast_alive=3
observe[redroid] t=+10s pid=11741 alive_polls=1
observe[redroid] t=+20s pid=none alive_polls=1
observe[redroid] t=+30s pid=none alive_polls=1
observe[redroid] t=+40s pid=13856 alive_polls=2
observe[redroid] t=+50s pid=14556 alive_polls=3
observe[redroid] t=+60s pid=none alive_polls=3
12-31 09:42:57.692   268   309 I chatty  : uid=1000(system) ActivityManager expire 39 lines
12-31 09:42:59.055   268   308 I dvm_lock_sample: [system_server,1,ActivityManager,118,ActivityTaskManagerService.java,6317,void com.android.server.wm.ActivityTaskManagerService$LocalService.setAllowAppSwitches(java.lang.String, int, int),,0,null,23]
12-31 09:42:59.055   268   307 I dvm_lock_sample: [system_server,0,android.bg,100,ActivityManagerService.java,2002,void com.android.server.am.ActivityManagerService$5.handleMessage(android.os.Message),ProcessList.java,2062,void com.android.server.am.ProcessList.handleProcessStart(com.android.server.am.ProcessRecord, java.lang.String, int[], int, int, int, java.lang.String, java.lang.String, java.lang.String, long),20]
12-31 09:42:59.058   268   407 I dvm_lock_sample: [system_server,0,backup,101,ActivityManagerService.java,6820,java.lang.String com.android.server.am.ActivityManagerService.checkContentProviderAccess(java.lang.String, int),ProcessList.java,2062,void com.android.server.am.ProcessList.handleProcessStart(com.android.server.am.ProcessRecord, java.lang.String, int[], int, int, int, java.lang.String, java.lang.String, java.lang.String, long),20]
12-31 09:43:02.756   268   308 I am_wtf  : [0,268,system_server,-1,ActivityManager,Sending non-protected broadcast com.android.systemui.demo from system 458:com.android.systemui/u0a109 pkg com.android.systemui]
12-31 09:43:02.757   268   308 I am_wtf  : [0,268,system_server,-1,ActivityManager,Sending non-protected broadcast com.android.systemui.demo from system 458:com.android.systemui/u0a109 pkg com.android.systemui]
12-31 09:43:24.228   268   309 I chatty  : uid=1000(system) ActivityManager expire 29 lines
12-31 09:43:24.233   268   268 I notification_cancel_all: [1000,268,com.supercell.brawlstars,0,0,0,5,NULL]
12-31 09:43:24.348   268   570 I wm_create_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp,NULL,NULL,NULL,268435456]
12-31 09:43:24.490   268  1677 I am_proc_bound: [0,1935,com.supercell.brawlstars]
12-31 09:43:24.490   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:24.713   268  1677 I am_proc_died: [0,1935,com.supercell.brawlstars,0,2]
12-31 09:43:24.869   268  1677 I am_proc_bound: [0,1962,com.supercell.brawlstars]
12-31 09:43:24.870   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:25.094   268  1677 I am_proc_died: [0,1962,com.supercell.brawlstars,0,2]
12-31 09:43:25.237   268   567 I am_proc_bound: [0,1992,com.supercell.brawlstars]
12-31 09:43:25.238   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:25.460   268  1677 I am_proc_died: [0,1992,com.supercell.brawlstars,0,2]
12-31 09:43:25.596   268  1677 I am_proc_bound: [0,2016,com.supercell.brawlstars]
12-31 09:43:25.596   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:25.816   268  1677 I am_proc_died: [0,2016,com.supercell.brawlstars,0,2]
12-31 09:43:25.952   268  1677 I am_proc_bound: [0,2041,com.supercell.brawlstars]
12-31 09:43:25.953   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:26.171   268  1677 I am_proc_died: [0,2041,com.supercell.brawlstars,0,2]
12-31 09:43:26.305   268   940 I am_proc_bound: [0,2066,com.supercell.brawlstars]
12-31 09:43:26.306   268   940 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:26.524   268   940 I am_proc_died: [0,2066,com.supercell.brawlstars,0,2]
12-31 09:43:26.659   268   940 I am_proc_bound: [0,2091,com.supercell.brawlstars]
12-31 09:43:26.659   268   940 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:26.890   268   567 I am_proc_died: [0,2091,com.supercell.brawlstars,0,2]
12-31 09:43:27.023   268   567 I am_proc_bound: [0,2116,com.supercell.brawlstars]
12-31 09:43:27.024   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:27.249   268   567 I am_proc_died: [0,2116,com.supercell.brawlstars,0,2]
12-31 09:43:27.383   268   567 I am_proc_bound: [0,2141,com.supercell.brawlstars]
12-31 09:43:27.384   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:27.600   268   567 I am_proc_died: [0,2141,com.supercell.brawlstars,0,2]
12-31 09:43:27.736   268   567 I am_proc_bound: [0,2166,com.supercell.brawlstars]
12-31 09:43:27.737   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:27.955   268   567 I am_proc_died: [0,2166,com.supercell.brawlstars,0,2]
12-31 09:43:28.090   268   567 I am_proc_bound: [0,2192,com.supercell.brawlstars]
12-31 09:43:28.090   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:28.308   268  1677 I am_proc_died: [0,2192,com.supercell.brawlstars,0,2]
12-31 09:43:28.443   268  1677 I am_proc_bound: [0,2217,com.supercell.brawlstars]
12-31 09:43:28.444   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:28.667   268  1677 I am_proc_died: [0,2217,com.supercell.brawlstars,0,2]
12-31 09:43:28.802   268  1677 I am_proc_bound: [0,2242,com.supercell.brawlstars]
12-31 09:43:28.803   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:29.024   268  1677 I am_proc_died: [0,2242,com.supercell.brawlstars,0,2]
12-31 09:43:29.155   268  1677 I am_proc_bound: [0,2266,com.supercell.brawlstars]
12-31 09:43:29.156   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:29.378   268   567 I am_proc_died: [0,2266,com.supercell.brawlstars,0,2]
12-31 09:43:29.516   268   567 I am_proc_bound: [0,2291,com.supercell.brawlstars]
12-31 09:43:29.517   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:29.740   268  1677 I am_proc_died: [0,2291,com.supercell.brawlstars,0,2]
12-31 09:43:29.876   268  1677 I am_proc_bound: [0,2316,com.supercell.brawlstars]
12-31 09:43:29.876   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:30.102   268   567 I am_proc_died: [0,2316,com.supercell.brawlstars,0,2]
12-31 09:43:30.241   268   567 I am_proc_bound: [0,2341,com.supercell.brawlstars]
12-31 09:43:30.242   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:30.463   268   940 I am_proc_died: [0,2341,com.supercell.brawlstars,0,2]
12-31 09:43:30.599   268   940 I am_proc_bound: [0,2366,com.supercell.brawlstars]
12-31 09:43:30.600   268   940 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:30.821   268   567 I am_proc_died: [0,2366,com.supercell.brawlstars,0,2]
12-31 09:43:30.959   268   567 I am_proc_bound: [0,2391,com.supercell.brawlstars]
12-31 09:43:30.960   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:31.184   268   940 I am_proc_died: [0,2391,com.supercell.brawlstars,0,2]
12-31 09:43:31.321   268   940 I am_proc_bound: [0,2416,com.supercell.brawlstars]
12-31 09:43:31.322   268   940 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:31.551   268   567 I am_proc_died: [0,2416,com.supercell.brawlstars,0,2]
12-31 09:43:31.686   268   567 I am_proc_bound: [0,2441,com.supercell.brawlstars]
12-31 09:43:31.687   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:31.904   268   940 I am_proc_died: [0,2441,com.supercell.brawlstars,0,2]
12-31 09:43:32.038   268   940 I am_proc_bound: [0,2466,com.supercell.brawlstars]
12-31 09:43:32.039   268   940 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:32.254   268   567 I am_proc_died: [0,2466,com.supercell.brawlstars,0,2]
12-31 09:43:32.389   268   567 I am_proc_bound: [0,2491,com.supercell.brawlstars]
12-31 09:43:32.390   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:32.606   268  1677 I am_proc_died: [0,2491,com.supercell.brawlstars,0,2]
12-31 09:43:32.738   268  1677 I am_proc_bound: [0,2515,com.supercell.brawlstars]
12-31 09:43:32.739   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:32.958   268   940 I am_proc_died: [0,2515,com.supercell.brawlstars,0,2]
12-31 09:43:33.092   268   940 I am_proc_bound: [0,2540,com.supercell.brawlstars]
12-31 09:43:33.093   268   940 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:33.315   268   940 I am_proc_died: [0,2540,com.supercell.brawlstars,0,2]
12-31 09:43:33.451   268   940 I am_proc_bound: [0,2565,com.supercell.brawlstars]
12-31 09:43:33.452   268   940 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:33.671   268   567 I am_proc_died: [0,2565,com.supercell.brawlstars,0,2]
12-31 09:43:33.805   268   567 I am_proc_bound: [0,2589,com.supercell.brawlstars]
12-31 09:43:33.806   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:34.024   268   567 I am_proc_died: [0,2589,com.supercell.brawlstars,0,2]
12-31 09:43:34.159   268   567 I am_proc_bound: [0,2614,com.supercell.brawlstars]
12-31 09:43:34.160   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:34.378   268   567 I am_proc_died: [0,2614,com.supercell.brawlstars,0,2]
12-31 09:43:34.383   268   309 I chatty  : uid=1000(system) ActivityManager expire 28 lines
12-31 09:43:34.513   268   567 I am_proc_bound: [0,2639,com.supercell.brawlstars]
12-31 09:43:34.514   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:34.753   268  1677 I am_proc_died: [0,2639,com.supercell.brawlstars,0,2]
12-31 09:43:34.891   268  1677 I am_proc_bound: [0,2664,com.supercell.brawlstars]
12-31 09:43:34.892   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:35.110   268  1677 I am_proc_died: [0,2664,com.supercell.brawlstars,0,2]
12-31 09:43:35.244   268  1677 I am_proc_bound: [0,2689,com.supercell.brawlstars]
12-31 09:43:35.244   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:35.463   268   940 I am_proc_died: [0,2689,com.supercell.brawlstars,0,2]
12-31 09:43:35.617   268   940 I am_proc_bound: [0,2714,com.supercell.brawlstars]
12-31 09:43:35.618   268   940 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:35.836   268  1677 I am_proc_died: [0,2714,com.supercell.brawlstars,0,2]
12-31 09:43:35.971   268  1677 I am_proc_bound: [0,2739,com.supercell.brawlstars]
12-31 09:43:35.972   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:36.193   268   567 I am_proc_died: [0,2739,com.supercell.brawlstars,0,2]
12-31 09:43:36.328   268   567 I am_proc_bound: [0,2764,com.supercell.brawlstars]
12-31 09:43:36.329   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:36.546   268   567 I am_proc_died: [0,2764,com.supercell.brawlstars,0,2]
12-31 09:43:36.680   268   567 I am_proc_bound: [0,2788,com.supercell.brawlstars]
12-31 09:43:36.680   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:36.900   268   940 I am_proc_died: [0,2788,com.supercell.brawlstars,0,2]
12-31 09:43:37.033   268   940 I am_proc_bound: [0,2813,com.supercell.brawlstars]
12-31 09:43:37.034   268   940 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:37.255   268   940 I am_proc_died: [0,2813,com.supercell.brawlstars,0,2]
12-31 09:43:37.388   268   940 I am_proc_bound: [0,2837,com.supercell.brawlstars]
12-31 09:43:37.389   268   940 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:37.608   268  1677 I am_proc_died: [0,2837,com.supercell.brawlstars,0,2]
12-31 09:43:37.742   268  1677 I am_proc_bound: [0,2862,com.supercell.brawlstars]
12-31 09:43:37.743   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:37.966   268  1677 I am_proc_died: [0,2862,com.supercell.brawlstars,0,2]
12-31 09:43:38.101   268  1677 I am_proc_bound: [0,2887,com.supercell.brawlstars]
12-31 09:43:38.102   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:38.325   268   343 I am_proc_died: [0,2887,com.supercell.brawlstars,0,2]
12-31 09:43:38.458   268   343 I am_proc_bound: [0,2912,com.supercell.brawlstars]
12-31 09:43:38.459   268   343 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:38.674   268   343 I am_proc_died: [0,2912,com.supercell.brawlstars,0,2]
12-31 09:43:38.808   268   343 I am_proc_bound: [0,2936,com.supercell.brawlstars]
12-31 09:43:38.808   268   343 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:39.024   268   343 I am_proc_died: [0,2936,com.supercell.brawlstars,0,2]
12-31 09:43:39.159   268   343 I am_proc_bound: [0,2961,com.supercell.brawlstars]
12-31 09:43:39.160   268   343 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:39.268   135   135 I Zygote  : Process 1536 exited due to signal 9 (Killed)
12-31 09:43:39.381   268  1677 I am_proc_died: [0,2961,com.supercell.brawlstars,0,2]
12-31 09:43:39.518   268  1677 I am_proc_bound: [0,2986,com.supercell.brawlstars]
12-31 09:43:39.519   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:39.738   268   343 I am_proc_died: [0,2986,com.supercell.brawlstars,0,2]
12-31 09:43:39.872   268   343 I am_proc_bound: [0,3011,com.supercell.brawlstars]
12-31 09:43:39.873   268   343 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:40.090   268   343 I am_proc_died: [0,3011,com.supercell.brawlstars,0,2]
12-31 09:43:40.224   268   343 I am_proc_bound: [0,3036,com.supercell.brawlstars]
12-31 09:43:40.224   268   343 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:40.446   268  1677 I am_proc_died: [0,3036,com.supercell.brawlstars,0,2]
12-31 09:43:40.579   268  1677 I am_proc_bound: [0,3061,com.supercell.brawlstars]
12-31 09:43:40.580   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:40.802   268   343 I am_proc_died: [0,3061,com.supercell.brawlstars,0,2]
12-31 09:43:40.937   268   343 I am_proc_bound: [0,3086,com.supercell.brawlstars]
12-31 09:43:40.938   268   343 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:41.159   268  1677 I am_proc_died: [0,3086,com.supercell.brawlstars,0,2]
12-31 09:43:41.294   268  1677 I am_proc_bound: [0,3111,com.supercell.brawlstars]
12-31 09:43:41.295   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:41.519   268   343 I ActivityManager: Process com.supercell.brawlstars (pid 3111) has died: fg  TOP 
12-31 09:43:41.519   268   343 I am_proc_died: [0,3111,com.supercell.brawlstars,0,2]
12-31 09:43:41.524   268   309 I ActivityManager: Start proc 3136:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:43:41.652   268   343 I am_proc_bound: [0,3136,com.supercell.brawlstars]
12-31 09:43:41.653   268   343 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:41.871   268   567 I ActivityManager: Process com.supercell.brawlstars (pid 3136) has died: fg  TOP 
12-31 09:43:41.871   268   567 I am_proc_died: [0,3136,com.supercell.brawlstars,0,2]
12-31 09:43:41.876   268   309 I ActivityManager: Start proc 3161:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:43:42.007   268   567 I am_proc_bound: [0,3161,com.supercell.brawlstars]
12-31 09:43:42.008   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:42.230   268   567 I ActivityManager: Process com.supercell.brawlstars (pid 3161) has died: fg  TOP 
12-31 09:43:42.230   268   567 I am_proc_died: [0,3161,com.supercell.brawlstars,0,2]
12-31 09:43:42.235   268   309 I ActivityManager: Start proc 3186:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:43:42.365   268   567 I am_proc_bound: [0,3186,com.supercell.brawlstars]
12-31 09:43:42.366   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:42.586   268  1677 I ActivityManager: Process com.supercell.brawlstars (pid 3186) has died: fg  TOP 
12-31 09:43:42.586   268  1677 I am_proc_died: [0,3186,com.supercell.brawlstars,0,2]
12-31 09:43:42.592   268   309 I ActivityManager: Start proc 3211:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:43:42.722   268  1677 I am_proc_bound: [0,3211,com.supercell.brawlstars]
12-31 09:43:42.723   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:42.945   268   567 I ActivityManager: Process com.supercell.brawlstars (pid 3211) has died: fg  TOP 
12-31 09:43:42.945   268   567 I am_proc_died: [0,3211,com.supercell.brawlstars,0,2]
12-31 09:43:42.952   268   309 I ActivityManager: Start proc 3236:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:43:43.082   268   567 I am_proc_bound: [0,3236,com.supercell.brawlstars]
12-31 09:43:43.083   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:43.322   268  1677 I ActivityManager: Process com.supercell.brawlstars (pid 3236) has died: fg  TOP 
12-31 09:43:43.322   268  1677 I am_proc_died: [0,3236,com.supercell.brawlstars,0,2]
12-31 09:43:43.328   268   309 I ActivityManager: Start proc 3261:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:43:43.456   268  1677 I am_proc_bound: [0,3261,com.supercell.brawlstars]
12-31 09:43:43.457   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:43.674   268  1677 I ActivityManager: Process com.supercell.brawlstars (pid 3261) has died: fg  TOP 
12-31 09:43:43.674   268  1677 I am_proc_died: [0,3261,com.supercell.brawlstars,0,2]
12-31 09:43:43.679   268   309 I ActivityManager: Start proc 3285:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:43:43.809   268  1677 I am_proc_bound: [0,3285,com.supercell.brawlstars]
12-31 09:43:43.810   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:44.028   268   940 I ActivityManager: Process com.supercell.brawlstars (pid 3285) has died: fg  TOP 
12-31 09:43:44.028   268   940 I am_proc_died: [0,3285,com.supercell.brawlstars,0,2]
12-31 09:43:44.033   268   309 I ActivityManager: Start proc 3310:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:43:44.163   268   940 I am_proc_bound: [0,3310,com.supercell.brawlstars]
12-31 09:43:44.164   268   940 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:44.388   268   297 I ActivityManager: Process com.supercell.brawlstars (pid 3310) has died: fg  TOP 
12-31 09:43:44.388   268   297 I am_proc_died: [0,3310,com.supercell.brawlstars,0,2]
12-31 09:43:44.394   268   309 I chatty  : uid=1000(system) ActivityManager expire 29 lines
12-31 09:43:44.394   268   309 I ActivityManager: Start proc 3335:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:43:44.522   268   297 I am_proc_bound: [0,3335,com.supercell.brawlstars]
12-31 09:43:44.523   268   297 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:44.740   268   567 I ActivityManager: Process com.supercell.brawlstars (pid 3335) has died: fg  TOP 
12-31 09:43:44.741   268   567 I am_proc_died: [0,3335,com.supercell.brawlstars,0,2]
12-31 09:43:44.746   268   309 I ActivityManager: Start proc 3360:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:43:44.875   268   567 I am_proc_bound: [0,3360,com.supercell.brawlstars]
12-31 09:43:44.876   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:45.096   268   297 I ActivityManager: Process com.supercell.brawlstars (pid 3360) has died: fg  TOP 
12-31 09:43:45.096   268   297 I am_proc_died: [0,3360,com.supercell.brawlstars,0,2]
12-31 09:43:45.100   268   309 I ActivityManager: Start proc 3386:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:43:45.230   268   297 I am_proc_bound: [0,3386,com.supercell.brawlstars]
12-31 09:43:45.231   268   297 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:45.451   268   297 I ActivityManager: Process com.supercell.brawlstars (pid 3386) has died: fg  TOP 
12-31 09:43:45.451   268   297 I am_proc_died: [0,3386,com.supercell.brawlstars,0,2]
12-31 09:43:45.456   268   309 I ActivityManager: Start proc 3411:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:43:45.584   268   297 I am_proc_bound: [0,3411,com.supercell.brawlstars]
12-31 09:43:45.585   268   297 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:45.805   268   567 I ActivityManager: Process com.supercell.brawlstars (pid 3411) has died: fg  TOP 
12-31 09:43:45.805   268   567 I am_proc_died: [0,3411,com.supercell.brawlstars,0,2]
12-31 09:43:45.810   268   309 I ActivityManager: Start proc 3436:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:43:45.939   268   567 I am_proc_bound: [0,3436,com.supercell.brawlstars]
12-31 09:43:45.940   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:46.158   268   297 I ActivityManager: Process com.supercell.brawlstars (pid 3436) has died: fg  TOP 
12-31 09:43:46.158   268   297 I am_proc_died: [0,3436,com.supercell.brawlstars,0,2]
12-31 09:43:46.163   268   309 I ActivityManager: Start proc 3461:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:43:46.292   268   297 I am_proc_bound: [0,3461,com.supercell.brawlstars]
12-31 09:43:46.293   268   297 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:46.511   268   297 I ActivityManager: Process com.supercell.brawlstars (pid 3461) has died: fg  TOP 
12-31 09:43:46.511   268   297 I am_proc_died: [0,3461,com.supercell.brawlstars,0,2]
12-31 09:43:46.516   268   309 I ActivityManager: Start proc 3486:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:43:46.645   268   297 I am_proc_bound: [0,3486,com.supercell.brawlstars]
12-31 09:43:46.646   268   297 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:46.862   268   567 I ActivityManager: Process com.supercell.brawlstars (pid 3486) has died: fg  TOP 
12-31 09:43:46.862   268   567 I am_proc_died: [0,3486,com.supercell.brawlstars,0,2]
12-31 09:43:46.867   268   309 I ActivityManager: Start proc 3511:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:43:46.996   268   567 I am_proc_bound: [0,3511,com.supercell.brawlstars]
12-31 09:43:46.997   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:47.214   268   567 I ActivityManager: Process com.supercell.brawlstars (pid 3511) has died: fg  TOP 
12-31 09:43:47.214   268   567 I am_proc_died: [0,3511,com.supercell.brawlstars,0,2]
12-31 09:43:47.219   268   309 I ActivityManager: Start proc 3536:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:43:47.347   268   567 I am_proc_bound: [0,3536,com.supercell.brawlstars]
12-31 09:43:47.348   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:47.566   268   567 I ActivityManager: Process com.supercell.brawlstars (pid 3536) has died: fg  TOP 
12-31 09:43:47.566   268   567 I am_proc_died: [0,3536,com.supercell.brawlstars,0,2]
12-31 09:43:47.571   268   309 I ActivityManager: Start proc 3560:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:43:47.702   268   567 I am_proc_bound: [0,3560,com.supercell.brawlstars]
12-31 09:43:47.703   268   567 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
12-31 09:43:47.921   268  1677 I ActivityManager: Process com.supercell.brawlstars (pid 3560) has died: fg  TOP 
12-31 09:43:47.921   268  1677 I am_proc_died: [0,3560,com.supercell.brawlstars,0,2]
12-31 09:43:47.925   268   309 I ActivityManager: Start proc 3585:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:43:48.054   268  1677 I am_proc_bound: [0,3585,com.supercell.brawlstars]
12-31 09:43:48.055   268  1677 I wm_restart_activity: [0,3725513,8,com.supercell.brawlstars/.GameApp]
screenshot: game-test-artifacts/redroid-r11std.png
redroid[r11std] alive=3 qoG=0 fast_alive=3
redroid r11std verdict: CRASHED_EARLY alive=3 qoG=0 fast=3 img=redroid/redroid:11.0.0-latest fast_alive=0
REDROID_RESULT: CRASHED_EARLY native-load failed on all images (spoof round not applicable)
OVERALL: FAILED
==> done. DROIDLOOM=[ENV_BLOCKED (==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state)] REDROID=[CRASHED_EARLY native-load failed on all images (spoof round not applicable)] OVERALL=FAILED

---
## Run 52942428940 — 2026-12-31T10:02:06Z — sha 081bf92
DROIDLOOM_REDROID_TEST v6 host_date=2026-12-31T09:50:30Z runner_kernel=7.0.0-1020-azure arch=x86_64
==> --- environment ---
df: /dev/root       145G   42G  103G  29% /
mem: Mem:            15Gi       863Mi        12Gi        45Mi       3.1Gi        14Gi
dri: card1 
binderfs_dir: ls: cannot access '/sys/fs/binderfs': No such file or directory 
kernel_config_binder: CONFIG_ANDROID_BINDERFS=m 
user_session: running runtime_dir=/run/user/1001
game dir listing: game-apks-arm64/com.supercell.brawlstars@arm64-v8a.xapk 
unpacked bundle game-apks-arm64/com.supercell.brawlstars@arm64-v8a.xapk -> game-apks-unpacked/config.ja.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/install_time_asset_pack.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.in.apk 
game apks: game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk 
==> run (<=600s): sudo apt-get update -y
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Hit:2 http://azure.archive.ubuntu.com/ubuntu noble InRelease
Get:6 https://packages.microsoft.com/ubuntu/24.04/prod noble InRelease [3600 B]
Get:3 http://azure.archive.ubuntu.com/ubuntu noble-updates InRelease [126 kB]
Get:4 http://azure.archive.ubuntu.com/ubuntu noble-backports InRelease [126 kB]
Get:7 https://packages.microsoft.com/ubuntu/24.04/prod noble/main arm64 Packages [962 kB]
Get:5 http://azure.archive.ubuntu.com/ubuntu noble-security InRelease [126 kB]
Get:8 https://packages.microsoft.com/ubuntu/24.04/prod noble/main amd64 Packages [1040 kB]
Get:9 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 Packages [1597 kB]
Get:19 https://packages.microsoft.com/ubuntu/24.04/prod noble/main armhf Packages [12.7 kB]
Get:10 http://azure.archive.ubuntu.com/ubuntu noble-updates/main Translation-en [336 kB]
Get:11 http://azure.archive.ubuntu.com/ubuntu noble-updates/universe amd64 Packages [1762 kB]
Get:12 http://azure.archive.ubuntu.com/ubuntu noble-updates/universe Translation-en [366 kB]
Get:13 http://azure.archive.ubuntu.com/ubuntu noble-updates/restricted amd64 Packages [2153 kB]
Get:14 http://azure.archive.ubuntu.com/ubuntu noble-updates/restricted Translation-en [488 kB]
Get:15 http://azure.archive.ubuntu.com/ubuntu noble-updates/multiverse amd64 Packages [50.9 kB]
Get:16 http://azure.archive.ubuntu.com/ubuntu noble-updates/multiverse Translation-en [15.2 kB]
Get:17 http://azure.archive.ubuntu.com/ubuntu noble-backports/main amd64 Packages [64.9 kB]
Get:18 http://azure.archive.ubuntu.com/ubuntu noble-backports/universe amd64 Packages [34.8 kB]
Get:20 http://azure.archive.ubuntu.com/ubuntu noble-security/main amd64 Packages [1349 kB]
Get:21 http://azure.archive.ubuntu.com/ubuntu noble-security/main Translation-en [265 kB]
Get:22 http://azure.archive.ubuntu.com/ubuntu noble-security/universe amd64 Packages [1300 kB]
Get:23 http://azure.archive.ubuntu.com/ubuntu noble-security/universe Translation-en [278 kB]
Get:24 http://azure.archive.ubuntu.com/ubuntu noble-security/restricted amd64 Packages [2043 kB]
Get:25 http://azure.archive.ubuntu.com/ubuntu noble-security/restricted Translation-en [467 kB]
Get:26 http://azure.archive.ubuntu.com/ubuntu noble-security/multiverse amd64 Packages [46.0 kB]
Get:27 http://azure.archive.ubuntu.com/ubuntu noble-security/multiverse Translation-en [13.3 kB]
Fetched 15.0 MB in 2s (9194 kB/s)
Reading package lists...
==> run (<=300s): sudo DEBIAN_FRONTEND=noninteractive apt-get install -y adb
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  android-libbase android-libboringssl android-libcutils android-liblog
  android-libziparchive android-sdk-platform-tools-common libprotobuf32t64
The following NEW packages will be installed:
  adb android-libbase android-libboringssl android-libcutils android-liblog
  android-libziparchive android-sdk-platform-tools-common libprotobuf32t64
0 upgraded, 8 newly installed, 0 to remove and 257 not upgraded.
Need to get 2147 kB of archives.
After this operation, 6731 kB of additional disk space will be used.
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Get:2 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-liblog amd64 1:34.0.4-1build3 [35.8 kB]
Get:3 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libbase amd64 1:34.0.4-1build3 [99.0 kB]
Get:4 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libboringssl amd64 14.0.0+r11-4build1 [729 kB]
Get:5 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libcutils amd64 1:34.0.4-1build3 [35.7 kB]
Get:6 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libziparchive amd64 1:34.0.4-1build3 [40.7 kB]
Get:7 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libprotobuf32t64 amd64 3.21.12-8.2ubuntu0.4 [923 kB]
Get:8 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 adb amd64 1:34.0.4-1build3 [278 kB]
Get:9 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-sdk-platform-tools-common all 28.0.2+9 [6402 B]
Fetched 2147 kB in 0s (17.6 MB/s)
Selecting previously unselected package android-liblog:amd64.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 217194 files and directories currently installed.)
Preparing to unpack .../0-android-liblog_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-liblog:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libbase:amd64.
Preparing to unpack .../1-android-libbase_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libbase:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libboringssl:amd64.
Preparing to unpack .../2-android-libboringssl_14.0.0+r11-4build1_amd64.deb ...
Unpacking android-libboringssl:amd64 (14.0.0+r11-4build1) ...
Selecting previously unselected package android-libcutils:amd64.
Preparing to unpack .../3-android-libcutils_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libcutils:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libziparchive:amd64.
Preparing to unpack .../4-android-libziparchive_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libziparchive:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package libprotobuf32t64:amd64.
Preparing to unpack .../5-libprotobuf32t64_3.21.12-8.2ubuntu0.4_amd64.deb ...
Unpacking libprotobuf32t64:amd64 (3.21.12-8.2ubuntu0.4) ...
Selecting previously unselected package adb.
Preparing to unpack .../6-adb_1%3a34.0.4-1build3_amd64.deb ...
Unpacking adb (1:34.0.4-1build3) ...
Selecting previously unselected package android-sdk-platform-tools-common.
Preparing to unpack .../7-android-sdk-platform-tools-common_28.0.2+9_all.deb ...
Unpacking android-sdk-platform-tools-common (28.0.2+9) ...
Setting up libprotobuf32t64:amd64 (3.21.12-8.2ubuntu0.4) ...
Setting up android-sdk-platform-tools-common (28.0.2+9) ...
Setting up android-liblog:amd64 (1:34.0.4-1build3) ...
Setting up android-libboringssl:amd64 (14.0.0+r11-4build1) ...
Setting up android-libbase:amd64 (1:34.0.4-1build3) ...
Setting up android-libziparchive:amd64 (1:34.0.4-1build3) ...
Setting up android-libcutils:amd64 (1:34.0.4-1build3) ...
Setting up adb (1:34.0.4-1build3) ...
Processing triggers for man-db (2.12.0-4build2) ...
Not building database; man-db/auto-update is not 'true'.
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...

Running kernel seems to be up-to-date.

No services need to be restarted.

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
adb: /usr/bin/adb Android Debug Bridge version 1.0.41
mount: /dev/binderfs: unknown filesystem type 'binderfs'.
       dmesg(1) may have more information after failed mount system call.
binderfs after mount: ls: cannot access '/sys/fs/binderfs': No such file or directory  dev: 
==> starting attempt 1 (Droidloom)...
==> --- attempt 1: Droidloom ---
modprobe: FATAL: Module ashmem_linux not found in directory /lib/modules/7.0.0-1020-azure
after vkms modprobe dri: card0 card1 
==> run (<=120s): curl -fsSL -o /tmp/denial-repo-key.asc https://denialwm.github.io/denial/denial-repo-key.asc
==> run (<=60s): gpg --show-keys --with-fingerprint /tmp/denial-repo-key.asc
gpg: directory '/home/runner/.gnupg' created
gpg: keybox '/home/runner/.gnupg/pubring.kbx' created
pub   ed25519 2026-07-25 [C] [expires: 2031-07-24]
      AE41 08FA 5E91 E26B E0EE  331E 0F5B 3AD1 6E02 3091
uid                      Doctor Logix (Denial Repository Signing) <doctor.logix@gmail.com>
sub   ed25519 2026-07-25 [S] [expires: 2027-07-25]

==> run (<=300s): sudo apt-get update -y
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Hit:2 http://azure.archive.ubuntu.com/ubuntu noble InRelease
Hit:6 https://packages.microsoft.com/ubuntu/24.04/prod noble InRelease
Hit:3 http://azure.archive.ubuntu.com/ubuntu noble-updates InRelease
Hit:4 http://azure.archive.ubuntu.com/ubuntu noble-backports InRelease
Hit:5 http://azure.archive.ubuntu.com/ubuntu noble-security InRelease
Get:7 https://github.com/denialwm/droidloom/releases/download/packages ./ InRelease [531 B]
Get:8 https://github.com/denialwm/droidloom/releases/download/packages ./ Packages [2584 B]
Fetched 3115 B in 1s (3936 B/s)
Reading package lists...
==> run (<=1200s): sudo env DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends droidloom-runtime droidloom-image droidloom-gapps sway grim adb
Reading package lists...
Building dependency tree...
Reading state information...
adb is already the newest version (1:34.0.4-1build3).
The following additional packages will be installed:
  droidloom-base glib-networking glib-networking-common
  glib-networking-services gsettings-desktop-schemas libasyncns0
  libdisplay-info1 libegl-mesa0 libegl1 libflac12t64 libgles2 libinput-bin
  libinput10 libliftoff0 libmp3lame0 libmpg123-0t64 libmtdev1t64 libopus0
  libpipewire-0.3-0t64 libpipewire-0.3-modules libproxy1v5 libpulse0 libroc0.3
  libseat1 libsnapd-glib-2-1 libsndfile1 libsoup-3.0-0 libsoup-3.0-common
  libspa-0.2-modules libspeexdsp1 libvorbisenc2 libwacom-common libwacom9
  libwayland-server0 libwebrtc-audio-processing1 libwlroots12t64
  libxcb-composite0 libxcb-ewmh2 libxcb-icccm4 libxcb-render-util0 libxcb-res0
  libxcb-xinput0 pipewire pipewire-bin pkexec session-migration swaybg
Suggested packages:
  opus-tools pulseaudio libwacom-bin swayidle swaylock xdg-desktop-portal-wlr
  xdg-desktop-portal-gtk
Recommended packages:
  wireplumber mesa-vulkan-drivers libpipewire-0.3-common rtkit wmenu
  sway-backgrounds foot
The following NEW packages will be installed:
  droidloom-base droidloom-gapps droidloom-image droidloom-runtime
  glib-networking glib-networking-common glib-networking-services grim
  gsettings-desktop-schemas libasyncns0 libdisplay-info1 libegl-mesa0 libegl1
  libflac12t64 libgles2 libinput-bin libinput10 libliftoff0 libmp3lame0
  libmpg123-0t64 libmtdev1t64 libopus0 libpipewire-0.3-0t64
  libpipewire-0.3-modules libproxy1v5 libpulse0 libroc0.3 libseat1
  libsnapd-glib-2-1 libsndfile1 libsoup-3.0-0 libsoup-3.0-common
  libspa-0.2-modules libspeexdsp1 libvorbisenc2 libwacom-common libwacom9
  libwayland-server0 libwebrtc-audio-processing1 libwlroots12t64
  libxcb-composite0 libxcb-ewmh2 libxcb-icccm4 libxcb-render-util0 libxcb-res0
  libxcb-xinput0 pipewire pipewire-bin pkexec session-migration sway swaybg
0 upgraded, 52 newly installed, 0 to remove and 257 not upgraded.
Need to get 1284 MB of archives.
After this operation, 1811 MB of additional disk space will be used.
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Get:2 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwebrtc-audio-processing1 amd64 0.3.1-0ubuntu6 [290 kB]
Get:3 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libspa-0.2-modules amd64 1.0.5-1ubuntu3.3 [628 kB]
Get:4 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpipewire-0.3-0t64 amd64 1.0.5-1ubuntu3.3 [252 kB]
Get:5 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libopus0 amd64 1.4-1build1 [208 kB]
Get:6 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libasyncns0 amd64 0.8-6build4 [11.3 kB]
Get:7 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libflac12t64 amd64 1.4.3+ds-2.1ubuntu2 [197 kB]
Get:8 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libmp3lame0 amd64 3.100-6build1 [142 kB]
Get:9 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libmpg123-0t64 amd64 1.32.5-1ubuntu1.1 [169 kB]
Get:10 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libvorbisenc2 amd64 1.3.7-1build3 [80.8 kB]
Get:11 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsndfile1 amd64 1.2.2-1ubuntu5.24.04.3 [210 kB]
Get:12 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpulse0 amd64 1:16.1+dfsg1-2ubuntu10.1 [292 kB]
Get:13 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libspeexdsp1 amd64 1.2.1-1ubuntu3 [43.1 kB]
Get:14 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libroc0.3 amd64 0.3.0+dfsg-7ubuntu2 [247 kB]
Get:15 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libproxy1v5 amd64 0.5.4-4build1 [26.5 kB]
Get:16 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking-common all 2.80.0-1build1 [6702 B]
Get:17 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking-services amd64 2.80.0-1build1 [12.8 kB]
Get:18 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 session-migration amd64 0.3.9build1 [9034 B]
Get:19 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 gsettings-desktop-schemas all 46.1-0ubuntu1 [35.6 kB]
Get:20 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking amd64 2.80.0-1build1 [64.1 kB]
Get:21 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsoup-3.0-common all 3.4.4-5ubuntu0.11 [13.0 kB]
Get:22 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsoup-3.0-0 amd64 3.4.4-5ubuntu0.11 [292 kB]
Get:23 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libsnapd-glib-2-1 amd64 1.64-0ubuntu5 [107 kB]
Get:24 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpipewire-0.3-modules amd64 1.0.5-1ubuntu3.3 [815 kB]
Get:25 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 pipewire-bin amd64 1.0.5-1ubuntu3.3 [365 kB]
Get:26 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 pipewire amd64 1.0.5-1ubuntu3.3 [90.1 kB]
Get:27 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 pkexec amd64 124-2ubuntu1.24.04.4 [15.9 kB]
Get:28 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 grim amd64 1.4.0+ds-2build2 [16.0 kB]
Get:29 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libdisplay-info1 amd64 0.1.1-2build1 [77.3 kB]
Get:30 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libegl-mesa0 amd64 25.2.8-0ubuntu0.24.04.5 [117 kB]
Get:31 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwacom-common all 2.10.0-2 [63.4 kB]
Get:32 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwacom9 amd64 2.10.0-2 [23.9 kB]
Get:33 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libinput-bin amd64 1.25.0-1ubuntu3.7 [23.6 kB]
Get:34 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libmtdev1t64 amd64 1.1.6-1.1build1 [14.4 kB]
Get:35 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libinput10 amd64 1.25.0-1ubuntu3.7 [133 kB]
Get:36 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libliftoff0 amd64 0.4.1-1 [14.8 kB]
Get:37 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libseat1 amd64 0.8.0-1 [28.3 kB]
Get:38 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwayland-server0 amd64 1.22.0-2.1build1 [33.9 kB]
Get:39 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libegl1 amd64 1.7.0-1build1 [28.7 kB]
Get:40 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libgles2 amd64 1.7.0-1build1 [17.1 kB]
Get:41 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-composite0 amd64 1.15-1ubuntu2 [5304 B]
Get:42 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-ewmh2 amd64 0.4.1-1.1build3 [18.1 kB]
Get:43 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-icccm4 amd64 0.4.1-1.1build3 [10.8 kB]
Get:44 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-render-util0 amd64 0.3.9-1build4 [9608 B]
Get:45 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-res0 amd64 1.15-1ubuntu2 [6682 B]
Get:46 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-xinput0 amd64 1.15-1ubuntu2 [33.2 kB]
Get:47 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libwlroots12t64 amd64 0.17.1-2.1build1 [392 kB]
Get:48 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 swaybg amd64 1.2.0-2build2 [15.8 kB]
Get:49 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 sway amd64 1.9-1build2 [352 kB]
Get:50 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-base 0.1.0-75 [1068 MB]
Get:51 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-image 0.1.0-75 [73.9 MB]
Get:52 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-runtime 0.1.0-75 [11.6 MB]
Get:53 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-gapps 4.9.20260513-75 [124 MB]
Fetched 1284 MB in 16s (78.1 MB/s)
Selecting previously unselected package droidloom-base.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 217255 files and directories currently installed.)
Preparing to unpack .../00-droidloom-base_0.1.0-75_amd64.deb ...
Unpacking droidloom-base (0.1.0-75) ...
Selecting previously unselected package droidloom-image.
Preparing to unpack .../01-droidloom-image_0.1.0-75_amd64.deb ...
Unpacking droidloom-image (0.1.0-75) ...
Selecting previously unselected package libwebrtc-audio-processing1:amd64.
Preparing to unpack .../02-libwebrtc-audio-processing1_0.3.1-0ubuntu6_amd64.deb ...
Unpacking libwebrtc-audio-processing1:amd64 (0.3.1-0ubuntu6) ...
Selecting previously unselected package libspa-0.2-modules:amd64.
Preparing to unpack .../03-libspa-0.2-modules_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libspa-0.2-modules:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package libpipewire-0.3-0t64:amd64.
Preparing to unpack .../04-libpipewire-0.3-0t64_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libpipewire-0.3-0t64:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package libopus0:amd64.
Preparing to unpack .../05-libopus0_1.4-1build1_amd64.deb ...
Unpacking libopus0:amd64 (1.4-1build1) ...
Selecting previously unselected package libasyncns0:amd64.
Preparing to unpack .../06-libasyncns0_0.8-6build4_amd64.deb ...
Unpacking libasyncns0:amd64 (0.8-6build4) ...
Selecting previously unselected package libflac12t64:amd64.
Preparing to unpack .../07-libflac12t64_1.4.3+ds-2.1ubuntu2_amd64.deb ...
Unpacking libflac12t64:amd64 (1.4.3+ds-2.1ubuntu2) ...
Selecting previously unselected package libmp3lame0:amd64.
Preparing to unpack .../08-libmp3lame0_3.100-6build1_amd64.deb ...
Unpacking libmp3lame0:amd64 (3.100-6build1) ...
Selecting previously unselected package libmpg123-0t64:amd64.
Preparing to unpack .../09-libmpg123-0t64_1.32.5-1ubuntu1.1_amd64.deb ...
Unpacking libmpg123-0t64:amd64 (1.32.5-1ubuntu1.1) ...
Selecting previously unselected package libvorbisenc2:amd64.
Preparing to unpack .../10-libvorbisenc2_1.3.7-1build3_amd64.deb ...
Unpacking libvorbisenc2:amd64 (1.3.7-1build3) ...
Selecting previously unselected package libsndfile1:amd64.
Preparing to unpack .../11-libsndfile1_1.2.2-1ubuntu5.24.04.3_amd64.deb ...
Unpacking libsndfile1:amd64 (1.2.2-1ubuntu5.24.04.3) ...
Selecting previously unselected package libpulse0:amd64.
Preparing to unpack .../12-libpulse0_1%3a16.1+dfsg1-2ubuntu10.1_amd64.deb ...
Unpacking libpulse0:amd64 (1:16.1+dfsg1-2ubuntu10.1) ...
Selecting previously unselected package libspeexdsp1:amd64.
Preparing to unpack .../13-libspeexdsp1_1.2.1-1ubuntu3_amd64.deb ...
Unpacking libspeexdsp1:amd64 (1.2.1-1ubuntu3) ...
Selecting previously unselected package libroc0.3:amd64.
Preparing to unpack .../14-libroc0.3_0.3.0+dfsg-7ubuntu2_amd64.deb ...
Unpacking libroc0.3:amd64 (0.3.0+dfsg-7ubuntu2) ...
Selecting previously unselected package libproxy1v5:amd64.
Preparing to unpack .../15-libproxy1v5_0.5.4-4build1_amd64.deb ...
Unpacking libproxy1v5:amd64 (0.5.4-4build1) ...
Selecting previously unselected package glib-networking-common.
Preparing to unpack .../16-glib-networking-common_2.80.0-1build1_all.deb ...
Unpacking glib-networking-common (2.80.0-1build1) ...
Selecting previously unselected package glib-networking-services.
Preparing to unpack .../17-glib-networking-services_2.80.0-1build1_amd64.deb ...
Unpacking glib-networking-services (2.80.0-1build1) ...
Selecting previously unselected package session-migration.
Preparing to unpack .../18-session-migration_0.3.9build1_amd64.deb ...
Unpacking session-migration (0.3.9build1) ...
Selecting previously unselected package gsettings-desktop-schemas.
Preparing to unpack .../19-gsettings-desktop-schemas_46.1-0ubuntu1_all.deb ...
Unpacking gsettings-desktop-schemas (46.1-0ubuntu1) ...
Selecting previously unselected package glib-networking:amd64.
Preparing to unpack .../20-glib-networking_2.80.0-1build1_amd64.deb ...
Unpacking glib-networking:amd64 (2.80.0-1build1) ...
Selecting previously unselected package libsoup-3.0-common.
Preparing to unpack .../21-libsoup-3.0-common_3.4.4-5ubuntu0.11_all.deb ...
Unpacking libsoup-3.0-common (3.4.4-5ubuntu0.11) ...
Selecting previously unselected package libsoup-3.0-0:amd64.
Preparing to unpack .../22-libsoup-3.0-0_3.4.4-5ubuntu0.11_amd64.deb ...
Unpacking libsoup-3.0-0:amd64 (3.4.4-5ubuntu0.11) ...
Selecting previously unselected package libsnapd-glib-2-1:amd64.
Preparing to unpack .../23-libsnapd-glib-2-1_1.64-0ubuntu5_amd64.deb ...
Unpacking libsnapd-glib-2-1:amd64 (1.64-0ubuntu5) ...
Selecting previously unselected package libpipewire-0.3-modules:amd64.
Preparing to unpack .../24-libpipewire-0.3-modules_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libpipewire-0.3-modules:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pipewire-bin.
Preparing to unpack .../25-pipewire-bin_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking pipewire-bin (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pipewire:amd64.
Preparing to unpack .../26-pipewire_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking pipewire:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pkexec.
Preparing to unpack .../27-pkexec_124-2ubuntu1.24.04.4_amd64.deb ...
Unpacking pkexec (124-2ubuntu1.24.04.4) ...
Selecting previously unselected package droidloom-runtime.
Preparing to unpack .../28-droidloom-runtime_0.1.0-75_amd64.deb ...
Unpacking droidloom-runtime (0.1.0-75) ...
Selecting previously unselected package droidloom-gapps.
Preparing to unpack .../29-droidloom-gapps_4.9.20260513-75_amd64.deb ...
Unpacking droidloom-gapps (4.9.20260513-75) ...
Selecting previously unselected package grim.
Preparing to unpack .../30-grim_1.4.0+ds-2build2_amd64.deb ...
Unpacking grim (1.4.0+ds-2build2) ...
Selecting previously unselected package libdisplay-info1:amd64.
Preparing to unpack .../31-libdisplay-info1_0.1.1-2build1_amd64.deb ...
Unpacking libdisplay-info1:amd64 (0.1.1-2build1) ...
Selecting previously unselected package libegl-mesa0:amd64.
Preparing to unpack .../32-libegl-mesa0_25.2.8-0ubuntu0.24.04.5_amd64.deb ...
Unpacking libegl-mesa0:amd64 (25.2.8-0ubuntu0.24.04.5) ...
Selecting previously unselected package libwacom-common.
Preparing to unpack .../33-libwacom-common_2.10.0-2_all.deb ...
Unpacking libwacom-common (2.10.0-2) ...
Selecting previously unselected package libwacom9:amd64.
Preparing to unpack .../34-libwacom9_2.10.0-2_amd64.deb ...
Unpacking libwacom9:amd64 (2.10.0-2) ...
Selecting previously unselected package libinput-bin.
Preparing to unpack .../35-libinput-bin_1.25.0-1ubuntu3.7_amd64.deb ...
Unpacking libinput-bin (1.25.0-1ubuntu3.7) ...
Selecting previously unselected package libmtdev1t64:amd64.
Preparing to unpack .../36-libmtdev1t64_1.1.6-1.1build1_amd64.deb ...
Unpacking libmtdev1t64:amd64 (1.1.6-1.1build1) ...
Selecting previously unselected package libinput10:amd64.
Preparing to unpack .../37-libinput10_1.25.0-1ubuntu3.7_amd64.deb ...
Unpacking libinput10:amd64 (1.25.0-1ubuntu3.7) ...
Selecting previously unselected package libliftoff0:amd64.
Preparing to unpack .../38-libliftoff0_0.4.1-1_amd64.deb ...
Unpacking libliftoff0:amd64 (0.4.1-1) ...
Selecting previously unselected package libseat1:amd64.
Preparing to unpack .../39-libseat1_0.8.0-1_amd64.deb ...
Unpacking libseat1:amd64 (0.8.0-1) ...
Selecting previously unselected package libwayland-server0:amd64.
Preparing to unpack .../40-libwayland-server0_1.22.0-2.1build1_amd64.deb ...
Unpacking libwayland-server0:amd64 (1.22.0-2.1build1) ...
Selecting previously unselected package libegl1:amd64.
Preparing to unpack .../41-libegl1_1.7.0-1build1_amd64.deb ...
Unpacking libegl1:amd64 (1.7.0-1build1) ...
Selecting previously unselected package libgles2:amd64.
Preparing to unpack .../42-libgles2_1.7.0-1build1_amd64.deb ...
Unpacking libgles2:amd64 (1.7.0-1build1) ...
Selecting previously unselected package libxcb-composite0:amd64.
Preparing to unpack .../43-libxcb-composite0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-composite0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libxcb-ewmh2:amd64.
Preparing to unpack .../44-libxcb-ewmh2_0.4.1-1.1build3_amd64.deb ...
Unpacking libxcb-ewmh2:amd64 (0.4.1-1.1build3) ...
Selecting previously unselected package libxcb-icccm4:amd64.
Preparing to unpack .../45-libxcb-icccm4_0.4.1-1.1build3_amd64.deb ...
Unpacking libxcb-icccm4:amd64 (0.4.1-1.1build3) ...
Selecting previously unselected package libxcb-render-util0:amd64.
Preparing to unpack .../46-libxcb-render-util0_0.3.9-1build4_amd64.deb ...
Unpacking libxcb-render-util0:amd64 (0.3.9-1build4) ...
Selecting previously unselected package libxcb-res0:amd64.
Preparing to unpack .../47-libxcb-res0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-res0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libxcb-xinput0:amd64.
Preparing to unpack .../48-libxcb-xinput0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-xinput0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libwlroots12t64:amd64.
Preparing to unpack .../49-libwlroots12t64_0.17.1-2.1build1_amd64.deb ...
Unpacking libwlroots12t64:amd64 (0.17.1-2.1build1) ...
Selecting previously unselected package swaybg.
Preparing to unpack .../50-swaybg_1.2.0-2build2_amd64.deb ...
Unpacking swaybg (1.2.0-2build2) ...
Selecting previously unselected package sway.
Preparing to unpack .../51-sway_1.9-1build2_amd64.deb ...
Unpacking sway (1.9-1build2) ...
Setting up libliftoff0:amd64 (0.4.1-1) ...
Setting up libwayland-server0:amd64 (1.22.0-2.1build1) ...
Setting up libxcb-res0:amd64 (1.15-1ubuntu2) ...
Setting up session-migration (0.3.9build1) ...
Created symlink /etc/systemd/user/graphical-session-pre.target.wants/session-migration.service → /usr/lib/systemd/user/session-migration.service.
Setting up libproxy1v5:amd64 (0.5.4-4build1) ...
Setting up libdisplay-info1:amd64 (0.1.1-2build1) ...
Setting up libxcb-xinput0:amd64 (1.15-1ubuntu2) ...
Setting up libwebrtc-audio-processing1:amd64 (0.3.1-0ubuntu6) ...
Setting up pkexec (124-2ubuntu1.24.04.4) ...
Setting up libxcb-render-util0:amd64 (0.3.9-1build4) ...
Setting up libxcb-icccm4:amd64 (0.4.1-1.1build3) ...
Setting up libsoup-3.0-common (3.4.4-5ubuntu0.11) ...
Setting up libmpg123-0t64:amd64 (1.32.5-1ubuntu1.1) ...
Setting up libegl-mesa0:amd64 (25.2.8-0ubuntu0.24.04.5) ...
Setting up libgles2:amd64 (1.7.0-1build1) ...
Setting up libspa-0.2-modules:amd64 (1.0.5-1ubuntu3.3) ...
Setting up libopus0:amd64 (1.4-1build1) ...
Setting up swaybg (1.2.0-2build2) ...
Setting up droidloom-base (0.1.0-75) ...
Setting up libxcb-composite0:amd64 (1.15-1ubuntu2) ...
Setting up libmtdev1t64:amd64 (1.1.6-1.1build1) ...
Setting up libasyncns0:amd64 (0.8-6build4) ...
Setting up droidloom-image (0.1.0-75) ...
Setting up libspeexdsp1:amd64 (1.2.1-1ubuntu3) ...
Setting up libegl1:amd64 (1.7.0-1build1) ...
Setting up grim (1.4.0+ds-2build2) ...
Setting up libxcb-ewmh2:amd64 (0.4.1-1.1build3) ...
Setting up libflac12t64:amd64 (1.4.3+ds-2.1ubuntu2) ...
Setting up libseat1:amd64 (0.8.0-1) ...
Setting up glib-networking-common (2.80.0-1build1) ...
Setting up libpipewire-0.3-0t64:amd64 (1.0.5-1ubuntu3.3) ...
Setting up libmp3lame0:amd64 (3.100-6build1) ...
Setting up libvorbisenc2:amd64 (1.3.7-1build3) ...
Setting up libwacom-common (2.10.0-2) ...
Setting up gsettings-desktop-schemas (46.1-0ubuntu1) ...
Setting up glib-networking-services (2.80.0-1build1) ...
Setting up libwacom9:amd64 (2.10.0-2) ...
Setting up libroc0.3:amd64 (0.3.0+dfsg-7ubuntu2) ...
Setting up libinput-bin (1.25.0-1ubuntu3.7) ...
Setting up libsndfile1:amd64 (1.2.2-1ubuntu5.24.04.3) ...
Setting up libinput10:amd64 (1.25.0-1ubuntu3.7) ...
Setting up libpulse0:amd64 (1:16.1+dfsg1-2ubuntu10.1) ...
Setting up libwlroots12t64:amd64 (0.17.1-2.1build1) ...
Setting up sway (1.9-1build2) ...
Processing triggers for man-db (2.12.0-4build2) ...
Not building database; man-db/auto-update is not 'true'.
Processing triggers for libglib2.0-0t64:amd64 (2.80.0-6ubuntu3.10) ...
Processing triggers for udev (255.4-1ubuntu8.19) ...
Setting up glib-networking:amd64 (2.80.0-1build1) ...
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...
Setting up libsoup-3.0-0:amd64 (3.4.4-5ubuntu0.11) ...
Setting up libsnapd-glib-2-1:amd64 (1.64-0ubuntu5) ...
Setting up libpipewire-0.3-modules:amd64 (1.0.5-1ubuntu3.3) ...
Setting up pipewire-bin (1.0.5-1ubuntu3.3) ...
Setting up pipewire:amd64 (1.0.5-1ubuntu3.3) ...
Created symlink /etc/systemd/user/default.target.wants/filter-chain.service → /usr/lib/systemd/user/filter-chain.service.
Created symlink /etc/systemd/user/sockets.target.wants/pipewire.socket → /usr/lib/systemd/user/pipewire.socket.
Created symlink /etc/systemd/user/default.target.wants/pipewire.service → /usr/lib/systemd/user/pipewire.service.
Setting up droidloom-runtime (0.1.0-75) ...
Droidloom is installed and stopped. Run droidloomctl start as your desktop user.
First start may request administrator authentication to create /etc/droidloom configuration, the service authorization rule, and Android data files under /var/lib/droidloom. Builds and subsequent starts do not need sudo.
Setting up droidloom-gapps (4.9.20260513-75) ...
Droidloom is installed and stopped. Run droidloomctl start as your desktop user.
First start may request administrator authentication to create /etc/droidloom configuration, the service authorization rule, and Android data files under /var/lib/droidloom. Builds and subsequent starts do not need sudo.
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...

Running kernel seems to be up-to-date.

No services need to be restarted.

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
==> run (<=120s): droidloomctl --version
droidloomctl 0.1.0
==> run (<=60s): systemctl --user status --no-pager -n 5
● runnervmdxvd2
    State: running
    Units: 177 loaded (incl. loaded aliases)
     Jobs: 0 queued
   Failed: 0 units
    Since: Thu 2026-12-31 09:32:54 UTC; 18min ago
  systemd: 255.4-1ubuntu8.19
   CGroup: /user.slice/user-1001.slice/user@1001.service
           ├─init.scope
           │ ├─1020 /usr/lib/systemd/systemd --user
           │ └─1026 "(sd-pam)"
           └─session.slice
             └─dbus.service
               └─3957 /usr/bin/dbus-daemon --session --address=systemd: --nofork --nopidfile --systemd-activation --syslog-only
sway socket: /run/user/1001/wayland-1
==> run (<=60s): droidloomctl gpu
GPU choice auto: Droidloom needs an AMD, Intel, NVIDIA, Qualcomm Adreno or Arm Mali GPU: no GPU matches auto; found: none. Configuration was not changed.
Choose with: droidloomctl gpu auto|amd|intel|nvidia|qualcomm|mali|PCI-ADDRESS
==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state
Droidloom package setup failed: Droidloom needs an AMD, Intel, NVIDIA, Qualcomm Adreno or Arm Mali GPU: no GPU matches auto; found: none. Configuration was not changed.
DROIDLOOM_RESULT: ENV_BLOCKED (==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state)
==> run (<=120s): droidloomctl stop
Waiting for Droidloom services to stop (up to 160 seconds)...
Droidloom is stopped
==> starting attempt 2 (Redroid)...
==> --- redroid attempt image=redroid/redroid:12.0.0_64only-latest label=r12 ---
==> run (<=900s): docker pull redroid/redroid:12.0.0_64only-latest
12.0.0_64only-latest: Pulling from redroid/redroid
5c0109100969: Pulling fs layer
5c0109100969: Verifying Checksum
5c0109100969: Download complete
5c0109100969: Pull complete
Digest: sha256:a6c464bbedcf1dcb67dbf91f329fbb19bee5b50631f0ca6bda6ed7c41b0e64e2
Status: Downloaded newer image for redroid/redroid:12.0.0_64only-latest
docker.io/redroid/redroid:12.0.0_64only-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data-r12:/data redroid/redroid:12.0.0_64only-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
e45336ae57eab7df70cd8f2c07a7c67dab6051e14dd49fda5decea3cd37812db
* daemon not running; starting now at tcp:5037
* daemon started successfully
connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid[r12] boot_completed=1 after 50s
==> redroid[r12] props (detection evidence):
prop ro.kernel.qemu=
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,arm64-v8a
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.dalvik.vm.isa.arm64=x86_64
prop ro.build.fingerprint=redroid/redroid_x86_64_only/redroid_x86_64_only:12/SP1A.210812.016.C2/eng.frank.20240527.145941:userdebug/test-keys
prop ro.product.model=redroid12_x86_64_only
uname_m=x86_64
==> run (<=120s): python3 -c import zipfile,sys
for a in sys.argv[1:]:
    try:
        hits=[n for n in zipfile.ZipFile(a).namelist() if n.endswith('libsupercell_brawlstars.so')]
        print('libscan', a, hits)
    except Exception as e:
        print('libscan', a, 'ERR', e) game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
libscan game-apks-unpacked/com.supercell.brawlstars.apk []
libscan game-apks-unpacked/config.ar.apk []
libscan game-apks-unpacked/config.armeabi_v7a.apk ['lib/armeabi-v7a/libsupercell_brawlstars.so']
libscan game-apks-unpacked/config.de.apk []
libscan game-apks-unpacked/config.en.apk []
libscan game-apks-unpacked/config.es.apk []
libscan game-apks-unpacked/config.fr.apk []
libscan game-apks-unpacked/config.hi.apk []
libscan game-apks-unpacked/config.in.apk []
libscan game-apks-unpacked/config.it.apk []
libscan game-apks-unpacked/config.ja.apk []
libscan game-apks-unpacked/config.ko.apk []
libscan game-apks-unpacked/config.my.apk []
libscan game-apks-unpacked/config.pt.apk []
libscan game-apks-unpacked/config.ru.apk []
libscan game-apks-unpacked/config.th.apk []
libscan game-apks-unpacked/config.tr.apk []
libscan game-apks-unpacked/config.tvdpi.apk []
libscan game-apks-unpacked/config.vi.apk []
libscan game-apks-unpacked/config.zh.apk []
libscan game-apks-unpacked/install_time_asset_pack.apk []
install full-minus-abi apks: game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk  
Success
redroid[r12] install ok=1
    codePath=/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==
    legacyNativeLibraryDir=/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/lib
    primaryCpuAbi=null
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/base.apk
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/split_config.ar.apk
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/split_config.de.apk
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/split_config.en.apk
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/split_config.es.apk
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/split_config.fr.apk
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/split_config.hi.apk
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/split_config.in.apk
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/split_config.it.apk
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/split_config.ja.apk
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/split_config.ko.apk
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/split_config.my.apk
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/split_config.pt.apk
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/split_config.ru.apk
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/split_config.th.apk
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/split_config.tr.apk
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/split_config.tvdpi.apk
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/split_config.vi.apk
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/split_config.zh.apk
package:/data/app/~~9j4dBxC0li9Jyb2hEaJiPQ==/com.supercell.brawlstars-VVfi6J9AZxor3k3uvLX05A==/split_install_time_asset_pack.apk
==> launching game on redroid[r12]...
launcher component: com.supercell.brawlstars/.GameApp
==> run (<=120s): adb -s 127.0.0.1:5555 shell am start -W -n com.supercell.brawlstars/.GameApp
Starting: Intent { cmp=com.supercell.brawlstars/.GameApp }
Status: ok
LaunchState: UNKNOWN (0)
Activity: com.supercell.brawlstars/.GameApp
WaitTime: 71
Complete
fastpoll t=+2s pid=none fast_alive=0
fastpoll t=+4s pid=none fast_alive=0
fastpoll t=+6s pid=none fast_alive=0
fastpoll t=+8s pid=none fast_alive=0
fastpoll t=+10s pid=none fast_alive=0
observe[redroid] t=+10s pid=none alive_polls=0
observe[redroid] t=+20s pid=none alive_polls=0
observe[redroid] t=+30s pid=none alive_polls=0
observe[redroid] t=+40s pid=none alive_polls=0
observe[redroid] t=+50s pid=none alive_polls=0
observe[redroid] t=+60s pid=none alive_polls=0
12-31 09:51:45.217   386   417 I dvm_lock_sample: [system_server,1,ActivityManager:procStart,113,ProcessList.java,2154,void com.android.server.am.ProcessList.handleProcessStart(com.android.server.am.ProcessRecord, java.lang.String, int[], int, int, int, java.lang.String, java.lang.String, java.lang.String, long),ActivityManagerService.java,11992,int com.android.server.am.ActivityManagerService.bindIsolatedService(android.app.IApplicationThread, android.os.IBinder, android.content.Intent, java.lang.String, android.app.IServiceConnection, int, java.lang.String, java.lang.String, int),22]
12-31 09:51:45.220   386   415 I dvm_lock_sample: [system_server,0,android.bg,104,ActivityManagerService.java,11991,int com.android.server.am.ActivityManagerService.bindIsolatedService(android.app.IApplicationThread, android.os.IBinder, android.content.Intent, java.lang.String, android.app.IServiceConnection, int, java.lang.String, java.lang.String, int),,0,null,20]
12-31 09:52:13.269   386   386 I notification_cancel_all: [1000,386,com.supercell.brawlstars,0,0,0,5,NULL]
12-31 09:52:13.389   386  1618 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-31 09:52:13.395   386  1618 I wm_create_activity: [0,242878325,11,com.supercell.brawlstars/.GameApp,NULL,NULL,NULL,268435456]
12-31 09:52:13.398   546   616 D StartingSurfaceDrawer: addSplashScreen com.supercell.brawlstars theme=7f120256 task=11 suggestType=3
12-31 09:52:13.404   386   417 I am_proc_start: [0,1894,10070,com.supercell.brawlstars,pre-top-activity,{com.supercell.brawlstars/com.supercell.brawlstars.GameApp}]
12-31 09:52:13.404   386   417 I ActivityManager: Start proc 1894:com.supercell.brawlstars/u0a70 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:52:13.416   386   789 I am_proc_bound: [0,1894,com.supercell.brawlstars]
12-31 09:52:13.417   386   789 I wm_restart_activity: [0,242878325,11,com.supercell.brawlstars/.GameApp]
12-31 09:52:13.417   386   789 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 09:52:13.456  1894  1894 D AndroidRuntime: Shutting down VM
12-31 09:52:13.456  1894  1894 E AndroidRuntime: FATAL EXCEPTION: main
12-31 09:52:13.456  1894  1894 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 1894
12-31 09:52:13.456  1894  1894 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: library "libsupercell_brawlstars.so" not found
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1656)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at tlb.A.a(Unknown Source:2)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at tlb.A.b(Unknown Source:3)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at tlb.A.a(Unknown Source:29)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at tlb.A.d(Unknown Source:10)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at tlb.A.<clinit>(Unknown Source:2)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at tlb.A.d(Unknown Source:0)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:262)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:975)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1062)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1310)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3011)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3003)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at android.app.ActivityThread.handleBindApplication(ActivityThread.java:6626)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at android.app.ActivityThread.access$1500(ActivityThread.java:247)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at android.app.ActivityThread$H.handleMessage(ActivityThread.java:2057)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at android.os.Handler.dispatchMessage(Handler.java:106)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at android.os.Looper.loopOnce(Looper.java:201)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at android.os.Looper.loop(Looper.java:288)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at android.app.ActivityThread.main(ActivityThread.java:7842)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at java.lang.reflect.Method.invoke(Native Method)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:548)
12-31 09:52:13.456  1894  1894 E AndroidRuntime: 	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:1003)
12-31 09:52:13.457   386   476 I am_crash: [1894,0,com.supercell.brawlstars,954842180,java.lang.UnsatisfiedLinkError,dlopen failed: library "libsupercell_brawlstars.so" not found,Runtime.java,1077]
12-31 09:52:13.458   386   476 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-31 09:52:13.458   386   476 I wm_finish_activity: [0,242878325,11,com.supercell.brawlstars/.GameApp,force-crash]
12-31 09:52:13.459   386   476 I wm_pause_activity: [0,242878325,com.supercell.brawlstars/.GameApp,userLeaving=false,finish]
12-31 09:52:13.459  1894  1894 I Process : Sending signal. PID: 1894 SIG: 9
12-31 09:52:13.459   386   410 I sysui_multi_action: [757,1144,758,7,806,com.supercell.brawlstars,871,com.supercell.brawlstars.GameApp]
12-31 09:52:13.465   386  1618 I ActivityManager: Process com.supercell.brawlstars (pid 1894) has died: fg  TOP 
12-31 09:52:13.465   386  1618 I am_proc_died: [0,1894,com.supercell.brawlstars,0,2]
12-31 09:52:13.466   105   105 I Zygote  : Process 1894 exited due to signal 9 (Killed)
12-31 09:52:13.735   386   411 W InputManager-JNI: Input channel object '258b02d Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-31 09:52:13.768   386   411 I wm_task_removed: [11,removeChild:removeChild last r=ActivityRecord{e7a0775 u0 com.supercell.brawlstars/.GameApp t-1 f}} in t=Task{f2042ba #11 type=standard A=10070:com.supercell.brawlstars U=0 visible=false mode=fullscreen translucent=true sz=0}]
12-31 09:52:13.868    91    91 I sf_frame_dur: [Splash Screen com.supercell.brawlstars#0,4,2,0,0,0,0,0]
12-31 09:52:13.959   386   410 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{e7a0775 u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-31 09:52:28.301   386   476 I ActivityManager: Killing 1536:com.android.dynsystem:dynsystem/1000 (adj 975): empty #17
12-31 09:52:28.306   105   105 I Zygote  : Process 1536 exited due to signal 9 (Killed)
screenshot: game-test-artifacts/redroid-r12.png
redroid[r12] alive=0 qoG=1 fast_alive=0
redroid r12 verdict: CRASHED_EARLY alive=0 qoG=1 fast=0 img=redroid/redroid:12.0.0_64only-latest fast_alive=0
==> --- redroid attempt image=redroid/redroid:13.0.0_64only-latest label=r13 ---
==> run (<=900s): docker pull redroid/redroid:13.0.0_64only-latest
13.0.0_64only-latest: Pulling from redroid/redroid
2824b019a4a8: Pulling fs layer
2824b019a4a8: Download complete
2824b019a4a8: Pull complete
Digest: sha256:5a42a569ee1d7c71796c0385e906cbaa4c3e0a162a56d9f26b29bdb1befac13b
Status: Downloaded newer image for redroid/redroid:13.0.0_64only-latest
docker.io/redroid/redroid:13.0.0_64only-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data-r13:/data redroid/redroid:13.0.0_64only-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
8246b8339e78905da4c8bb16040f24837d784bf492d2728ac75f501161087f12
already connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid[r13] boot_completed=1 after 50s
==> redroid[r13] props (detection evidence):
prop ro.kernel.qemu=
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,arm64-v8a
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.dalvik.vm.isa.arm64=x86_64
prop ro.build.fingerprint=redroid/redroid_x86_64_only/redroid_x86_64_only:13/TQ3A.230805.001.S1/eng.frank.20240527.135352:userdebug/test-keys
prop ro.product.model=redroid13_x86_64_only
uname_m=x86_64
==> run (<=120s): python3 -c import zipfile,sys
for a in sys.argv[1:]:
    try:
        hits=[n for n in zipfile.ZipFile(a).namelist() if n.endswith('libsupercell_brawlstars.so')]
        print('libscan', a, hits)
    except Exception as e:
        print('libscan', a, 'ERR', e) game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
libscan game-apks-unpacked/com.supercell.brawlstars.apk []
libscan game-apks-unpacked/config.ar.apk []
libscan game-apks-unpacked/config.armeabi_v7a.apk ['lib/armeabi-v7a/libsupercell_brawlstars.so']
libscan game-apks-unpacked/config.de.apk []
libscan game-apks-unpacked/config.en.apk []
libscan game-apks-unpacked/config.es.apk []
libscan game-apks-unpacked/config.fr.apk []
libscan game-apks-unpacked/config.hi.apk []
libscan game-apks-unpacked/config.in.apk []
libscan game-apks-unpacked/config.it.apk []
libscan game-apks-unpacked/config.ja.apk []
libscan game-apks-unpacked/config.ko.apk []
libscan game-apks-unpacked/config.my.apk []
libscan game-apks-unpacked/config.pt.apk []
libscan game-apks-unpacked/config.ru.apk []
libscan game-apks-unpacked/config.th.apk []
libscan game-apks-unpacked/config.tr.apk []
libscan game-apks-unpacked/config.tvdpi.apk []
libscan game-apks-unpacked/config.vi.apk []
libscan game-apks-unpacked/config.zh.apk []
libscan game-apks-unpacked/install_time_asset_pack.apk []
install full-minus-abi apks: game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk  
adb: failed to finalize session
Failure [INSTALL_FAILED_MISSING_SPLIT: Missing split for com.supercell.brawlstars]
retry install filtered (no asset pack): game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk  
adb: failed to finalize session
Failure [INSTALL_FAILED_MISSING_SPLIT: Missing split for com.supercell.brawlstars]
redroid[r13] install ok=0
redroid r13 verdict: ENV_BLOCKED install redroid/redroid:13.0.0_64only-latest fast_alive=0
==> --- redroid attempt image=redroid/redroid:13.0.0-latest label=r13std ---
==> run (<=900s): docker pull redroid/redroid:13.0.0-latest
13.0.0-latest: Pulling from redroid/redroid
934d98bf3e54: Pulling fs layer
934d98bf3e54: Verifying Checksum
934d98bf3e54: Download complete
934d98bf3e54: Pull complete
Digest: sha256:41e5f0c1ff27a4a474c474e5595168cedf6c40fc5dd102c5617f48c80f511e9e
Status: Downloaded newer image for redroid/redroid:13.0.0-latest
docker.io/redroid/redroid:13.0.0-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data-r13std:/data redroid/redroid:13.0.0-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
e2b1193ae55a5b5cc4d037f871649b99918d4114399d6ff89712a7f052cef9ed
already connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid[r13std] boot_completed=1 after 50s
==> redroid[r13std] props (detection evidence):
prop ro.kernel.qemu=
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,arm64-v8a,x86,armeabi-v7a,armeabi
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.dalvik.vm.isa.arm64=x86_64
prop ro.build.fingerprint=redroid/redroid_x86_64/redroid_x86_64:13/TQ3A.230805.001.S1/eng.frank.20240527.133549:userdebug/test-keys
prop ro.product.model=redroid13_x86_64
uname_m=x86_64
==> run (<=120s): python3 -c import zipfile,sys
for a in sys.argv[1:]:
    try:
        hits=[n for n in zipfile.ZipFile(a).namelist() if n.endswith('libsupercell_brawlstars.so')]
        print('libscan', a, hits)
    except Exception as e:
        print('libscan', a, 'ERR', e) game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
libscan game-apks-unpacked/com.supercell.brawlstars.apk []
libscan game-apks-unpacked/config.ar.apk []
libscan game-apks-unpacked/config.armeabi_v7a.apk ['lib/armeabi-v7a/libsupercell_brawlstars.so']
libscan game-apks-unpacked/config.de.apk []
libscan game-apks-unpacked/config.en.apk []
libscan game-apks-unpacked/config.es.apk []
libscan game-apks-unpacked/config.fr.apk []
libscan game-apks-unpacked/config.hi.apk []
libscan game-apks-unpacked/config.in.apk []
libscan game-apks-unpacked/config.it.apk []
libscan game-apks-unpacked/config.ja.apk []
libscan game-apks-unpacked/config.ko.apk []
libscan game-apks-unpacked/config.my.apk []
libscan game-apks-unpacked/config.pt.apk []
libscan game-apks-unpacked/config.ru.apk []
libscan game-apks-unpacked/config.th.apk []
libscan game-apks-unpacked/config.tr.apk []
libscan game-apks-unpacked/config.tvdpi.apk []
libscan game-apks-unpacked/config.vi.apk []
libscan game-apks-unpacked/config.zh.apk []
libscan game-apks-unpacked/install_time_asset_pack.apk []
install FULL apks (incl. armeabi-v7a split): game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk 
Success
redroid[r13std] install ok=1
    codePath=/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==
    legacyNativeLibraryDir=/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/lib
    primaryCpuAbi=armeabi-v7a
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/base.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.ar.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.armeabi_v7a.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.de.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.en.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.es.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.fr.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.hi.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.in.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.it.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.ja.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.ko.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.my.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.pt.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.ru.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.th.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.tr.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.tvdpi.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.vi.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.zh.apk
package:/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_install_time_asset_pack.apk
==> launching game on redroid[r13std]...
launcher component: com.supercell.brawlstars/.GameApp
==> run (<=120s): adb -s 127.0.0.1:5555 shell am start -W -n com.supercell.brawlstars/.GameApp
Starting: Intent { cmp=com.supercell.brawlstars/.GameApp }
Status: ok
LaunchState: UNKNOWN (0)
Activity: com.supercell.brawlstars/.GameApp
WaitTime: 50
Complete
fastpoll t=+2s pid=none fast_alive=0
fastpoll t=+4s pid=none fast_alive=0
fastpoll t=+6s pid=none fast_alive=0
fastpoll t=+8s pid=none fast_alive=0
fastpoll t=+10s pid=none fast_alive=0
observe[redroid] t=+10s pid=none alive_polls=0
observe[redroid] t=+20s pid=none alive_polls=0
observe[redroid] t=+30s pid=none alive_polls=0
observe[redroid] t=+40s pid=none alive_polls=0
observe[redroid] t=+50s pid=none alive_polls=0
observe[redroid] t=+60s pid=none alive_polls=0
12-31 09:54:30.189   234   261 I am_wtf  : [0,234,system_server,-1,ActivityManager,Sending non-protected broadcast com.android.systemui.STARTED from system 553:com.android.systemui/u0a61 pkg com.android.systemui]
12-31 09:54:53.479   234   234 I notification_cancel_all: [1000,234,com.supercell.brawlstars,0,0,0,5,NULL]
12-31 09:54:53.951   234  1269 W BackupTransportManager: Package com.supercell.brawlstars enabled setting: 0
12-31 09:54:53.973   234   661 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-31 09:54:53.980   234   661 I wm_create_activity: [0,220923640,8,com.supercell.brawlstars/.GameApp,NULL,NULL,NULL,268435456]
12-31 09:54:53.989   234   262 I am_proc_start: [0,2350,10077,com.supercell.brawlstars,next-top-activity,{com.supercell.brawlstars/com.supercell.brawlstars.GameApp}]
12-31 09:54:53.989   234   262 I ActivityManager: Start proc 2350:com.supercell.brawlstars/u0a77 for next-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:54:53.990   234   249 D CoreBackPreview: Window{6229009 u0 Splash Screen com.supercell.brawlstars}: Setting back callback OnBackInvokedCallbackInfo{mCallback=android.window.IOnBackInvokedCallback$Stub$Proxy@b6c444b, mPriority=0}
12-31 09:54:54.001   234   249 I am_proc_bound: [0,2350,com.supercell.brawlstars]
12-31 09:54:54.002   234   249 I wm_restart_activity: [0,220923640,8,com.supercell.brawlstars/.GameApp]
12-31 09:54:54.002   234   249 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked - onActivityStateChanged]
12-31 09:54:54.007  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.ar.dm': No such file or directory
12-31 09:54:54.007  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.ar.dm': No such file or directory
12-31 09:54:54.007  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.armeabi_v7a.dm': No such file or directory
12-31 09:54:54.007  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.armeabi_v7a.dm': No such file or directory
12-31 09:54:54.007  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.de.dm': No such file or directory
12-31 09:54:54.008  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.de.dm': No such file or directory
12-31 09:54:54.008  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.en.dm': No such file or directory
12-31 09:54:54.008  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.en.dm': No such file or directory
12-31 09:54:54.008  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.es.dm': No such file or directory
12-31 09:54:54.008  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.es.dm': No such file or directory
12-31 09:54:54.008  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.fr.dm': No such file or directory
12-31 09:54:54.008  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.fr.dm': No such file or directory
12-31 09:54:54.008  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.hi.dm': No such file or directory
12-31 09:54:54.008  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.hi.dm': No such file or directory
12-31 09:54:54.008  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.in.dm': No such file or directory
12-31 09:54:54.008  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.in.dm': No such file or directory
12-31 09:54:54.008  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.it.dm': No such file or directory
12-31 09:54:54.008  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.it.dm': No such file or directory
12-31 09:54:54.008  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.ja.dm': No such file or directory
12-31 09:54:54.008  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.ja.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.ko.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.ko.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.my.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.my.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.pt.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.pt.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.ru.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.ru.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.th.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.th.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.tr.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.tr.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.tvdpi.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.tvdpi.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.vi.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.vi.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.zh.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_config.zh.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_install_time_asset_pack.dm': No such file or directory
12-31 09:54:54.009  2350  2350 W ziparchive: Unable to open '/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/split_install_time_asset_pack.dm': No such file or directory
12-31 09:54:54.016  2350  2350 D AndroidRuntime: Shutting down VM
12-31 09:54:54.017  2350  2350 E AndroidRuntime: FATAL EXCEPTION: main
12-31 09:54:54.017  2350  2350 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 2350
12-31 09:54:54.017  2350  2350 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: "/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/lib/arm/libsupercell_brawlstars.so" is for EM_ARM (40) instead of EM_386 (3)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1661)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at tlb.A.a(Unknown Source:2)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at tlb.A.b(Unknown Source:3)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at tlb.A.a(Unknown Source:29)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at tlb.A.d(Unknown Source:10)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at tlb.A.<clinit>(Unknown Source:2)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at tlb.A.d(Unknown Source:0)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:273)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:1039)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1126)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1374)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3090)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3082)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at android.app.ActivityThread.handleBindApplication(ActivityThread.java:6696)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at android.app.ActivityThread.-$$Nest$mhandleBindApplication(Unknown Source:0)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at android.app.ActivityThread$H.handleMessage(ActivityThread.java:2132)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at android.os.Handler.dispatchMessage(Handler.java:106)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at android.os.Looper.loopOnce(Looper.java:201)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at android.os.Looper.loop(Looper.java:288)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at android.app.ActivityThread.main(ActivityThread.java:7918)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at java.lang.reflect.Method.invoke(Native Method)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:548)
12-31 09:54:54.017  2350  2350 E AndroidRuntime: 	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:936)
12-31 09:54:54.017   234   248 I am_crash: [2350,0,com.supercell.brawlstars,954842180,java.lang.UnsatisfiedLinkError,dlopen failed: "/data/app/~~DtZ8LVrweQVjgJFYEPj-4A==/com.supercell.brawlstars-g2w_D5faKdKI2u2YKwOxEw==/lib/arm/libsupercell_brawlstars.so" is for EM_ARM (40) instead of EM_386 (3),Runtime.java,1077]
12-31 09:54:54.021   234   248 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-31 09:54:54.021   234   248 I wm_finish_activity: [0,220923640,8,com.supercell.brawlstars/.GameApp,force-crash]
12-31 09:54:54.021   234   248 I wm_pause_activity: [0,220923640,com.supercell.brawlstars/.GameApp,userLeaving=false,finish]
12-31 09:54:54.022   234   255 I sysui_multi_action: [757,1144,758,7,806,com.supercell.brawlstars,871,com.supercell.brawlstars.GameApp]
12-31 09:54:54.022  2350  2350 I Process : Sending signal. PID: 2350 SIG: 9
12-31 09:54:54.031   234  2239 I ActivityManager: Process com.supercell.brawlstars (pid 2350) has died: fg  TOP 
12-31 09:54:54.031   234  2239 I am_proc_died: [0,2350,com.supercell.brawlstars,0,2]
12-31 09:54:54.032   157   157 I Zygote  : Process 2350 exited due to signal 9 (Killed)
12-31 09:54:54.040   234   256 W InputManager-JNI: Input channel object '6229009 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-31 09:54:54.040   234   256 I wm_task_removed: [8,removeChild:removeChild last r=ActivityRecord{d2b06f8 u0 com.supercell.brawlstars/.GameApp} t-1 f}} in t=Task{158d96a #8 type=standard A=10077:com.supercell.brawlstars}]
12-31 09:54:54.521   234   255 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{d2b06f8 u0 com.supercell.brawlstars/.GameApp} t-1 f}}
12-31 09:55:00.060   234   296 I ActivityManager: PendingStartActivityUids startActivity to updateOomAdj delay:5539ms, uid:10062
screenshot: game-test-artifacts/redroid-r13std.png
redroid[r13std] alive=0 qoG=1 fast_alive=0
redroid r13std verdict: CRASHED_EARLY alive=0 qoG=1 fast=0 img=redroid/redroid:13.0.0-latest fast_alive=0
==> --- redroid attempt image=redroid/redroid:12.0.0-latest label=r12std ---
==> run (<=900s): docker pull redroid/redroid:12.0.0-latest
12.0.0-latest: Pulling from redroid/redroid
0a61690c96e7: Pulling fs layer
0a61690c96e7: Verifying Checksum
0a61690c96e7: Download complete
0a61690c96e7: Pull complete
Digest: sha256:52332b2d74f337982d5ac281a8020ec297fb1ea05cbdcdaaa9c19a2065ae1adc
Status: Downloaded newer image for redroid/redroid:12.0.0-latest
docker.io/redroid/redroid:12.0.0-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data-r12std:/data redroid/redroid:12.0.0-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
d0134c0a5ba215b964e1e9939e13f343c0227f50265ffcbadbd02d6ea8aa1da8
already connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid[r12std] boot_completed=1 after 50s
==> redroid[r12std] props (detection evidence):
prop ro.kernel.qemu=
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,arm64-v8a,x86,armeabi-v7a,armeabi
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.dalvik.vm.isa.arm64=x86_64
prop ro.build.fingerprint=redroid/redroid_x86_64/redroid_x86_64:12/SP1A.210812.016.C2/eng.frank.20240527.144937:userdebug/test-keys
prop ro.product.model=redroid12_x86_64
uname_m=x86_64
==> run (<=120s): python3 -c import zipfile,sys
for a in sys.argv[1:]:
    try:
        hits=[n for n in zipfile.ZipFile(a).namelist() if n.endswith('libsupercell_brawlstars.so')]
        print('libscan', a, hits)
    except Exception as e:
        print('libscan', a, 'ERR', e) game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
libscan game-apks-unpacked/com.supercell.brawlstars.apk []
libscan game-apks-unpacked/config.ar.apk []
libscan game-apks-unpacked/config.armeabi_v7a.apk ['lib/armeabi-v7a/libsupercell_brawlstars.so']
libscan game-apks-unpacked/config.de.apk []
libscan game-apks-unpacked/config.en.apk []
libscan game-apks-unpacked/config.es.apk []
libscan game-apks-unpacked/config.fr.apk []
libscan game-apks-unpacked/config.hi.apk []
libscan game-apks-unpacked/config.in.apk []
libscan game-apks-unpacked/config.it.apk []
libscan game-apks-unpacked/config.ja.apk []
libscan game-apks-unpacked/config.ko.apk []
libscan game-apks-unpacked/config.my.apk []
libscan game-apks-unpacked/config.pt.apk []
libscan game-apks-unpacked/config.ru.apk []
libscan game-apks-unpacked/config.th.apk []
libscan game-apks-unpacked/config.tr.apk []
libscan game-apks-unpacked/config.tvdpi.apk []
libscan game-apks-unpacked/config.vi.apk []
libscan game-apks-unpacked/config.zh.apk []
libscan game-apks-unpacked/install_time_asset_pack.apk []
install FULL apks (incl. armeabi-v7a split): game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk 
Success
redroid[r12std] install ok=1
    codePath=/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==
    legacyNativeLibraryDir=/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/lib
    primaryCpuAbi=armeabi-v7a
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/base.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_config.ar.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_config.armeabi_v7a.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_config.de.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_config.en.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_config.es.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_config.fr.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_config.hi.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_config.in.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_config.it.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_config.ja.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_config.ko.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_config.my.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_config.pt.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_config.ru.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_config.th.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_config.tr.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_config.tvdpi.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_config.vi.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_config.zh.apk
package:/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/split_install_time_asset_pack.apk
==> launching game on redroid[r12std]...
launcher component: com.supercell.brawlstars/.GameApp
==> run (<=120s): adb -s 127.0.0.1:5555 shell am start -W -n com.supercell.brawlstars/.GameApp
Starting: Intent { cmp=com.supercell.brawlstars/.GameApp }
Status: ok
LaunchState: UNKNOWN (0)
Activity: com.supercell.brawlstars/.GameApp
WaitTime: 45
Complete
fastpoll t=+2s pid=none fast_alive=0
fastpoll t=+4s pid=none fast_alive=0
fastpoll t=+6s pid=none fast_alive=0
fastpoll t=+8s pid=none fast_alive=0
fastpoll t=+10s pid=none fast_alive=0
observe[redroid] t=+10s pid=none alive_polls=0
observe[redroid] t=+20s pid=none alive_polls=0
observe[redroid] t=+30s pid=none alive_polls=0
observe[redroid] t=+40s pid=none alive_polls=0
observe[redroid] t=+50s pid=none alive_polls=0
observe[redroid] t=+60s pid=none alive_polls=0
12-31 09:56:24.433   404   542 I dvm_lock_sample: [system_server,0,NetworkStats,19,ActivityManagerService.java,13578,int com.android.server.am.ActivityManagerService.broadcastIntentWithFeature(android.app.IApplicationThread, java.lang.String, android.content.Intent, java.lang.String, android.content.IIntentReceiver, int, java.lang.String, android.os.Bundle, java.lang.String[], java.lang.String[], int, android.os.Bundle, boolean, boolean, int),,0,null,3]
12-31 09:56:25.044   404   444 I dvm_lock_sample: [system_server,1,android.display,145,ActivityManagerService.java,15895,void com.android.server.am.ActivityManagerService$LocalService.updateOomLevelsForDisplay(int),-,11992,int com.android.server.am.ActivityManagerService.bindIsolatedService(android.app.IApplicationThread, android.os.IBinder, android.content.Intent, java.lang.String, android.app.IServiceConnection, int, java.lang.String, java.lang.String, int),29]
12-31 09:56:25.050   404   404 I dvm_lock_sample: [system_server,0,main,145,ActivityManagerService.java,13578,int com.android.server.am.ActivityManagerService.broadcastIntentWithFeature(android.app.IApplicationThread, java.lang.String, android.content.Intent, java.lang.String, android.content.IIntentReceiver, int, java.lang.String, android.os.Bundle, java.lang.String[], java.lang.String[], int, android.os.Bundle, boolean, boolean, int),,0,null,29]
12-31 09:56:54.549   404   404 I notification_cancel_all: [1000,404,com.supercell.brawlstars,0,0,0,5,NULL]
12-31 09:56:54.686   404  1047 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-31 09:56:54.694   404  1047 I wm_create_activity: [0,209658983,11,com.supercell.brawlstars/.GameApp,NULL,NULL,NULL,268435456]
12-31 09:56:54.695   610   714 D StartingSurfaceDrawer: addSplashScreen com.supercell.brawlstars theme=7f120256 task=11 suggestType=3
12-31 09:56:54.708   404   451 I am_proc_start: [0,2036,10070,com.supercell.brawlstars,pre-top-activity,{com.supercell.brawlstars/com.supercell.brawlstars.GameApp}]
12-31 09:56:54.708   404   451 I ActivityManager: Start proc 2036:com.supercell.brawlstars/u0a70 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:56:54.717   404   810 I am_proc_bound: [0,2036,com.supercell.brawlstars]
12-31 09:56:54.718   404   810 I wm_restart_activity: [0,209658983,11,com.supercell.brawlstars/.GameApp]
12-31 09:56:54.718   404   810 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 09:56:54.729  2036  2036 D AndroidRuntime: Shutting down VM
12-31 09:56:54.729  2036  2036 E AndroidRuntime: FATAL EXCEPTION: main
12-31 09:56:54.729  2036  2036 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 2036
12-31 09:56:54.729  2036  2036 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: "/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/lib/arm/libsupercell_brawlstars.so" is for EM_ARM (40) instead of EM_386 (3)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1656)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at tlb.A.a(Unknown Source:2)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at tlb.A.b(Unknown Source:3)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at tlb.A.a(Unknown Source:29)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at tlb.A.d(Unknown Source:10)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at tlb.A.<clinit>(Unknown Source:2)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at tlb.A.d(Unknown Source:0)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:262)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:975)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1062)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1310)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3011)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3003)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at android.app.ActivityThread.handleBindApplication(ActivityThread.java:6626)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at android.app.ActivityThread.access$1500(ActivityThread.java:247)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at android.app.ActivityThread$H.handleMessage(ActivityThread.java:2057)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at android.os.Handler.dispatchMessage(Handler.java:106)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at android.os.Looper.loopOnce(Looper.java:201)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at android.os.Looper.loop(Looper.java:288)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at android.app.ActivityThread.main(ActivityThread.java:7842)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at java.lang.reflect.Method.invoke(Native Method)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:548)
12-31 09:56:54.729  2036  2036 E AndroidRuntime: 	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:1003)
12-31 09:56:54.729   404   439 I am_crash: [2036,0,com.supercell.brawlstars,954842180,java.lang.UnsatisfiedLinkError,dlopen failed: "/data/app/~~NLCraSzsWGSYpqCHtdh0jA==/com.supercell.brawlstars-weyQZdJyHDRAi6EL7LWRNQ==/lib/arm/libsupercell_brawlstars.so" is for EM_ARM (40) instead of EM_386 (3),Runtime.java,1077]
12-31 09:56:54.730   404   439 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-31 09:56:54.730   404   439 I wm_finish_activity: [0,209658983,11,com.supercell.brawlstars/.GameApp,force-crash]
12-31 09:56:54.730   404   439 I wm_pause_activity: [0,209658983,com.supercell.brawlstars/.GameApp,userLeaving=false,finish]
12-31 09:56:54.731  2036  2036 I Process : Sending signal. PID: 2036 SIG: 9
12-31 09:56:54.731   404   444 I sysui_multi_action: [757,1144,758,7,806,com.supercell.brawlstars,871,com.supercell.brawlstars.GameApp]
12-31 09:56:54.739   404  1047 I ActivityManager: Process com.supercell.brawlstars (pid 2036) has died: fg  TOP 
12-31 09:56:54.739   404  1047 I am_proc_died: [0,2036,com.supercell.brawlstars,0,2]
12-31 09:56:54.739   108   108 I Zygote  : Process 2036 exited due to signal 9 (Killed)
12-31 09:56:54.765   404   445 W InputManager-JNI: Input channel object 'cac85b9 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-31 09:56:54.766   404   445 I wm_task_removed: [11,removeChild:removeChild last r=ActivityRecord{c7f2467 u0 com.supercell.brawlstars/.GameApp t-1 f}} in t=Task{79d4f29 #11 type=standard A=10070:com.supercell.brawlstars U=0 visible=false mode=fullscreen translucent=true sz=0}]
12-31 09:56:55.231   404   444 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{c7f2467 u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-31 09:57:09.583   404   730 I ActivityManager: Killing 1673:com.android.dynsystem:dynsystem/1000 (adj 975): empty #17
12-31 09:57:09.588   107   107 I Zygote  : Process 1673 exited due to signal 9 (Killed)
screenshot: game-test-artifacts/redroid-r12std.png
redroid[r12std] alive=0 qoG=1 fast_alive=0
redroid r12std verdict: CRASHED_EARLY alive=0 qoG=1 fast=0 img=redroid/redroid:12.0.0-latest fast_alive=0
==> --- redroid attempt image=redroid/redroid:11.0.0-latest label=r11std ---
==> run (<=900s): docker pull redroid/redroid:11.0.0-latest
11.0.0-latest: Pulling from redroid/redroid
86659c33c84d: Pulling fs layer
86659c33c84d: Download complete
86659c33c84d: Pull complete
Digest: sha256:60b0810684be4578733a847be3314c50b70f73bc92405b5a627ebe9b633ebb5e
Status: Downloaded newer image for redroid/redroid:11.0.0-latest
docker.io/redroid/redroid:11.0.0-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data-r11std:/data redroid/redroid:11.0.0-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
42a827ff0c448346df7373425260f5bc491ba68b27a5e57b4a2e8f99d1e7a45d
already connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid[r11std] boot_completed=1 after 50s
==> redroid[r11std] props (detection evidence):
prop ro.kernel.qemu=1
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,x86,arm64-v8a,armeabi-v7a,armeabi
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.dalvik.vm.isa.arm64=x86_64
prop ro.build.fingerprint=redroid/redroid_x86_64/redroid_x86_64:11/RD2A.211001.002/eng.frank.20240527.144006:userdebug/test-keys
prop ro.product.model=redroid11_x86_64
uname_m=x86_64
==> run (<=120s): python3 -c import zipfile,sys
for a in sys.argv[1:]:
    try:
        hits=[n for n in zipfile.ZipFile(a).namelist() if n.endswith('libsupercell_brawlstars.so')]
        print('libscan', a, hits)
    except Exception as e:
        print('libscan', a, 'ERR', e) game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
libscan game-apks-unpacked/com.supercell.brawlstars.apk []
libscan game-apks-unpacked/config.ar.apk []
libscan game-apks-unpacked/config.armeabi_v7a.apk ['lib/armeabi-v7a/libsupercell_brawlstars.so']
libscan game-apks-unpacked/config.de.apk []
libscan game-apks-unpacked/config.en.apk []
libscan game-apks-unpacked/config.es.apk []
libscan game-apks-unpacked/config.fr.apk []
libscan game-apks-unpacked/config.hi.apk []
libscan game-apks-unpacked/config.in.apk []
libscan game-apks-unpacked/config.it.apk []
libscan game-apks-unpacked/config.ja.apk []
libscan game-apks-unpacked/config.ko.apk []
libscan game-apks-unpacked/config.my.apk []
libscan game-apks-unpacked/config.pt.apk []
libscan game-apks-unpacked/config.ru.apk []
libscan game-apks-unpacked/config.th.apk []
libscan game-apks-unpacked/config.tr.apk []
libscan game-apks-unpacked/config.tvdpi.apk []
libscan game-apks-unpacked/config.vi.apk []
libscan game-apks-unpacked/config.zh.apk []
libscan game-apks-unpacked/install_time_asset_pack.apk []
install FULL apks (incl. armeabi-v7a split): game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk 
Success
redroid[r11std] install ok=1
    codePath=/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==
    legacyNativeLibraryDir=/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/lib
    primaryCpuAbi=armeabi-v7a
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/base.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_config.ar.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_config.armeabi_v7a.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_config.de.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_config.en.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_config.es.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_config.fr.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_config.hi.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_config.in.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_config.it.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_config.ja.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_config.ko.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_config.my.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_config.pt.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_config.ru.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_config.th.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_config.tr.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_config.tvdpi.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_config.vi.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_config.zh.apk
package:/data/app/~~F0kzixW8hriMhZDLv9RLZg==/com.supercell.brawlstars-3yZTaYOIyhNJqYfTRmyppw==/split_install_time_asset_pack.apk
==> launching game on redroid[r11std]...
launcher component: com.supercell.brawlstars/.GameApp
==> run (<=120s): adb -s 127.0.0.1:5555 shell am start -W -n com.supercell.brawlstars/.GameApp
Starting: Intent { cmp=com.supercell.brawlstars/.GameApp }
fastpoll t=+2s pid=none fast_alive=0
fastpoll t=+4s pid=12135 fast_alive=1
fastpoll t=+6s pid=12312 fast_alive=2
fastpoll t=+8s pid=none fast_alive=2
fastpoll t=+10s pid=12639 fast_alive=3
observe[redroid] t=+10s pid=13464 alive_polls=1
observe[redroid] t=+20s pid=14289 alive_polls=2
observe[redroid] t=+30s pid=none alive_polls=2
observe[redroid] t=+40s pid=15961 alive_polls=3
observe[redroid] t=+50s pid=16782 alive_polls=4
observe[redroid] t=+60s pid=17610 alive_polls=5
12-31 09:58:30.562   270   311 I chatty  : uid=1000(system) ActivityManager expire 36 lines
12-31 09:58:31.604   270   310 I dvm_lock_sample: [system_server,1,ActivityManager,142,ActivityTaskManagerService.java,6317,void com.android.server.wm.ActivityTaskManagerService$LocalService.setAllowAppSwitches(java.lang.String, int, int),-,972,android.content.res.Configuration com.android.server.wm.ActivityTaskManagerService.getGlobalConfigurationForPid(int),28]
12-31 09:58:31.605   270   311 I dvm_lock_sample: [system_server,1,ActivityManager:procStart,135,ActivityTaskManagerService.java,6508,void com.android.server.wm.ActivityTaskManagerService$LocalService.onProcessMapped(int, com.android.server.wm.WindowProcessController),,0,null,27]
12-31 09:58:31.607   270   410 I dvm_lock_sample: [system_server,0,backup,137,ActivityManagerService.java,15530,android.content.Intent com.android.server.am.ActivityManagerService.registerReceiverWithFeature(android.app.IApplicationThread, java.lang.String, java.lang.String, android.content.IIntentReceiver, android.content.IntentFilter, java.lang.String, int, int),ProcessList.java,2062,void com.android.server.am.ProcessList.handleProcessStart(com.android.server.am.ProcessRecord, java.lang.String, int[], int, int, int, java.lang.String, java.lang.String, java.lang.String, long),27]
12-31 09:58:35.619   270   310 I am_wtf  : [0,270,system_server,-1,ActivityManager,Sending non-protected broadcast com.android.systemui.demo from system 464:com.android.systemui/u0a109 pkg com.android.systemui]
12-31 09:58:35.620   270   310 I am_wtf  : [0,270,system_server,-1,ActivityManager,Sending non-protected broadcast com.android.systemui.demo from system 464:com.android.systemui/u0a109 pkg com.android.systemui]
12-31 09:58:55.320   270   311 I chatty  : uid=1000(system) ActivityManager expire 33 lines
12-31 09:58:55.378   270   270 I notification_cancel_all: [1000,270,com.supercell.brawlstars,0,0,0,5,NULL]
12-31 09:58:55.503   270   613 I wm_create_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp,NULL,NULL,NULL,268435456]
12-31 09:58:55.627   270   607 I am_proc_bound: [0,1939,com.supercell.brawlstars]
12-31 09:58:55.952   270   612 I am_proc_bound: [0,1964,com.supercell.brawlstars]
12-31 09:58:56.172   126   126 I Zygote  : Process 1078 exited due to signal 9 (Killed)
12-31 09:58:56.283   270   612 I am_proc_bound: [0,1995,com.supercell.brawlstars]
12-31 09:58:56.599   270   612 I am_proc_bound: [0,2020,com.supercell.brawlstars]
12-31 09:58:56.900   270   612 I am_proc_bound: [0,2045,com.supercell.brawlstars]
12-31 09:58:57.203   270   299 I am_proc_bound: [0,2070,com.supercell.brawlstars]
12-31 09:58:57.508   270   612 I am_proc_bound: [0,2095,com.supercell.brawlstars]
12-31 09:58:57.819   270   299 I am_proc_bound: [0,2120,com.supercell.brawlstars]
12-31 09:58:58.128   270   299 I am_proc_bound: [0,2145,com.supercell.brawlstars]
12-31 09:58:58.438   270   612 I am_proc_bound: [0,2170,com.supercell.brawlstars]
12-31 09:58:58.755   270   612 I am_proc_bound: [0,2195,com.supercell.brawlstars]
12-31 09:58:59.069   270   299 I am_proc_bound: [0,2219,com.supercell.brawlstars]
12-31 09:58:59.437   270  1664 I am_proc_bound: [0,2243,com.supercell.brawlstars]
12-31 09:58:59.746   270   299 I am_proc_bound: [0,2268,com.supercell.brawlstars]
12-31 09:59:00.052   270  1664 I am_proc_bound: [0,2293,com.supercell.brawlstars]
12-31 09:59:00.358   270   299 I am_proc_bound: [0,2318,com.supercell.brawlstars]
12-31 09:59:00.663   270  1664 I am_proc_bound: [0,2343,com.supercell.brawlstars]
12-31 09:59:00.966   270   299 I am_proc_bound: [0,2369,com.supercell.brawlstars]
12-31 09:59:01.272   270  1664 I am_proc_bound: [0,2394,com.supercell.brawlstars]
12-31 09:59:01.575   270   299 I am_proc_bound: [0,2420,com.supercell.brawlstars]
12-31 09:59:01.887   270   299 I am_proc_bound: [0,2445,com.supercell.brawlstars]
12-31 09:59:02.196   270  1664 I am_proc_bound: [0,2471,com.supercell.brawlstars]
12-31 09:59:02.499   270   299 I am_proc_bound: [0,2496,com.supercell.brawlstars]
12-31 09:59:02.804   270   299 I am_proc_bound: [0,2521,com.supercell.brawlstars]
12-31 09:59:03.150   270  1806 I am_proc_bound: [0,2546,com.supercell.brawlstars]
12-31 09:59:03.343   270   614 I am_proc_died: [0,2546,com.supercell.brawlstars,0,2]
12-31 09:59:03.459   270   614 I am_proc_bound: [0,2571,com.supercell.brawlstars]
12-31 09:59:03.650   270  1806 I am_proc_died: [0,2571,com.supercell.brawlstars,0,2]
12-31 09:59:03.768   270  1806 I am_proc_bound: [0,2596,com.supercell.brawlstars]
12-31 09:59:03.957   270   614 I am_proc_died: [0,2596,com.supercell.brawlstars,0,2]
12-31 09:59:04.073   270   614 I am_proc_bound: [0,2621,com.supercell.brawlstars]
12-31 09:59:04.259   270  1664 I am_proc_died: [0,2621,com.supercell.brawlstars,0,2]
12-31 09:59:04.375   270  1664 I am_proc_bound: [0,2646,com.supercell.brawlstars]
12-31 09:59:04.564   270  1664 I am_proc_died: [0,2646,com.supercell.brawlstars,0,2]
12-31 09:59:04.682   270  1664 I am_proc_bound: [0,2671,com.supercell.brawlstars]
12-31 09:59:04.877   270  1664 I am_proc_died: [0,2671,com.supercell.brawlstars,0,2]
12-31 09:59:04.992   270  1664 I am_proc_bound: [0,2696,com.supercell.brawlstars]
12-31 09:59:05.183   270  1806 I am_proc_died: [0,2696,com.supercell.brawlstars,0,2]
12-31 09:59:05.298   270  1806 I am_proc_bound: [0,2721,com.supercell.brawlstars]
12-31 09:59:05.490   270  1664 I am_proc_died: [0,2721,com.supercell.brawlstars,0,2]
12-31 09:59:05.495   270   311 I chatty  : uid=1000(system) ActivityManager expire 33 lines
12-31 09:59:05.606   270  1664 I am_proc_bound: [0,2746,com.supercell.brawlstars]
12-31 09:59:05.795   270   614 I am_proc_died: [0,2746,com.supercell.brawlstars,0,2]
12-31 09:59:05.909   270   614 I am_proc_bound: [0,2770,com.supercell.brawlstars]
12-31 09:59:06.102   270  1806 I am_proc_died: [0,2770,com.supercell.brawlstars,0,2]
12-31 09:59:06.217   270  1806 I am_proc_bound: [0,2795,com.supercell.brawlstars]
12-31 09:59:06.456   270  1806 I am_proc_died: [0,2795,com.supercell.brawlstars,0,2]
12-31 09:59:06.569   270  1806 I am_proc_bound: [0,2820,com.supercell.brawlstars]
12-31 09:59:06.759   270  1806 I am_proc_died: [0,2820,com.supercell.brawlstars,0,2]
12-31 09:59:06.876   270  1806 I am_proc_bound: [0,2845,com.supercell.brawlstars]
12-31 09:59:07.064   270  1806 I am_proc_died: [0,2845,com.supercell.brawlstars,0,2]
12-31 09:59:07.179   270  1806 I am_proc_bound: [0,2870,com.supercell.brawlstars]
12-31 09:59:07.366   270   614 I am_proc_died: [0,2870,com.supercell.brawlstars,0,2]
12-31 09:59:07.481   270   614 I am_proc_bound: [0,2895,com.supercell.brawlstars]
12-31 09:59:07.674   270  1806 I am_proc_died: [0,2895,com.supercell.brawlstars,0,2]
12-31 09:59:07.789   270  1806 I am_proc_bound: [0,2920,com.supercell.brawlstars]
12-31 09:59:07.981   270   299 I am_proc_died: [0,2920,com.supercell.brawlstars,0,2]
12-31 09:59:08.097   270   299 I am_proc_bound: [0,2945,com.supercell.brawlstars]
12-31 09:59:08.283   270   614 I am_proc_died: [0,2945,com.supercell.brawlstars,0,2]
12-31 09:59:08.396   270   614 I am_proc_bound: [0,2970,com.supercell.brawlstars]
12-31 09:59:08.586   270  1806 I am_proc_died: [0,2970,com.supercell.brawlstars,0,2]
12-31 09:59:08.702   270  1806 I am_proc_bound: [0,2995,com.supercell.brawlstars]
12-31 09:59:08.900   270  1806 I am_proc_died: [0,2995,com.supercell.brawlstars,0,2]
12-31 09:59:09.017   270  1806 I am_proc_bound: [0,3020,com.supercell.brawlstars]
12-31 09:59:09.207   270   299 I am_proc_died: [0,3020,com.supercell.brawlstars,0,2]
12-31 09:59:09.322   270   299 I am_proc_bound: [0,3044,com.supercell.brawlstars]
12-31 09:59:09.510   270  1806 I am_proc_died: [0,3044,com.supercell.brawlstars,0,2]
12-31 09:59:09.624   270  1806 I am_proc_bound: [0,3069,com.supercell.brawlstars]
12-31 09:59:09.811   270   614 I am_proc_died: [0,3069,com.supercell.brawlstars,0,2]
12-31 09:59:09.927   270   614 I am_proc_bound: [0,3094,com.supercell.brawlstars]
12-31 09:59:10.119   270   299 I am_proc_died: [0,3094,com.supercell.brawlstars,0,2]
12-31 09:59:10.236   270   299 I am_proc_bound: [0,3119,com.supercell.brawlstars]
12-31 09:59:10.338   126   126 I Zygote  : Process 1195 exited due to signal 9 (Killed)
12-31 09:59:10.429   270  1806 I am_proc_died: [0,3119,com.supercell.brawlstars,0,2]
12-31 09:59:10.544   270  1806 I am_proc_bound: [0,3144,com.supercell.brawlstars]
12-31 09:59:10.735   270   614 I am_proc_died: [0,3144,com.supercell.brawlstars,0,2]
12-31 09:59:10.850   270   614 I am_proc_bound: [0,3169,com.supercell.brawlstars]
12-31 09:59:11.039   270  1806 I am_proc_died: [0,3169,com.supercell.brawlstars,0,2]
12-31 09:59:11.155   270  1806 I am_proc_bound: [0,3194,com.supercell.brawlstars]
12-31 09:59:11.346   270  1806 I am_proc_died: [0,3194,com.supercell.brawlstars,0,2]
12-31 09:59:11.463   270  1806 I am_proc_bound: [0,3219,com.supercell.brawlstars]
12-31 09:59:11.657   270   614 I am_proc_died: [0,3219,com.supercell.brawlstars,0,2]
12-31 09:59:11.772   270   614 I am_proc_bound: [0,3244,com.supercell.brawlstars]
12-31 09:59:11.962   270   614 I am_proc_died: [0,3244,com.supercell.brawlstars,0,2]
12-31 09:59:12.076   270   614 I am_proc_bound: [0,3269,com.supercell.brawlstars]
12-31 09:59:12.272   270  1806 I am_proc_died: [0,3269,com.supercell.brawlstars,0,2]
12-31 09:59:12.390   270  1806 I am_proc_bound: [0,3294,com.supercell.brawlstars]
12-31 09:59:12.579   270   614 I am_proc_died: [0,3294,com.supercell.brawlstars,0,2]
12-31 09:59:12.696   270   614 I am_proc_bound: [0,3319,com.supercell.brawlstars]
12-31 09:59:12.888   270  1806 I am_proc_died: [0,3319,com.supercell.brawlstars,0,2]
12-31 09:59:13.008   270  1806 I am_proc_bound: [0,3344,com.supercell.brawlstars]
12-31 09:59:13.196   270   614 I am_proc_died: [0,3344,com.supercell.brawlstars,0,2]
12-31 09:59:13.311   270   614 I am_proc_bound: [0,3369,com.supercell.brawlstars]
12-31 09:59:13.499   270  1806 I am_proc_died: [0,3369,com.supercell.brawlstars,0,2]
12-31 09:59:13.616   270  1806 I am_proc_bound: [0,3394,com.supercell.brawlstars]
12-31 09:59:13.804   270   614 I am_proc_died: [0,3394,com.supercell.brawlstars,0,2]
12-31 09:59:13.916   270   614 I am_proc_bound: [0,3419,com.supercell.brawlstars]
12-31 09:59:14.100   270   614 I am_proc_died: [0,3419,com.supercell.brawlstars,0,2]
12-31 09:59:14.213   270   614 I am_proc_bound: [0,3444,com.supercell.brawlstars]
12-31 09:59:14.397   270   298 I am_proc_died: [0,3444,com.supercell.brawlstars,0,2]
12-31 09:59:14.510   270   298 I am_proc_bound: [0,3469,com.supercell.brawlstars]
12-31 09:59:14.703   270   614 I am_proc_died: [0,3469,com.supercell.brawlstars,0,2]
12-31 09:59:14.820   270   614 I am_proc_bound: [0,3494,com.supercell.brawlstars]
12-31 09:59:14.821   270   614 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:15.008   270   298 I am_proc_died: [0,3494,com.supercell.brawlstars,0,2]
12-31 09:59:15.124   270   298 I am_proc_bound: [0,3519,com.supercell.brawlstars]
12-31 09:59:15.125   270   298 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:15.312   270   607 I am_proc_died: [0,3519,com.supercell.brawlstars,0,2]
12-31 09:59:15.425   270   299 I am_proc_bound: [0,3544,com.supercell.brawlstars]
12-31 09:59:15.425   270   299 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:15.610   270   607 I am_proc_died: [0,3544,com.supercell.brawlstars,0,2]
12-31 09:59:15.615   270   311 I chatty  : uid=1000(system) ActivityManager expire 33 lines
12-31 09:59:15.725   270   607 I am_proc_bound: [0,3569,com.supercell.brawlstars]
12-31 09:59:15.726   270   607 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:15.913   270   607 I am_proc_died: [0,3569,com.supercell.brawlstars,0,2]
12-31 09:59:16.027   270   607 I am_proc_bound: [0,3594,com.supercell.brawlstars]
12-31 09:59:16.028   270   607 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:16.217   270   299 I am_proc_died: [0,3594,com.supercell.brawlstars,0,2]
12-31 09:59:16.332   270   299 I am_proc_bound: [0,3618,com.supercell.brawlstars]
12-31 09:59:16.333   270   299 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:16.522   270   607 I am_proc_died: [0,3618,com.supercell.brawlstars,0,2]
12-31 09:59:16.635   270   607 I am_proc_bound: [0,3644,com.supercell.brawlstars]
12-31 09:59:16.636   270   607 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:16.822   270   299 I am_proc_died: [0,3644,com.supercell.brawlstars,0,2]
12-31 09:59:16.936   270   299 I am_proc_bound: [0,3669,com.supercell.brawlstars]
12-31 09:59:16.937   270   299 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:17.125   270   299 I am_proc_died: [0,3669,com.supercell.brawlstars,0,2]
12-31 09:59:17.239   270   299 I am_proc_bound: [0,3693,com.supercell.brawlstars]
12-31 09:59:17.240   270   299 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:17.425   270   607 I am_proc_died: [0,3693,com.supercell.brawlstars,0,2]
12-31 09:59:17.543   270   607 I am_proc_bound: [0,3718,com.supercell.brawlstars]
12-31 09:59:17.544   270   607 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:17.731   270   299 I am_proc_died: [0,3718,com.supercell.brawlstars,0,2]
12-31 09:59:17.847   270   509 I am_proc_bound: [0,3743,com.supercell.brawlstars]
12-31 09:59:17.848   270   509 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:18.037   270   299 I am_proc_died: [0,3743,com.supercell.brawlstars,0,2]
12-31 09:59:18.152   270   299 I am_proc_bound: [0,3768,com.supercell.brawlstars]
12-31 09:59:18.153   270   299 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:18.340   270   509 I am_proc_died: [0,3768,com.supercell.brawlstars,0,2]
12-31 09:59:18.455   270   509 I am_proc_bound: [0,3793,com.supercell.brawlstars]
12-31 09:59:18.456   270   509 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:18.642   270   607 I am_proc_died: [0,3793,com.supercell.brawlstars,0,2]
12-31 09:59:18.758   270   607 I am_proc_bound: [0,3818,com.supercell.brawlstars]
12-31 09:59:18.758   270   607 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:18.948   270   607 I am_proc_died: [0,3818,com.supercell.brawlstars,0,2]
12-31 09:59:19.064   270   607 I am_proc_bound: [0,3843,com.supercell.brawlstars]
12-31 09:59:19.065   270   607 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:19.255   270   509 I am_proc_died: [0,3843,com.supercell.brawlstars,0,2]
12-31 09:59:19.369   270   509 I am_proc_bound: [0,3868,com.supercell.brawlstars]
12-31 09:59:19.370   270   509 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:19.552   270   607 I am_proc_died: [0,3868,com.supercell.brawlstars,0,2]
12-31 09:59:19.666   270   607 I am_proc_bound: [0,3893,com.supercell.brawlstars]
12-31 09:59:19.667   270   607 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:19.854   270   509 I am_proc_died: [0,3893,com.supercell.brawlstars,0,2]
12-31 09:59:19.969   270   509 I am_proc_bound: [0,3918,com.supercell.brawlstars]
12-31 09:59:19.970   270   509 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:20.155   270   607 I am_proc_died: [0,3918,com.supercell.brawlstars,0,2]
12-31 09:59:20.271   270   607 I am_proc_bound: [0,3943,com.supercell.brawlstars]
12-31 09:59:20.272   270   607 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:20.459   270   509 I am_proc_died: [0,3943,com.supercell.brawlstars,0,2]
12-31 09:59:20.576   270   509 I am_proc_bound: [0,3968,com.supercell.brawlstars]
12-31 09:59:20.577   270   509 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:20.763   270   509 I am_proc_died: [0,3968,com.supercell.brawlstars,0,2]
12-31 09:59:20.877   270   509 I am_proc_bound: [0,3993,com.supercell.brawlstars]
12-31 09:59:20.878   270   509 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:21.062   270   607 I am_proc_died: [0,3993,com.supercell.brawlstars,0,2]
12-31 09:59:21.177   270   607 I am_proc_bound: [0,4018,com.supercell.brawlstars]
12-31 09:59:21.178   270   607 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:21.369   270   299 I am_proc_died: [0,4018,com.supercell.brawlstars,0,2]
12-31 09:59:21.484   270   299 I am_proc_bound: [0,4043,com.supercell.brawlstars]
12-31 09:59:21.485   270   299 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:21.672   270   607 I am_proc_died: [0,4043,com.supercell.brawlstars,0,2]
12-31 09:59:21.787   270   607 I am_proc_bound: [0,4068,com.supercell.brawlstars]
12-31 09:59:21.787   270   607 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:21.976   270   299 I am_proc_died: [0,4068,com.supercell.brawlstars,0,2]
12-31 09:59:22.094   270   299 I am_proc_bound: [0,4093,com.supercell.brawlstars]
12-31 09:59:22.094   270   299 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:22.281   270   299 I am_proc_died: [0,4093,com.supercell.brawlstars,0,2]
12-31 09:59:22.395   270   299 I am_proc_bound: [0,4118,com.supercell.brawlstars]
12-31 09:59:22.396   270   299 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:22.585   270   299 I am_proc_died: [0,4118,com.supercell.brawlstars,0,2]
12-31 09:59:22.701   270   299 I am_proc_bound: [0,4143,com.supercell.brawlstars]
12-31 09:59:22.701   270   299 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:22.888   270   299 I am_proc_died: [0,4143,com.supercell.brawlstars,0,2]
12-31 09:59:23.001   270   299 I am_proc_bound: [0,4168,com.supercell.brawlstars]
12-31 09:59:23.002   270   299 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:23.190   270   509 I am_proc_died: [0,4168,com.supercell.brawlstars,0,2]
12-31 09:59:23.305   270   509 I am_proc_bound: [0,4193,com.supercell.brawlstars]
12-31 09:59:23.306   270   509 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:23.496   270   509 I am_proc_died: [0,4193,com.supercell.brawlstars,0,2]
12-31 09:59:23.612   270   509 I am_proc_bound: [0,4218,com.supercell.brawlstars]
12-31 09:59:23.613   270   509 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:23.804   270   509 I am_proc_died: [0,4218,com.supercell.brawlstars,0,2]
12-31 09:59:23.920   270   509 I am_proc_bound: [0,4243,com.supercell.brawlstars]
12-31 09:59:23.921   270   509 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:24.109   270   509 I am_proc_died: [0,4243,com.supercell.brawlstars,0,2]
12-31 09:59:24.225   270   509 I am_proc_bound: [0,4268,com.supercell.brawlstars]
12-31 09:59:24.225   270   509 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:24.412   270   509 I am_proc_died: [0,4268,com.supercell.brawlstars,0,2]
12-31 09:59:24.526   270   509 I am_proc_bound: [0,4293,com.supercell.brawlstars]
12-31 09:59:24.527   270   509 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:24.712   270   299 I am_proc_died: [0,4293,com.supercell.brawlstars,0,2]
12-31 09:59:24.828   270   299 I am_proc_bound: [0,4318,com.supercell.brawlstars]
12-31 09:59:24.829   270   299 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:25.015   270  1806 I am_proc_died: [0,4318,com.supercell.brawlstars,0,2]
12-31 09:59:25.129   270  1806 I am_proc_bound: [0,4343,com.supercell.brawlstars]
12-31 09:59:25.130   270  1806 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:25.317   270   614 I am_proc_died: [0,4343,com.supercell.brawlstars,0,2]
12-31 09:59:25.434   270   614 I am_proc_bound: [0,4368,com.supercell.brawlstars]
12-31 09:59:25.435   270   614 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:25.623   270   607 I am_proc_died: [0,4368,com.supercell.brawlstars,0,2]
12-31 09:59:25.629   270   311 I chatty  : uid=1000(system) ActivityManager expire 33 lines
12-31 09:59:25.745   270   607 I am_proc_bound: [0,4394,com.supercell.brawlstars]
12-31 09:59:25.746   270   607 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:25.936   270   614 I ActivityManager: Process com.supercell.brawlstars (pid 4394) has died: fg  TOP 
12-31 09:59:25.936   270   614 I am_proc_died: [0,4394,com.supercell.brawlstars,0,2]
12-31 09:59:25.942   270   311 I ActivityManager: Start proc 4419:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:59:26.052   270   614 I am_proc_bound: [0,4419,com.supercell.brawlstars]
12-31 09:59:26.053   270   614 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:26.242   270   614 I ActivityManager: Process com.supercell.brawlstars (pid 4419) has died: fg  TOP 
12-31 09:59:26.243   270   614 I am_proc_died: [0,4419,com.supercell.brawlstars,0,2]
12-31 09:59:26.248   270   311 I ActivityManager: Start proc 4444:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:59:26.358   270   614 I am_proc_bound: [0,4444,com.supercell.brawlstars]
12-31 09:59:26.359   270   614 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:26.550   270   607 I ActivityManager: Process com.supercell.brawlstars (pid 4444) has died: fg  TOP 
12-31 09:59:26.550   270   607 I am_proc_died: [0,4444,com.supercell.brawlstars,0,2]
12-31 09:59:26.556   270   311 I ActivityManager: Start proc 4469:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:59:26.664   270   607 I am_proc_bound: [0,4469,com.supercell.brawlstars]
12-31 09:59:26.665   270   607 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:26.850   270   614 I ActivityManager: Process com.supercell.brawlstars (pid 4469) has died: fg  TOP 
12-31 09:59:26.850   270   614 I am_proc_died: [0,4469,com.supercell.brawlstars,0,2]
12-31 09:59:26.855   270   311 I ActivityManager: Start proc 4494:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:59:26.964   270   614 I am_proc_bound: [0,4494,com.supercell.brawlstars]
12-31 09:59:26.965   270   614 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:27.155   270  1806 I ActivityManager: Process com.supercell.brawlstars (pid 4494) has died: fg  TOP 
12-31 09:59:27.155   270  1806 I am_proc_died: [0,4494,com.supercell.brawlstars,0,2]
12-31 09:59:27.160   270   311 I ActivityManager: Start proc 4519:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 09:59:27.271   270  1806 I am_proc_bound: [0,4519,com.supercell.brawlstars]
12-31 09:59:27.272   270  1806 I wm_restart_activity: [0,129097986,8,com.supercell.brawlstars/.GameApp]
12-31 09:59:27.458   270   614 I ActivityManager: Process com.supercell.brawlstars (pid 4519) has died: fg  TOP 
screenshot: game-test-artifacts/redroid-r11std.png
redroid[r11std] alive=5 qoG=0 fast_alive=3
redroid r11std verdict: LAUNCH_STABLE fast_alive=0
REDROID_RESULT: LAUNCH_STABLE
OVERALL: LAUNCH_STABLE
==> done. DROIDLOOM=[ENV_BLOCKED (==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state)] REDROID=[LAUNCH_STABLE] OVERALL=LAUNCH_STABLE

---
## Run 52944639494 — 2026-12-31T10:24:30Z — sha 33a068c
DROIDLOOM_REDROID_TEST v7 host_date=2026-12-31T10:05:33Z runner_kernel=7.0.0-1020-azure arch=x86_64
==> --- environment ---
df: /dev/root       145G   42G  103G  29% /
mem: Mem:            15Gi       916Mi        11Gi        44Mi       3.2Gi        14Gi
dri: card1 
binderfs_dir: ls: cannot access '/sys/fs/binderfs': No such file or directory 
kernel_config_binder: CONFIG_ANDROID_BINDERFS=m 
user_session: running runtime_dir=/run/user/1001
game dir listing: game-apks-arm64/com.supercell.brawlstars@arm64-v8a.xapk 
unpacked bundle game-apks-arm64/com.supercell.brawlstars@arm64-v8a.xapk -> game-apks-unpacked/config.ja.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/install_time_asset_pack.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.in.apk 
game apks: game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk 
==> run (<=600s): sudo apt-get update -y
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Get:6 https://packages.microsoft.com/ubuntu/24.04/prod noble InRelease [3600 B]
Get:7 https://packages.microsoft.com/ubuntu/24.04/prod noble/main arm64 Packages [962 kB]
Get:8 https://packages.microsoft.com/ubuntu/24.04/prod noble/main armhf Packages [12.7 kB]
Get:9 https://packages.microsoft.com/ubuntu/24.04/prod noble/main amd64 Packages [1040 kB]
Hit:2 http://azure.archive.ubuntu.com/ubuntu noble InRelease
Get:3 http://azure.archive.ubuntu.com/ubuntu noble-updates InRelease [126 kB]
Get:4 http://azure.archive.ubuntu.com/ubuntu noble-backports InRelease [126 kB]
Get:5 http://azure.archive.ubuntu.com/ubuntu noble-security InRelease [126 kB]
Get:10 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 Packages [1597 kB]
Get:11 http://azure.archive.ubuntu.com/ubuntu noble-updates/main Translation-en [336 kB]
Get:12 http://azure.archive.ubuntu.com/ubuntu noble-updates/universe amd64 Packages [1762 kB]
Get:13 http://azure.archive.ubuntu.com/ubuntu noble-updates/universe Translation-en [366 kB]
Get:14 http://azure.archive.ubuntu.com/ubuntu noble-updates/restricted amd64 Packages [2153 kB]
Get:15 http://azure.archive.ubuntu.com/ubuntu noble-updates/restricted Translation-en [488 kB]
Get:16 http://azure.archive.ubuntu.com/ubuntu noble-updates/multiverse amd64 Packages [50.9 kB]
Get:17 http://azure.archive.ubuntu.com/ubuntu noble-updates/multiverse Translation-en [15.2 kB]
Get:18 http://azure.archive.ubuntu.com/ubuntu noble-backports/main amd64 Packages [64.9 kB]
Get:19 http://azure.archive.ubuntu.com/ubuntu noble-backports/universe amd64 Packages [34.8 kB]
Get:20 http://azure.archive.ubuntu.com/ubuntu noble-security/main amd64 Packages [1349 kB]
Get:21 http://azure.archive.ubuntu.com/ubuntu noble-security/main Translation-en [265 kB]
Get:22 http://azure.archive.ubuntu.com/ubuntu noble-security/universe amd64 Packages [1300 kB]
Get:23 http://azure.archive.ubuntu.com/ubuntu noble-security/universe Translation-en [278 kB]
Get:24 http://azure.archive.ubuntu.com/ubuntu noble-security/restricted amd64 Packages [2043 kB]
Get:25 http://azure.archive.ubuntu.com/ubuntu noble-security/restricted Translation-en [467 kB]
Get:26 http://azure.archive.ubuntu.com/ubuntu noble-security/multiverse amd64 Packages [46.0 kB]
Get:27 http://azure.archive.ubuntu.com/ubuntu noble-security/multiverse Translation-en [13.3 kB]
Fetched 15.0 MB in 2min 0s (126 kB/s)
Reading package lists...
==> run (<=300s): sudo DEBIAN_FRONTEND=noninteractive apt-get install -y adb
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  android-libbase android-libboringssl android-libcutils android-liblog
  android-libziparchive android-sdk-platform-tools-common libprotobuf32t64
The following NEW packages will be installed:
  adb android-libbase android-libboringssl android-libcutils android-liblog
  android-libziparchive android-sdk-platform-tools-common libprotobuf32t64
0 upgraded, 8 newly installed, 0 to remove and 257 not upgraded.
Need to get 2147 kB of archives.
After this operation, 6731 kB of additional disk space will be used.
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Get:2 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-liblog amd64 1:34.0.4-1build3 [35.8 kB]
Get:3 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libbase amd64 1:34.0.4-1build3 [99.0 kB]
Get:4 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libboringssl amd64 14.0.0+r11-4build1 [729 kB]
Get:5 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libcutils amd64 1:34.0.4-1build3 [35.7 kB]
Get:6 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-libziparchive amd64 1:34.0.4-1build3 [40.7 kB]
Get:7 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libprotobuf32t64 amd64 3.21.12-8.2ubuntu0.4 [923 kB]
Get:8 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 adb amd64 1:34.0.4-1build3 [278 kB]
Get:9 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 android-sdk-platform-tools-common all 28.0.2+9 [6402 B]
Fetched 2147 kB in 19s (112 kB/s)
Selecting previously unselected package android-liblog:amd64.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 217194 files and directories currently installed.)
Preparing to unpack .../0-android-liblog_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-liblog:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libbase:amd64.
Preparing to unpack .../1-android-libbase_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libbase:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libboringssl:amd64.
Preparing to unpack .../2-android-libboringssl_14.0.0+r11-4build1_amd64.deb ...
Unpacking android-libboringssl:amd64 (14.0.0+r11-4build1) ...
Selecting previously unselected package android-libcutils:amd64.
Preparing to unpack .../3-android-libcutils_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libcutils:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package android-libziparchive:amd64.
Preparing to unpack .../4-android-libziparchive_1%3a34.0.4-1build3_amd64.deb ...
Unpacking android-libziparchive:amd64 (1:34.0.4-1build3) ...
Selecting previously unselected package libprotobuf32t64:amd64.
Preparing to unpack .../5-libprotobuf32t64_3.21.12-8.2ubuntu0.4_amd64.deb ...
Unpacking libprotobuf32t64:amd64 (3.21.12-8.2ubuntu0.4) ...
Selecting previously unselected package adb.
Preparing to unpack .../6-adb_1%3a34.0.4-1build3_amd64.deb ...
Unpacking adb (1:34.0.4-1build3) ...
Selecting previously unselected package android-sdk-platform-tools-common.
Preparing to unpack .../7-android-sdk-platform-tools-common_28.0.2+9_all.deb ...
Unpacking android-sdk-platform-tools-common (28.0.2+9) ...
Setting up libprotobuf32t64:amd64 (3.21.12-8.2ubuntu0.4) ...
Setting up android-sdk-platform-tools-common (28.0.2+9) ...
Setting up android-liblog:amd64 (1:34.0.4-1build3) ...
Setting up android-libboringssl:amd64 (14.0.0+r11-4build1) ...
Setting up android-libbase:amd64 (1:34.0.4-1build3) ...
Setting up android-libziparchive:amd64 (1:34.0.4-1build3) ...
Setting up android-libcutils:amd64 (1:34.0.4-1build3) ...
Setting up adb (1:34.0.4-1build3) ...
Processing triggers for man-db (2.12.0-4build2) ...
Not building database; man-db/auto-update is not 'true'.
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...

Running kernel seems to be up-to-date.

No services need to be restarted.

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
adb: /usr/bin/adb Android Debug Bridge version 1.0.41
mount: /dev/binderfs: unknown filesystem type 'binderfs'.
       dmesg(1) may have more information after failed mount system call.
binderfs after mount: ls: cannot access '/sys/fs/binderfs': No such file or directory  dev: 
==> starting attempt 1 (Droidloom)...
==> --- attempt 1: Droidloom ---
modprobe: FATAL: Module ashmem_linux not found in directory /lib/modules/7.0.0-1020-azure
after vkms modprobe dri: card0 card1 
==> run (<=120s): curl -fsSL -o /tmp/denial-repo-key.asc https://denialwm.github.io/denial/denial-repo-key.asc
==> run (<=60s): gpg --show-keys --with-fingerprint /tmp/denial-repo-key.asc
gpg: directory '/home/runner/.gnupg' created
gpg: keybox '/home/runner/.gnupg/pubring.kbx' created
pub   ed25519 2026-07-25 [C] [expires: 2031-07-24]
      AE41 08FA 5E91 E26B E0EE  331E 0F5B 3AD1 6E02 3091
uid                      Doctor Logix (Denial Repository Signing) <doctor.logix@gmail.com>
sub   ed25519 2026-07-25 [S] [expires: 2027-07-25]

==> run (<=300s): sudo apt-get update -y
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Hit:6 https://packages.microsoft.com/ubuntu/24.04/prod noble InRelease
Hit:2 http://azure.archive.ubuntu.com/ubuntu noble InRelease
Hit:3 http://azure.archive.ubuntu.com/ubuntu noble-updates InRelease
Hit:4 http://azure.archive.ubuntu.com/ubuntu noble-backports InRelease
Hit:5 http://azure.archive.ubuntu.com/ubuntu noble-security InRelease
Get:7 https://github.com/denialwm/droidloom/releases/download/packages ./ InRelease [531 B]
Get:8 https://github.com/denialwm/droidloom/releases/download/packages ./ Packages [2584 B]
Fetched 3115 B in 1s (4095 B/s)
Reading package lists...
==> run (<=1200s): sudo env DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends droidloom-runtime droidloom-image droidloom-gapps sway grim adb
Reading package lists...
Building dependency tree...
Reading state information...
adb is already the newest version (1:34.0.4-1build3).
The following additional packages will be installed:
  droidloom-base glib-networking glib-networking-common
  glib-networking-services gsettings-desktop-schemas libasyncns0
  libdisplay-info1 libegl-mesa0 libegl1 libflac12t64 libgles2 libinput-bin
  libinput10 libliftoff0 libmp3lame0 libmpg123-0t64 libmtdev1t64 libopus0
  libpipewire-0.3-0t64 libpipewire-0.3-modules libproxy1v5 libpulse0 libroc0.3
  libseat1 libsnapd-glib-2-1 libsndfile1 libsoup-3.0-0 libsoup-3.0-common
  libspa-0.2-modules libspeexdsp1 libvorbisenc2 libwacom-common libwacom9
  libwayland-server0 libwebrtc-audio-processing1 libwlroots12t64
  libxcb-composite0 libxcb-ewmh2 libxcb-icccm4 libxcb-render-util0 libxcb-res0
  libxcb-xinput0 pipewire pipewire-bin pkexec session-migration swaybg
Suggested packages:
  opus-tools pulseaudio libwacom-bin swayidle swaylock xdg-desktop-portal-wlr
  xdg-desktop-portal-gtk
Recommended packages:
  wireplumber mesa-vulkan-drivers libpipewire-0.3-common rtkit wmenu
  sway-backgrounds foot
The following NEW packages will be installed:
  droidloom-base droidloom-gapps droidloom-image droidloom-runtime
  glib-networking glib-networking-common glib-networking-services grim
  gsettings-desktop-schemas libasyncns0 libdisplay-info1 libegl-mesa0 libegl1
  libflac12t64 libgles2 libinput-bin libinput10 libliftoff0 libmp3lame0
  libmpg123-0t64 libmtdev1t64 libopus0 libpipewire-0.3-0t64
  libpipewire-0.3-modules libproxy1v5 libpulse0 libroc0.3 libseat1
  libsnapd-glib-2-1 libsndfile1 libsoup-3.0-0 libsoup-3.0-common
  libspa-0.2-modules libspeexdsp1 libvorbisenc2 libwacom-common libwacom9
  libwayland-server0 libwebrtc-audio-processing1 libwlroots12t64
  libxcb-composite0 libxcb-ewmh2 libxcb-icccm4 libxcb-render-util0 libxcb-res0
  libxcb-xinput0 pipewire pipewire-bin pkexec session-migration sway swaybg
0 upgraded, 52 newly installed, 0 to remove and 257 not upgraded.
Need to get 1284 MB of archives.
After this operation, 1811 MB of additional disk space will be used.
Get:1 file:/etc/apt/apt-mirrors.txt Mirrorlist [144 B]
Get:2 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwebrtc-audio-processing1 amd64 0.3.1-0ubuntu6 [290 kB]
Get:50 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-base 0.1.0-75 [1068 MB]
Get:3 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libspa-0.2-modules amd64 1.0.5-1ubuntu3.3 [628 kB]
Get:4 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpipewire-0.3-0t64 amd64 1.0.5-1ubuntu3.3 [252 kB]
Get:5 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libopus0 amd64 1.4-1build1 [208 kB]
Get:6 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libasyncns0 amd64 0.8-6build4 [11.3 kB]
Get:7 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libflac12t64 amd64 1.4.3+ds-2.1ubuntu2 [197 kB]
Get:8 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libmp3lame0 amd64 3.100-6build1 [142 kB]
Get:9 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libmpg123-0t64 amd64 1.32.5-1ubuntu1.1 [169 kB]
Get:10 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libvorbisenc2 amd64 1.3.7-1build3 [80.8 kB]
Get:51 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-image 0.1.0-75 [73.9 MB]
Get:52 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-runtime 0.1.0-75 [11.6 MB]
Get:11 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsndfile1 amd64 1.2.2-1ubuntu5.24.04.3 [210 kB]
Get:53 https://github.com/denialwm/droidloom/releases/download/packages ./ droidloom-gapps 4.9.20260513-75 [124 MB]
Get:12 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpulse0 amd64 1:16.1+dfsg1-2ubuntu10.1 [292 kB]
Get:13 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libspeexdsp1 amd64 1.2.1-1ubuntu3 [43.1 kB]
Get:14 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libroc0.3 amd64 0.3.0+dfsg-7ubuntu2 [247 kB]
Get:15 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libproxy1v5 amd64 0.5.4-4build1 [26.5 kB]
Get:16 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking-common all 2.80.0-1build1 [6702 B]
Get:17 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking-services amd64 2.80.0-1build1 [12.8 kB]
Get:18 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 session-migration amd64 0.3.9build1 [9034 B]
Get:19 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 gsettings-desktop-schemas all 46.1-0ubuntu1 [35.6 kB]
Get:20 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 glib-networking amd64 2.80.0-1build1 [64.1 kB]
Get:21 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsoup-3.0-common all 3.4.4-5ubuntu0.11 [13.0 kB]
Get:22 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libsoup-3.0-0 amd64 3.4.4-5ubuntu0.11 [292 kB]
Get:23 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libsnapd-glib-2-1 amd64 1.64-0ubuntu5 [107 kB]
Get:24 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libpipewire-0.3-modules amd64 1.0.5-1ubuntu3.3 [815 kB]
Get:25 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 pipewire-bin amd64 1.0.5-1ubuntu3.3 [365 kB]
Get:26 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 pipewire amd64 1.0.5-1ubuntu3.3 [90.1 kB]
Get:27 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 pkexec amd64 124-2ubuntu1.24.04.4 [15.9 kB]
Get:28 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 grim amd64 1.4.0+ds-2build2 [16.0 kB]
Get:29 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libdisplay-info1 amd64 0.1.1-2build1 [77.3 kB]
Get:30 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libegl-mesa0 amd64 25.2.8-0ubuntu0.24.04.5 [117 kB]
Get:31 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwacom-common all 2.10.0-2 [63.4 kB]
Get:32 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwacom9 amd64 2.10.0-2 [23.9 kB]
Get:33 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libinput-bin amd64 1.25.0-1ubuntu3.7 [23.6 kB]
Get:34 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libmtdev1t64 amd64 1.1.6-1.1build1 [14.4 kB]
Get:35 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 libinput10 amd64 1.25.0-1ubuntu3.7 [133 kB]
Get:36 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libliftoff0 amd64 0.4.1-1 [14.8 kB]
Get:37 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libseat1 amd64 0.8.0-1 [28.3 kB]
Get:38 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libwayland-server0 amd64 1.22.0-2.1build1 [33.9 kB]
Get:39 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libegl1 amd64 1.7.0-1build1 [28.7 kB]
Get:40 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libgles2 amd64 1.7.0-1build1 [17.1 kB]
Get:41 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-composite0 amd64 1.15-1ubuntu2 [5304 B]
Get:42 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-ewmh2 amd64 0.4.1-1.1build3 [18.1 kB]
Get:43 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-icccm4 amd64 0.4.1-1.1build3 [10.8 kB]
Get:44 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-render-util0 amd64 0.3.9-1build4 [9608 B]
Get:45 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-res0 amd64 1.15-1ubuntu2 [6682 B]
Get:46 http://azure.archive.ubuntu.com/ubuntu noble/main amd64 libxcb-xinput0 amd64 1.15-1ubuntu2 [33.2 kB]
Get:47 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 libwlroots12t64 amd64 0.17.1-2.1build1 [392 kB]
Get:48 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 swaybg amd64 1.2.0-2build2 [15.8 kB]
Get:49 http://azure.archive.ubuntu.com/ubuntu noble/universe amd64 sway amd64 1.9-1build2 [352 kB]
Fetched 1284 MB in 54s (23.6 MB/s)
Selecting previously unselected package droidloom-base.
(Reading database ... (Reading database ... 5%(Reading database ... 10%(Reading database ... 15%(Reading database ... 20%(Reading database ... 25%(Reading database ... 30%(Reading database ... 35%(Reading database ... 40%(Reading database ... 45%(Reading database ... 50%(Reading database ... 55%(Reading database ... 60%(Reading database ... 65%(Reading database ... 70%(Reading database ... 75%(Reading database ... 80%(Reading database ... 85%(Reading database ... 90%(Reading database ... 95%(Reading database ... 100%(Reading database ... 217255 files and directories currently installed.)
Preparing to unpack .../00-droidloom-base_0.1.0-75_amd64.deb ...
Unpacking droidloom-base (0.1.0-75) ...
Selecting previously unselected package droidloom-image.
Preparing to unpack .../01-droidloom-image_0.1.0-75_amd64.deb ...
Unpacking droidloom-image (0.1.0-75) ...
Selecting previously unselected package libwebrtc-audio-processing1:amd64.
Preparing to unpack .../02-libwebrtc-audio-processing1_0.3.1-0ubuntu6_amd64.deb ...
Unpacking libwebrtc-audio-processing1:amd64 (0.3.1-0ubuntu6) ...
Selecting previously unselected package libspa-0.2-modules:amd64.
Preparing to unpack .../03-libspa-0.2-modules_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libspa-0.2-modules:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package libpipewire-0.3-0t64:amd64.
Preparing to unpack .../04-libpipewire-0.3-0t64_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libpipewire-0.3-0t64:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package libopus0:amd64.
Preparing to unpack .../05-libopus0_1.4-1build1_amd64.deb ...
Unpacking libopus0:amd64 (1.4-1build1) ...
Selecting previously unselected package libasyncns0:amd64.
Preparing to unpack .../06-libasyncns0_0.8-6build4_amd64.deb ...
Unpacking libasyncns0:amd64 (0.8-6build4) ...
Selecting previously unselected package libflac12t64:amd64.
Preparing to unpack .../07-libflac12t64_1.4.3+ds-2.1ubuntu2_amd64.deb ...
Unpacking libflac12t64:amd64 (1.4.3+ds-2.1ubuntu2) ...
Selecting previously unselected package libmp3lame0:amd64.
Preparing to unpack .../08-libmp3lame0_3.100-6build1_amd64.deb ...
Unpacking libmp3lame0:amd64 (3.100-6build1) ...
Selecting previously unselected package libmpg123-0t64:amd64.
Preparing to unpack .../09-libmpg123-0t64_1.32.5-1ubuntu1.1_amd64.deb ...
Unpacking libmpg123-0t64:amd64 (1.32.5-1ubuntu1.1) ...
Selecting previously unselected package libvorbisenc2:amd64.
Preparing to unpack .../10-libvorbisenc2_1.3.7-1build3_amd64.deb ...
Unpacking libvorbisenc2:amd64 (1.3.7-1build3) ...
Selecting previously unselected package libsndfile1:amd64.
Preparing to unpack .../11-libsndfile1_1.2.2-1ubuntu5.24.04.3_amd64.deb ...
Unpacking libsndfile1:amd64 (1.2.2-1ubuntu5.24.04.3) ...
Selecting previously unselected package libpulse0:amd64.
Preparing to unpack .../12-libpulse0_1%3a16.1+dfsg1-2ubuntu10.1_amd64.deb ...
Unpacking libpulse0:amd64 (1:16.1+dfsg1-2ubuntu10.1) ...
Selecting previously unselected package libspeexdsp1:amd64.
Preparing to unpack .../13-libspeexdsp1_1.2.1-1ubuntu3_amd64.deb ...
Unpacking libspeexdsp1:amd64 (1.2.1-1ubuntu3) ...
Selecting previously unselected package libroc0.3:amd64.
Preparing to unpack .../14-libroc0.3_0.3.0+dfsg-7ubuntu2_amd64.deb ...
Unpacking libroc0.3:amd64 (0.3.0+dfsg-7ubuntu2) ...
Selecting previously unselected package libproxy1v5:amd64.
Preparing to unpack .../15-libproxy1v5_0.5.4-4build1_amd64.deb ...
Unpacking libproxy1v5:amd64 (0.5.4-4build1) ...
Selecting previously unselected package glib-networking-common.
Preparing to unpack .../16-glib-networking-common_2.80.0-1build1_all.deb ...
Unpacking glib-networking-common (2.80.0-1build1) ...
Selecting previously unselected package glib-networking-services.
Preparing to unpack .../17-glib-networking-services_2.80.0-1build1_amd64.deb ...
Unpacking glib-networking-services (2.80.0-1build1) ...
Selecting previously unselected package session-migration.
Preparing to unpack .../18-session-migration_0.3.9build1_amd64.deb ...
Unpacking session-migration (0.3.9build1) ...
Selecting previously unselected package gsettings-desktop-schemas.
Preparing to unpack .../19-gsettings-desktop-schemas_46.1-0ubuntu1_all.deb ...
Unpacking gsettings-desktop-schemas (46.1-0ubuntu1) ...
Selecting previously unselected package glib-networking:amd64.
Preparing to unpack .../20-glib-networking_2.80.0-1build1_amd64.deb ...
Unpacking glib-networking:amd64 (2.80.0-1build1) ...
Selecting previously unselected package libsoup-3.0-common.
Preparing to unpack .../21-libsoup-3.0-common_3.4.4-5ubuntu0.11_all.deb ...
Unpacking libsoup-3.0-common (3.4.4-5ubuntu0.11) ...
Selecting previously unselected package libsoup-3.0-0:amd64.
Preparing to unpack .../22-libsoup-3.0-0_3.4.4-5ubuntu0.11_amd64.deb ...
Unpacking libsoup-3.0-0:amd64 (3.4.4-5ubuntu0.11) ...
Selecting previously unselected package libsnapd-glib-2-1:amd64.
Preparing to unpack .../23-libsnapd-glib-2-1_1.64-0ubuntu5_amd64.deb ...
Unpacking libsnapd-glib-2-1:amd64 (1.64-0ubuntu5) ...
Selecting previously unselected package libpipewire-0.3-modules:amd64.
Preparing to unpack .../24-libpipewire-0.3-modules_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking libpipewire-0.3-modules:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pipewire-bin.
Preparing to unpack .../25-pipewire-bin_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking pipewire-bin (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pipewire:amd64.
Preparing to unpack .../26-pipewire_1.0.5-1ubuntu3.3_amd64.deb ...
Unpacking pipewire:amd64 (1.0.5-1ubuntu3.3) ...
Selecting previously unselected package pkexec.
Preparing to unpack .../27-pkexec_124-2ubuntu1.24.04.4_amd64.deb ...
Unpacking pkexec (124-2ubuntu1.24.04.4) ...
Selecting previously unselected package droidloom-runtime.
Preparing to unpack .../28-droidloom-runtime_0.1.0-75_amd64.deb ...
Unpacking droidloom-runtime (0.1.0-75) ...
Selecting previously unselected package droidloom-gapps.
Preparing to unpack .../29-droidloom-gapps_4.9.20260513-75_amd64.deb ...
Unpacking droidloom-gapps (4.9.20260513-75) ...
Selecting previously unselected package grim.
Preparing to unpack .../30-grim_1.4.0+ds-2build2_amd64.deb ...
Unpacking grim (1.4.0+ds-2build2) ...
Selecting previously unselected package libdisplay-info1:amd64.
Preparing to unpack .../31-libdisplay-info1_0.1.1-2build1_amd64.deb ...
Unpacking libdisplay-info1:amd64 (0.1.1-2build1) ...
Selecting previously unselected package libegl-mesa0:amd64.
Preparing to unpack .../32-libegl-mesa0_25.2.8-0ubuntu0.24.04.5_amd64.deb ...
Unpacking libegl-mesa0:amd64 (25.2.8-0ubuntu0.24.04.5) ...
Selecting previously unselected package libwacom-common.
Preparing to unpack .../33-libwacom-common_2.10.0-2_all.deb ...
Unpacking libwacom-common (2.10.0-2) ...
Selecting previously unselected package libwacom9:amd64.
Preparing to unpack .../34-libwacom9_2.10.0-2_amd64.deb ...
Unpacking libwacom9:amd64 (2.10.0-2) ...
Selecting previously unselected package libinput-bin.
Preparing to unpack .../35-libinput-bin_1.25.0-1ubuntu3.7_amd64.deb ...
Unpacking libinput-bin (1.25.0-1ubuntu3.7) ...
Selecting previously unselected package libmtdev1t64:amd64.
Preparing to unpack .../36-libmtdev1t64_1.1.6-1.1build1_amd64.deb ...
Unpacking libmtdev1t64:amd64 (1.1.6-1.1build1) ...
Selecting previously unselected package libinput10:amd64.
Preparing to unpack .../37-libinput10_1.25.0-1ubuntu3.7_amd64.deb ...
Unpacking libinput10:amd64 (1.25.0-1ubuntu3.7) ...
Selecting previously unselected package libliftoff0:amd64.
Preparing to unpack .../38-libliftoff0_0.4.1-1_amd64.deb ...
Unpacking libliftoff0:amd64 (0.4.1-1) ...
Selecting previously unselected package libseat1:amd64.
Preparing to unpack .../39-libseat1_0.8.0-1_amd64.deb ...
Unpacking libseat1:amd64 (0.8.0-1) ...
Selecting previously unselected package libwayland-server0:amd64.
Preparing to unpack .../40-libwayland-server0_1.22.0-2.1build1_amd64.deb ...
Unpacking libwayland-server0:amd64 (1.22.0-2.1build1) ...
Selecting previously unselected package libegl1:amd64.
Preparing to unpack .../41-libegl1_1.7.0-1build1_amd64.deb ...
Unpacking libegl1:amd64 (1.7.0-1build1) ...
Selecting previously unselected package libgles2:amd64.
Preparing to unpack .../42-libgles2_1.7.0-1build1_amd64.deb ...
Unpacking libgles2:amd64 (1.7.0-1build1) ...
Selecting previously unselected package libxcb-composite0:amd64.
Preparing to unpack .../43-libxcb-composite0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-composite0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libxcb-ewmh2:amd64.
Preparing to unpack .../44-libxcb-ewmh2_0.4.1-1.1build3_amd64.deb ...
Unpacking libxcb-ewmh2:amd64 (0.4.1-1.1build3) ...
Selecting previously unselected package libxcb-icccm4:amd64.
Preparing to unpack .../45-libxcb-icccm4_0.4.1-1.1build3_amd64.deb ...
Unpacking libxcb-icccm4:amd64 (0.4.1-1.1build3) ...
Selecting previously unselected package libxcb-render-util0:amd64.
Preparing to unpack .../46-libxcb-render-util0_0.3.9-1build4_amd64.deb ...
Unpacking libxcb-render-util0:amd64 (0.3.9-1build4) ...
Selecting previously unselected package libxcb-res0:amd64.
Preparing to unpack .../47-libxcb-res0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-res0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libxcb-xinput0:amd64.
Preparing to unpack .../48-libxcb-xinput0_1.15-1ubuntu2_amd64.deb ...
Unpacking libxcb-xinput0:amd64 (1.15-1ubuntu2) ...
Selecting previously unselected package libwlroots12t64:amd64.
Preparing to unpack .../49-libwlroots12t64_0.17.1-2.1build1_amd64.deb ...
Unpacking libwlroots12t64:amd64 (0.17.1-2.1build1) ...
Selecting previously unselected package swaybg.
Preparing to unpack .../50-swaybg_1.2.0-2build2_amd64.deb ...
Unpacking swaybg (1.2.0-2build2) ...
Selecting previously unselected package sway.
Preparing to unpack .../51-sway_1.9-1build2_amd64.deb ...
Unpacking sway (1.9-1build2) ...
Setting up libliftoff0:amd64 (0.4.1-1) ...
Setting up libwayland-server0:amd64 (1.22.0-2.1build1) ...
Setting up libxcb-res0:amd64 (1.15-1ubuntu2) ...
Setting up session-migration (0.3.9build1) ...
Created symlink /etc/systemd/user/graphical-session-pre.target.wants/session-migration.service → /usr/lib/systemd/user/session-migration.service.
Setting up libproxy1v5:amd64 (0.5.4-4build1) ...
Setting up libdisplay-info1:amd64 (0.1.1-2build1) ...
Setting up libxcb-xinput0:amd64 (1.15-1ubuntu2) ...
Setting up libwebrtc-audio-processing1:amd64 (0.3.1-0ubuntu6) ...
Setting up pkexec (124-2ubuntu1.24.04.4) ...
Setting up libxcb-render-util0:amd64 (0.3.9-1build4) ...
Setting up libxcb-icccm4:amd64 (0.4.1-1.1build3) ...
Setting up libsoup-3.0-common (3.4.4-5ubuntu0.11) ...
Setting up libmpg123-0t64:amd64 (1.32.5-1ubuntu1.1) ...
Setting up libegl-mesa0:amd64 (25.2.8-0ubuntu0.24.04.5) ...
Setting up libgles2:amd64 (1.7.0-1build1) ...
Setting up libspa-0.2-modules:amd64 (1.0.5-1ubuntu3.3) ...
Setting up libopus0:amd64 (1.4-1build1) ...
Setting up swaybg (1.2.0-2build2) ...
Setting up droidloom-base (0.1.0-75) ...
Setting up libxcb-composite0:amd64 (1.15-1ubuntu2) ...
Setting up libmtdev1t64:amd64 (1.1.6-1.1build1) ...
Setting up libasyncns0:amd64 (0.8-6build4) ...
Setting up droidloom-image (0.1.0-75) ...
Setting up libspeexdsp1:amd64 (1.2.1-1ubuntu3) ...
Setting up libegl1:amd64 (1.7.0-1build1) ...
Setting up grim (1.4.0+ds-2build2) ...
Setting up libxcb-ewmh2:amd64 (0.4.1-1.1build3) ...
Setting up libflac12t64:amd64 (1.4.3+ds-2.1ubuntu2) ...
Setting up libseat1:amd64 (0.8.0-1) ...
Setting up glib-networking-common (2.80.0-1build1) ...
Setting up libpipewire-0.3-0t64:amd64 (1.0.5-1ubuntu3.3) ...
Setting up libmp3lame0:amd64 (3.100-6build1) ...
Setting up libvorbisenc2:amd64 (1.3.7-1build3) ...
Setting up libwacom-common (2.10.0-2) ...
Setting up gsettings-desktop-schemas (46.1-0ubuntu1) ...
Setting up glib-networking-services (2.80.0-1build1) ...
Setting up libwacom9:amd64 (2.10.0-2) ...
Setting up libroc0.3:amd64 (0.3.0+dfsg-7ubuntu2) ...
Setting up libinput-bin (1.25.0-1ubuntu3.7) ...
Setting up libsndfile1:amd64 (1.2.2-1ubuntu5.24.04.3) ...
Setting up libinput10:amd64 (1.25.0-1ubuntu3.7) ...
Setting up libpulse0:amd64 (1:16.1+dfsg1-2ubuntu10.1) ...
Setting up libwlroots12t64:amd64 (0.17.1-2.1build1) ...
Setting up sway (1.9-1build2) ...
Processing triggers for man-db (2.12.0-4build2) ...
Not building database; man-db/auto-update is not 'true'.
Processing triggers for libglib2.0-0t64:amd64 (2.80.0-6ubuntu3.10) ...
Processing triggers for udev (255.4-1ubuntu8.19) ...
Setting up glib-networking:amd64 (2.80.0-1build1) ...
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...
Setting up libsoup-3.0-0:amd64 (3.4.4-5ubuntu0.11) ...
Setting up libsnapd-glib-2-1:amd64 (1.64-0ubuntu5) ...
Setting up libpipewire-0.3-modules:amd64 (1.0.5-1ubuntu3.3) ...
Setting up pipewire-bin (1.0.5-1ubuntu3.3) ...
Setting up pipewire:amd64 (1.0.5-1ubuntu3.3) ...
Created symlink /etc/systemd/user/default.target.wants/filter-chain.service → /usr/lib/systemd/user/filter-chain.service.
Created symlink /etc/systemd/user/sockets.target.wants/pipewire.socket → /usr/lib/systemd/user/pipewire.socket.
Created symlink /etc/systemd/user/default.target.wants/pipewire.service → /usr/lib/systemd/user/pipewire.service.
Setting up droidloom-runtime (0.1.0-75) ...
Droidloom is installed and stopped. Run droidloomctl start as your desktop user.
First start may request administrator authentication to create /etc/droidloom configuration, the service authorization rule, and Android data files under /var/lib/droidloom. Builds and subsequent starts do not need sudo.
Setting up droidloom-gapps (4.9.20260513-75) ...
Droidloom is installed and stopped. Run droidloomctl start as your desktop user.
First start may request administrator authentication to create /etc/droidloom configuration, the service authorization rule, and Android data files under /var/lib/droidloom. Builds and subsequent starts do not need sudo.
Processing triggers for libc-bin (2.39-0ubuntu8.12) ...

Running kernel seems to be up-to-date.

No services need to be restarted.

No containers need to be restarted.

No user sessions are running outdated binaries.

No VM guests are running outdated hypervisor (qemu) binaries on this host.
==> run (<=120s): droidloomctl --version
droidloomctl 0.1.0
==> run (<=60s): systemctl --user status --no-pager -n 5
● runnervmdxvd2
    State: running
    Units: 189 loaded (incl. loaded aliases)
     Jobs: 0 queued
   Failed: 0 units
    Since: Thu 2026-12-31 09:27:09 UTC; 42min ago
  systemd: 255.4-1ubuntu8.19
   CGroup: /user.slice/user-1001.slice/user@1001.service
           ├─init.scope
           │ ├─1193 /usr/lib/systemd/systemd --user
           │ └─1202 "(sd-pam)"
           └─session.slice
             └─dbus.service
               └─5054 /usr/bin/dbus-daemon --session --address=systemd: --nofork --nopidfile --systemd-activation --syslog-only
sway socket: /run/user/1001/wayland-1
==> run (<=60s): droidloomctl gpu
GPU choice auto: Droidloom needs an AMD, Intel, NVIDIA, Qualcomm Adreno or Arm Mali GPU: no GPU matches auto; found: none. Configuration was not changed.
Choose with: droidloomctl gpu auto|amd|intel|nvidia|qualcomm|mali|PCI-ADDRESS
==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state
Droidloom package setup failed: Droidloom needs an AMD, Intel, NVIDIA, Qualcomm Adreno or Arm Mali GPU: no GPU matches auto; found: none. Configuration was not changed.
DROIDLOOM_RESULT: ENV_BLOCKED (==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state)
==> run (<=120s): droidloomctl stop
Waiting for Droidloom services to stop (up to 160 seconds)...
Droidloom is stopped
==> starting attempt 2 (Redroid)...
==> --- redroid attempt image=redroid/redroid:12.0.0_64only-latest label=r12 ---
==> run (<=900s): docker pull redroid/redroid:12.0.0_64only-latest
12.0.0_64only-latest: Pulling from redroid/redroid
5c0109100969: Pulling fs layer
5c0109100969: Verifying Checksum
5c0109100969: Download complete
5c0109100969: Pull complete
Digest: sha256:a6c464bbedcf1dcb67dbf91f329fbb19bee5b50631f0ca6bda6ed7c41b0e64e2
Status: Downloaded newer image for redroid/redroid:12.0.0_64only-latest
docker.io/redroid/redroid:12.0.0_64only-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data-r12:/data redroid/redroid:12.0.0_64only-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
d8470517fd019a52c0de562384c5080aff464dac7282f933ac2fadf5fe14fc82
* daemon not running; starting now at tcp:5037
* daemon started successfully
connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid[r12] boot_completed=1 after 50s
==> redroid[r12] props (detection evidence):
prop ro.kernel.qemu=
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,arm64-v8a
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.dalvik.vm.isa.arm64=x86_64
prop ro.build.fingerprint=redroid/redroid_x86_64_only/redroid_x86_64_only:12/SP1A.210812.016.C2/eng.frank.20240527.145941:userdebug/test-keys
prop ro.product.model=redroid12_x86_64_only
uname_m=x86_64
==> run (<=120s): python3 -c import zipfile,sys
for a in sys.argv[1:]:
    try:
        hits=[n for n in zipfile.ZipFile(a).namelist() if n.endswith('libsupercell_brawlstars.so')]
        print('libscan', a, hits)
    except Exception as e:
        print('libscan', a, 'ERR', e) game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
libscan game-apks-unpacked/com.supercell.brawlstars.apk []
libscan game-apks-unpacked/config.ar.apk []
libscan game-apks-unpacked/config.armeabi_v7a.apk ['lib/armeabi-v7a/libsupercell_brawlstars.so']
libscan game-apks-unpacked/config.de.apk []
libscan game-apks-unpacked/config.en.apk []
libscan game-apks-unpacked/config.es.apk []
libscan game-apks-unpacked/config.fr.apk []
libscan game-apks-unpacked/config.hi.apk []
libscan game-apks-unpacked/config.in.apk []
libscan game-apks-unpacked/config.it.apk []
libscan game-apks-unpacked/config.ja.apk []
libscan game-apks-unpacked/config.ko.apk []
libscan game-apks-unpacked/config.my.apk []
libscan game-apks-unpacked/config.pt.apk []
libscan game-apks-unpacked/config.ru.apk []
libscan game-apks-unpacked/config.th.apk []
libscan game-apks-unpacked/config.tr.apk []
libscan game-apks-unpacked/config.tvdpi.apk []
libscan game-apks-unpacked/config.vi.apk []
libscan game-apks-unpacked/config.zh.apk []
libscan game-apks-unpacked/install_time_asset_pack.apk []
install full-minus-abi apks: game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk  
Success
redroid[r12] install ok=1
    codePath=/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==
    legacyNativeLibraryDir=/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/lib
    primaryCpuAbi=null
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/base.apk
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/split_config.ar.apk
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/split_config.de.apk
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/split_config.en.apk
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/split_config.es.apk
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/split_config.fr.apk
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/split_config.hi.apk
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/split_config.in.apk
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/split_config.it.apk
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/split_config.ja.apk
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/split_config.ko.apk
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/split_config.my.apk
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/split_config.pt.apk
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/split_config.ru.apk
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/split_config.th.apk
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/split_config.tr.apk
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/split_config.tvdpi.apk
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/split_config.vi.apk
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/split_config.zh.apk
package:/data/app/~~gH7f0vcDBHsa6OxgZS6OmQ==/com.supercell.brawlstars-_nLaFmAd-MlT8TzD6TUTNg==/split_install_time_asset_pack.apk
==> launching game on redroid[r12]...
launcher component: com.supercell.brawlstars/.GameApp
==> run (<=120s): adb -s 127.0.0.1:5555 shell am start -W -n com.supercell.brawlstars/.GameApp
Starting: Intent { cmp=com.supercell.brawlstars/.GameApp }
Status: ok
LaunchState: UNKNOWN (0)
Activity: com.supercell.brawlstars/.GameApp
WaitTime: 104
Complete
fastpoll t=+2s pid=none fast_alive=0
fastpoll t=+4s pid=none fast_alive=0
fastpoll t=+6s pid=none fast_alive=0
fastpoll t=+8s pid=none fast_alive=0
fastpoll t=+10s pid=none fast_alive=0
==> redroid[r12] first-death evidence (tombstone/debug window):
12-31 10:10:17.231  1904  1904 D AndroidRuntime: Shutting down VM
12-31 10:10:17.232  1904  1904 E AndroidRuntime: FATAL EXCEPTION: main
12-31 10:10:17.232  1904  1904 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 1904
12-31 10:10:17.232  1904  1904 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: library "libsupercell_brawlstars.so" not found
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1656)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at tlb.A.a(Unknown Source:2)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at tlb.A.b(Unknown Source:3)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at tlb.A.a(Unknown Source:29)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at tlb.A.d(Unknown Source:10)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at tlb.A.<clinit>(Unknown Source:2)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at tlb.A.d(Unknown Source:0)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:262)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:975)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1062)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1310)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3011)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3003)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.ActivityThread.handleBindApplication(ActivityThread.java:6626)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.ActivityThread.access$1500(ActivityThread.java:247)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.ActivityThread$H.handleMessage(ActivityThread.java:2057)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.os.Handler.dispatchMessage(Handler.java:106)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.os.Looper.loopOnce(Looper.java:201)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.os.Looper.loop(Looper.java:288)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.ActivityThread.main(ActivityThread.java:7842)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at java.lang.reflect.Method.invoke(Native Method)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:548)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:1003)
12-31 10:10:17.232   390   909 I am_crash: [1904,0,com.supercell.brawlstars,954842180,java.lang.UnsatisfiedLinkError,dlopen failed: library "libsupercell_brawlstars.so" not found,Runtime.java,1077]
observe[redroid] t=+10s pid=none alive_polls=0 first_pid=none same_pid_polls=0
observe[redroid] t=+20s pid=none alive_polls=0 first_pid=none same_pid_polls=0
observe[redroid] t=+30s pid=none alive_polls=0 first_pid=none same_pid_polls=0
observe[redroid] t=+40s pid=none alive_polls=0 first_pid=none same_pid_polls=0
observe[redroid] t=+50s pid=none alive_polls=0 first_pid=none same_pid_polls=0
observe[redroid] t=+60s pid=none alive_polls=0 first_pid=none same_pid_polls=0
12-31 10:09:47.475   390   390 I dvm_lock_sample: [system_server,0,main,171,ActivityManagerService.java,13578,int com.android.server.am.ActivityManagerService.broadcastIntentWithFeature(android.app.IApplicationThread, java.lang.String, android.content.Intent, java.lang.String, android.content.IIntentReceiver, int, java.lang.String, android.os.Bundle, java.lang.String[], java.lang.String[], int, android.os.Bundle, boolean, boolean, int),-,11992,int com.android.server.am.ActivityManagerService.bindIsolatedService(android.app.IApplicationThread, android.os.IBinder, android.content.Intent, java.lang.String, android.app.IServiceConnection, int, java.lang.String, java.lang.String, int),34]
12-31 10:09:47.475   390   415 I dvm_lock_sample: [system_server,1,android.display,169,ActivityManagerService.java,15895,void com.android.server.am.ActivityManagerService$LocalService.updateOomLevelsForDisplay(int),-,11992,int com.android.server.am.ActivityManagerService.bindIsolatedService(android.app.IApplicationThread, android.os.IBinder, android.content.Intent, java.lang.String, android.app.IServiceConnection, int, java.lang.String, java.lang.String, int),33]
12-31 10:09:47.648   390   409 I dvm_lock_sample: [system_server,1,Binder:390_1,21,ActivityManagerService.java,4642,void com.android.server.am.ActivityManagerService.attachApplication(android.app.IApplicationThread, long),-,4648,void com.android.server.am.ActivityManagerService.attachApplication(android.app.IApplicationThread, long),4]
12-31 10:10:16.954   390   390 I notification_cancel_all: [1000,390,com.supercell.brawlstars,0,0,0,5,NULL]
12-31 10:10:17.132   390  1274 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-31 10:10:17.141   390  1274 I wm_create_activity: [0,42323474,11,com.supercell.brawlstars/.GameApp,NULL,NULL,NULL,268435456]
12-31 10:10:17.143   555   624 D StartingSurfaceDrawer: addSplashScreen com.supercell.brawlstars theme=7f120256 task=11 suggestType=3
12-31 10:10:17.158   390   422 I am_proc_start: [0,1904,10070,com.supercell.brawlstars,pre-top-activity,{com.supercell.brawlstars/com.supercell.brawlstars.GameApp}]
12-31 10:10:17.158   390   422 I ActivityManager: Start proc 1904:com.supercell.brawlstars/u0a70 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:10:17.168   390   667 I am_proc_bound: [0,1904,com.supercell.brawlstars]
12-31 10:10:17.169   390   667 I wm_restart_activity: [0,42323474,11,com.supercell.brawlstars/.GameApp]
12-31 10:10:17.169   390   667 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:10:17.231  1904  1904 D AndroidRuntime: Shutting down VM
12-31 10:10:17.232  1904  1904 E AndroidRuntime: FATAL EXCEPTION: main
12-31 10:10:17.232  1904  1904 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 1904
12-31 10:10:17.232  1904  1904 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: library "libsupercell_brawlstars.so" not found
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1656)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at tlb.A.a(Unknown Source:2)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at tlb.A.b(Unknown Source:3)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at tlb.A.a(Unknown Source:29)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at tlb.A.d(Unknown Source:10)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at tlb.A.<clinit>(Unknown Source:2)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at tlb.A.d(Unknown Source:0)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:262)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:975)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1062)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1310)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3011)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3003)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.ActivityThread.handleBindApplication(ActivityThread.java:6626)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.ActivityThread.access$1500(ActivityThread.java:247)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.ActivityThread$H.handleMessage(ActivityThread.java:2057)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.os.Handler.dispatchMessage(Handler.java:106)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.os.Looper.loopOnce(Looper.java:201)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.os.Looper.loop(Looper.java:288)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at android.app.ActivityThread.main(ActivityThread.java:7842)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at java.lang.reflect.Method.invoke(Native Method)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:548)
12-31 10:10:17.232  1904  1904 E AndroidRuntime: 	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:1003)
12-31 10:10:17.232   390   909 I am_crash: [1904,0,com.supercell.brawlstars,954842180,java.lang.UnsatisfiedLinkError,dlopen failed: library "libsupercell_brawlstars.so" not found,Runtime.java,1077]
12-31 10:10:17.233   390   909 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-31 10:10:17.233   390   909 I wm_finish_activity: [0,42323474,11,com.supercell.brawlstars/.GameApp,force-crash]
12-31 10:10:17.234   390   909 I wm_pause_activity: [0,42323474,com.supercell.brawlstars/.GameApp,userLeaving=false,finish]
12-31 10:10:17.235  1904  1904 I Process : Sending signal. PID: 1904 SIG: 9
12-31 10:10:17.235   390   415 I sysui_multi_action: [757,1144,758,7,806,com.supercell.brawlstars,871,com.supercell.brawlstars.GameApp]
12-31 10:10:17.242   390  1274 I ActivityManager: Process com.supercell.brawlstars (pid 1904) has died: fg  TOP 
12-31 10:10:17.242   390  1274 I am_proc_died: [0,1904,com.supercell.brawlstars,0,2]
12-31 10:10:17.242   119   119 I Zygote  : Process 1904 exited due to signal 9 (Killed)
12-31 10:10:17.478   390   416 W InputManager-JNI: Input channel object 'cc4aa0c Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-31 10:10:17.511   390   416 I wm_task_removed: [11,removeChild:removeChild last r=ActivityRecord{285ce12 u0 com.supercell.brawlstars/.GameApp t-1 f}} in t=Task{5fd91d3 #11 type=standard A=10070:com.supercell.brawlstars U=0 visible=false mode=fullscreen translucent=true sz=0}]
12-31 10:10:17.645    89    89 I sf_frame_dur: [Splash Screen com.supercell.brawlstars#0,1,2,0,0,0,0,0]
12-31 10:10:17.734   390   415 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{285ce12 u0 com.supercell.brawlstars/.GameApp t-1 f}}
screenshot: game-test-artifacts/redroid-r12.png
redroid[r12] alive=0 qoG=1 fast_alive=0
redroid r12 verdict: CRASHED_EARLY alive=0 qoG=1 fast=0 img=redroid/redroid:12.0.0_64only-latest fast_alive=0
==> --- redroid attempt image=redroid/redroid:13.0.0_64only-latest label=r13 ---
==> run (<=900s): docker pull redroid/redroid:13.0.0_64only-latest
13.0.0_64only-latest: Pulling from redroid/redroid
2824b019a4a8: Pulling fs layer
2824b019a4a8: Download complete
2824b019a4a8: Pull complete
Digest: sha256:5a42a569ee1d7c71796c0385e906cbaa4c3e0a162a56d9f26b29bdb1befac13b
Status: Downloaded newer image for redroid/redroid:13.0.0_64only-latest
docker.io/redroid/redroid:13.0.0_64only-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data-r13:/data redroid/redroid:13.0.0_64only-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
e913a04172e07f66b8b8d557c0b296b742a28264eeb1c3f52c8bba5b3bb1d735
already connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid[r13] boot_completed=1 after 50s
==> redroid[r13] props (detection evidence):
prop ro.kernel.qemu=
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,arm64-v8a
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.dalvik.vm.isa.arm64=x86_64
prop ro.build.fingerprint=redroid/redroid_x86_64_only/redroid_x86_64_only:13/TQ3A.230805.001.S1/eng.frank.20240527.135352:userdebug/test-keys
prop ro.product.model=redroid13_x86_64_only
uname_m=x86_64
==> run (<=120s): python3 -c import zipfile,sys
for a in sys.argv[1:]:
    try:
        hits=[n for n in zipfile.ZipFile(a).namelist() if n.endswith('libsupercell_brawlstars.so')]
        print('libscan', a, hits)
    except Exception as e:
        print('libscan', a, 'ERR', e) game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
libscan game-apks-unpacked/com.supercell.brawlstars.apk []
libscan game-apks-unpacked/config.ar.apk []
libscan game-apks-unpacked/config.armeabi_v7a.apk ['lib/armeabi-v7a/libsupercell_brawlstars.so']
libscan game-apks-unpacked/config.de.apk []
libscan game-apks-unpacked/config.en.apk []
libscan game-apks-unpacked/config.es.apk []
libscan game-apks-unpacked/config.fr.apk []
libscan game-apks-unpacked/config.hi.apk []
libscan game-apks-unpacked/config.in.apk []
libscan game-apks-unpacked/config.it.apk []
libscan game-apks-unpacked/config.ja.apk []
libscan game-apks-unpacked/config.ko.apk []
libscan game-apks-unpacked/config.my.apk []
libscan game-apks-unpacked/config.pt.apk []
libscan game-apks-unpacked/config.ru.apk []
libscan game-apks-unpacked/config.th.apk []
libscan game-apks-unpacked/config.tr.apk []
libscan game-apks-unpacked/config.tvdpi.apk []
libscan game-apks-unpacked/config.vi.apk []
libscan game-apks-unpacked/config.zh.apk []
libscan game-apks-unpacked/install_time_asset_pack.apk []
install full-minus-abi apks: game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk  
adb: failed to finalize session
Failure [INSTALL_FAILED_MISSING_SPLIT: Missing split for com.supercell.brawlstars]
retry install filtered (no asset pack): game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk  
adb: failed to finalize session
Failure [INSTALL_FAILED_MISSING_SPLIT: Missing split for com.supercell.brawlstars]
redroid[r13] install ok=0
redroid r13 verdict: ENV_BLOCKED install redroid/redroid:13.0.0_64only-latest fast_alive=0
==> --- redroid attempt image=redroid/redroid:13.0.0-latest label=r13std ---
==> run (<=900s): docker pull redroid/redroid:13.0.0-latest
13.0.0-latest: Pulling from redroid/redroid
934d98bf3e54: Pulling fs layer
934d98bf3e54: Download complete
934d98bf3e54: Pull complete
Digest: sha256:41e5f0c1ff27a4a474c474e5595168cedf6c40fc5dd102c5617f48c80f511e9e
Status: Downloaded newer image for redroid/redroid:13.0.0-latest
docker.io/redroid/redroid:13.0.0-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data-r13std:/data redroid/redroid:13.0.0-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
c7d0e348a4064402f493ce826a5c6d7207c539d5e087d19cb1702e1b3ecbf395
already connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid[r13std] boot_completed=1 after 50s
==> redroid[r13std] props (detection evidence):
prop ro.kernel.qemu=
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,arm64-v8a,x86,armeabi-v7a,armeabi
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.dalvik.vm.isa.arm64=x86_64
prop ro.build.fingerprint=redroid/redroid_x86_64/redroid_x86_64:13/TQ3A.230805.001.S1/eng.frank.20240527.133549:userdebug/test-keys
prop ro.product.model=redroid13_x86_64
uname_m=x86_64
==> run (<=120s): python3 -c import zipfile,sys
for a in sys.argv[1:]:
    try:
        hits=[n for n in zipfile.ZipFile(a).namelist() if n.endswith('libsupercell_brawlstars.so')]
        print('libscan', a, hits)
    except Exception as e:
        print('libscan', a, 'ERR', e) game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
libscan game-apks-unpacked/com.supercell.brawlstars.apk []
libscan game-apks-unpacked/config.ar.apk []
libscan game-apks-unpacked/config.armeabi_v7a.apk ['lib/armeabi-v7a/libsupercell_brawlstars.so']
libscan game-apks-unpacked/config.de.apk []
libscan game-apks-unpacked/config.en.apk []
libscan game-apks-unpacked/config.es.apk []
libscan game-apks-unpacked/config.fr.apk []
libscan game-apks-unpacked/config.hi.apk []
libscan game-apks-unpacked/config.in.apk []
libscan game-apks-unpacked/config.it.apk []
libscan game-apks-unpacked/config.ja.apk []
libscan game-apks-unpacked/config.ko.apk []
libscan game-apks-unpacked/config.my.apk []
libscan game-apks-unpacked/config.pt.apk []
libscan game-apks-unpacked/config.ru.apk []
libscan game-apks-unpacked/config.th.apk []
libscan game-apks-unpacked/config.tr.apk []
libscan game-apks-unpacked/config.tvdpi.apk []
libscan game-apks-unpacked/config.vi.apk []
libscan game-apks-unpacked/config.zh.apk []
libscan game-apks-unpacked/install_time_asset_pack.apk []
install FULL apks (incl. armeabi-v7a split): game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk 
Success
redroid[r13std] install ok=1
    codePath=/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==
    legacyNativeLibraryDir=/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/lib
    primaryCpuAbi=armeabi-v7a
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/base.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.ar.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.armeabi_v7a.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.de.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.en.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.es.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.fr.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.hi.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.in.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.it.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.ja.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.ko.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.my.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.pt.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.ru.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.th.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.tr.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.tvdpi.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.vi.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.zh.apk
package:/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_install_time_asset_pack.apk
==> launching game on redroid[r13std]...
launcher component: com.supercell.brawlstars/.GameApp
==> run (<=120s): adb -s 127.0.0.1:5555 shell am start -W -n com.supercell.brawlstars/.GameApp
Starting: Intent { cmp=com.supercell.brawlstars/.GameApp }
Status: ok
LaunchState: UNKNOWN (0)
Activity: com.supercell.brawlstars/.GameApp
WaitTime: 82
Complete
fastpoll t=+2s pid=none fast_alive=0
fastpoll t=+4s pid=none fast_alive=0
fastpoll t=+6s pid=none fast_alive=0
fastpoll t=+8s pid=none fast_alive=0
fastpoll t=+10s pid=none fast_alive=0
==> redroid[r13std] first-death evidence (tombstone/debug window):
12-31 10:12:41.472   240   315 I dropbox_file_copy: [/data/tombstones/tombstone_00,98304,SYSTEM_TOMBSTONE]
12-31 10:12:42.011   240  1160 I am_crash: [240,0,com.android.bluetooth,550026821,Native crash,Aborted,unknown,0]
12-31 10:12:42.035   240   315 I dropbox_file_copy: [/data/tombstones/tombstone_01,98304,SYSTEM_TOMBSTONE]
12-31 10:12:45.317   240   315 I dropbox_file_copy: [/data/tombstones/tombstone_02,98304,SYSTEM_TOMBSTONE]
12-31 10:12:45.920   240  1907 I am_crash: [240,0,com.android.bluetooth,550026821,Native crash,Aborted,unknown,0]
12-31 10:12:49.423   240  1984 I am_crash: [240,0,com.android.bluetooth,550026821,Native crash,Aborted,unknown,0]
12-31 10:12:53.164   240  2078 I am_crash: [240,0,com.android.bluetooth,550026821,Native crash,Aborted,unknown,0]
12-31 10:12:58.546   240  2254 I am_crash: [240,0,com.android.bluetooth,550026821,Native crash,Aborted,unknown,0]
12-31 10:13:03.375   240  2329 I am_crash: [240,0,com.android.bluetooth,550026821,Native crash,Aborted,unknown,0]
12-31 10:13:06.877  2390  2390 D AndroidRuntime: Shutting down VM
12-31 10:13:06.877  2390  2390 E AndroidRuntime: FATAL EXCEPTION: main
12-31 10:13:06.877  2390  2390 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 2390
12-31 10:13:06.877  2390  2390 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: "/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/lib/arm/libsupercell_brawlstars.so" is for EM_ARM (40) instead of EM_386 (3)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1661)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at tlb.A.a(Unknown Source:2)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at tlb.A.b(Unknown Source:3)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at tlb.A.a(Unknown Source:29)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at tlb.A.d(Unknown Source:10)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at tlb.A.<clinit>(Unknown Source:2)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at tlb.A.d(Unknown Source:0)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:273)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:1039)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1126)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1374)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3090)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3082)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.ActivityThread.handleBindApplication(ActivityThread.java:6696)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.ActivityThread.-$$Nest$mhandleBindApplication(Unknown Source:0)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.ActivityThread$H.handleMessage(ActivityThread.java:2132)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.os.Handler.dispatchMessage(Handler.java:106)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.os.Looper.loopOnce(Looper.java:201)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.os.Looper.loop(Looper.java:288)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.ActivityThread.main(ActivityThread.java:7918)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at java.lang.reflect.Method.invoke(Native Method)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:548)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:936)
12-31 10:13:06.878   240   254 I am_crash: [2390,0,com.supercell.brawlstars,954842180,java.lang.UnsatisfiedLinkError,dlopen failed: "/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/lib/arm/libsupercell_brawlstars.so" is for EM_ARM (40) instead of EM_386 (3),Runtime.java,1077]
observe[redroid] t=+10s pid=none alive_polls=0 first_pid=none same_pid_polls=0
observe[redroid] t=+20s pid=none alive_polls=0 first_pid=none same_pid_polls=0
observe[redroid] t=+30s pid=none alive_polls=0 first_pid=none same_pid_polls=0
observe[redroid] t=+40s pid=none alive_polls=0 first_pid=none same_pid_polls=0
observe[redroid] t=+50s pid=none alive_polls=0 first_pid=none same_pid_polls=0
observe[redroid] t=+60s pid=none alive_polls=0 first_pid=none same_pid_polls=0
12-31 10:12:41.240   240   268 I am_wtf  : [0,240,system_server,-1,ActivityManager,Sending non-protected broadcast com.android.systemui.STARTED from system 551:com.android.systemui/u0a62 pkg com.android.systemui]
12-31 10:13:06.556   240   240 I notification_cancel_all: [1000,240,com.supercell.brawlstars,0,0,0,5,NULL]
12-31 10:13:06.802   240   255 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-31 10:13:06.817   240   255 I wm_create_activity: [0,9100268,8,com.supercell.brawlstars/.GameApp,NULL,NULL,NULL,268435456]
12-31 10:13:06.840   240   269 I am_proc_start: [0,2390,10077,com.supercell.brawlstars,next-top-activity,{com.supercell.brawlstars/com.supercell.brawlstars.GameApp}]
12-31 10:13:06.840   240   269 I ActivityManager: Start proc 2390:com.supercell.brawlstars/u0a77 for next-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:13:06.840   240  2257 D CoreBackPreview: Window{352bc84 u0 Splash Screen com.supercell.brawlstars}: Setting back callback OnBackInvokedCallbackInfo{mCallback=android.window.IOnBackInvokedCallback$Stub$Proxy@5bddd8f, mPriority=0}
12-31 10:13:06.853   240  2257 I am_proc_bound: [0,2390,com.supercell.brawlstars]
12-31 10:13:06.856   240  2257 I wm_restart_activity: [0,9100268,8,com.supercell.brawlstars/.GameApp]
12-31 10:13:06.856   240  2257 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked - onActivityStateChanged]
12-31 10:13:06.863  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.ar.dm': No such file or directory
12-31 10:13:06.863  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.ar.dm': No such file or directory
12-31 10:13:06.863  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.armeabi_v7a.dm': No such file or directory
12-31 10:13:06.863  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.armeabi_v7a.dm': No such file or directory
12-31 10:13:06.863  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.de.dm': No such file or directory
12-31 10:13:06.863  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.de.dm': No such file or directory
12-31 10:13:06.863  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.en.dm': No such file or directory
12-31 10:13:06.864  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.en.dm': No such file or directory
12-31 10:13:06.864  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.es.dm': No such file or directory
12-31 10:13:06.864  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.es.dm': No such file or directory
12-31 10:13:06.864  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.fr.dm': No such file or directory
12-31 10:13:06.864  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.fr.dm': No such file or directory
12-31 10:13:06.864  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.hi.dm': No such file or directory
12-31 10:13:06.864  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.hi.dm': No such file or directory
12-31 10:13:06.864  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.in.dm': No such file or directory
12-31 10:13:06.864  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.in.dm': No such file or directory
12-31 10:13:06.864  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.it.dm': No such file or directory
12-31 10:13:06.864  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.it.dm': No such file or directory
12-31 10:13:06.864  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.ja.dm': No such file or directory
12-31 10:13:06.864  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.ja.dm': No such file or directory
12-31 10:13:06.865  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.ko.dm': No such file or directory
12-31 10:13:06.865  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.ko.dm': No such file or directory
12-31 10:13:06.865  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.my.dm': No such file or directory
12-31 10:13:06.865  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.my.dm': No such file or directory
12-31 10:13:06.865  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.pt.dm': No such file or directory
12-31 10:13:06.865  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.pt.dm': No such file or directory
12-31 10:13:06.865  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.ru.dm': No such file or directory
12-31 10:13:06.865  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.ru.dm': No such file or directory
12-31 10:13:06.865  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.th.dm': No such file or directory
12-31 10:13:06.865  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.th.dm': No such file or directory
12-31 10:13:06.865  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.tr.dm': No such file or directory
12-31 10:13:06.865  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.tr.dm': No such file or directory
12-31 10:13:06.866  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.tvdpi.dm': No such file or directory
12-31 10:13:06.866  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.tvdpi.dm': No such file or directory
12-31 10:13:06.866  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.vi.dm': No such file or directory
12-31 10:13:06.866  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.vi.dm': No such file or directory
12-31 10:13:06.866  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.zh.dm': No such file or directory
12-31 10:13:06.866  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_config.zh.dm': No such file or directory
12-31 10:13:06.866  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_install_time_asset_pack.dm': No such file or directory
12-31 10:13:06.866  2390  2390 W ziparchive: Unable to open '/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/split_install_time_asset_pack.dm': No such file or directory
12-31 10:13:06.877  2390  2390 D AndroidRuntime: Shutting down VM
12-31 10:13:06.877  2390  2390 E AndroidRuntime: FATAL EXCEPTION: main
12-31 10:13:06.877  2390  2390 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 2390
12-31 10:13:06.877  2390  2390 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: "/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/lib/arm/libsupercell_brawlstars.so" is for EM_ARM (40) instead of EM_386 (3)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1661)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at tlb.A.a(Unknown Source:2)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at tlb.A.b(Unknown Source:3)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at tlb.A.a(Unknown Source:29)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at tlb.A.d(Unknown Source:10)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at tlb.A.<clinit>(Unknown Source:2)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at tlb.A.d(Unknown Source:0)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:273)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:1039)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1126)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1374)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3090)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3082)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.ActivityThread.handleBindApplication(ActivityThread.java:6696)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.ActivityThread.-$$Nest$mhandleBindApplication(Unknown Source:0)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.ActivityThread$H.handleMessage(ActivityThread.java:2132)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.os.Handler.dispatchMessage(Handler.java:106)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.os.Looper.loopOnce(Looper.java:201)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.os.Looper.loop(Looper.java:288)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at android.app.ActivityThread.main(ActivityThread.java:7918)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at java.lang.reflect.Method.invoke(Native Method)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:548)
12-31 10:13:06.877  2390  2390 E AndroidRuntime: 	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:936)
12-31 10:13:06.878   240   254 I am_crash: [2390,0,com.supercell.brawlstars,954842180,java.lang.UnsatisfiedLinkError,dlopen failed: "/data/app/~~lAhrjmof1HjKz2jqmPCaNw==/com.supercell.brawlstars-tuhA8XiT7We8qddnbr4Faw==/lib/arm/libsupercell_brawlstars.so" is for EM_ARM (40) instead of EM_386 (3),Runtime.java,1077]
12-31 10:13:06.880   240   254 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-31 10:13:06.881   240   254 I wm_finish_activity: [0,9100268,8,com.supercell.brawlstars/.GameApp,force-crash]
12-31 10:13:06.881   240   254 I wm_pause_activity: [0,9100268,com.supercell.brawlstars/.GameApp,userLeaving=false,finish]
12-31 10:13:06.882   240   262 I sysui_multi_action: [757,1144,758,7,806,com.supercell.brawlstars,871,com.supercell.brawlstars.GameApp]
12-31 10:13:06.882  2390  2390 I Process : Sending signal. PID: 2390 SIG: 9
12-31 10:13:06.891   240   254 I ActivityManager: Process com.supercell.brawlstars (pid 2390) has died: fg  TOP 
12-31 10:13:06.891   240   254 I am_proc_died: [0,2390,com.supercell.brawlstars,0,2]
12-31 10:13:06.891   145   145 I Zygote  : Process 2390 exited due to signal 9 (Killed)
12-31 10:13:06.921   240   263 W InputManager-JNI: Input channel object '352bc84 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-31 10:13:06.922   240   263 I wm_task_removed: [8,removeChild:removeChild last r=ActivityRecord{8adbec u0 com.supercell.brawlstars/.GameApp} t-1 f}} in t=Task{b76603e #8 type=standard A=10077:com.supercell.brawlstars}]
12-31 10:13:07.381   240   262 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{8adbec u0 com.supercell.brawlstars/.GameApp} t-1 f}}
12-31 10:13:16.554   240   240 I ActivityManager: PendingStartActivityUids startActivity to updateOomAdj delay:9173ms, uid:10060
screenshot: game-test-artifacts/redroid-r13std.png
redroid[r13std] alive=0 qoG=1 fast_alive=0
redroid r13std verdict: CRASHED_EARLY alive=0 qoG=1 fast=0 img=redroid/redroid:13.0.0-latest fast_alive=0
==> --- redroid attempt image=redroid/redroid:12.0.0-latest label=r12std ---
==> run (<=900s): docker pull redroid/redroid:12.0.0-latest
12.0.0-latest: Pulling from redroid/redroid
0a61690c96e7: Pulling fs layer
0a61690c96e7: Verifying Checksum
0a61690c96e7: Download complete
0a61690c96e7: Pull complete
Digest: sha256:52332b2d74f337982d5ac281a8020ec297fb1ea05cbdcdaaa9c19a2065ae1adc
Status: Downloaded newer image for redroid/redroid:12.0.0-latest
docker.io/redroid/redroid:12.0.0-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data-r12std:/data redroid/redroid:12.0.0-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
5e45868931aa00045c7211417d65ed4f186e5cfac2ca64042e3b71d4e7ffd699
already connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid[r12std] boot_completed=1 after 50s
==> redroid[r12std] props (detection evidence):
prop ro.kernel.qemu=
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,arm64-v8a,x86,armeabi-v7a,armeabi
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.dalvik.vm.isa.arm64=x86_64
prop ro.build.fingerprint=redroid/redroid_x86_64/redroid_x86_64:12/SP1A.210812.016.C2/eng.frank.20240527.144937:userdebug/test-keys
prop ro.product.model=redroid12_x86_64
uname_m=x86_64
==> run (<=120s): python3 -c import zipfile,sys
for a in sys.argv[1:]:
    try:
        hits=[n for n in zipfile.ZipFile(a).namelist() if n.endswith('libsupercell_brawlstars.so')]
        print('libscan', a, hits)
    except Exception as e:
        print('libscan', a, 'ERR', e) game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
libscan game-apks-unpacked/com.supercell.brawlstars.apk []
libscan game-apks-unpacked/config.ar.apk []
libscan game-apks-unpacked/config.armeabi_v7a.apk ['lib/armeabi-v7a/libsupercell_brawlstars.so']
libscan game-apks-unpacked/config.de.apk []
libscan game-apks-unpacked/config.en.apk []
libscan game-apks-unpacked/config.es.apk []
libscan game-apks-unpacked/config.fr.apk []
libscan game-apks-unpacked/config.hi.apk []
libscan game-apks-unpacked/config.in.apk []
libscan game-apks-unpacked/config.it.apk []
libscan game-apks-unpacked/config.ja.apk []
libscan game-apks-unpacked/config.ko.apk []
libscan game-apks-unpacked/config.my.apk []
libscan game-apks-unpacked/config.pt.apk []
libscan game-apks-unpacked/config.ru.apk []
libscan game-apks-unpacked/config.th.apk []
libscan game-apks-unpacked/config.tr.apk []
libscan game-apks-unpacked/config.tvdpi.apk []
libscan game-apks-unpacked/config.vi.apk []
libscan game-apks-unpacked/config.zh.apk []
libscan game-apks-unpacked/install_time_asset_pack.apk []
install FULL apks (incl. armeabi-v7a split): game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk 
Success
redroid[r12std] install ok=1
    codePath=/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==
    legacyNativeLibraryDir=/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/lib
    primaryCpuAbi=armeabi-v7a
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/base.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_config.ar.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_config.armeabi_v7a.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_config.de.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_config.en.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_config.es.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_config.fr.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_config.hi.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_config.in.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_config.it.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_config.ja.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_config.ko.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_config.my.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_config.pt.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_config.ru.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_config.th.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_config.tr.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_config.tvdpi.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_config.vi.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_config.zh.apk
package:/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/split_install_time_asset_pack.apk
==> launching game on redroid[r12std]...
launcher component: com.supercell.brawlstars/.GameApp
==> run (<=120s): adb -s 127.0.0.1:5555 shell am start -W -n com.supercell.brawlstars/.GameApp
Starting: Intent { cmp=com.supercell.brawlstars/.GameApp }
Status: ok
LaunchState: UNKNOWN (0)
Activity: com.supercell.brawlstars/.GameApp
WaitTime: 66
Complete
fastpoll t=+2s pid=none fast_alive=0
fastpoll t=+4s pid=none fast_alive=0
fastpoll t=+6s pid=none fast_alive=0
fastpoll t=+8s pid=none fast_alive=0
fastpoll t=+10s pid=none fast_alive=0
==> redroid[r12std] first-death evidence (tombstone/debug window):
12-31 10:15:11.537  2026  2026 D AndroidRuntime: Shutting down VM
12-31 10:15:11.538  2026  2026 E AndroidRuntime: FATAL EXCEPTION: main
12-31 10:15:11.538  2026  2026 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 2026
12-31 10:15:11.538  2026  2026 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: "/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/lib/arm/libsupercell_brawlstars.so" is for EM_ARM (40) instead of EM_386 (3)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1656)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at tlb.A.a(Unknown Source:2)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at tlb.A.b(Unknown Source:3)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at tlb.A.a(Unknown Source:29)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at tlb.A.d(Unknown Source:10)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at tlb.A.<clinit>(Unknown Source:2)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at tlb.A.d(Unknown Source:0)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:262)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:975)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1062)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1310)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3011)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3003)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.ActivityThread.handleBindApplication(ActivityThread.java:6626)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.ActivityThread.access$1500(ActivityThread.java:247)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.ActivityThread$H.handleMessage(ActivityThread.java:2057)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.os.Handler.dispatchMessage(Handler.java:106)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.os.Looper.loopOnce(Looper.java:201)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.os.Looper.loop(Looper.java:288)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.ActivityThread.main(ActivityThread.java:7842)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at java.lang.reflect.Method.invoke(Native Method)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:548)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:1003)
12-31 10:15:11.538   382  1361 I am_crash: [2026,0,com.supercell.brawlstars,954842180,java.lang.UnsatisfiedLinkError,dlopen failed: "/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/lib/arm/libsupercell_brawlstars.so" is for EM_ARM (40) instead of EM_386 (3),Runtime.java,1077]
observe[redroid] t=+10s pid=none alive_polls=0 first_pid=none same_pid_polls=0
observe[redroid] t=+20s pid=none alive_polls=0 first_pid=none same_pid_polls=0
observe[redroid] t=+30s pid=none alive_polls=0 first_pid=none same_pid_polls=0
observe[redroid] t=+40s pid=none alive_polls=0 first_pid=none same_pid_polls=0
observe[redroid] t=+50s pid=none alive_polls=0 first_pid=none same_pid_polls=0
observe[redroid] t=+60s pid=none alive_polls=0 first_pid=none same_pid_polls=0
12-31 10:14:42.827   382   596 I dvm_lock_sample: [system_server,1,Binder:382_5,178,ActivityManagerService.java,12015,void com.android.server.am.ActivityManagerService.publishService(android.os.IBinder, android.content.Intent, android.os.IBinder),ContentProviderHelper.java,535,android.app.ContentProviderHolder com.android.server.am.ContentProviderHelper.getContentProviderImpl(android.app.IApplicationThread, java.lang.String, android.os.IBinder, int, java.lang.String, java.lang.String, boolean, int),35]
12-31 10:14:42.828   382   382 I dvm_lock_sample: [system_server,0,main,177,ActivityManagerService.java,13578,int com.android.server.am.ActivityManagerService.broadcastIntentWithFeature(android.app.IApplicationThread, java.lang.String, android.content.Intent, java.lang.String, android.content.IIntentReceiver, int, java.lang.String, android.os.Bundle, java.lang.String[], java.lang.String[], int, android.os.Bundle, boolean, boolean, int),,0,null,35]
12-31 10:14:42.829   382   497 I dvm_lock_sample: [system_server,1,StorageManagerService,174,ActivityManagerService.java,11991,int com.android.server.am.ActivityManagerService.bindIsolatedService(android.app.IApplicationThread, android.os.IBinder, android.content.Intent, java.lang.String, android.app.IServiceConnection, int, java.lang.String, java.lang.String, int),,0,null,34]
12-31 10:15:11.304   382   382 I notification_cancel_all: [1000,382,com.supercell.brawlstars,0,0,0,5,NULL]
12-31 10:15:11.476   382  1308 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-31 10:15:11.488   382  1308 I wm_create_activity: [0,13041665,11,com.supercell.brawlstars/.GameApp,NULL,NULL,NULL,268435456]
12-31 10:15:11.489   609   732 D StartingSurfaceDrawer: addSplashScreen com.supercell.brawlstars theme=7f120256 task=11 suggestType=3
12-31 10:15:11.499   382   448 I am_proc_start: [0,2026,10070,com.supercell.brawlstars,pre-top-activity,{com.supercell.brawlstars/com.supercell.brawlstars.GameApp}]
12-31 10:15:11.499   382   448 I ActivityManager: Start proc 2026:com.supercell.brawlstars/u0a70 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:15:11.516   382  1984 I am_proc_bound: [0,2026,com.supercell.brawlstars]
12-31 10:15:11.517   382  1984 I wm_restart_activity: [0,13041665,11,com.supercell.brawlstars/.GameApp]
12-31 10:15:11.517   382  1984 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:15:11.537  2026  2026 D AndroidRuntime: Shutting down VM
12-31 10:15:11.538  2026  2026 E AndroidRuntime: FATAL EXCEPTION: main
12-31 10:15:11.538  2026  2026 E AndroidRuntime: Process: com.supercell.brawlstars, PID: 2026
12-31 10:15:11.538  2026  2026 E AndroidRuntime: java.lang.UnsatisfiedLinkError: dlopen failed: "/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/lib/arm/libsupercell_brawlstars.so" is for EM_ARM (40) instead of EM_386 (3)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:1077)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at java.lang.Runtime.loadLibrary0(Runtime.java:998)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at java.lang.System.loadLibrary(System.java:1656)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at tlb.A.a(Unknown Source:2)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at tlb.A.b(Unknown Source:3)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at tlb.A.a(Unknown Source:29)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at tlb.A.d(Unknown Source:10)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at tlb.A.<clinit>(Unknown Source:2)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at tlb.A.d(Unknown Source:0)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at androidx.core.app.CoreComponentFactory.<clinit>(Unknown Source:0)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at java.lang.Class.newInstance(Native Method)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.LoadedApk.createAppFactory(LoadedApk.java:262)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.LoadedApk.createOrUpdateClassLoaderLocked(LoadedApk.java:975)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.LoadedApk.getClassLoader(LoadedApk.java:1062)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.LoadedApk.getResources(LoadedApk.java:1310)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3011)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.ContextImpl.createAppContext(ContextImpl.java:3003)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.ActivityThread.handleBindApplication(ActivityThread.java:6626)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.ActivityThread.access$1500(ActivityThread.java:247)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.ActivityThread$H.handleMessage(ActivityThread.java:2057)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.os.Handler.dispatchMessage(Handler.java:106)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.os.Looper.loopOnce(Looper.java:201)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.os.Looper.loop(Looper.java:288)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at android.app.ActivityThread.main(ActivityThread.java:7842)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at java.lang.reflect.Method.invoke(Native Method)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:548)
12-31 10:15:11.538  2026  2026 E AndroidRuntime: 	at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:1003)
12-31 10:15:11.538   382  1361 I am_crash: [2026,0,com.supercell.brawlstars,954842180,java.lang.UnsatisfiedLinkError,dlopen failed: "/data/app/~~tOwqZOGt3BNn0IWKHNYw1A==/com.supercell.brawlstars-6Ra9HsvnpAQPDP4ZAUHozg==/lib/arm/libsupercell_brawlstars.so" is for EM_ARM (40) instead of EM_386 (3),Runtime.java,1077]
12-31 10:15:11.539   382  1361 W ActivityTaskManager:   Force finishing activity com.supercell.brawlstars/.GameApp
12-31 10:15:11.539   382  1361 I wm_finish_activity: [0,13041665,11,com.supercell.brawlstars/.GameApp,force-crash]
12-31 10:15:11.540   382  1361 I wm_pause_activity: [0,13041665,com.supercell.brawlstars/.GameApp,userLeaving=false,finish]
12-31 10:15:11.541   382   441 I sysui_multi_action: [757,1144,758,7,806,com.supercell.brawlstars,871,com.supercell.brawlstars.GameApp]
12-31 10:15:11.542  2026  2026 I Process : Sending signal. PID: 2026 SIG: 9
12-31 10:15:11.551   382  1361 I ActivityManager: Process com.supercell.brawlstars (pid 2026) has died: fg  TOP 
12-31 10:15:11.551   382  1361 I am_proc_died: [0,2026,com.supercell.brawlstars,0,2]
12-31 10:15:11.552   130   130 I Zygote  : Process 2026 exited due to signal 9 (Killed)
12-31 10:15:11.566   382   442 W InputManager-JNI: Input channel object 'fa2ae39 Splash Screen com.supercell.brawlstars (client)' was disposed without first being removed with the input manager!
12-31 10:15:11.568   382   442 I wm_task_removed: [11,removeChild:removeChild last r=ActivityRecord{c70001 u0 com.supercell.brawlstars/.GameApp t-1 f}} in t=Task{18178e2 #11 type=standard A=10070:com.supercell.brawlstars U=0 visible=false mode=fullscreen translucent=true sz=0}]
12-31 10:15:12.040   382   441 W ActivityTaskManager: Activity top resumed state loss timeout for ActivityRecord{c70001 u0 com.supercell.brawlstars/.GameApp t-1 f}}
12-31 10:15:26.356   382  1308 I ActivityManager: Killing 1655:com.android.dynsystem:dynsystem/1000 (adj 975): empty #17
12-31 10:15:26.362   123   123 I Zygote  : Process 1655 exited due to signal 9 (Killed)
screenshot: game-test-artifacts/redroid-r12std.png
redroid[r12std] alive=0 qoG=1 fast_alive=0
redroid r12std verdict: CRASHED_EARLY alive=0 qoG=1 fast=0 img=redroid/redroid:12.0.0-latest fast_alive=0
==> --- redroid attempt image=redroid/redroid:11.0.0-latest label=r11std ---
==> run (<=900s): docker pull redroid/redroid:11.0.0-latest
11.0.0-latest: Pulling from redroid/redroid
86659c33c84d: Pulling fs layer
86659c33c84d: Verifying Checksum
86659c33c84d: Download complete
86659c33c84d: Pull complete
Digest: sha256:60b0810684be4578733a847be3314c50b70f73bc92405b5a627ebe9b633ebb5e
Status: Downloaded newer image for redroid/redroid:11.0.0-latest
docker.io/redroid/redroid:11.0.0-latest
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data-r11std:/data redroid/redroid:11.0.0-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
a37e13afd98efc3f292218501d3dbf08e83a98ef15312a253b4333401985caba
already connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
redroid[r11std] boot_completed=1 after 50s
==> redroid[r11std] props (detection evidence):
prop ro.kernel.qemu=1
prop ro.boot.qemu=
prop ro.hardware=redroid
prop ro.product.cpu.abilist=x86_64,x86,arm64-v8a,armeabi-v7a,armeabi
prop ro.dalvik.vm.native.bridge=libnb.so
prop ro.dalvik.vm.isa.arm64=x86_64
prop ro.build.fingerprint=redroid/redroid_x86_64/redroid_x86_64:11/RD2A.211001.002/eng.frank.20240527.144006:userdebug/test-keys
prop ro.product.model=redroid11_x86_64
uname_m=x86_64
==> run (<=120s): python3 -c import zipfile,sys
for a in sys.argv[1:]:
    try:
        hits=[n for n in zipfile.ZipFile(a).namelist() if n.endswith('libsupercell_brawlstars.so')]
        print('libscan', a, hits)
    except Exception as e:
        print('libscan', a, 'ERR', e) game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
libscan game-apks-unpacked/com.supercell.brawlstars.apk []
libscan game-apks-unpacked/config.ar.apk []
libscan game-apks-unpacked/config.armeabi_v7a.apk ['lib/armeabi-v7a/libsupercell_brawlstars.so']
libscan game-apks-unpacked/config.de.apk []
libscan game-apks-unpacked/config.en.apk []
libscan game-apks-unpacked/config.es.apk []
libscan game-apks-unpacked/config.fr.apk []
libscan game-apks-unpacked/config.hi.apk []
libscan game-apks-unpacked/config.in.apk []
libscan game-apks-unpacked/config.it.apk []
libscan game-apks-unpacked/config.ja.apk []
libscan game-apks-unpacked/config.ko.apk []
libscan game-apks-unpacked/config.my.apk []
libscan game-apks-unpacked/config.pt.apk []
libscan game-apks-unpacked/config.ru.apk []
libscan game-apks-unpacked/config.th.apk []
libscan game-apks-unpacked/config.tr.apk []
libscan game-apks-unpacked/config.tvdpi.apk []
libscan game-apks-unpacked/config.vi.apk []
libscan game-apks-unpacked/config.zh.apk []
libscan game-apks-unpacked/install_time_asset_pack.apk []
install FULL apks (incl. armeabi-v7a split): game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk 
Success
redroid[r11std] install ok=1
    codePath=/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==
    legacyNativeLibraryDir=/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/lib
    primaryCpuAbi=armeabi-v7a
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/base.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_config.ar.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_config.armeabi_v7a.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_config.de.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_config.en.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_config.es.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_config.fr.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_config.hi.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_config.in.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_config.it.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_config.ja.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_config.ko.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_config.my.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_config.pt.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_config.ru.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_config.th.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_config.tr.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_config.tvdpi.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_config.vi.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_config.zh.apk
package:/data/app/~~I9JM2I9CrcRw7ta81d1kIg==/com.supercell.brawlstars-XfxIXTIFdJJgXgEfdDZ38A==/split_install_time_asset_pack.apk
==> launching game on redroid[r11std]...
launcher component: com.supercell.brawlstars/.GameApp
==> run (<=120s): adb -s 127.0.0.1:5555 shell am start -W -n com.supercell.brawlstars/.GameApp
Starting: Intent { cmp=com.supercell.brawlstars/.GameApp }
fastpoll t=+2s pid=8588 fast_alive=1
fastpoll t=+4s pid=8715 fast_alive=2
fastpoll t=+6s pid=8818 fast_alive=3
fastpoll t=+8s pid=none fast_alive=3
fastpoll t=+10s pid=9046 fast_alive=4
==> redroid[r11std] first-death evidence (tombstone/debug window):
observe[redroid] t=+10s pid=9774 alive_polls=1 first_pid=9774 same_pid_polls=1
observe[redroid] t=+20s pid=10323 alive_polls=2 first_pid=9774 same_pid_polls=1
observe[redroid] t=+30s pid=10871 alive_polls=3 first_pid=9774 same_pid_polls=1
observe[redroid] t=+40s pid=11421 alive_polls=4 first_pid=9774 same_pid_polls=1
observe[redroid] t=+50s pid=11973 alive_polls=5 first_pid=9774 same_pid_polls=1
observe[redroid] t=+60s pid=12519 alive_polls=6 first_pid=9774 same_pid_polls=1
12-31 10:16:50.971   271   312 I chatty  : uid=1000(system) ActivityManager expire 38 lines
12-31 10:16:52.541   271   311 I dvm_lock_sample: [system_server,1,ActivityManager,178,BroadcastQueue.java,949,void com.android.server.am.BroadcastQueue.processNextBroadcast(boolean),ActivityManagerService.java,15181,int com.android.server.am.ActivityManagerService.bindIsolatedService(android.app.IApplicationThread, android.os.IBinder, android.content.Intent, java.lang.String, android.app.IServiceConnection, int, java.lang.String, java.lang.String, int),35]
12-31 10:16:52.557   271   310 I dvm_lock_sample: [system_server,0,android.bg,186,ActivityManagerService.java,2002,void com.android.server.am.ActivityManagerService$5.handleMessage(android.os.Message),-,15181,int com.android.server.am.ActivityManagerService.bindIsolatedService(android.app.IApplicationThread, android.os.IBinder, android.content.Intent, java.lang.String, android.app.IServiceConnection, int, java.lang.String, java.lang.String, int),37]
12-31 10:16:56.062   271   311 I am_wtf  : [0,271,system_server,-1,ActivityManager,Sending non-protected broadcast com.android.systemui.demo from system 453:com.android.systemui/u0a109 pkg com.android.systemui]
12-31 10:16:56.064   271   311 I am_wtf  : [0,271,system_server,-1,ActivityManager,Sending non-protected broadcast com.android.systemui.demo from system 453:com.android.systemui/u0a109 pkg com.android.systemui]
12-31 10:17:18.229   271   312 I chatty  : uid=1000(system) ActivityManager expire 23 lines
12-31 10:17:18.230   271   271 I notification_cancel_all: [1000,271,com.supercell.brawlstars,0,0,0,5,NULL]
12-31 10:17:18.379   271   299 I ActivityTaskManager: START u0 {flg=0x10000000 cmp=com.supercell.brawlstars/.GameApp} from uid 2000
12-31 10:17:18.386   271   299 I wm_create_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp,NULL,NULL,NULL,268435456]
12-31 10:17:18.399   271   312 I ActivityManager: Start proc 1942:com.supercell.brawlstars/u0a116 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:18.576   271   569 I am_proc_bound: [0,1942,com.supercell.brawlstars]
12-31 10:17:18.577   271   569 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:18.578   271   569 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:18.869   271   574 I ActivityManager: Process com.supercell.brawlstars (pid 1942) has died: fg  TOP 
12-31 10:17:18.869   271   574 I am_proc_died: [0,1942,com.supercell.brawlstars,0,2]
12-31 10:17:18.881   271   312 I ActivityManager: Start proc 1969:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:19.073   271   563 I am_proc_bound: [0,1969,com.supercell.brawlstars]
12-31 10:17:19.074   271   563 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:19.074   271   563 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:19.356   271   574 I ActivityManager: Process com.supercell.brawlstars (pid 1969) has died: fg  TOP 
12-31 10:17:19.356   271   574 I am_proc_died: [0,1969,com.supercell.brawlstars,0,2]
12-31 10:17:19.363   271   312 I ActivityManager: Start proc 1999:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:19.533   271   563 I am_proc_bound: [0,1999,com.supercell.brawlstars]
12-31 10:17:19.534   271   563 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:19.534   271   563 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:19.815   271   574 I ActivityManager: Process com.supercell.brawlstars (pid 1999) has died: fg  TOP 
12-31 10:17:19.815   271   574 I am_proc_died: [0,1999,com.supercell.brawlstars,0,2]
12-31 10:17:19.822   271   312 I ActivityManager: Start proc 2024:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:19.988   271   574 I am_proc_bound: [0,2024,com.supercell.brawlstars]
12-31 10:17:19.989   271   574 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:19.989   271   574 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:20.271   271  1665 I ActivityManager: Process com.supercell.brawlstars (pid 2024) has died: fg  TOP 
12-31 10:17:20.271   271  1665 I am_proc_died: [0,2024,com.supercell.brawlstars,0,2]
12-31 10:17:20.277   271   312 I ActivityManager: Start proc 2049:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:20.444   271  1665 I am_proc_bound: [0,2049,com.supercell.brawlstars]
12-31 10:17:20.445   271  1665 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:20.445   271  1665 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:20.725   271  1665 I ActivityManager: Process com.supercell.brawlstars (pid 2049) has died: fg  TOP 
12-31 10:17:20.725   271  1665 I am_proc_died: [0,2049,com.supercell.brawlstars,0,2]
12-31 10:17:20.731   271   312 I ActivityManager: Start proc 2074:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:20.904   271  1665 I am_proc_bound: [0,2074,com.supercell.brawlstars]
12-31 10:17:20.905   271  1665 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:20.905   271  1665 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:21.185   271   574 I ActivityManager: Process com.supercell.brawlstars (pid 2074) has died: fg  TOP 
12-31 10:17:21.185   271   574 I am_proc_died: [0,2074,com.supercell.brawlstars,0,2]
12-31 10:17:21.191   271   312 I ActivityManager: Start proc 2099:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:21.362   271   574 I am_proc_bound: [0,2099,com.supercell.brawlstars]
12-31 10:17:21.363   271   574 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:21.363   271   574 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:21.642   271   574 I ActivityManager: Process com.supercell.brawlstars (pid 2099) has died: fg  TOP 
12-31 10:17:21.642   271   574 I am_proc_died: [0,2099,com.supercell.brawlstars,0,2]
12-31 10:17:21.650   271   312 I ActivityManager: Start proc 2124:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:21.821   271   574 I am_proc_bound: [0,2124,com.supercell.brawlstars]
12-31 10:17:21.822   271   574 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:21.823   271   574 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:22.103   271   563 I ActivityManager: Process com.supercell.brawlstars (pid 2124) has died: fg  TOP 
12-31 10:17:22.104   271   563 I am_proc_died: [0,2124,com.supercell.brawlstars,0,2]
12-31 10:17:22.110   271   312 I ActivityManager: Start proc 2149:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:22.278   271   563 I am_proc_bound: [0,2149,com.supercell.brawlstars]
12-31 10:17:22.279   271   563 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:22.279   271   563 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:22.559   271   571 I ActivityManager: Process com.supercell.brawlstars (pid 2149) has died: fg  TOP 
12-31 10:17:22.559   271   571 I am_proc_died: [0,2149,com.supercell.brawlstars,0,2]
12-31 10:17:22.566   271   312 I ActivityManager: Start proc 2174:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:22.733   271   571 I am_proc_bound: [0,2174,com.supercell.brawlstars]
12-31 10:17:22.734   271   571 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:22.734   271   571 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:23.023   271   563 I ActivityManager: Process com.supercell.brawlstars (pid 2174) has died: fg  TOP 
12-31 10:17:23.023   271   563 I am_proc_died: [0,2174,com.supercell.brawlstars,0,2]
12-31 10:17:23.030   271   312 I ActivityManager: Start proc 2199:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:23.201   271   563 I am_proc_bound: [0,2199,com.supercell.brawlstars]
12-31 10:17:23.202   271   563 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:23.202   271   563 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:23.479   271   563 I ActivityManager: Process com.supercell.brawlstars (pid 2199) has died: fg  TOP 
12-31 10:17:23.480   271   563 I am_proc_died: [0,2199,com.supercell.brawlstars,0,2]
12-31 10:17:23.486   271   312 I ActivityManager: Start proc 2224:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:23.653   271   563 I am_proc_bound: [0,2224,com.supercell.brawlstars]
12-31 10:17:23.654   271   563 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:23.654   271   563 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:23.938   271   571 I ActivityManager: Process com.supercell.brawlstars (pid 2224) has died: fg  TOP 
12-31 10:17:23.938   271   571 I am_proc_died: [0,2224,com.supercell.brawlstars,0,2]
12-31 10:17:23.945   271   312 I ActivityManager: Start proc 2249:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:24.113   271   571 I am_proc_bound: [0,2249,com.supercell.brawlstars]
12-31 10:17:24.114   271   571 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:24.114   271   571 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:24.393   271   563 I ActivityManager: Process com.supercell.brawlstars (pid 2249) has died: fg  TOP 
12-31 10:17:24.393   271   563 I am_proc_died: [0,2249,com.supercell.brawlstars,0,2]
12-31 10:17:24.400   271   312 I ActivityManager: Start proc 2274:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:24.569   271   563 I am_proc_bound: [0,2274,com.supercell.brawlstars]
12-31 10:17:24.570   271   563 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:24.570   271   563 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:24.847   271   571 I ActivityManager: Process com.supercell.brawlstars (pid 2274) has died: fg  TOP 
12-31 10:17:24.847   271   571 I am_proc_died: [0,2274,com.supercell.brawlstars,0,2]
12-31 10:17:24.853   271   312 I ActivityManager: Start proc 2299:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:25.021   271   571 I am_proc_bound: [0,2299,com.supercell.brawlstars]
12-31 10:17:25.022   271   571 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:25.022   271   571 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:25.306   271   571 I ActivityManager: Process com.supercell.brawlstars (pid 2299) has died: fg  TOP 
12-31 10:17:25.306   271   571 I am_proc_died: [0,2299,com.supercell.brawlstars,0,2]
12-31 10:17:25.313   271   312 I ActivityManager: Start proc 2324:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:25.480   271   571 I am_proc_bound: [0,2324,com.supercell.brawlstars]
12-31 10:17:25.481   271   571 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:25.482   271   571 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:25.765   271   571 I ActivityManager: Process com.supercell.brawlstars (pid 2324) has died: fg  TOP 
12-31 10:17:25.765   271   571 I am_proc_died: [0,2324,com.supercell.brawlstars,0,2]
12-31 10:17:25.771   271   312 I ActivityManager: Start proc 2349:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:25.941   271   571 I am_proc_bound: [0,2349,com.supercell.brawlstars]
12-31 10:17:25.942   271   571 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:25.942   271   571 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:26.223   271   569 I ActivityManager: Process com.supercell.brawlstars (pid 2349) has died: fg  TOP 
12-31 10:17:26.223   271   569 I am_proc_died: [0,2349,com.supercell.brawlstars,0,2]
12-31 10:17:26.229   271   312 I ActivityManager: Start proc 2374:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:26.398   271   569 I am_proc_bound: [0,2374,com.supercell.brawlstars]
12-31 10:17:26.399   271   569 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:26.399   271   569 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:26.680   271   569 I ActivityManager: Process com.supercell.brawlstars (pid 2374) has died: fg  TOP 
12-31 10:17:26.680   271   569 I am_proc_died: [0,2374,com.supercell.brawlstars,0,2]
12-31 10:17:26.686   271   312 I ActivityManager: Start proc 2399:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:26.853   271   569 I am_proc_bound: [0,2399,com.supercell.brawlstars]
12-31 10:17:26.854   271   569 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:26.854   271   569 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:27.147   271   571 I ActivityManager: Process com.supercell.brawlstars (pid 2399) has died: fg  TOP 
12-31 10:17:27.147   271   571 I am_proc_died: [0,2399,com.supercell.brawlstars,0,2]
12-31 10:17:27.153   271   312 I ActivityManager: Start proc 2423:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:27.320   271   571 I am_proc_bound: [0,2423,com.supercell.brawlstars]
12-31 10:17:27.321   271   571 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:27.322   271   571 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:27.604   271   569 I ActivityManager: Process com.supercell.brawlstars (pid 2423) has died: fg  TOP 
12-31 10:17:27.604   271   569 I am_proc_died: [0,2423,com.supercell.brawlstars,0,2]
12-31 10:17:27.610   271   312 I ActivityManager: Start proc 2448:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:27.779   271   569 I am_proc_bound: [0,2448,com.supercell.brawlstars]
12-31 10:17:27.780   271   569 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:27.781   271   569 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:28.061   271   571 I ActivityManager: Process com.supercell.brawlstars (pid 2448) has died: fg  TOP 
12-31 10:17:28.061   271   571 I am_proc_died: [0,2448,com.supercell.brawlstars,0,2]
12-31 10:17:28.068   271   312 I ActivityManager: Start proc 2473:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:28.236   271   571 I am_proc_bound: [0,2473,com.supercell.brawlstars]
12-31 10:17:28.237   271   571 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:28.238   271   571 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:28.517   271   571 I ActivityManager: Process com.supercell.brawlstars (pid 2473) has died: fg  TOP 
12-31 10:17:28.517   271   571 I am_proc_died: [0,2473,com.supercell.brawlstars,0,2]
12-31 10:17:28.523   271   312 I chatty  : uid=1000(system) ActivityManager expire 22 lines
12-31 10:17:28.523   271   312 I ActivityManager: Start proc 2498:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:28.691   271   571 I am_proc_bound: [0,2498,com.supercell.brawlstars]
12-31 10:17:28.692   271   571 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:28.693   271   571 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:28.969   271  1665 I ActivityManager: Process com.supercell.brawlstars (pid 2498) has died: fg  TOP 
12-31 10:17:28.969   271  1665 I am_proc_died: [0,2498,com.supercell.brawlstars,0,2]
12-31 10:17:28.975   271   312 I ActivityManager: Start proc 2523:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:29.144   271  1665 I am_proc_bound: [0,2523,com.supercell.brawlstars]
12-31 10:17:29.145   271  1665 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:29.145   271  1665 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:29.420   271   569 I ActivityManager: Process com.supercell.brawlstars (pid 2523) has died: fg  TOP 
12-31 10:17:29.420   271   569 I am_proc_died: [0,2523,com.supercell.brawlstars,0,2]
12-31 10:17:29.426   271   312 I ActivityManager: Start proc 2548:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:29.594   271   569 I am_proc_bound: [0,2548,com.supercell.brawlstars]
12-31 10:17:29.595   271   569 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:29.596   271   569 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:29.870   271   571 I ActivityManager: Process com.supercell.brawlstars (pid 2548) has died: fg  TOP 
12-31 10:17:29.870   271   571 I am_proc_died: [0,2548,com.supercell.brawlstars,0,2]
12-31 10:17:29.877   271   312 I ActivityManager: Start proc 2573:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:30.050   271   571 I am_proc_bound: [0,2573,com.supercell.brawlstars]
12-31 10:17:30.051   271   571 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:30.051   271   571 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:30.331   271   574 I ActivityManager: Process com.supercell.brawlstars (pid 2573) has died: fg  TOP 
12-31 10:17:30.331   271   574 I am_proc_died: [0,2573,com.supercell.brawlstars,0,2]
12-31 10:17:30.337   271   312 I ActivityManager: Start proc 2598:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:30.504   271   574 I am_proc_bound: [0,2598,com.supercell.brawlstars]
12-31 10:17:30.505   271   574 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:30.505   271   574 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:30.784   271   574 I ActivityManager: Process com.supercell.brawlstars (pid 2598) has died: fg  TOP 
12-31 10:17:30.784   271   574 I am_proc_died: [0,2598,com.supercell.brawlstars,0,2]
12-31 10:17:30.790   271   312 I ActivityManager: Start proc 2622:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:30.956   271   574 I am_proc_bound: [0,2622,com.supercell.brawlstars]
12-31 10:17:30.957   271   574 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:30.957   271   574 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:31.235   271   574 I ActivityManager: Process com.supercell.brawlstars (pid 2622) has died: fg  TOP 
12-31 10:17:31.235   271   574 I am_proc_died: [0,2622,com.supercell.brawlstars,0,2]
12-31 10:17:31.241   271   312 I ActivityManager: Start proc 2647:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:31.407   271   574 I am_proc_bound: [0,2647,com.supercell.brawlstars]
12-31 10:17:31.408   271   574 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:31.408   271   574 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:31.686   271   574 I ActivityManager: Process com.supercell.brawlstars (pid 2647) has died: fg  TOP 
12-31 10:17:31.686   271   574 I am_proc_died: [0,2647,com.supercell.brawlstars,0,2]
12-31 10:17:31.692   271   312 I ActivityManager: Start proc 2672:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:31.858   271   574 I am_proc_bound: [0,2672,com.supercell.brawlstars]
12-31 10:17:31.859   271   574 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:31.859   271   574 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:32.143   271   574 I ActivityManager: Process com.supercell.brawlstars (pid 2672) has died: fg  TOP 
12-31 10:17:32.144   271   574 I am_proc_died: [0,2672,com.supercell.brawlstars,0,2]
12-31 10:17:32.149   271   312 I ActivityManager: Start proc 2696:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:32.316   271   574 I am_proc_bound: [0,2696,com.supercell.brawlstars]
12-31 10:17:32.317   271   574 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:32.317   271   574 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:32.591   271   571 I ActivityManager: Process com.supercell.brawlstars (pid 2696) has died: fg  TOP 
12-31 10:17:32.591   271   571 I am_proc_died: [0,2696,com.supercell.brawlstars,0,2]
12-31 10:17:32.598   271   312 I ActivityManager: Start proc 2721:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:32.766   271   571 I am_proc_bound: [0,2721,com.supercell.brawlstars]
12-31 10:17:32.767   271   571 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:32.767   271   571 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:33.044   271   571 I ActivityManager: Process com.supercell.brawlstars (pid 2721) has died: fg  TOP 
12-31 10:17:33.044   271   571 I am_proc_died: [0,2721,com.supercell.brawlstars,0,2]
12-31 10:17:33.050   271   312 I ActivityManager: Start proc 2746:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:33.220   271   571 I am_proc_bound: [0,2746,com.supercell.brawlstars]
12-31 10:17:33.221   271   571 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:33.222   271   571 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:33.501   271   574 I ActivityManager: Process com.supercell.brawlstars (pid 2746) has died: fg  TOP 
12-31 10:17:33.501   271   574 I am_proc_died: [0,2746,com.supercell.brawlstars,0,2]
12-31 10:17:33.508   271   312 I ActivityManager: Start proc 2771:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:33.673   271   574 I am_proc_bound: [0,2771,com.supercell.brawlstars]
12-31 10:17:33.674   271   574 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:33.675   271   574 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:33.953   271   569 I ActivityManager: Process com.supercell.brawlstars (pid 2771) has died: fg  TOP 
12-31 10:17:33.953   271   569 I am_proc_died: [0,2771,com.supercell.brawlstars,0,2]
12-31 10:17:33.960   271   312 I ActivityManager: Start proc 2796:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:34.127   271   569 I am_proc_bound: [0,2796,com.supercell.brawlstars]
12-31 10:17:34.128   271   569 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:34.129   271   569 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:34.409   271   569 I ActivityManager: Process com.supercell.brawlstars (pid 2796) has died: fg  TOP 
12-31 10:17:34.409   271   569 I am_proc_died: [0,2796,com.supercell.brawlstars,0,2]
12-31 10:17:34.415   271   312 I ActivityManager: Start proc 2821:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:34.584   271   569 I am_proc_bound: [0,2821,com.supercell.brawlstars]
12-31 10:17:34.585   271   569 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:34.585   271   569 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:34.872   271   571 I ActivityManager: Process com.supercell.brawlstars (pid 2821) has died: fg  TOP 
12-31 10:17:34.872   271   571 I am_proc_died: [0,2821,com.supercell.brawlstars,0,2]
12-31 10:17:34.879   271   312 I ActivityManager: Start proc 2846:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:35.047   271   571 I am_proc_bound: [0,2846,com.supercell.brawlstars]
12-31 10:17:35.048   271   571 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:35.049   271   571 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:35.330   271   569 I ActivityManager: Process com.supercell.brawlstars (pid 2846) has died: fg  TOP 
12-31 10:17:35.330   271   569 I am_proc_died: [0,2846,com.supercell.brawlstars,0,2]
12-31 10:17:35.337   271   312 I ActivityManager: Start proc 2871:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:35.506   271   569 I am_proc_bound: [0,2871,com.supercell.brawlstars]
12-31 10:17:35.507   271   569 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:35.508   271   569 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:35.788   271   569 I ActivityManager: Process com.supercell.brawlstars (pid 2871) has died: fg  TOP 
12-31 10:17:35.788   271   569 I am_proc_died: [0,2871,com.supercell.brawlstars,0,2]
12-31 10:17:35.794   271   312 I ActivityManager: Start proc 2896:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:35.961   271   569 I am_proc_bound: [0,2896,com.supercell.brawlstars]
12-31 10:17:35.962   271   569 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:35.962   271   569 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:36.242   271   574 I ActivityManager: Process com.supercell.brawlstars (pid 2896) has died: fg  TOP 
12-31 10:17:36.242   271   574 I am_proc_died: [0,2896,com.supercell.brawlstars,0,2]
12-31 10:17:36.250   271   312 I ActivityManager: Start proc 2921:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:17:36.418   271   574 I am_proc_bound: [0,2921,com.supercell.brawlstars]
12-31 10:17:36.419   271   574 I wm_restart_activity: [0,202400161,8,com.supercell.brawlstars/.GameApp]
12-31 10:17:36.419   271   574 I wm_set_resumed_activity: [0,com.supercell.brawlstars/.GameApp,minimalResumeActivityLocked]
12-31 10:17:36.699   271   569 I ActivityManager: Process com.supercell.brawlstars (pid 2921) has died: fg  TOP 
12-31 10:17:36.699   271   569 I am_proc_died: [0,2921,com.supercell.brawlstars,0,2]
screenshot: game-test-artifacts/redroid-r11std.png
redroid[r11std] alive=1 qoG=0 fast_alive=4
redroid r11std verdict: CRASHED_EARLY alive=1 qoG=0 fast=4 img=redroid/redroid:11.0.0-latest fast_alive=0
==> --- redroid final: r11std hold round (am clear-task after launch) ---
==> run (<=120s): docker run -d --privileged --name redroid-bs -p 5555:5555 -v /tmp/redroid-data-r11hold:/data redroid/redroid:11.0.0-latest androidboot.use_memfd=true androidboot.redroid_width=1080 androidboot.redroid_height=1920 androidboot.redroid_dpi=440 androidboot.redroid_fps=30
d80e24c869625ad365be37ed6e0033855c847219fac739f075fdfd31a4f4e547
already connected to 127.0.0.1:5555
already connected to 127.0.0.1:5555
r11hold boot_completed=1 after 50s
==> run (<=600s): adb -s 127.0.0.1:5555 install-multiple -r game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
==> run (<=600s): adb -s 127.0.0.1:5555 install-multiple -r game-apks-unpacked/com.supercell.brawlstars.apk game-apks-unpacked/config.ar.apk game-apks-unpacked/config.armeabi_v7a.apk game-apks-unpacked/config.de.apk game-apks-unpacked/config.en.apk game-apks-unpacked/config.es.apk game-apks-unpacked/config.fr.apk game-apks-unpacked/config.hi.apk game-apks-unpacked/config.in.apk game-apks-unpacked/config.it.apk game-apks-unpacked/config.ja.apk game-apks-unpacked/config.ko.apk game-apks-unpacked/config.my.apk game-apks-unpacked/config.pt.apk game-apks-unpacked/config.ru.apk game-apks-unpacked/config.th.apk game-apks-unpacked/config.tr.apk game-apks-unpacked/config.tvdpi.apk game-apks-unpacked/config.vi.apk game-apks-unpacked/config.zh.apk game-apks-unpacked/install_time_asset_pack.apk
Success
launcher component: com.supercell.brawlstars/.GameApp
==> run (<=120s): adb -s 127.0.0.1:5555 shell am start -W -n com.supercell.brawlstars/.GameApp
Starting: Intent { cmp=com.supercell.brawlstars/.GameApp }
fastpoll t=+2s pid=8616 fast_alive=1
fastpoll t=+4s pid=8744 fast_alive=2
fastpoll t=+6s pid=8846 fast_alive=3
fastpoll t=+8s pid=none fast_alive=3
fastpoll t=+10s pid=9073 fast_alive=4
==> run (<=60s): adb -s 127.0.0.1:5555 shell am clear-task com.supercell.brawlstars
==> run (<=60s): adb -s 127.0.0.1:5555 shell am clear-task com.supercell.brawlstars
Unknown command: clear-task
r11hold t=+10s pid=none first_pid=none same_pid_polls=0
r11hold t=+20s pid=none first_pid=none same_pid_polls=0
r11hold t=+30s pid=10749 first_pid=10749 same_pid_polls=1
r11hold t=+40s pid=none first_pid=10749 same_pid_polls=1
r11hold t=+50s pid=11878 first_pid=10749 same_pid_polls=1
r11hold t=+60s pid=12431 first_pid=10749 same_pid_polls=1
r11hold t=+70s pid=none first_pid=10749 same_pid_polls=1
12-31 10:20:42.622   271   573 I am_proc_died: [0,637,WebViewLoader-x86,-700,0]
12-31 10:20:42.750   271   579 I am_proc_died: [0,671,WebViewLoader-x86_64,-700,0]
12-31 10:20:44.876   271   578 I am_proc_died: [0,838,com.android.settings:CryptKeeper,985,19]
12-31 10:20:44.904   271   581 I am_proc_died: [0,1256,com.android.documentsui,985,19]
12-31 10:20:44.959   271   553 I am_proc_died: [0,1228,com.android.keychain,985,19]
12-31 10:20:44.992   271   299 I am_proc_died: [0,1300,com.android.music,985,19]
12-31 10:20:45.071   271   299 I am_proc_died: [0,1478,com.android.calendar,985,19]
12-31 10:20:47.032   271   573 I am_proc_died: [0,1278,com.android.provision,975,19]
12-31 10:21:07.473   271  1162 I am_proc_died: [0,1534,com.android.contacts,975,19]
12-31 10:21:07.475   271   582 I am_proc_died: [0,1508,com.android.camera2,985,19]
12-31 10:21:08.363   271   553 I am_proc_died: [0,1089,com.android.deskclock,985,19]
12-31 10:21:09.580   271   312 I ActivityManager: Start proc 1897:com.supercell.brawlstars/u0a116 for pre-top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:10.048   271   579 I ActivityManager: Process com.supercell.brawlstars (pid 1897) has died: fg  TOP 
12-31 10:21:10.048   271   579 I am_proc_died: [0,1897,com.supercell.brawlstars,0,2]
12-31 10:21:10.066   271   312 I ActivityManager: Start proc 1924:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:10.534   271   583 I ActivityManager: Process com.supercell.brawlstars (pid 1924) has died: fg  TOP 
12-31 10:21:10.534   271   583 I am_proc_died: [0,1924,com.supercell.brawlstars,0,2]
12-31 10:21:10.539   271   312 I ActivityManager: Start proc 1957:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:10.990   271   583 I ActivityManager: Process com.supercell.brawlstars (pid 1957) has died: fg  TOP 
12-31 10:21:10.990   271   583 I am_proc_died: [0,1957,com.supercell.brawlstars,0,2]
12-31 10:21:10.997   271   312 I ActivityManager: Start proc 1982:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:11.447   271   583 I ActivityManager: Process com.supercell.brawlstars (pid 1982) has died: fg  TOP 
12-31 10:21:11.447   271   583 I am_proc_died: [0,1982,com.supercell.brawlstars,0,2]
12-31 10:21:11.454   271   312 I ActivityManager: Start proc 2007:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:11.899   271   582 I ActivityManager: Process com.supercell.brawlstars (pid 2007) has died: fg  TOP 
12-31 10:21:11.899   271   582 I am_proc_died: [0,2007,com.supercell.brawlstars,0,2]
12-31 10:21:11.905   271   312 I ActivityManager: Start proc 2032:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:12.348   271   582 I ActivityManager: Process com.supercell.brawlstars (pid 2032) has died: fg  TOP 
12-31 10:21:12.348   271   582 I am_proc_died: [0,2032,com.supercell.brawlstars,0,2]
12-31 10:21:12.354   271   312 I ActivityManager: Start proc 2058:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:12.802   271   582 I ActivityManager: Process com.supercell.brawlstars (pid 2058) has died: fg  TOP 
12-31 10:21:12.802   271   582 I am_proc_died: [0,2058,com.supercell.brawlstars,0,2]
12-31 10:21:12.809   271   312 I ActivityManager: Start proc 2083:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:13.254   271   582 I ActivityManager: Process com.supercell.brawlstars (pid 2083) has died: fg  TOP 
12-31 10:21:13.254   271   582 I am_proc_died: [0,2083,com.supercell.brawlstars,0,2]
12-31 10:21:13.260   271   312 I ActivityManager: Start proc 2108:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:13.708   271   579 I ActivityManager: Process com.supercell.brawlstars (pid 2108) has died: fg  TOP 
12-31 10:21:13.708   271   579 I am_proc_died: [0,2108,com.supercell.brawlstars,0,2]
12-31 10:21:13.715   271   312 I ActivityManager: Start proc 2132:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:14.163   271   582 I ActivityManager: Process com.supercell.brawlstars (pid 2132) has died: fg  TOP 
12-31 10:21:14.163   271   582 I am_proc_died: [0,2132,com.supercell.brawlstars,0,2]
12-31 10:21:14.170   271   312 I ActivityManager: Start proc 2157:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:14.615   271   582 I ActivityManager: Process com.supercell.brawlstars (pid 2157) has died: fg  TOP 
12-31 10:21:14.615   271   582 I am_proc_died: [0,2157,com.supercell.brawlstars,0,2]
12-31 10:21:14.621   271   312 I ActivityManager: Start proc 2182:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:15.068   271   582 I ActivityManager: Process com.supercell.brawlstars (pid 2182) has died: fg  TOP 
12-31 10:21:15.068   271   582 I am_proc_died: [0,2182,com.supercell.brawlstars,0,2]
12-31 10:21:15.074   271   312 I ActivityManager: Start proc 2207:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:15.523   271   579 I ActivityManager: Process com.supercell.brawlstars (pid 2207) has died: fg  TOP 
12-31 10:21:15.523   271   579 I am_proc_died: [0,2207,com.supercell.brawlstars,0,2]
12-31 10:21:15.529   271   312 I ActivityManager: Start proc 2231:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:15.973   271   583 I ActivityManager: Process com.supercell.brawlstars (pid 2231) has died: fg  TOP 
12-31 10:21:15.973   271   583 I am_proc_died: [0,2231,com.supercell.brawlstars,0,2]
12-31 10:21:15.979   271   312 I ActivityManager: Start proc 2256:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:16.426   271   583 I ActivityManager: Process com.supercell.brawlstars (pid 2256) has died: fg  TOP 
12-31 10:21:16.426   271   583 I am_proc_died: [0,2256,com.supercell.brawlstars,0,2]
12-31 10:21:16.432   271   312 I ActivityManager: Start proc 2281:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:16.879   271   583 I ActivityManager: Process com.supercell.brawlstars (pid 2281) has died: fg  TOP 
12-31 10:21:16.879   271   583 I am_proc_died: [0,2281,com.supercell.brawlstars,0,2]
12-31 10:21:16.885   271   312 I ActivityManager: Start proc 2306:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:17.332   271   582 I ActivityManager: Process com.supercell.brawlstars (pid 2306) has died: fg  TOP 
12-31 10:21:17.332   271   582 I am_proc_died: [0,2306,com.supercell.brawlstars,0,2]
12-31 10:21:17.339   271   312 I ActivityManager: Start proc 2331:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:17.785   271   583 I ActivityManager: Process com.supercell.brawlstars (pid 2331) has died: fg  TOP 
12-31 10:21:17.785   271   583 I am_proc_died: [0,2331,com.supercell.brawlstars,0,2]
12-31 10:21:17.791   271   312 I ActivityManager: Start proc 2355:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:18.235   271   582 I ActivityManager: Process com.supercell.brawlstars (pid 2355) has died: fg  TOP 
12-31 10:21:18.235   271   582 I am_proc_died: [0,2355,com.supercell.brawlstars,0,2]
12-31 10:21:18.242   271   312 I ActivityManager: Start proc 2380:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:18.686   271   583 I ActivityManager: Process com.supercell.brawlstars (pid 2380) has died: fg  TOP 
12-31 10:21:18.686   271   583 I am_proc_died: [0,2380,com.supercell.brawlstars,0,2]
12-31 10:21:18.692   271   312 I ActivityManager: Start proc 2405:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:19.138   271   582 I ActivityManager: Process com.supercell.brawlstars (pid 2405) has died: fg  TOP 
12-31 10:21:19.138   271   582 I am_proc_died: [0,2405,com.supercell.brawlstars,0,2]
12-31 10:21:19.144   271   312 I ActivityManager: Start proc 2430:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:19.589   271   583 I ActivityManager: Process com.supercell.brawlstars (pid 2430) has died: fg  TOP 
12-31 10:21:19.589   271   583 I am_proc_died: [0,2430,com.supercell.brawlstars,0,2]
12-31 10:21:19.595   271   312 I ActivityManager: Start proc 2455:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:20.032   271   582 I ActivityManager: Process com.supercell.brawlstars (pid 2455) has died: fg  TOP 
12-31 10:21:20.032   271   582 I am_proc_died: [0,2455,com.supercell.brawlstars,0,2]
12-31 10:21:20.038   271   312 I ActivityManager: Start proc 2480:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:20.484   271   582 I ActivityManager: Process com.supercell.brawlstars (pid 2480) has died: fg  TOP 
12-31 10:21:20.484   271   582 I am_proc_died: [0,2480,com.supercell.brawlstars,0,2]
12-31 10:21:20.490   271   312 I ActivityManager: Start proc 2505:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:20.934   271   582 I ActivityManager: Process com.supercell.brawlstars (pid 2505) has died: fg  TOP 
12-31 10:21:20.934   271   582 I am_proc_died: [0,2505,com.supercell.brawlstars,0,2]
12-31 10:21:20.940   271   312 I ActivityManager: Start proc 2530:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:21.381   271   579 I ActivityManager: Process com.supercell.brawlstars (pid 2530) has died: fg  TOP 
12-31 10:21:21.381   271   579 I am_proc_died: [0,2530,com.supercell.brawlstars,0,2]
12-31 10:21:21.387   271   312 I ActivityManager: Start proc 2555:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:21.836   271   579 I ActivityManager: Process com.supercell.brawlstars (pid 2555) has died: fg  TOP 
12-31 10:21:21.836   271   579 I am_proc_died: [0,2555,com.supercell.brawlstars,0,2]
12-31 10:21:21.842   271   312 I ActivityManager: Start proc 2580:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:22.283   271   579 I ActivityManager: Process com.supercell.brawlstars (pid 2580) has died: fg  TOP 
12-31 10:21:22.283   271   579 I am_proc_died: [0,2580,com.supercell.brawlstars,0,2]
12-31 10:21:22.289   271   312 I ActivityManager: Start proc 2605:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:22.735   271   579 I ActivityManager: Process com.supercell.brawlstars (pid 2605) has died: fg  TOP 
12-31 10:21:22.735   271   579 I am_proc_died: [0,2605,com.supercell.brawlstars,0,2]
12-31 10:21:22.742   271   312 I ActivityManager: Start proc 2630:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:23.182   271   583 I ActivityManager: Process com.supercell.brawlstars (pid 2630) has died: fg  TOP 
12-31 10:21:23.182   271   583 I am_proc_died: [0,2630,com.supercell.brawlstars,0,2]
12-31 10:21:23.188   271   312 I ActivityManager: Start proc 2655:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:23.631   271   582 I ActivityManager: Process com.supercell.brawlstars (pid 2655) has died: fg  TOP 
12-31 10:21:23.631   271   582 I am_proc_died: [0,2655,com.supercell.brawlstars,0,2]
12-31 10:21:23.637   271   312 I ActivityManager: Start proc 2680:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:24.081   271   579 I ActivityManager: Process com.supercell.brawlstars (pid 2680) has died: fg  TOP 
12-31 10:21:24.081   271   579 I am_proc_died: [0,2680,com.supercell.brawlstars,0,2]
12-31 10:21:24.087   271   312 I ActivityManager: Start proc 2705:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:24.530   271   582 I ActivityManager: Process com.supercell.brawlstars (pid 2705) has died: fg  TOP 
12-31 10:21:24.530   271   582 I am_proc_died: [0,2705,com.supercell.brawlstars,0,2]
12-31 10:21:24.536   271   312 I ActivityManager: Start proc 2730:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:24.977   271   579 I ActivityManager: Process com.supercell.brawlstars (pid 2730) has died: fg  TOP 
12-31 10:21:24.977   271   579 I am_proc_died: [0,2730,com.supercell.brawlstars,0,2]
12-31 10:21:24.983   271   312 I ActivityManager: Start proc 2755:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:25.426   271   583 I ActivityManager: Process com.supercell.brawlstars (pid 2755) has died: fg  TOP 
12-31 10:21:25.426   271   583 I am_proc_died: [0,2755,com.supercell.brawlstars,0,2]
12-31 10:21:25.432   271   312 I ActivityManager: Start proc 2780:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
12-31 10:21:25.878   271   582 I ActivityManager: Process com.supercell.brawlstars (pid 2780) has died: fg  TOP 
12-31 10:21:25.878   271   582 I am_proc_died: [0,2780,com.supercell.brawlstars,0,2]
12-31 10:21:25.884   271   312 I ActivityManager: Start proc 2805:com.supercell.brawlstars/u0a116 for top-activity {com.supercell.brawlstars/com.supercell.brawlstars.GameApp}
screenshot: game-test-artifacts/redroid-r11hold.png
REDROID_RESULT: CRASHED_EARLY r11hold same_pid_polls=1
OVERALL: FAILED
==> done. DROIDLOOM=[ENV_BLOCKED (==> run (<=300s): sudo /usr/lib/droidloom/droidloom-package-helper setup --uid 1001 --data-home /home/runner/.local/share --state-home /home/runner/.local/state)] REDROID=[CRASHED_EARLY r11hold same_pid_polls=1] OVERALL=FAILED

