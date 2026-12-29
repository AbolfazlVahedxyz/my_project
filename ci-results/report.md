# V2Ray config report

* Iran reachability: check-host.net IR nodes (Tehran / Isfahan / Qom)
* Functional + throughput tests: GitHub Actions runner (ubuntu-latest)
* Minimum throughput gate: 4.0 Mbps

* rejected: {'site': 65, 'no_latency': 11, 'xray_start': 7, 'slow': 5, 'flake': 3, 'high_ping': 1}

| # | proto | server | exit | ping | IR ping | Telegram | speed | score |
|---|-------|--------|------|------|---------|---------|-------|-------|
| 1 | vless | 62.210.91.10:23576 | FR | 395ms | 81.4ms | 38.46Mbps | 39.04Mbps | 120.4 |
| 2 | ss | 82.38.31.185:8080 | NL | 308ms | 87.0ms | 41.53Mbps | 41.19Mbps | 124.5 |
| 3 | ss | 82.38.31.187:8080 | NL | 313ms | 88.4ms | 43.74Mbps | 42.71Mbps | 125.9 |
| 4 | ss | 82.38.31.186:8080 | NL | 309ms | 88.6ms | 42.95Mbps | 42.95Mbps | 126.1 |
| 5 | vless | 51.158.206.34:23576 | NL | 366ms | 89.1ms | 43.0Mbps | 41.31Mbps | 126.6 |
| 6 | vless | 51.158.206.26:23576 | NL | 372ms | 92.8ms | 42.75Mbps | 40.76Mbps | 130.3 |
| 7 | vless | 192.178.41.13:443 | DE | 377ms | 87.7ms | 32.85Mbps | 31.54Mbps | 135.3 |
| 8 | ss | 52.215.207.87:443 | DE | 295ms | 92.2ms | 40.78Mbps | 34.11Mbps | 136.2 |
| 9 | vless | 45.90.59.15:443 | CH | 437ms | 94.3ms | 35.66Mbps | 37.27Mbps | 136.4 |
| 10 | vless | 104.21.46.87:443 | DE | 528ms | 81.9ms | 31.73Mbps | 22.86Mbps | 147.5 |
| 11 | vless | 81.180.93.162:858 | RO | 897ms | 78.1ms | 22.65Mbps | 21.07Mbps | 149.3 |
| 12 | vless | 172.67.247.113:2083 | NL | 1333ms | 57.3ms | 18.11Mbps | 16.09Mbps | 150.5 |
| 13 | vless | 152.70.58.201:443 | NL | 478ms | 82.6ms | 15.93Mbps | 17.33Mbps | 176.8 |
| 14 | vless | 104.16.183.101:443 | JP | 656ms | 56.0ms | 11.36Mbps | 16.48Mbps | 188.0 |
| 15 | vless | 185.95.231.156:443 | US | 75ms | 163.6ms | 51.94Mbps | 103.42Mbps | 201.1 |
| 16 | vless | 209.200.246.148:443 | CA | 129ms | 169.7ms | 35.72Mbps | 127.01Mbps | 211.7 |
| 17 | vmess | 23.162.200.198:18000 | CA | 105ms | 174.7ms | 33.28Mbps | 105.27Mbps | 219.8 |
| 18 | vless | 11a3aet.al1.safetunn.shop:443 | NL | 594ms | 172.8ms | 26.81Mbps | 28.71Mbps | 228.7 |
| 19 | vless | 172.64.80.1:443 | JP | 502ms | 57.3ms | 8.22Mbps | 22.91Mbps | 239.8 |
| 20 | vless | de2.lalibobi.online:443 | DE | 547ms | 188.4ms | 25.26Mbps | 31.86Mbps | 247.8 |
| 21 | vless | 62.210.91.2:23576 | FR | 402ms | 104.1ms | 8.72Mbps | 22.92Mbps | 276.1 |
| 22 | vless | sync.2ml.bid:443 | JP | 1032ms | 151.5ms | 11.75Mbps | 18.65Mbps | 279.2 |
| 23 | vless | 195.211.96.208:443 | US | 296ms | 209.6ms | 20.43Mbps | 48.97Mbps | 283.0 |
| 24 | vmess | 84.17.41.2:18000 | US | 230ms | 228.5ms | 25.31Mbps | 43.41Mbps | 287.8 |
| 25 | vless | 15.204.97.216:23576 | US | 324ms | 242.9ms | 19.86Mbps | 50.36Mbps | 318.4 |
| 26 | vless | 04535dt.us8.h1clayd.click:443 | US | 1245ms | 229.6ms | 16.45Mbps | 19.21Mbps | 320.8 |
| 27 | vless | 15.204.97.219:23576 | US | 324ms | 237.0ms | 10.82Mbps | 48.98Mbps | 375.6 |
| 28 | vless | xinnusvpn.duckdns.org:8443 | NL | 775ms | 269.4ms | 11.87Mbps | 12.99Mbps | 395.8 |
| 29 | vmess | 172.111.146.64:80 | JP | 1303ms | 323.3ms | 13.76Mbps | 15.19Mbps | 432.3 |
| 30 | vmess | 134.195.196.211:18000 | CA | 108ms | 169.2ms | 5.5Mbps | 42.08Mbps | 441.9 |
| 31 | vless | 109.176.202.7:443 | DK | 438ms | 1093.4ms | 23.11Mbps | 30.32Mbps | 1158.3 |
| 32 | vless | 47.253.226.114:443 | US | 46ms | 168.4ms | 0.43Mbps | 11.3Mbps | 3656.8 |
