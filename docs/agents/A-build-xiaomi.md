# Agent A — Build & Xiaomi installability (supervisor)

| Sub-agent | Owns | v10 checklist | Status |
|---|---|---|---|
| A1 Gradle/JDK | `settings.gradle`, root `build.gradle`, wrapper 8.2, `gradle.properties`, JDK 17 | wrapper jar committed + pinned 8.2, `gradlew` executable, AGP 8.2.2 / Kotlin 1.9.22 | ✅ |
| A2 Signing | `app/build.gradle` signingConfigs, CI secrets, `scripts/setup-signing.sh` | release signed from `KEYSTORE_*` secrets when present; debug fallback for sideload with warning; **no keystore in git (CI gate)** | ✅ |
| A3 Manifest/SDK | `AndroidManifest.xml`, `app/build.gradle` | compile/target 34, minSdk 21, `exported=true` launcher, adaptive icon + legacy icon, FGS `specialUse`, `allowBackup=false` | ✅ |
| A4 Xiaomi help | `HelpActivity.kt`, `docs/XIAOMI_INSTALL_FAQ.md` | one-tap intents: unknown-app-sources, battery optimization, Private DNS, app-info (autostart) | ✅ |

Known Xiaomi/HyperOS traps (diagnosed from real failures):
- Gmail **blocks `.apk` attachments** — the mailed file never arrives intact.
  Always deliver via GitHub Releases download link.
- Debug-signed CI builds get a **new key every run** → updates over an
  installed copy fail ("App not installed"). Fix: stable secrets (A2) or
  uninstall-old-first instruction in the release notes.
- HyperOS blocks installs per-source: browser/file-manager needs
  "Allow from this source" (Settings → Privacy → Special permissions →
  Install unknown apps).
- Aggressive battery killer stops VPN tunnels: Autostart ON + Battery saver
  "No restrictions" (Help screen buttons).
- Private DNS (DoT) fighting the local VPN → detect + warn in-app (`MainActivity`).
