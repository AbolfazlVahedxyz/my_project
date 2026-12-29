#!/usr/bin/env bash
# BrawlDNS stable signing setup (Agent A2).
#
# WHY: every GitHub Actions runner generates a fresh debug key, so builds
# signed with it have a DIFFERENT signature each time. Android/Xiaomi then
# refuse to install a new build OVER the old one ("App not installed").
# A stable upload key fixes updates forever. The keystore itself must NEVER
# be committed to git - it is stored as GitHub Actions secrets instead.
#
# Usage (on a machine with JDK 17 + GitHub CLI):
#   bash scripts/setup-signing.sh
# It creates upload-keystore.jks (git-ignored), then prints/sets secrets:
#   KEYSTORE_BASE64, KEYSTORE_PASSWORD, KEY_ALIAS, KEY_PASSWORD
set -euo pipefail
cd "$(dirname "$0")/.."

KS="upload-keystore.jks"
ALIAS="${KEY_ALIAS:-brawldns}"
if [ -f "$KS" ]; then
  echo "Keystore already exists: $KS (delete it to regenerate)"
else
  command -v keytool >/dev/null || { echo "keytool not found - install JDK 17 first (Android Studio: Settings > Build Tools > Gradle > Gradle JDK)"; exit 1; }
  read -rsp "Choose a keystore password (save it somewhere safe!): " KS_PASS; echo
  read -rsp "Choose a key password (Enter = same as keystore): " KEY_PASS; echo
  KEY_PASS="${KEY_PASS:-$KS_PASS}"
  keytool -genkeypair -v -keystore "$KS" -alias "$ALIAS" -keyalg RSA -keysize 2048 \
    -validity 10000 -storepass "$KS_PASS" -keypass "$KEY_PASS" \
    -dname "CN=BrawlDNS, O=BrawlDNS, C=NL"
  echo "Created $KS (git-ignored)"
  export KS_PASS KEY_PASS
fi

# shellcheck disable=SC2012
echo
echo "Now store these as GitHub Actions secrets for AbolfazlVahedxyz/my_project:"
echo "  gh secret set KEYSTORE_BASE64 < <(base64 -w0 $KS)"
echo "  gh secret set KEYSTORE_PASSWORD   # paste the keystore password"
echo "  gh secret set KEY_ALIAS           # paste: $ALIAS"
echo "  gh secret set KEY_PASSWORD        # paste the key password"
echo
echo "After that, CI release builds are signed with this stable key and"
echo "Xiaomi installs updates over previous versions without uninstalling."
