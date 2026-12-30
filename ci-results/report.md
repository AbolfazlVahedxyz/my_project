# V2Ray config report

* Iran reachability: check-host.net IR nodes (Tehran / Isfahan / Qom)
* Functional + throughput tests: GitHub Actions runner (ubuntu-latest)
* Minimum throughput gate: 4.0 Mbps

* rejected: {'xray_start': 65, 'site': 32, 'no_latency': 9, 'slow': 9, 'high_ping': 4, 'flake': 1}

| # | proto | server | exit | ping | IR ping | Telegram | speed | score |
|---|-------|--------|------|------|---------|---------|-------|-------|
| 1 | vless | 185.18.250.2:443 | US | 87ms | 17.6ms | 37.86Mbps | 126.41Mbps | 57.2 |
| 2 | vless | 104.17.74.134:443 | DE | 89ms | 53.1ms | 38.17Mbps | 125.28Mbps | 92.4 |
| 3 | vless | 45.137.201.245:443 | BG | 513ms | 53.9ms | 25.14Mbps | 25.01Mbps | 113.9 |
| 4 | vless | 144.31.220.229:443 | DE | 525ms | 78.2ms | 35.48Mbps | 38.41Mbps | 120.5 |
| 5 | vless | 45.137.201.93:443 | BG | 527ms | 60.3ms | 24.09Mbps | 24.5Mbps | 122.6 |
| 6 | vless | 193.111.124.139:443 | FR | 433ms | 87.0ms | 40.31Mbps | 39.63Mbps | 124.9 |
| 7 | vless | 51.158.206.34:23576 | NL | 363ms | 89.1ms | 42.66Mbps | 41.34Mbps | 126.6 |
| 8 | vless | 96.62.103.78:443 | FI | 506ms | 68.1ms | 30.54Mbps | 25.12Mbps | 127.8 |
| 9 | vless | 135.126.18.37:443 | FR | 385ms | 87.8ms | 36.9Mbps | 38.43Mbps | 128.5 |
| 10 | vless | 51.158.206.26:23576 | NL | 375ms | 92.8ms | 43.54Mbps | 42.01Mbps | 130.3 |
| 11 | vless | 57.128.159.177:443 | GB | 357ms | 93.2ms | 41.95Mbps | 38.81Mbps | 131.8 |
| 12 | vless | 31.56.214.236:443 | NL | 474ms | 83.9ms | 32.33Mbps | 27.93Mbps | 137.6 |
| 13 | vless | 91.92.49.181:443 | PL | 459ms | 89.7ms | 31.46Mbps | 31.31Mbps | 137.6 |
| 14 | vless | gdd-uk.ok-habits.xyz:443 | GB | 339ms | 98.1ms | 33.97Mbps | 40.9Mbps | 142.3 |
| 15 | vless | 62.210.91.10:23576 | FR | 391ms | 81.4ms | 24.15Mbps | 40.56Mbps | 143.5 |
| 16 | vless | 31.76.35.60:443 | DE | 370ms | 68.9ms | 19.66Mbps | 37.04Mbps | 145.2 |
| 17 | vless | 45.90.59.15:443 | CH | 443ms | 94.3ms | 35.81Mbps | 21.58Mbps | 163.8 |
| 18 | vless | 185.229.221.61:443 | SE | 478ms | 107.3ms | 24.12Mbps | 28.21Mbps | 169.5 |
| 19 | vless | 82.41.188.67:443 | PL | 503ms | 107.0ms | 25.31Mbps | 20.11Mbps | 181.6 |
| 20 | vless | 187.54.9.135:443 | RO | 550ms | 112.8ms | 20.73Mbps | 27.16Mbps | 185.2 |
| 21 | vless | pnldir.connectads.ir:2089 | PL | 689ms | 89.1ms | 14.47Mbps | 25.69Mbps | 192.8 |
| 22 | vless | 185.95.231.156:443 | US | 85ms | 163.6ms | 43.03Mbps | 81.63Mbps | 201.1 |
| 23 | vless | d-df.ok-habits.xyz:443 | DE | 392ms | 170.2ms | 38.61Mbps | 40.36Mbps | 209.1 |
| 24 | vless | fi-outgress.cdn.msemse.ru:443 | FI | 907ms | 82.0ms | 11.31Mbps | 25.56Mbps | 214.6 |
| 25 | vmess | 23.162.200.198:18000 | CA | 108ms | 174.7ms | 36.94Mbps | 106.27Mbps | 215.3 |
| 26 | vless | 209.200.246.148:443 | CA | 132ms | 169.7ms | 32.02Mbps | 76.56Mbps | 216.5 |
| 27 | vless | clayfield.hobbybroken.com:443 | DE | 420ms | 180.6ms | 41.33Mbps | 43.08Mbps | 218.1 |
| 28 | vless | 11a3aet.al1.safetunn.shop:443 | NL | 642ms | 172.8ms | 32.47Mbps | 31.94Mbps | 219.8 |
| 29 | vless | nl-globalcdn.msemse.ru:443 | NL | 462ms | 181.0ms | 29.62Mbps | 35.25Mbps | 231.6 |
| 30 | vless | plcdn-a1.msemse.ru:443 | PL | 567ms | 171.9ms | 27.3Mbps | 25.01Mbps | 231.9 |
| 31 | vless | 62.210.91.2:23576 | FR | 456ms | 104.1ms | 11.16Mbps | 26.47Mbps | 238.5 |
| 32 | vless | de3.seliora.ru:8443 | DE | 510ms | 163.0ms | 22.53Mbps | 17.59Mbps | 248.3 |
| 33 | vmess | 84.17.41.2:18000 | US | 212ms | 228.5ms | 25.58Mbps | 47.9Mbps | 287.1 |
| 34 | vless | 0592efg.us8.h1clayd.click:443 | US | 1004ms | 253.4ms | 29.68Mbps | 29.84Mbps | 303.9 |
| 35 | vless | 15.204.97.216:23576 | US | 307ms | 242.9ms | 22.29Mbps | 50.2Mbps | 310.2 |
| 36 | vless | 15.204.97.219:23576 | US | 318ms | 237.0ms | 10.37Mbps | 48.43Mbps | 381.6 |
| 37 | vless | 130.94.104.132:443 | CL | 482ms | 279.0ms | 14.1Mbps | 30.1Mbps | 385.4 |
| 38 | vmess | ghus23.westmgreen.com:443 | US | 429ms | 319.7ms | 19.49Mbps | 39.92Mbps | 396.7 |
| 39 | vmess | ghus21.westmgreen.com:443 | US | 427ms | 328.6ms | 20.59Mbps | 41.39Mbps | 401.5 |
| 40 | vmess | 172.111.146.64:80 | JP | 865ms | 323.3ms | 4.92Mbps | 4.92Mbps | 628.2 |
| 41 | vless | 188.114.99.0:443 | JP | 907ms | 75.9ms | 2.32Mbps | 10.14Mbps | 722.5 |
| 42 | vless | 89.124.252.147:20446 | FI | 1013ms | 97.1ms | 4.34Mbps | 1.53Mbps | 1077.5 |
| 43 | vless | 47.253.226.114:443 | US | 39ms | 168.4ms | 0.45Mbps | 11.72Mbps | 3501.7 |
| 44 | vless | 109.176.202.7:443 | DK | 968ms | 1093.4ms | 8.69Mbps | 0.21Mbps | 6093.4 |
