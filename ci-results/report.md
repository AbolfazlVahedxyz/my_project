# V2Ray config report

* Iran reachability: check-host.net IR nodes (Tehran / Isfahan / Qom)
* Functional + throughput tests: GitHub Actions runner (ubuntu-latest)
* Minimum throughput gate: 4.0 Mbps

* rejected: {'site': 71, 'no_latency': 18, 'xray_start': 6, 'slow': 5, 'high_ping': 5, 'flake': 5}

| # | proto | server | exit | ping | IR ping | Telegram | speed | score |
|---|-------|--------|------|------|---------|---------|-------|-------|
| 1 | vless | 62.210.91.10:23576 | FR | 609ms | 81.4ms | 25.09Mbps | 24.93Mbps | 141.6 |
| 2 | vless | 193.111.124.139:443 | FR | 553ms | 87.0ms | 26.64Mbps | 25.3Mbps | 146.3 |
| 3 | ss | 82.38.31.210:8080 | NL | 492ms | 84.7ms | 25.27Mbps | 23.73Mbps | 147.9 |
| 4 | vless | 192.178.41.13:443 | DE | 554ms | 87.7ms | 24.43Mbps | 24.85Mbps | 149.1 |
| 5 | ss | 82.38.31.186:8080 | NL | 498ms | 88.6ms | 24.94Mbps | 24.61Mbps | 149.6 |
| 6 | vless | 51.158.206.26:23576 | NL | 622ms | 92.8ms | 25.12Mbps | 24.34Mbps | 154.4 |
| 7 | ss | 52.215.207.87:443 | DE | 520ms | 92.2ms | 27.3Mbps | 21.7Mbps | 161.3 |
| 8 | vless | 104.21.46.87:443 | DE | 812ms | 81.9ms | 21.12Mbps | 18.2Mbps | 164.3 |
| 9 | vless | 45.90.59.15:443 | CH | 672ms | 94.3ms | 21.27Mbps | 19.11Mbps | 172.8 |
| 10 | vless | 172.64.80.1:443 | JP | 383ms | 57.3ms | 10.38Mbps | 21.37Mbps | 201.8 |
| 11 | vless | 185.95.231.156:443 | US | 263ms | 163.6ms | 38.38Mbps | 44.13Mbps | 202.7 |
| 12 | vless | 51.158.206.34:23576 | NL | 627ms | 89.1ms | 9.32Mbps | 23.85Mbps | 250.0 |
| 13 | vless | 62.210.91.2:23576 | FR | 617ms | 104.1ms | 10.21Mbps | 21.54Mbps | 251.0 |
| 14 | vless | 11a3aet.al1.safetunn.shop:443 | NL | 856ms | 172.8ms | 19.05Mbps | 17.95Mbps | 256.4 |
| 15 | vless | 195.211.96.208:443 | US | 57ms | 209.6ms | 25.22Mbps | 163.58Mbps | 269.1 |
| 16 | vless | de2.lalibobi.online:443 | DE | 813ms | 188.4ms | 17.16Mbps | 19.72Mbps | 275.8 |
| 17 | ss | 173.244.56.6:443 | US | 136ms | 224.3ms | 28.3Mbps | 78.63Mbps | 277.3 |
| 18 | vmess | 84.17.41.2:18000 | US | 43ms | 228.5ms | 28.1Mbps | 132.96Mbps | 281.9 |
| 19 | vless | 81.180.93.162:858 | RO | 1004ms | 78.1ms | 13.31Mbps | 7.23Mbps | 285.6 |
| 20 | vless | 172.67.192.112:443 | JP | 686ms | 80.6ms | 7.25Mbps | 17.71Mbps | 287.5 |
| 21 | vless | sync.2ml.bid:443 | JP | 485ms | 151.5ms | 10.03Mbps | 25.57Mbps | 301.1 |
| 22 | vless | 104.16.183.101:443 | JP | 702ms | 56.0ms | 5.81Mbps | 14.55Mbps | 314.2 |
| 23 | vless | xinnusvpn.duckdns.org:8443 | NL | 998ms | 269.4ms | 16.01Mbps | 24.78Mbps | 363.1 |
| 24 | vless | 15.204.97.219:23576 | US | 47ms | 237.0ms | 5.37Mbps | 406.81Mbps | 516.3 |
| 25 | ss | 43.173.115.131:36666 | US | 134ms | 232.1ms | 4.51Mbps | 4.36Mbps | 576.1 |
| 26 | ss | 82.38.31.199:8080 | NL | 493ms | 91.1ms | 26.17Mbps | 2.65Mbps | 657.1 |
| 27 | vless | 15.204.97.216:23576 | US | 54ms | 242.9ms | 2.51Mbps | 191.78Mbps | 840.5 |
| 28 | vless | 47.253.226.114:443 | US | 403ms | 168.4ms | 2.11Mbps | 6.75Mbps | 879.3 |
