# V2Ray config report

* Iran reachability: check-host.net IR nodes (Tehran / Isfahan / Qom)
* Functional + throughput tests: GitHub Actions runner (ubuntu-latest)
* Minimum throughput gate: 4.0 Mbps

* rejected: {'site': 73, 'no_latency': 20, 'slow': 9, 'xray_start': 6, 'high_ping': 6, 'flake': 1}

| # | proto | server | exit | ping | IR ping | Telegram | speed | score |
|---|-------|--------|------|------|---------|---------|-------|-------|
| 1 | vless | 62.210.91.10:23576 | FR | 615ms | 81.4ms | 24.54Mbps | 23.56Mbps | 145.1 |
| 2 | ss | 82.38.31.210:8080 | NL | 489ms | 84.7ms | 24.91Mbps | 24.29Mbps | 146.5 |
| 3 | ss | 82.38.31.185:8080 | NL | 504ms | 87.0ms | 24.88Mbps | 24.69Mbps | 147.8 |
| 4 | ss | 82.38.31.187:8080 | NL | 503ms | 88.4ms | 25.79Mbps | 24.7Mbps | 149.1 |
| 5 | vless | 193.111.124.139:443 | FR | 644ms | 87.0ms | 25.19Mbps | 23.92Mbps | 149.7 |
| 6 | vless | 51.158.206.34:23576 | NL | 625ms | 89.1ms | 25.2Mbps | 24.27Mbps | 150.9 |
| 7 | ss | 82.38.31.186:8080 | NL | 506ms | 88.6ms | 25.05Mbps | 21.3Mbps | 159.0 |
| 8 | vless | 192.178.41.13:443 | DE | 546ms | 87.7ms | 21.04Mbps | 22.95Mbps | 159.0 |
| 9 | vless | 51.158.203.6:9149 | NL | 650ms | 92.2ms | 23.77Mbps | 20.92Mbps | 163.9 |
| 10 | vless | 62.210.91.2:23576 | FR | 618ms | 104.1ms | 23.7Mbps | 24.51Mbps | 167.4 |
| 11 | vless | 45.90.59.15:443 | CH | 716ms | 94.3ms | 21.14Mbps | 19.74Mbps | 170.3 |
| 12 | vless | 48.102.166.22:8443 | NL | 913ms | 75.7ms | 16.68Mbps | 15.8Mbps | 170.6 |
| 13 | vless | 51.158.206.26:23576 | NL | 622ms | 92.8ms | 19.18Mbps | 24.25Mbps | 171.0 |
| 14 | vmess | openai.com:443 | US | 578ms | 150.7ms | 40.33Mbps | 40.33Mbps | 188.2 |
| 15 | ss | 52.215.207.87:443 | DE | 586ms | 92.2ms | 28.09Mbps | 14.32Mbps | 196.9 |
| 16 | vless | 185.95.231.156:443 | US | 267ms | 163.6ms | 35.26Mbps | 38.19Mbps | 206.1 |
| 17 | vless | 209.200.246.148:443 | CA | 377ms | 169.7ms | 28.15Mbps | 38.07Mbps | 223.0 |
| 18 | vmess | 23.162.200.198:18000 | CA | 835ms | 174.7ms | 31.94Mbps | 19.51Mbps | 251.6 |
| 19 | vless | 195.211.96.208:443 | US | 55ms | 209.6ms | 29.32Mbps | 133.26Mbps | 260.8 |
| 20 | vless | 81.180.93.162:858 | RO | 994ms | 78.1ms | 8.11Mbps | 12.1Mbps | 263.1 |
| 21 | vless | 11a3aet.al1.safetunn.shop:443 | NL | 858ms | 172.8ms | 18.09Mbps | 16.55Mbps | 263.4 |
| 22 | vless | de2.lalibobi.online:443 | DE | 829ms | 188.4ms | 19.27Mbps | 18.51Mbps | 269.4 |
| 23 | ss | 173.244.56.6:443 | US | 146ms | 224.3ms | 29.35Mbps | 75.36Mbps | 275.4 |
| 24 | vmess | 84.17.41.2:18000 | US | 44ms | 228.5ms | 30.88Mbps | 183.41Mbps | 277.1 |
| 25 | vless | 104.21.46.87:443 | DE | 800ms | 81.9ms | 18.55Mbps | 7.51Mbps | 281.6 |
| 26 | ss | 173.244.56.9:443 | US | 134ms | 219.9ms | 23.73Mbps | 77.96Mbps | 283.1 |
| 27 | vless | 15.204.97.216:23576 | US | 58ms | 242.9ms | 27.14Mbps | 281.88Mbps | 298.2 |
| 28 | vless | xinnusvpn.duckdns.org:8443 | NL | 1026ms | 269.4ms | 19.42Mbps | 23.66Mbps | 346.6 |
| 29 | vless | 04535dt.us8.h1clayd.click:443 | US | 1500ms | 229.6ms | 12.58Mbps | 12.89Mbps | 348.8 |
| 30 | vless | 141.193.213.20:2096 | SG | 858ms | 21.4ms | 4.44Mbps | 4.52Mbps | 359.2 |
| 31 | vless | 15.204.97.219:23576 | US | 59ms | 237.0ms | 9.18Mbps | 97.62Mbps | 400.4 |
| 32 | vless | 104.26.13.54:2096 | SG | 1472ms | 84.0ms | 4.44Mbps | 3.89Mbps | 469.6 |
| 33 | vmess | 134.195.196.211:18000 | CA | 194ms | 169.2ms | 4.37Mbps | 30.86Mbps | 512.4 |
| 34 | ss | 43.173.115.131:36666 | US | 265ms | 232.1ms | 6.13Mbps | 4.58Mbps | 559.6 |
