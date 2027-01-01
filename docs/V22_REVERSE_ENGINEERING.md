# v22 — Reverse engineering Iranian gaming services

Field demand (2026-12-31): find out what GodPing, PollDNS, IranMojo,
Shelter, LagZero, DNSBox, GameRenter and AshnaPing actually use, how they
heal lag, and adopt whatever is legitimately adoptable. Findings:

## GodPing (godping.ir)
- **Type:** paid WireGuard VPN (Android app uses WireGuard; PPTP/L2TP too),
  NOT a DNS service for gameplay. DNS is only a secondary path for
  console downloads/updates.
- **Secret:** all entry servers are hosted **inside Iran**, 15+ routes
  (Plus tier adds Iran–Bahrain, Iran–UAE, Iran–Romania routings). The
  first hop stays domestic (fast, low-loss), then premium transit abroad.
  Fixed Iranian IP per account. Explicitly does not bypass filtering.
- **Verdict:** mechanism = WireGuard tunnel to nearby relays with better
  peering. Our free equivalent already ships: built-in Cloudflare WARP
  (v18) with v19/v21 traffic verification + fallback. GodPing's private
  relays/accounts cannot (and must not) be embedded.

## AshnaPing (ashnaping.ir)
- **Type:** paid WireGuard gaming configs + Android app with 24 routes in
  7 countries (Iran hub + Azerbaijan, Bulgaria, Germany, Finland,
  Turkey), per-game split tunnel, simultaneous Wi-Fi + 4G/5G bonding,
  4-level "packet protector" (redundancy), 5 GB free tier.
- **Verdict:** same relay model as GodPing plus dual-network bonding.
  Bonding needs two uplinks; a single-VPN Android app cannot bond
  Wi-Fi+cellular game traffic the same way (the OS owns both paths).
  Our DNS-layer multipath racing (v13) mirrors the redundancy idea
  where it is implementable.

## LagZero (lagzerotm.com)
- **Type:** multipath ping reducer app (Windows/Android): game traffic is
  sent over up to 4 paths at once; if one path slows or drops packets,
  the others keep the session alive. Plus a per-user private DNS for
  consoles (anti-sanction only) and a **public DNS pair
  95.38.132.152 / 95.38.132.153** (also listed by GameFA).
- **Adopted (v22):** LagZero public DNS preset added; multipath racing
  at the DNS layer already shipped in v13 (UDP primary + secondary +
  TCP legs race, first answer wins).

## PollDNS (poldns.ir)
- **Type:** smart anti-sanction DNS with an SNI-reading transparent
  proxy for ~100 store/launcher/login domains (Steam, Epic, Battle.net,
  PSN...). Gameplay traffic never touches their servers; ping unchanged,
  downloads stay direct. Filtered (not sanctioned) services are NOT
  unblocked. No public resolver IPs published (paid/free-trial account
  DNS).
- **Verdict:** login/store unblock only; nothing adoptable without an
  account, and gameplay lag is untouched by design.

## DNSBox (dnsbox.ir)
- **Type:** per-user registered-IP dedicated DNS (paid), anti-sanction
  answers for PSN/Xbox/Steam/Epic/Battle.net. Explicitly does not change
  in-game ping. IPs are assigned per account after registration.
- **Verdict:** same class as XoDNS/Shecan-Pro (already supported via
  presets); no public endpoints to embed.

## Shelter (sheltertm.com)
- **Type:** public gaming/anti-sanction DNS with several published sets.
  GameRenter's support pages list three working pairs:
  91.92.249.227/94.156.71.115, 91.92.245.189/91.92.255.40,
  94.156.66.16/94.156.66.26 (an older 94.103.125.157/158 pair also
  circulates).
- **Adopted (v22):** all three GameRenter sets added as presets
  (shelter1/2/3) alongside the existing shelter preset.

## GameRenter (gamerenter.ir)
- **Type:** game shop/support hub; publishes curated DNS lists
  (Electro, Radar, 403, Shelter sets) rather than operating a resolver.
- **Adopted:** its Shelter sets (above).

## IranMojo (iranmojo.com)
- **Type:** game store/blog. Their own support answers state DNS does
  not directly reduce ping; they recommend the usual public lists.
- **Verdict:** nothing proprietary to adopt.

## Bottom line
Iranian "no-lag" services are paid WireGuard relays with servers in
Iran and premium international routes (GodPing, AshnaPing), multipath
packet redundancy (LagZero, AshnaPing bonding), and anti-sanction DNS
(Shelter, LagZero DNS, PollDNS, DNSBox, Shecan, Electro, ...). BrawlDNS
v22 ships every legitimately adoptable piece: the full public Iranian
DNS catalog (14 Iranian presets, auto-pick prefers the fastest
answering Iranian resolver), DNS multipath racing since v13, and a
built-in WireGuard/WARP tunnel with traffic verification and automatic
direct fallback as the free relay equivalent. Private paid relays
cannot be embedded — that requires their accounts/servers.
