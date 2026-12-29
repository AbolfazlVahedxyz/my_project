# Agent C — Premium UI/UX (supervisor)

| Sub-agent | Owns | v10 checklist | Status |
|---|---|---|---|
| C1 Design | `themes.xml`, `colors.xml`, `bg_header/bg_card`, adaptive icon | Material 3 dark navy + cyan/gold, card server picker with selection stroke, status pill, stats row | ✅ |
| C2 Persian/RTL | `values/strings.xml` (+ `values-en`), RTL layouts | full Persian UI, `supportsRtl=true`, English fallback resources | ✅ |
| C3 Logs & stats | `VpnState.kt`, `LogsActivity.kt` | query/blocked counters, uptime ticker, last-120 query log (domain, type, server, ms, OK/BLOCKED/FAIL), clear button; memory-only, no upload | ✅ |
| C4 QS tile | `DnsTileService.kt` | tile toggles tunnel, subtitle shows active server, opens app for first consent | ✅ |
| C5 Boot | `BootReceiver.kt`, Prefs boot switch | reconnect after reboot only if enabled + consent exists; Xiaomi Autostart hint | ✅ |
| C6 Diagnostics/auto | `MainActivity` diag line, auto-best toggle, `ExcludedApps.kt` dialog | live probe ms + Private-DNS state, benchmark-on-connect, split-tunnel exclusions | ✅ v11 |

Interactions: tapping a server card while connected restarts the tunnel with
the new server (no manual off/on). Custom-DNS field overrides presets;
tapping a preset clears the custom value. Private-DNS conflict is detected
via `LinkProperties.privateDnsServerName` and warned inline.
