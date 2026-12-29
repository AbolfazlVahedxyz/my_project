# V2Ray config report

* Iran reachability: check-host.net IR nodes (Tehran / Isfahan / Qom)
* Functional + throughput tests: GitHub Actions runner (ubuntu-latest)
* Minimum throughput gate: 2.0 Mbps

* rejected: {'site': 16, 'no_latency': 7, 'slow': 3, 'xray_start': 1, 'high_ping': 1}

| # | proto | server | exit | ping | IR ping | Telegram | speed | score |
|---|-------|--------|------|------|---------|---------|-------|-------|
| 1 | vless | 62.210.91.10:23576 | FR | 384ms | 81.4ms | 38.96Mbps | 38.66Mbps | 120.2 |
| 2 | ss | 82.38.31.198:8080 | NL | 1483ms | 87.8ms | 42.68Mbps | 42.59Mbps | 125.3 |
| 3 | vless | 11a3aet.al1.safetunn.shop:443 | NL | 694ms | 172.8ms | 22.38Mbps | 30.96Mbps | 239.8 |
| 4 | vmess | authority-thirty-follow-been.trycloudflare.com:443 | CA | 429ms | 169.8ms | 20.29Mbps | 30.19Mbps | 243.7 |
| 5 | ss | 173.244.56.9:443 | US | 183ms | 219.9ms | 21.64Mbps | 67.57Mbps | 289.2 |
| 6 | vless | 04535dt.us8.h1clayd.click:443 | US | 1290ms | 229.6ms | 18.46Mbps | 19.27Mbps | 310.9 |
| 7 | vmess | 23.162.200.198:18000 | CA | 113ms | 174.7ms | 4.92Mbps | 45.18Mbps | 479.6 |
| 8 | vless | 15.204.97.219:23576 | US | 311ms | 237.0ms | 3.69Mbps | 47.4Mbps | 643.5 |
| 9 | vmess | 84.17.41.2:18000 | US | 224ms | 228.5ms | 3.29Mbps | 47.47Mbps | 684.4 |
