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

