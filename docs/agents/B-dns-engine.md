# Agent B — Core DNS engine (supervisor)

| Sub-agent | Owns | v10 checklist | Status |
|---|---|---|---|
| B1 Packet parser | `DnsPacket.kt` | parse/verify IPv4+UDP+DNS, TXID, question (name/qtype) parsing, query builder, blocked-answer builder; all JVM unit-tested | ✅ |
| B2 UDP forwarder | `DnsVpnService.kt` | tun 10.0.0.2/32 + DNS 10.0.0.1 + /32 route + `allowBypass`, `protect()` upstream, bounded 16-thread pool, server switching without restart, `onRevoke` cleanup | ✅ |
| B3 DoH client | `DohClient.kt`, preset `dohUrl`s | RFC 8484 POST `application/dns-message`, 5 s timeouts, automatic UDP fallback; Cloudflare/Google/Quad9/AdGuard endpoints | ✅ |
| B4 Filter | `FilterEngine.kt` | built-in ad/tracker suffix list, subdomain-safe matching, local answers (A→0.0.0.0, AAAA→::, else NXDOMAIN), toggleable | ✅ |
| B5 Benchmark | `DnsBenchmark.kt` | one UDP probe per preset (example.com A, TXID-verified), "fastest" picker | ✅ |
| B6 Cache+prefetch | `DnsCache.kt`, service PREFETCH_DOMAINS | TTL-aware cache (TXID rewrite, LRU 512), game domains warmed at connect | ✅ v11 |
| B7 DoT/TCP | `TcpDns.kt`, `DnsPacket.frameTcpMessage` | UDP→TCP→DoH and DoT(853)→UDP→TCP fallbacks for throttled UDP/53 | ✅ v11 |
| B8 Watchdog/IPv6 | `DnsVpnService` watchdog, IPv6 tun fd00::/128 | probe every 20s, auto-failover after 2 failures; AAAA interception via fd00::1 | ✅ v11 |

Design notes:
- Pure packet logic (`DnsPacket`) has zero Android imports → fast CI unit tests.
- DoH sockets deliberately bypass the tun (only 10.0.0.1/32 is routed), so no
  loop; the system resolver still only ever talks to 10.0.0.1.
- IPv6 transport inside the tun is not tunnelled (v9 behaviour, kept):
  AAAA *queries* arrive over IPv4/UDP and are answered by the upstream;
  filtering answers AAAA locally with `::`.
- Honest scope: DNS-only tunnel. It changes DNS resolution, not the IP.
