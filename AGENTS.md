# AGENTS.md — BrawlDNS agent hierarchy

This repo is maintained by a supervisor/sub-agent hierarchy. Every supervisor
owns a checklist under `docs/agents/` and a fast static gate in
`scripts/agent_supervisor_checks.py` (run in CI before every build).

```
Supervisor TL (release owner)
├── Agent A — Build & Xiaomi installability      docs/agents/A-build-xiaomi.md
│   ├── A1 Gradle/JDK/toolchain
│   ├── A2 Signing (stable keystore via secrets, never in git)
│   ├── A3 Manifest / SDK levels / adaptive icon
│   └── A4 Xiaomi/HyperOS install help (in-app + docs/XIAOMI_INSTALL_FAQ.md)
├── Agent B — Core DNS engine                    docs/agents/B-dns-engine.md
│   ├── B1 Packet parser (IPv4/UDP/DNS, unit-tested)
│   ├── B2 UDP forwarder (bounded pool, protected sockets)
│   ├── B3 DNS-over-HTTPS client (RFC 8484, UDP fallback)
│   ├── B4 On-device ad/tracker filter (local answers)
│   ├── B5 Speed benchmark (UDP latency probe)
│   ├── B6 TTL DNS cache + game prefetch
│   ├── B7 DoT (853) + TCP/53 fallbacks
│   └── B8 Watchdog auto-failover + IPv6 interception
├── Agent C — Premium UI/UX                      docs/agents/C-premium-ui.md
│   ├── C1 Material 3 dark design system
│   ├── C2 Persian + RTL (+ English strings)
│   ├── C3 Query log & live counters
│   ├── C4 Quick Settings tile
│   ├── C5 Auto-connect on boot
│   └── C6 Diagnostics + auto-best connect + split tunnel
├── Agent D — QA / CI                            docs/agents/D-qa-ci.md
│   ├── D1 JVM unit tests          D2 Android Lint
│   ├── D3 Emulator functional test D4 apksigner/aapt2 APK verification
│   └── D5 Supervisor gate (scripts/agent_supervisor_checks.py)
└── Agent E — Research, clean-room               docs/agents/E-research.md
    ├── E1 Intra (Jigsaw)          E2 Nebulo
    ├── E3 personalDNSfilter       E4 RethinkDNS / Blokada
    └── E5 Cloudflare 1.1.1.1      → docs/RESEARCH_PREMIUM_APPS.md
```

## Rules for anyone (human or agent) editing this repo
1. Run `python3 scripts/agent_supervisor_checks.py` — must print PASS.
2. Never commit a keystore/private key (`.gitignore` blocks it; CI gate checks).
3. Never copy code/assets from proprietary apps. Features are re-implemented
   clean-room (see docs/RESEARCH_PREMIUM_APPS.md for sources & licences).
4. Bump `versionCode`/`versionName` in `app/build.gradle` for every release.
5. Keep `minSdk 21` + `targetSdk 34` unless a supervisor updates A3 checks.
6. APKs are published to GitHub Releases only — never commit `*.apk`.
7. The tunnel is DNS-only (allowBypass). It is NOT a full VPN and does not
   hide the user's IP/location. Docs/UI must keep saying so honestly.
