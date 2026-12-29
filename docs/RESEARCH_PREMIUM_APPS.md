# Premium DNS apps — clean-room research (Agent E)

Feature-level analysis of the reference apps below, used to design
BrawlDNS v10. **Clean-room rule:** concepts and user-visible features were
studied from public docs/listings/open-source READMEs; all implementation
here is original Kotlin written for this repo. No proprietary code, assets,
strings or APK contents were copied or decompiled.

| App | What it does well (public feature set) | Licence/source | Adopted in BrawlDNS v10 |
|---|---|---|---|
| **Intra** (Jigsaw/Google) | DNS-over-HTTPS for all lookups, per-server settings, query log, simple on/off UX | Apache-2.0, open source | DoH mode (B3), query log + counters (C3), preset picker |
| **Nebulo** | DoH + DoT + DoH3, DNS cache, custom blocklists (multi-format), DNS speed test, query logging, no analytics, battery-light | GPL-3.0, open source | Speed benchmark (B5), built-in blocklist filter (B4), DoH (B3). DoT/DoH3/cache: roadmap |
| **personalDNSfilter** | Local domain filtering from blocklists (answers with loopback), DoH/DoT/UDP upstreams, QS tile, Android + desktop Java | GPL-2.0, open source | Local blocked answers A→0.0.0.0 (B4), QS tile (C4), multi-upstream presets |
| **RethinkDNS** | Encrypted DNS + blocklists + per-app firewall + WireGuard in one local VPN | Apache-2.0, open source | Encrypted-DNS + blocklist concepts only; firewall/WireGuard out of scope |
| **Blokada** | One-tap ad/tracker blocking hostlists, allowlists, counters | Mixed/open components | Block counters in UI (C3), filter toggle (B4) |
| **Cloudflare 1.1.1.1** | Minimal UX, instant connect, speed/privacy positioning | Proprietary (behaviour only) | One-tap toggle UX, Cloudflare preset with DoH endpoint |

## Feature gap analysis → v10 scope
- ✅ Encrypted upstream (DoH) with graceful UDP fallback — B3
- ✅ DNS speed benchmark + "pick fastest" — B5
- ✅ On-device ad/tracker filter with local answers — B4
- ✅ Query log + blocked/uptime counters (memory-only) — C3
- ✅ Quick Settings tile + boot reconnect — C4/C5
- ✅ Iranian gaming presets (Shecan/Electro/Begzar/Radar) + global presets — E
- ✅ Xiaomi/HyperOS install & battery guidance in-app — A4
- ✅ v11 implemented: IPv6 interception, TTL cache, game prefetch, auto-best server, watchdog failover, DoT + TCP fallbacks, split-tunnel exclusions.
- ⏭ Still roadmap: user-importable blocklists (URL/file), per-app allow-list mode with full forwarding, DoH3/QUIC.

## Tooling (Agent A1 / D) used to build this the premium way
- Kotlin 1.9.22 + Android Gradle Plugin 8.2.2 + Gradle 8.2 wrapper (pinned)
- JDK 17 (Temurin) on GitHub Actions, Android SDK platform 34 / build-tools 34
- `apksigner` + `aapt2` verification on every build (D4)
- Android Lint + JVM unit tests + API-33 emulator functional test (D1–D3)
- R8 minification + resource shrinking for the release APK, AAB for Play
