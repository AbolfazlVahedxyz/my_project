# Master agent map (v10.0)

| Supervisor | Sub-agents | Gate in CI | Status |
|---|---|---|---|
| TL — Release owner | A, B, C, D, E | `supervisors` job must pass before `build` | ✅ active |
| A — Build & Xiaomi | A1 Gradle, A2 Signing, A3 Manifest/SDK, A4 HyperOS help | static checks A* | ✅ v10 |
| B — DNS engine | B1 Packet, B2 UDP fwd, B3 DoH, B4 Filter, B5 Benchmark | static checks B* + unit tests | ✅ v10 |
| C — Premium UI | C1 Design, C2 RTL, C3 Logs/stats, C4 Tile, C5 Boot | static checks C* + emulator UI test | ✅ v10 |
| D — QA/CI | D1 Unit, D2 Lint, D3 Emulator, D4 APK verify, D5 Supervisor gate | full pipeline | ✅ v10 |
| E — Research | E1 Intra, E2 Nebulo, E3 personalDNSfilter, E4 Rethink/Blokada, E5 1.1.1.1 | doc existence + clean-room rule | ✅ v10 |

How it runs: GitHub Actions `Build BrawlDNS APK`
1. `supervisors` job — every agent above runs its static checklist
   (`scripts/agent_supervisor_checks.py`).
2. `build` job — unit tests, APK+AAB, lint, `apksigner`/`aapt2` verification,
   GitHub Release v10.0.
3. `emulator-smoke` job — installs the APK on Android 13 emulator, drives the
   real UI + VPN consent dialog, proves DNS resolves through the tunnel.

Release rule: a build ships only when all three stages are green.
