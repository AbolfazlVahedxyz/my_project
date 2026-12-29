# Agent E — Research / clean-room reverse engineering (supervisor)

Method: study **public documentation, store listings and open-source
behaviour** of premium DNS apps, then re-implement the *features* from
scratch in original Kotlin. No proprietary APK is decompiled, no code or
assets are copied. Full table: `docs/RESEARCH_PREMIUM_APPS.md`.

| Sub-agent | Studied | Adopted into BrawlDNS v10 |
|---|---|---|
| E1 Intra (Jigsaw) | DoH-only tunnel, query log, server picker | DoH mode (B3), query log + counters (C3) |
| E2 Nebulo | DoH/DoT/DoH3, cache, blocklists, speed test, logs | speed benchmark (B5), blocklist filter (B4), DoH (B3) |
| E3 personalDNSfilter | local blocklists→loopback answers, QS tile, DoT/DoH upstreams | local blocked answers (B4), QS tile (C4) |
| E4 RethinkDNS / Blokada | firewall-first scope; encrypted DNS + blocklists | blocklists only — per-app firewall intentionally out of scope |
| E5 Cloudflare 1.1.1.1 | one-tap simplicity, preset picker UX | card picker + big toggle (C1) |

Licence guardrail: E1–E5 code is never vendored here. If a future feature
needs third-party code, it must be licence-compatible (Apache-2.0/MIT) and
credited in this file.
