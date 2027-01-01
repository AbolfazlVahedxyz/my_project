#!/usr/bin/env python3
"""
BrawlDNS supervisor-agent checks (Agent D/QA).

Structure (see AGENTS.md):
  Supervisor TL
  |- Agent A: Build & Xiaomi installability   (sub: A1 Gradle/JDK, A2 Signing,
  |                                            A3 Manifest/SDK, A4 MIUI help)
  |- Agent B: Core DNS engine                 (sub: B1 Packet, B2 UDP fwd,
  |                                            B3 DoH, B4 Filter, B5 Benchmark)
  |- Agent C: Premium UI/UX                   (sub: C1 Design, C2 Persian/RTL,
  |                                            C3 Logs/stats, C4 QS tile, C5 Boot)
  |- Agent D: QA / CI                         (sub: D1 Unit tests, D2 Lint,
  |                                            D3 Emulator, D4 APK verify)
  |- Agent E: Research (clean-room)           (sub: E1 Intra, E2 Nebulo,
                                               E3 personalDNSfilter, E4 Rethink/
                                               Blokada, E5 Cloudflare 1.1.1.1)

Each supervisor runs fast static checks here in CI before any build.
Exit code 1 if any check fails.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAILURES = []
PASSES = 0


def read(rel):
    p = os.path.join(ROOT, rel)
    if not os.path.isfile(p):
        return None
    with open(p, encoding="utf-8", errors="ignore") as f:
        return f.read()


def check(agent, label, ok, detail=""):
    global PASSES
    status = "PASS" if ok else "FAIL"
    if ok:
        PASSES += 1
    else:
        FAILURES.append(f"[{agent}] {label} {detail}")
    print(f"  [{status}] {agent} :: {label}" + (f"  ({detail})" if detail and not ok else ""))


def has(rel, needle):
    content = read(rel)
    return content is not None and needle in content


# ---------------------------------------------------------------- Agent A
print("Agent A - Build & Xiaomi installability")
for rel in [
    "settings.gradle", "build.gradle", "app/build.gradle", "gradle.properties",
    "gradle/wrapper/gradle-wrapper.jar", "gradle/wrapper/gradle-wrapper.properties",
    "gradlew", "gradlew.bat", "app/proguard-rules.pro", ".gitignore",
]:
    check("A1 Gradle", f"file exists: {rel}", os.path.isfile(os.path.join(ROOT, rel)))

check("A1 Gradle", "gradlew is executable",
      os.access(os.path.join(ROOT, "gradlew"), os.X_OK))
check("A1 Gradle", "wrapper pins Gradle 8.2",
      has("gradle/wrapper/gradle-wrapper.properties", "gradle-8.2"))
check("A1 Gradle", "settings.gradle includes :app", has("settings.gradle", "include ':app'"))

bg = read("app/build.gradle") or ""
for needle, label in [
    ("compileSdk 34", "compileSdk 34"),
    ("targetSdk 34", "targetSdk 34 (Android 14)"),
    ("minSdk 24", "minSdk 24 (WireGuard tunnel lib requirement)"),
    ("versionCode 26", "versionCode 26"),
    ('versionName "26.0"', 'versionName "26.0"'),
    ("signingConfigs", "signing config present (A2)"),
    ("KEYSTORE_FILE", "release signing from CI secrets/env (A2)"),
    ("minifyEnabled true", "release minification on"),
]:
    check("A2/A3 Build", label, needle in bg)

manifest = read("app/src/main/AndroidManifest.xml") or ""
for needle, label in [
    ('android:exported="true"', "launcher exported=true (Android 12+)"),
    ("BIND_VPN_SERVICE", "VPN service permission"),
    ('android:foregroundServiceType="specialUse"', "FGS type specialUse (Android 14)"),
    ("PROPERTY_SPECIAL_USE_FGS_SUBTYPE", "specialUse subtype property"),
    ("FOREGROUND_SERVICE_SPECIAL_USE", "FGS specialUse permission"),
    ("POST_NOTIFICATIONS", "notification permission"),
    ("RECEIVE_BOOT_COMPLETED", "boot receiver permission (A4/C5)"),
    ("BIND_QUICK_SETTINGS_TILE", "QS tile permission (C4)"),
    ('android:icon="@mipmap/ic_launcher"', "adaptive launcher icon wired"),
    ('android:allowBackup="false"', "allowBackup=false (privacy)"),
]:
    check("A3 Manifest", label, needle in manifest)
check("A3 Manifest", "adaptive icon (anydpi-v26) exists",
      read("app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml") is not None)
check("A3 Manifest", "legacy vector icon exists",
      read("app/src/main/res/drawable/ic_launcher.xml") is not None)
check("A4 Xiaomi", "HelpActivity explains Xiaomi install steps",
      has("app/src/main/java/com/brawldns/app/HelpActivity.kt", "ACTION_MANAGE_UNKNOWN_APP_SOURCES")
      and has("app/src/main/res/layout/activity_help.xml", "HyperOS"))

# ---------------------------------------------------------------- Agent B
print("Agent B - Core DNS engine")
dp = "app/src/main/java/com/brawldns/app/DnsPacket.kt"
for needle, label in [
    ("fun parseQuery", "B1 parseQuery"),
    ("fun parseQuestion", "B1 question parsing (log/filter)"),
    ("fun buildQuery", "B1/B5 buildQuery (benchmark)"),
    ("fun buildBlockedResponse", "B4 blocked answers"),
    ("fun ipv4HeaderChecksum", "B1 IPv4 checksum"),
]:
    check("B Engine", label, has(dp, needle))

svc = "app/src/main/java/com/brawldns/app/DnsVpnService.kt"
for needle, label in [
    ("addRoute(DNS_ADDR, 32)", "B2 /32 DNS route into tun"),
    ("allowBypass()", "B2 allowBypass non-DNS traffic"),
    ("protect(socket)", "B2 protected upstream socket"),
    ("Executors.newFixedThreadPool", "B2 bounded worker pool"),
    ("DohClient.query", "B3 DoH upstream with UDP fallback"),
    ("FilterEngine.isBlocked", "B4 filter check before forwarding"),
    ("VpnState.record", "C3 query logging"),
    ("FOREGROUND_SERVICE_TYPE_SPECIAL_USE", "Android 14 FGS type"),
]:
    check("B Engine", label, has(svc, needle))

check("B3 DoH", "RFC8484 dns-message client", has(
    "app/src/main/java/com/brawldns/app/DohClient.kt", "application/dns-message"))
check("B4 Filter", "suffix filter engine", has(
    "app/src/main/java/com/brawldns/app/FilterEngine.kt", "fun isBlocked"))
check("B5 Benchmark", "UDP latency probe", has(
    "app/src/main/java/com/brawldns/app/DnsBenchmark.kt", "fun pingUdp"))
check("B Presets", "preset catalog with DoH endpoints", has(
    "app/src/main/java/com/brawldns/app/DnsPreset.kt", "cloudflare-dns.com"))
check("B6 Cache", "TTL-aware DNS cache exists", read(
    "app/src/main/java/com/brawldns/app/DnsCache.kt") is not None)
check("B Presets v13", "403/Radar/XoDNS Iranian preset catalog", has(
    "app/src/main/java/com/brawldns/app/DnsPreset.kt", "dns.403.online")
    and has("app/src/main/java/com/brawldns/app/DnsPreset.kt", "10.202.10.10")
    and has("app/src/main/java/com/brawldns/app/DnsPreset.kt", "85.208.255.182"))
check("B Race v13", "parallel primary+secondary racing upstream + benchmark", has(
    svc, "secondaryDns")
    and has("app/src/main/java/com/brawldns/app/DnsBenchmark.kt", "pingBestOf"))
check("B Cache v13", "steered answers served from cache (no re-probe lag)",
      not has(svc, "&& !steer"))
check("B7 DoT/TCP", "DNS-over-TLS client (port 853)", has(
    "app/src/main/java/com/brawldns/app/TcpDns.kt", "queryDot"))
check("B7 DoT/TCP", "TCP framing helpers", has(
    "app/src/main/java/com/brawldns/app/DnsPacket.kt", "fun frameTcpMessage"))
check("B IPv6", "IPv6 UDP interception (v11 fix)", has(
    "app/src/main/java/com/brawldns/app/DnsPacket.kt", "fun isDnsUdp6Query"))
check("B8 Watchdog", "auto-failover watchdog + prefetch", has(
    "app/src/main/java/com/brawldns/app/DnsVpnService.kt", "startWatchdog") and has(
    "app/src/main/java/com/brawldns/app/DnsVpnService.kt", "PREFETCH_DOMAINS"))
check("B Split tunnel", "excluded apps bypass tunnel", has(
    "app/src/main/java/com/brawldns/app/DnsVpnService.kt", "addDisallowedApplication"))

# ---------------------------------------------------------------- Agent C
print("Agent C - Premium UI/UX")
layout = read("app/src/main/res/layout/activity_main.xml") or ""
for rid in ["buttonToggle", "textStatus", "textDiag", "textToggleHint",
            "buttonBoost", "buttonLogs", "buttonHelp", "buttonExcluded"]:
    check("C UI", f"layout id @{rid}", f"@+id/{rid}" in layout)
for rel, label in [
    ("app/src/main/java/com/brawldns/app/LogsActivity.kt", "C3 LogsActivity"),
    ("app/src/main/java/com/brawldns/app/HelpActivity.kt", "C/A4 HelpActivity"),
    ("app/src/main/java/com/brawldns/app/DnsTileService.kt", "C4 QS tile service"),
    ("app/src/main/java/com/brawldns/app/BootReceiver.kt", "C5 boot receiver"),
    ("app/src/main/java/com/brawldns/app/VpnState.kt", "C3 shared stats/log state"),
]:
    check("C UI", label, os.path.isfile(os.path.join(ROOT, rel)))
check("C2 RTL", "supportsRtl + Persian strings",
      "supportsRtl=\"true\"" in manifest and "روشن کردن" in (read(
          "app/src/main/res/values/strings.xml") or ""))
check("C1 Design", "premium dark theme", has(
    "app/src/main/res/values/themes.xml", "bd_navy"))

# ---------------------------------------------------------------- Agent D
print("Agent D - QA / CI")
test_files = []
for dirpath, _, files in os.walk(os.path.join(ROOT, "app/src/test")):
    for f in files:
        if f.endswith(".kt"):
            test_files.append(os.path.join(dirpath, f))
test_src = "".join(open(p, encoding="utf-8", errors="ignore").read() for p in test_files)
check("D1 Unit tests", "test files exist", len(test_files) >= 2, f"found={test_files}")
check("D1 Unit tests", ">= 24 @Test methods", test_src.count("@Test") >= 24,
      f"count={test_src.count('@Test')}")
wf = read(".github/workflows/build-apk.yml") or ""
for needle, label in [
    ("testDebugUnitTest", "D1 unit tests in CI"),
    ("lintDebug", "D2 lint in CI"),
    ("assembleDebug", "build APK in CI"),
    ("bundleRelease", "AAB bundle for Play in CI"),
    ("apksigner", "D4 APK signature verification"),
    ("android-emulator-runner", "D3 emulator functional test"),
    ("agent_supervisor_checks.py", "supervisor gate before build"),
    ("Game Boost", "GitHub Release published (title uses $TAG from versionName)"),
]:
    check("D CI", label, needle in wf)

print("Agent D3 - Real Brawl Stars game test")
gw = read(".github/workflows/game-emulator-test.yml") or ""
check("D3 Game", "game workflow: apkeep download + arm64 emulator", "apkeep" in gw and "arm64-v8a" in gw)
check("D3 Game", "game script tests real package per preset", has(
    "scripts/game_emulator_test.sh", "com.supercell.brawlstars") and has(
    "scripts/game_emulator_test.sh", "launch_game_observe"))

print("Agent C4 - Game Boost (v12)")
check("C4 Boost", "game catalog + boost screen present", has(
    "app/src/main/java/com/brawldns/app/GameCatalog.kt", "com.supercell.brawlstars") and has(
    "app/src/main/java/com/brawldns/app/BoostActivity.kt", "buttonBoost"))
check("C4 Boost", "service endpoint steering + boost prefs", has(
    "app/src/main/java/com/brawldns/app/DnsVpnService.kt", "steerWithOptimizer") and has(
    "app/src/main/java/com/brawldns/app/Prefs.kt", "boost_game_id"))
check("C4 Boost", "dns answer ip patching helpers", has(
    "app/src/main/java/com/brawldns/app/DnsPacket.kt", "patchFirstAnswerIp") and has(
    "app/src/main/java/com/brawldns/app/VpnState.kt", "recordBoostEndpoint"))
check("C4 Lag v14", "lag session recorder present", has(
    "app/src/main/java/com/brawldns/app/LagSession.kt", "object LagSession") and has(
    "app/src/main/java/com/brawldns/app/LagSession.kt", "recordProbe"))
check("C4 Lag v14", "service lag sampler + query forwarding", has(
    "app/src/main/java/com/brawldns/app/DnsVpnService.kt", "startLagSampler") and has(
    "app/src/main/java/com/brawldns/app/VpnState.kt", "LagSession.recordQuery"))
check("C4 Lag v14", "boost screen lag summary + share", has(
    "app/src/main/java/com/brawldns/app/BoostActivity.kt", "shareLagReport") and has(
    "app/src/main/res/layout/activity_boost.xml", "buttonShareLag"))
check("C4 Lag v14", "lag unit tests present", has(
    "app/src/test/java/com/brawldns/app/LagSessionTest.kt", "summarize_basic"))
check("C4 LagDoctor v15", "lag diagnosis engine present", has(
    "app/src/main/java/com/brawldns/app/LagDiagnosis.kt", "object LagDiagnosis") and has(
    "app/src/main/java/com/brawldns/app/LagDiagnosis.kt", "ROUTE_CONGESTED"))
check("C4 LagDoctor v15", "egress exit fetch + near-colo logic", has(
    "app/src/main/java/com/brawldns/app/EgressInfo.kt", "object EgressInfo") and has(
    "app/src/main/java/com/brawldns/app/EgressInfo.kt", "isNearColo") and has(
    "app/src/main/java/com/brawldns/app/DnsVpnService.kt", "startEgressFetch"))
check("C4 LagDoctor v15", "boost verdict line + report diagnosis", has(
    "app/src/main/java/com/brawldns/app/BoostActivity.kt", "refreshLagVerdict") and has(
    "app/src/main/res/layout/activity_boost.xml", "textLagVerdict") and has(
    "app/src/main/java/com/brawldns/app/LagSession.kt", "LagDiagnosis.diagnose"))
check("C4 LagDoctor v15", "v15 unit tests present", has(
    "app/src/test/java/com/brawldns/app/V15FeaturesTest.kt", "diagnose_congested"))
check("C4 RouteOpt v16", "continuous route optimizer present", has(
    "app/src/main/java/com/brawldns/app/RouteOptimizer.kt", "class RouteOptimizer") and has(
    "app/src/main/java/com/brawldns/app/DnsVpnService.kt", "startRouteOptimizer") and has(
    "app/src/main/java/com/brawldns/app/DnsVpnService.kt", "harvestCandidates"))
check("C4 RouteOpt v16", "optimizer live steering without query-path probes", has(
    "app/src/main/java/com/brawldns/app/DnsVpnService.kt", "steerWithOptimizer") and has(
    "app/src/main/java/com/brawldns/app/BoostActivity.kt", "refreshRouteOptimizer") and has(
    "app/src/main/res/layout/activity_boost.xml", "textRouteOptimizer"))
check("C4 RouteOpt v16", "v16 unit tests present", has(
    "app/src/test/java/com/brawldns/app/V16FeaturesTest.kt", "pickBest_hysteresis"))
check("C4 Relay v17", "udp relay codec + tunnel present", has(
    "app/src/main/java/com/brawldns/app/RelayCodec.kt", "buildTcpRst") and has(
    "app/src/main/java/com/brawldns/app/DnsVpnService.kt", "RelayTunnel started") and has(
    "app/src/main/java/com/brawldns/app/DnsVpnService.kt", "harvestRouteIps"))
check("C4 Relay v17", "relay server script + prefs + ui", has(
    "relay/brawldns_relay.py", "create_datagram_endpoint") and has(
    "app/src/main/java/com/brawldns/app/Prefs.kt", "relay_enabled") and has(
    "app/src/main/res/layout/activity_boost.xml", "switchRelay"))
check("C4 Relay v17", "v17 unit tests present", has(
    "app/src/test/java/com/brawldns/app/V17FeaturesTest.kt", "buildTcpRst_fieldsAndChecksums"))
check("C4 Warp v18", "wireguard tunnel dep + desugaring in build.gradle", has(
    "app/build.gradle", "com.wireguard.android:tunnel") and has(
    "app/build.gradle", "coreLibraryDesugaringEnabled true"))
check("C4 Warp v18", "warp client registration + profile present", has(
    "app/src/main/java/com/brawldns/app/WarpClient.kt", "v0a5641") and has(
    "app/src/main/java/com/brawldns/app/WarpClient.kt", "wireGuardEndpoint") and has(
    "app/src/main/java/com/brawldns/app/WarpClient.kt", "buildProfileText"))
check("C4 Warp v18", "service warp mode wires GoBackend + fallback", has(
    "app/src/main/java/com/brawldns/app/DnsVpnService.kt", "startWarpMode") and has(
    "app/src/main/java/com/brawldns/app/DnsVpnService.kt", "GoBackend") and has(
    "app/src/main/java/com/brawldns/app/DnsVpnService.kt", "WarpTunnel FALLBACK"))
check("C4 Warp v18", "warp prefs default-on + ui + strings", has(
    "app/src/main/java/com/brawldns/app/Prefs.kt", "warp_enabled") and has(
    "app/src/main/res/layout/activity_boost.xml", "switchWarp") and has(
    "app/src/main/res/values/strings.xml", "warp_status_on") and has(
    "app/src/main/res/values-en/strings.xml", "warp_status_on"))
check("C4 Warp v18", "v18 unit tests + workflow v18 tag present", has(
    "app/src/test/java/com/brawldns/app/V18FeaturesTest.kt", "endpointStripsPlaceholderPortV6") and has(
    ".github/workflows/build-apk.yml", "v18.*"))
check("C4 Warp v19", "warp traffic probe + auto-fallback present", has(
    "app/src/main/java/com/brawldns/app/DnsVpnService.kt", "warpProbeThroughTunnel") and has(
    "app/src/main/java/com/brawldns/app/DnsVpnService.kt", "traffic-probe-failed") and has(
    ".github/workflows/build-apk.yml", "v19.*"))
check("C4 Warp v19", "boost screen card redesign present", has(
    "app/src/main/res/layout/activity_boost.xml", "MaterialCardView") and has(
    "app/src/main/res/values/themes.xml", "BoostCard"))
check("C4 Warp v20", "one-button home: big toggle starts boost+warp in background", has(
    "app/src/main/res/layout/activity_main.xml", "buttonToggle") and has(
    "app/src/main/res/layout/activity_main.xml", "150dp") and has(
    "app/src/main/java/com/brawldns/app/MainActivity.kt", "EXTRA_WARP") and has(
    ".github/workflows/build-apk.yml", "v20.*"))
check("C4 Warp v21", "iran dns autopick + dual warp probe", has(
    "app/src/main/java/com/brawldns/app/DnsPreset.kt", "IRANIAN_IDS") and has(
    "app/src/main/java/com/brawldns/app/DnsPreset.kt", "37.32.5.60") and has(
    "app/src/main/java/com/brawldns/app/DnsVpnService.kt", "supercell.com") and has(
    ".github/workflows/build-apk.yml", "v21.*"))
check("C4 Warp v22", "lagzero+shelter dns presets from reverse engineering", has(
    "app/src/main/java/com/brawldns/app/DnsPreset.kt", "95.38.132.152") and has(
    "app/src/main/java/com/brawldns/app/DnsPreset.kt", "91.92.249.227") and has(
    ".github/workflows/build-apk.yml", "v22.*"))
check("C4 Warp v23", "bugfixes: queries manifest + manual dns sticks + benchmark failsafe", has(
    "app/src/main/AndroidManifest.xml", "com.supercell.brawlstars") and has(
    "app/src/main/java/com/brawldns/app/BoostActivity.kt", "switchDnsAuto") and has(
    "app/src/main/java/com/brawldns/app/MainActivity.kt", "proceedOnce") and has(
    ".github/workflows/build-apk.yml", "v23.*"))
check("C4 Warp v24", "connecting state + fast warp fail + button-ON regression", has(
    "app/src/main/java/com/brawldns/app/VpnState.kt", "fun setStarting") and has(
    "app/src/main/java/com/brawldns/app/WarpClient.kt", "connectTimeout = 4_000") and has(
    "scripts/emulator_test.sh", "BUTTON_ON_OK") and has(
    ".github/workflows/build-apk.yml", "v24.*"))
check("C4 Warp v25", "usable-response racing + doh benchmark (udp53 hijack fix)", has(
    "app/src/main/java/com/brawldns/app/DnsVpnService.kt", "isUsableResponse") and has(
    "app/src/main/java/com/brawldns/app/DnsBenchmark.kt", "dohPing") and has(
    ".github/workflows/build-apk.yml", "v25 fixes"))
check("C4 Diag v26", "diagnostic logs (per-leg outcomes, events, headline verdict)", has(
    "app/src/main/java/com/brawldns/app/DiagLog.kt", "object DiagLog") and has(
    "app/src/main/java/com/brawldns/app/DnsVpnService.kt", "classifyLeg") and has(
    "app/src/main/java/com/brawldns/app/DiagAnalyzer.kt", "PORT53_BLOCKED") and has(
    "app/src/main/res/layout/activity_logs.xml", "textDiagSummary") and has(
    "app/src/main/java/com/brawldns/app/BoostActivity.kt", "PORT53_BLOCKED") and has(
    ".github/workflows/build-apk.yml", "v26.*"))
check("C4 Runtime v15", "droidloom/redroid game-test workflow present", has(
    ".github/workflows/droidloom-game-test.yml", "droidloom_game_test.sh") and has(
    "scripts/droidloom_game_test.sh", "DROIDLOOM_RESULT"))
check("C4 Runtime v15", "emulator + MENA lag research docs present",
      os.path.isfile(os.path.join(ROOT, "docs/BRAWL_EMULATOR_RESEARCH.md")) and
      os.path.isfile(os.path.join(ROOT, "docs/MENA_BRAWL_LAG_RESEARCH.md")))

# ---------------------------------------------------------------- Agent E
print("Agent E - Research (clean-room)")
for rel, label in [
    ("docs/RESEARCH_PREMIUM_APPS.md", "E premium-apps research doc"),
    ("docs/XIAOMI_INSTALL_FAQ.md", "A4 Xiaomi install FAQ doc"),
    ("docs/agents/00-MASTER.md", "agent hierarchy doc"),
    ("AGENTS.md", "root AGENTS.md"),
]:
    check("E Docs", label, os.path.isfile(os.path.join(ROOT, rel)))
for agent_file in ["A-build-xiaomi.md", "B-dns-engine.md", "C-premium-ui.md",
                   "D-qa-ci.md", "E-research.md"]:
    check("E Docs", f"sub-agent checklist {agent_file}",
          os.path.isfile(os.path.join(ROOT, "docs/agents", agent_file)))

# ------------------------------------------------------------- Security gate
print("Security gate (A2)")
bad = []
for dirpath, dirs, files in os.walk(ROOT):
    if ".git" in dirpath.split(os.sep):
        continue
    dirs[:] = [d for d in dirs if d != ".git"]
    for f in files:
        if f.endswith((".jks", ".keystore")) or f == "keystore.properties":
            bad.append(os.path.join(dirpath, f))
check("A2 Security", "no keystore/private-key files in repo", not bad, str(bad))
key_text = has("app/build.gradle", "BEGIN PRIVATE KEY")
check("A2 Security", "no embedded private keys", not key_text)

print(f"\n{PASSES} checks passed, {len(FAILURES)} failed")
if FAILURES:
    print("FAILURES:")
    for f in FAILURES:
        print(" -", f)
    sys.exit(1)
print("ALL SUPERVISOR AGENTS: PASS")
