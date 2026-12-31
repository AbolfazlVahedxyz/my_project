# BrawlDNS relay server

`brawldns_relay.py` — a tiny UDP relay (Python 3.8+, stdlib only) that the
BrawlDNS app (v17+) sends game traffic through when the direct ISP route to
the game server is bad. Run it on your own cheap VPS near the game servers
(e.g. Istanbul or Frankfurt):

```bash
python3 brawldns_relay.py --host 0.0.0.0 --port 5353 --token 'your-secret-token'
```

Then in the app: Boost screen → «مسیر اختصاصی (رله)» → enter this server's
IP, port and the same token, enable the switch, tap BOOST.

Full guide (systemd unit, firewall, protocol, limits):
`docs/V17_RELAY.md` in the repo root.
