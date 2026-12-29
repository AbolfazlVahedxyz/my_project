# Agent D — QA / CI (supervisor)

| Sub-agent | Owns | v10 checklist | Status |
|---|---|---|---|
| D1 Unit tests | `app/src/test/...` | packet checksum/header vectors, question parse, blocked answers (A/AAAA/NXDOMAIN), filter rules incl. lookalike domains, preset/IP validation, IPv6 packet+checksum, TCP framing, TTL cache (v11: 25 tests) | ✅ CI |
| D2 Lint | `lintDebug` step | report uploaded as artifact (non-blocking until baseline is clean) | ✅ CI |
| D3 Emulator | `scripts/emulator_test.sh`, `ui_tap.py` | API 33 emulator: install → pick Cloudflare card → real VPN consent dialog → service running → hostname resolves via tunnel → zero crashes; screenshots/dumps archived | ✅ CI |
| D4 APK verify | workflow verify step | `apksigner verify --print-certs` + `aapt2 dump badging`, SHA-256 published with the release | ✅ CI |
| D5 Supervisor gate | `scripts/agent_supervisor_checks.py` | A–E static checklists + "no keystore in git" security gate run before every build | ✅ CI |

Pipeline: `.github/workflows/build-apk.yml`
`supervisors → build (tests, debug+release APK, AAB, release v10.0) → emulator-smoke`
