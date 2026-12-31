# V2Ray config report

* Iran reachability: check-host.net IR nodes (Tehran / Isfahan / Qom)
* Functional + throughput tests: GitHub Actions runner (ubuntu-latest)
* Minimum throughput gate: 4.0 Mbps

* rejected: {'xray_start': 59, 'site': 33, 'no_latency': 10, 'high_ping': 5, 'slow': 4, 'flake': 1}

| # | proto | server | exit | ping | IR ping | Telegram | speed | score |
|---|-------|--------|------|------|---------|---------|-------|-------|
| 1 | vless | 51.158.206.34:23576 | NL | 535ms | 89.1ms | 28.31Mbps | 28.25Mbps | 142.2 |
| 2 | vless | 45.137.201.245:443 | BG | 709ms | 53.9ms | 16.85Mbps | 16.24Mbps | 146.3 |
| 3 | vless | 62.210.91.10:23576 | FR | 547ms | 81.4ms | 23.07Mbps | 29.2Mbps | 146.4 |
| 4 | vless | 51.158.206.26:23576 | NL | 536ms | 92.8ms | 27.51Mbps | 27.51Mbps | 147.3 |
| 5 | vless | 193.111.124.139:443 | FR | 602ms | 87.0ms | 23.0Mbps | 25.88Mbps | 152.2 |
| 6 | vless | 45.137.201.93:443 | BG | 680ms | 60.3ms | 16.28Mbps | 17.26Mbps | 152.4 |
| 7 | vless | 57.128.159.177:443 | GB | 564ms | 93.2ms | 24.99Mbps | 24.15Mbps | 155.3 |
| 8 | vless | 45.90.59.15:443 | CH | 773ms | 94.3ms | 24.35Mbps | 23.68Mbps | 157.6 |
| 9 | vless | 104.21.46.87:443 | DE | 777ms | 81.9ms | 20.38Mbps | 19.81Mbps | 157.6 |
| 10 | vless | 91.92.49.181:443 | PL | 677ms | 89.7ms | 21.25Mbps | 21.78Mbps | 160.3 |
| 11 | vless | gdd-uk.ok-habits.xyz:443 | GB | 545ms | 98.1ms | 23.0Mbps | 26.89Mbps | 163.3 |
| 12 | vless | 82.41.188.67:443 | PL | 686ms | 107.0ms | 21.2Mbps | 20.44Mbps | 180.4 |
| 13 | vless | fi-outgress.cdn.msemse.ru:443 | FI | 1282ms | 82.0ms | 14.74Mbps | 14.51Mbps | 185.4 |
| 14 | vless | 185.95.231.156:443 | US | 247ms | 163.6ms | 39.19Mbps | 40.79Mbps | 201.9 |
| 15 | vless | 47.253.226.114:443 | US | 229ms | 168.4ms | 36.43Mbps | 65.9Mbps | 209.6 |
| 16 | vless | 209.200.246.148:443 | CA | 341ms | 169.7ms | 29.08Mbps | 43.54Mbps | 221.3 |
| 17 | vless | d-df.ok-habits.xyz:443 | DE | 575ms | 170.2ms | 27.19Mbps | 27.98Mbps | 225.4 |
| 18 | vmess | 23.162.200.198:18000 | CA | 212ms | 174.7ms | 26.9Mbps | 57.61Mbps | 230.5 |
| 19 | vless | clayfield.hobbybroken.com:443 | DE | 660ms | 180.6ms | 25.39Mbps | 25.73Mbps | 239.7 |
| 20 | vless | 11a3aet.al1.safetunn.shop:443 | NL | 809ms | 172.8ms | 19.63Mbps | 21.16Mbps | 249.2 |
| 21 | vless | plcdn-a1.msemse.ru:443 | PL | 1088ms | 171.9ms | 19.95Mbps | 16.67Mbps | 261.9 |
| 22 | vless | 38.107.234.57:8443 | KZ | 1381ms | 108.6ms | 9.45Mbps | 9.42Mbps | 267.8 |
| 23 | vless | 62.210.91.2:23576 | FR | 545ms | 104.1ms | 6.81Mbps | 27.73Mbps | 324.4 |
| 24 | vless | 0592efg.us8.h1clayd.click:443 | US | 1448ms | 253.4ms | 23.48Mbps | 19.42Mbps | 330.6 |
| 25 | vless | 46.250.231.137:443 | SG | 780ms | 231.5ms | 14.95Mbps | 16.43Mbps | 331.8 |
| 26 | vmess | ghus23.westmgreen.com:443 | US | 237ms | 319.7ms | 23.8Mbps | 87.65Mbps | 382.7 |
| 27 | vless | 130.94.104.132:443 | CL | 555ms | 279.0ms | 14.05Mbps | 25.45Mbps | 385.8 |
| 28 | vless | 185.229.221.61:443 | SE | 923ms | 107.3ms | 8.2Mbps | 5.09Mbps | 402.0 |
| 29 | vmess | ghus21.westmgreen.com:443 | US | 231ms | 328.6ms | 20.11Mbps | 78.38Mbps | 403.2 |
| 30 | vmess | 134.195.196.211:18000 | CA | 1134ms | 169.2ms | 5.35Mbps | 24.23Mbps | 449.6 |
| 31 | vless | pnldir.connectads.ir:2089 | PL | 863ms | 89.1ms | 19.2Mbps | 3.39Mbps | 531.6 |
| 32 | vless | 15.204.97.216:23576 | US | 142ms | 242.9ms | 4.91Mbps | 102.61Mbps | 548.4 |
| 33 | vmess | 84.17.41.2:18000 | US | 117ms | 228.5ms | 3.22Mbps | 71.42Mbps | 694.3 |
| 34 | vless | 15.204.97.219:23576 | US | 142ms | 237.0ms | 2.8Mbps | 120.84Mbps | 772.7 |
| 35 | vless | 198.35.47.129:443 | US | 202ms | 218.4ms | 0.47Mbps | 6.46Mbps | 3409.9 |
