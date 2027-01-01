# v18 — Built-in WARP tunnel (the VPN fix, inside the app)

## Why

User report after v15 (Lag Doctor), v16 (RouteOptimizer) and v17 (BYO-VPS
relay): *"still lagging — but when I turn on a VPN the lag is gone, so the
app must be able to do it too."* They were right about the mechanism: a VPN
changes the **route** (traffic exits through a different network), while
DNS steering can only change the **answer**. Middle-East lag on many ISPs is
a broken/congested direct route to the game servers (hot-potato peering,
cable cuts, peak-hour filtering) — the only in-app fix that reliably works
is to carry the traffic through a tunnel whose exit point has a good route,
exactly what a VPN does.

v18 therefore embeds a real WireGuard tunnel to **Cloudflare WARP** in the
app: tap BOOST → the app registers a free WARP device, starts a WireGuard
tunnel through the nearest Cloudflare edge, and all traffic (game included)
exits there. No VPS, no manual setup, no account.

## How it works

1. **Keypair** — a Curve25519 keypair is generated once with the official
   WireGuard library (`com.wireguard.crypto.KeyPair`) and the private key is
   stored only in the app's SharedPreferences. Only the *public* key ever
   leaves the device.
2. **Registration** (`WarpClient`, same public protocol as the open-source
   `wgcf` tool and the official 1.1.1.1 app):
   - `POST https://api.cloudflareclient.com/v0a5641/reg` with the public key,
     device model, RFC3339 `tos` timestamp, `key_type=curve25519`,
     `tunnel_type=wireguard`, headers `User-Agent: 1.1.1.1/6.38.9-5641
     (Android 16.0.0)` / `CF-Client-Version: a-6.38.9-5641`.
   - `GET /v0a5641/reg/{deviceId}` (Bearer token) returns the device config:
     tunnel IPv4/IPv6 addresses, peer public key, endpoint host/ports.
   - Endpoint selection mirrors wgcf test-for-test (explicit host wins;
     placeholder `:0` ports stripped; port = `ports[0]` else 2408; IPv6
     bracketed).
3. **Profile** — standard wgcf-style WireGuard config: the device addresses
   as /32 + /128, DNS 1.1.1.1/1.0.0.1, **MTU 1280**, `AllowedIPs =
   0.0.0.0/0, ::/0` (full tunnel), `PersistentKeepalive = 25`.
4. **Tunnel** — `GoBackend` from the official
   `com.wireguard.android:tunnel` library (Maven Central) establishes the
   TUN via its own `GoBackend$VpnService` (auto-merged from the library
   manifest). The app's existing one-time VPN consent covers it
   (`VpnService.prepare()` before first use, same as before). Our own
   `DnsVpnService` TUN is **not** established in this mode — Android allows
   only one active VPN.
5. **Proof** — after `setState(UP)` the service forces one DNS packet
   through the new TUN to trigger the WireGuard handshake immediately, then
   polls statistics: a handshake timestamp within 10 s proves the tunnel is
   really carrying traffic. A 3 s telemetry loop publishes handshake age +
   RX/TX byte counters to the Boost screen and the lag report
   (`WarpTunnel UP`, `WarpTunnel stats hsAge=…` logcat lines).

## Fallback (never break the game)

WARP mode is entered only from BOOST with the WARP switch on (**on by
default**). If anything fails — no VPN consent, registration blocked,
network error, no handshake in 10 s — the service logs `WarpTunnel
FALLBACK`, downs the tunnel and falls back to the exact v17 path (direct /
user-relay TUN). The Boost screen shows "WARP unavailable; direct route
active". Turning the WARP switch **off** restores pure v17 behavior.

## Privacy / storage

- Stored locally: WireGuard private key, WARP device id + access token
  (all in `brawldns_prefs`). Nothing is uploaded except the registration
  request to Cloudflare (public key + device model + timestamp) and the
  normal WireGuard handshake traffic.
- A stale device registration (404/401/403) transparently re-registers with
  the same keypair.
- minSdk raised 21 → 24: the WireGuard tunnel library requires API 24+
  (Android 7, 2016 — effectively universal today).

## UI

Boost screen gains a **"Built-in WARP tunnel"** section above the relay
section: switch (default on) + live status line (handshake age, ↓/↑ MB, or
connecting/down/fallback message, color-coded). Lag reports include a
`warp tunnel:` evidence line.

## Tests

- `V18FeaturesTest` (JVM): register payload fields, RFC3339 timestamp,
  endpoint selection (all five wgcf cases + host-wins), CF response parsing,
  profile template (MTU/AllowedIPs/keepalive/address forms).
- Emulator CI: after the v16/v17 scenarios, force-stops the app and starts
  BOOST with `warp_on=true`; asserts `WarpTunnel UP` **or** `WarpTunnel
  FALLBACK` evidence in logcat and zero `FATAL EXCEPTION`s (registration may
  legitimately be blocked from some datacenter IPs — the fallback path must
  still come up clean).

## Known limits

- Cloudflare may block datacenter-style registrations (TLS/client
  fingerprinting); Android's own TLS stack is used, and any block triggers
  the direct fallback instead of a broken connection.
- Full-tunnel mode replaces the v16 DNS steering and v17 relay while on
  (that's the point of a VPN); turn the switch off to use them.
- One WARP device per install (free tier); re-registration reuses the same
  keypair so the device identity is stable across restarts.

## v19 addendum — traffic-verified tunnel + Boost redesign

Field report on v18: on some ISPs the WireGuard handshake completes but the
endpoint path is throttled/killed right after it, leaving a "healthy"
full-tunnel carrying no traffic — the game then cannot even log in. v19
therefore trusts **traffic, not the handshake**:

- At startup, after the handshake, the service probes a real TCP connect
  through the tunnel (1.1.1.1:443, unprotected socket). Three failed tries
  → immediate fallback to the v17 direct/relay TUN (`traffic-probe-failed`).
- The 3 s stats loop re-probes every cycle; three consecutive failures tear
  the tunnel down and restart direct (`traffic-probe-failed-x3`), so a
  tunnel that dies mid-session recovers in seconds instead of stranding
  the user offline. Lag-report warp lines now include `probe=ok|fail`.
- The Boost screen was redesigned around Material cards (shared `BoostCard`
  style), a prominent BOOST button and cyan-tinted selection rows; all view
  ids are unchanged.

## v20 addendum — one-button home screen

User request: a single big ON/OFF button in the middle, everything else in
the background. The home screen is now just the title, status, one giant
150dp ON/OFF MaterialButton and a one-line background status (WARP
verified / WARP fallback → direct / direct DNS). Tapping it runs the full
automatic stack: background preset benchmark (auto-best), BOOST on, WARP
on (per prefs, default on) with the v19 traffic probe + direct fallback.
No scrolling, no server cards, no mode radios on the home screen.
Advanced controls (relay, game/route pickers, lag evidence) remain on the
Boost screen behind a small footer link next to logs/excluded-apps/help.
The old granular controls (mode radios, filter/boot/failover/prefetch
switches, custom DNS field) keep their saved prefs and defaults — they are
simply no longer surfaced on the home screen.

## v21 addendum — Iran DNS auto-pick + dual-target tunnel probe

Field report: from inside Iran the game would not even open with any DNS.
Two causes: (1) auto-best used raw answer speed, but foreign resolvers
(Cloudflare/Google) are commonly hijacked/redirected by Iranian ISPs —
they answer example.com fast yet return filtered answers for Supercell,
so the game never connects; (2) the tunnel probe only checked
1.1.1.1, so a WARP egress that Supercell refuses still looked healthy.
v21: new Iranian presets (Zeus 37.32.5.60, Shelter 94.103.125.157,
Electro new set 78.157.108.21, Vanilla 10.139.177.21) join
Shecan/Electro/Begzar/403/Radar/XoDNS in `DnsPresets.IRANIAN_IDS`;
auto-best now prefers the fastest *answering* Iranian resolver (foreign
only if none answer); the WARP traffic probe requires both 1.1.1.1:443
and supercell.com:443 through the tunnel, else it falls back to
direct+Iranian DNS. Note: 10.202.x/10.139.x resolvers only answer on
Iranian ISP connections by design.

## v23 addendum — field bugfixes (not-installed, manual DNS, stuck ON)

User field reports: (1) Boost screen claimed Brawl Stars was not
installed; (2) manual DNS choice was overridden by home auto-best;
(3) the ON button sometimes never started the VPN. Root causes/fixes:
Android 11+ package visibility — missing `<queries>` made
getPackageInfo/getLaunchIntentForPackage fail for installed games;
manual route picks in Boost now set auto-best off (switchDnsAuto, and
the pick sticks across home-screen ONs); benchmark completion is
failsafe-guarded (proceed exactly once, 6s timeout, probe exceptions
cannot lose the callback) and establish() failures now surface on the
home status line via VpnState.lastError instead of failing silently.

## v24 addendum — connecting state (button looked dead during WARP startup)

Field report: big button "stays OFF, nothing changes; most buttons don't
work" (the v23 not-installed fix itself was confirmed working). Root
cause: during WARP registration + handshake + probe (up to ~a minute on
filtered networks) `isRunning` stays false, so the home button kept
showing OFF with no progress indication, and a second tap restarted the
whole slow negotiation. v24: VpnState.starting flag — launchers set it
before startForegroundService; the big button shows a connecting state
(tap again to cancel) in both Main and Boost screens; WarpClient
timeouts tightened (4s connect / 6s read) and the startup probe reduced
to 2 tries x 1.5s so blocked networks fall back to direct+Iranian DNS
in seconds; proceedOnce ignores destroyed activities. The emulator
suite now asserts the button actually reaches ON (BUTTON_ON_OK).

## v25 addendum — UDP/53 hijack (from user DNS-log screenshot)

The user emailed a screenshot of LogsActivity (2027-01-01 16:23): almost
every query FAILed — mostly at the full 3700ms upstream timeout
(3000ms + 700ms grace), some fast at 600-2500ms, one OK at 138ms. All
Supercell hosts (game.brawlstarsgame.com, collector.snowplow.supercell.com,
cdn.id.supercell.com, ...) failed, so the game could not resolve its
servers. Diagnosis: on this network port 53 is intercepted — the ISP
resolver either never answers (timeout) or answers fast with
SERVFAIL-class errors; since v13 racing already forwarded the first
non-null packet, error answers also short-circuited. v25 fixes the
upstream path: DoH and DoT legs now always race (any mode) when the
preset offers them, only well-formed NOERROR/NXDOMAIN answers matching
the query ID can win (isUsableResponse), the latch completes as soon as
every leg finished so dead networks fail fast, pingUdp rejects non-zero
rcodes, and auto-best benchmarking falls back to per-preset DoH probing
(dohPing) so presets with working HTTPS transports win even when
UDP/53 is dead.

## v26 diagnostics — logs that say WHERE the problem is (2027-01-01)
Motivated by the same field screenshot as v25: the old log line
"[FAIL 3700ms]" carried no cause, so a user screenshot could not localize
the fault without guessing. v26 instruments every layer:
- DNS legs are labelled (udp:<ip>/tcp:<ip>/doh/dot) and each leg's outcome
  is classified (ok, nxdomain, timeout, conn-fail, rcode=SERVFAIL/REFUSED/
  FORMERR/NOTIMP, garbage, wrong-id, not-response, error, pending).
  Winning answers record transport + rcode in the query log; total
  failures record the full per-leg breakdown ("udp:timeout,doh:timeout,
  dot:conn-fail"). Cache/filter answers are labelled too.
- Logs screen: headline verdict (DiagAnalyzer) in Persian naming the
  fault — port-53 blocked but DoH/DoT answering, ISP SERVFAIL hijack,
  no DNS path at all, healthy, partial — plus OK/FAIL/blocked counts,
  per-transport wins and the top failure cause. Auto-refreshes every 2.5s.
- DiagLog events: VPN start/establish/up, WARP config/handshake/traffic
  probe per target (1.1.1.1 vs supercell separately)/fallback reason,
  watchdog probe failures + auto-failover, benchmark per-preset UDP/DoH
  results and the chosen preset.
- Lag report gains transports summary (wins per transport, rcodes,
  failure causes) + diag event tail; LagDiagnosis gains PORT53_BLOCKED
  and NO_DNS_PATH verdicts (only when transport counters are supplied).
- One-tap share on the Logs screen sends the complete text report
  (paste into chat/e-mail instead of screenshots).
