#!/usr/bin/env bash
# Deep emulator test, run by the GitHub workflow as:
#   API_LEVEL=<level> bash .github/scripts/emu_test.sh
# Runs under bash (not the runner's sh -e): every stage is marker-logged
# into install.txt, and set +e means the script always runs to the end
# and commits whatever evidence it gathered.
set +e

API="${API_LEVEL:-33}"
RES="test-results/${RESULT_SUBDIR:-api-$API}"
MARK="$RES/install.txt"
mkdir -p "$RES"

adb wait-for-device
sleep 5
adb install -r android-app/app/build/outputs/apk/release/app-release.apk 2>&1 | tee "$MARK"
adb shell pm list packages | grep brawldns >> "$MARK" 2>&1
adb shell pm disable-user --user 0 com.google.android.apps.nexuslauncher
adb shell am start -W -n com.brawldns.panel/.MainActivity 2>&1 | tee -a "$MARK"
echo "stage launched" >> "$MARK"
sleep 6

dump_now() {
  adb shell uiautomator dump /sdcard/dump.xml >/dev/null 2>&1
  adb pull /sdcard/dump.xml dump.xml >/dev/null 2>&1
}

dump_now
wc -c dump.xml >> "$MARK" 2>&1
COORDS=$(python3 .github/scripts/ui_tap.py dump.xml testbtn 2>>"$MARK")
echo "testbtn coords=[$COORDS]" >> "$MARK"
if [ -n "$COORDS" ]; then adb shell input tap $COORDS; else adb shell input tap 540 556; fi
echo "stage tapped-test-all" >> "$MARK"
sleep 4

for i in 1 2 3 4 5 6 7 8; do
  dump_now
  if python3 .github/scripts/ui_tap.py dump.xml testing >/dev/null 2>&1; then
    echo "testing-started iter=$i" >> "$MARK"
    break
  fi
  if [ -n "$COORDS" ]; then adb shell input tap $COORDS; else adb shell input tap 540 556; fi
  sleep 3
done

for i in $(seq 1 24); do
  dump_now
  if python3 .github/scripts/ui_tap.py dump.xml winner >/dev/null 2>&1; then
    echo "test-winner-found iter=$i" >> "$MARK"
    break
  fi
  sleep 5
done

adb shell screencap -p /sdcard/screen.png
adb pull /sdcard/screen.png "$RES/screen.png"
cp dump.xml "$RES/window_dump.xml"
echo "stage after-test screenshot" >> "$MARK"

C2=""
for i in 1 2 3 4 5; do
  dump_now
  C2=$(python3 .github/scripts/ui_tap.py dump.xml connect 2>>"$MARK")
  if [ -n "$C2" ]; then break; fi
  adb shell input swipe 540 1900 540 600 250
  sleep 2
done
echo "connect coords=[$C2]" >> "$MARK"
if [ -n "$C2" ]; then adb shell input tap $C2; echo "stage tapped-connect" >> "$MARK"; fi
sleep 3

for i in 1 2; do
  dump_now
  C3=$(python3 .github/scripts/ui_tap.py dump.xml "exact:OK" 2>>"$MARK")
  if [ -n "$C3" ]; then adb shell input tap $C3; echo "stage tapped-vpn-ok iter=$i coords=$C3" >> "$MARK"; fi
  sleep 3
done

adb shell input swipe 540 600 540 1900 250
sleep 1
adb shell input swipe 540 600 540 1900 250
sleep 1
dump_now
if python3 .github/scripts/ui_tap.py dump.xml connected >/dev/null 2>&1; then
  echo "vpn-connected" >> "$MARK"
else
  echo "vpn-status-not-confirmed-in-ui" >> "$MARK"
fi
adb shell screencap -p /sdcard/connected.png
adb pull /sdcard/connected.png "$RES/screen_connected.png"
cp dump.xml "$RES/connected_dump.xml"
adb shell dumpsys connectivity 2>/dev/null | grep -i -B2 -A6 "vpn" > "$RES/vpn.txt"
adb shell dumpsys activity services com.brawldns.panel 2>/dev/null >> "$RES/vpn.txt"
echo "stage connected screenshot" >> "$MARK"

timeout 40 adb shell ping -c 4 supercell.com > "$RES/supercell_ping.txt" 2>&1
echo "stage supercell-ping done" >> "$MARK"
adb logcat -d -s BrawlDNS > "$RES/vpn_debug_log.txt" 2>/dev/null
timeout 40 adb shell ping -c 2 supercell.com > "$RES/supercell_ping2.txt" 2>&1
adb logcat -d -s BrawlDNS >> "$RES/vpn_debug_log.txt" 2>/dev/null
echo "net.dns1:" >> "$MARK"
adb shell getprop net.dns1 >> "$MARK" 2>&1

adb shell am start -a android.intent.action.VIEW -d "https://supercell.com/en/games/brawlstars"
echo "stage opened-browser" >> "$MARK"
sleep 10

for r in 1 2 3 4 5 6 7 8; do
  if [ "$r" = "4" ]; then
    adb shell am start -a android.intent.action.VIEW -d "https://supercell.com/en/games/brawlstars"
    echo "stage re-opened-browser" >> "$MARK"
    sleep 6
  fi
  dump_now
  HIT=""
  for L in "Accept & continue" "Use without an account" "Use without account" "Not now" "Continue" "No thanks" "Skip" "Got it" "Next" "OK" "Chrome"; do
    C4=$(python3 .github/scripts/ui_tap.py dump.xml "exact:$L" 2>>"$MARK")
    if [ -n "$C4" ]; then adb shell input tap $C4; HIT="$L"; break; fi
  done
  echo "chrome-first-run-tap=[$HIT] round=$r" >> "$MARK"
  sleep 4
done

sleep 8
echo "stage supercell screenshot" >> "$MARK"
adb shell screencap -p /sdcard/supercell.png
adb pull /sdcard/supercell.png "$RES/screen_supercell.png"
adb shell uiautomator dump /sdcard/dump.xml >/dev/null 2>&1
adb pull /sdcard/dump.xml "$RES/supercell_dump.xml"
adb shell dumpsys activity activities 2>/dev/null | grep -i -E "topResumedActivity|mResumedActivity" | head -5 > "$RES/supercell_focus.txt"
adb shell dumpsys window windows 2>/dev/null | grep -i -E "mCurrentFocus|mFocusedApp" | head -5 >> "$RES/supercell_focus.txt"
adb shell dumpsys activity activities 2>/dev/null | grep -A2 -i brawldns | head -40 > "$RES/focus.txt"
adb logcat -d -t 2000 2>/dev/null | grep -i -E "brawldns|FATAL|AndroidRuntime" > "$RES/logcat.txt"
rm -f dump.xml
echo "stage done" >> "$MARK"
ls -lh "$RES/"
