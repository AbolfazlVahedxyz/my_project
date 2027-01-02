# V2Ray config report

* Iran reachability: check-host.net IR nodes (Tehran / Isfahan / Qom)
* Functional + throughput tests: GitHub Actions runner (ubuntu-latest)
* Minimum throughput gate: 4.0 Mbps

* rejected: {'site': 222, 'no_latency': 18, 'slow': 8, 'xray_start': 6, 'high_ping': 5, 'flake': 1}

| # | proto | server | exit | ping | IR ping | Telegram | speed | score |
|---|-------|--------|------|------|---------|---------|-------|-------|
| 1 | ss | 67.219.151.70:19999 | US | 142ms | Nonems | 40.16Mbps | 90.47Mbps | 3037.5 |
| 2 | vless | 185.95.231.156:443 | US | 122ms | Nonems | 43.42Mbps | 64.74Mbps | 3037.5 |
| 3 | vless | 159.89.87.21:28190 | US | 112ms | Nonems | 45.25Mbps | 131.45Mbps | 3037.5 |
| 4 | vless | 100.49.12.40:52784 | NL | 86ms | Nonems | 44.21Mbps | 191.86Mbps | 3037.5 |
| 5 | vless | 79.141.172.225:443 | US | 141ms | Nonems | 41.2Mbps | 145.2Mbps | 3037.5 |
| 6 | ss | 23.108.41.83:19999 | US | 62ms | Nonems | 39.27Mbps | 161.25Mbps | 3038.2 |
| 7 | ss | 23.108.41.76:19999 | US | 68ms | Nonems | 38.11Mbps | 148.44Mbps | 3039.4 |
| 8 | ss | 23.108.41.70:19999 | US | 62ms | Nonems | 37.22Mbps | 125.84Mbps | 3040.3 |
| 9 | vless | 51.158.206.34:23576 | NL | 406ms | Nonems | 36.92Mbps | 36.92Mbps | 3040.6 |
| 10 | vless | 77.112.179.209:443 | US | 182ms | Nonems | 36.73Mbps | 105.64Mbps | 3040.8 |
| 11 | ss | 23.108.41.77:19999 | US | 65ms | Nonems | 36.73Mbps | 135.46Mbps | 3040.8 |
| 12 | vless | 67.219.151.70:52014 | US | 194ms | Nonems | 36.64Mbps | 83.92Mbps | 3040.9 |
| 13 | ss | 23.108.41.80:19999 | US | 68ms | Nonems | 36.34Mbps | 122.27Mbps | 3041.3 |
| 14 | vless | anecdotal-part.video-streams.org:443 | US | 170ms | Nonems | 36.27Mbps | 101.26Mbps | 3041.4 |
| 15 | vless | guessable-turnpikes.cdn-content.com:443 | US | 238ms | Nonems | 36.06Mbps | 98.67Mbps | 3041.6 |
| 16 | vless | 51.158.206.26:23576 | NL | 412ms | Nonems | 38.12Mbps | 36.0Mbps | 3041.7 |
| 17 | ss | 23.108.41.68:19999 | US | 64ms | Nonems | 36.0Mbps | 165.72Mbps | 3041.7 |
| 18 | ss | 23.108.41.72:19999 | US | 78ms | Nonems | 35.93Mbps | 132.49Mbps | 3041.7 |
| 19 | ss | 173.208.189.234:19999 | US | 159ms | Nonems | 35.81Mbps | 76.3Mbps | 3041.9 |
| 20 | ss | 23.108.41.84:19999 | US | 67ms | Nonems | 35.83Mbps | 101.47Mbps | 3041.9 |
| 21 | vless | 79.127.248.75:52014 | US | 202ms | Nonems | 35.41Mbps | 67.6Mbps | 3042.4 |
| 22 | vless | adheres-scruple.quick-cdn.net:443 | US | 172ms | Nonems | 35.27Mbps | 68.12Mbps | 3042.5 |
| 23 | ss | 109.104.152.217:19999 | US | 182ms | Nonems | 35.22Mbps | 89.9Mbps | 3042.6 |
| 24 | vless | joyfuller-altruists.quick-cdn.net:443 | US | 191ms | Nonems | 35.09Mbps | 95.89Mbps | 3042.7 |
| 25 | ss | 109.104.152.96:19999 | US | 190ms | Nonems | 35.14Mbps | 78.17Mbps | 3042.7 |
| 26 | vless | 62.210.91.10:23576 | FR | 388ms | Nonems | 35.03Mbps | 37.72Mbps | 3042.8 |
| 27 | ss | 109.104.152.86:19999 | US | 211ms | Nonems | 35.0Mbps | 85.16Mbps | 3042.9 |
| 28 | ss | 23.108.41.82:19999 | US | 71ms | Nonems | 34.93Mbps | 140.37Mbps | 3042.9 |
| 29 | vless | barbered-mattocks.video-streams.org:443 | US | 183ms | Nonems | 34.89Mbps | 102.06Mbps | 3043.0 |
| 30 | ss | 109.104.152.242:19999 | US | 184ms | Nonems | 34.63Mbps | 61.27Mbps | 3043.3 |
| 31 | vless | 195.123.221.36:443 | NL | 461ms | Nonems | 34.87Mbps | 34.55Mbps | 3043.4 |
| 32 | vless | imaginary-warren.video-streams.org:443 | US | 206ms | Nonems | 33.83Mbps | 98.05Mbps | 3044.3 |
| 33 | vless | piracy-android.video-streams.org:443 | US | 199ms | Nonems | 33.88Mbps | 89.0Mbps | 3044.3 |
| 34 | ss | 109.104.152.52:19999 | US | 179ms | Nonems | 33.83Mbps | 88.17Mbps | 3044.3 |
| 35 | vmess | 173.208.207.210:1270 | US | 203ms | Nonems | 33.71Mbps | 74.73Mbps | 3044.5 |
| 36 | vless | 109.176.202.7:443 | DK | 441ms | Nonems | 33.65Mbps | 34.93Mbps | 3044.6 |
| 37 | vless | nl01.oasisv.su:443 | NL | 507ms | Nonems | 33.75Mbps | 32.69Mbps | 3045.9 |
| 38 | ss | 204.12.213.66:19999 | US | 165ms | Nonems | 32.48Mbps | 95.18Mbps | 3046.2 |
| 39 | vless | 209.200.246.148:443 | CA | 171ms | Nonems | 31.96Mbps | 77.98Mbps | 3046.9 |
| 40 | vless | 80.79.122.164:443 | EE | 464ms | Nonems | 30.68Mbps | 31.55Mbps | 3048.9 |
| 41 | vless | 140.248.149.242:443 | US | 403ms | Nonems | 30.02Mbps | 61.33Mbps | 3050.0 |
| 42 | ss | 109.104.152.74:19999 | US | 179ms | Nonems | 29.85Mbps | 82.15Mbps | 3050.3 |
| 43 | vless | 146.75.37.242:443 | US | 275ms | Nonems | 29.73Mbps | 67.75Mbps | 3050.5 |
| 44 | vless | 188.245.51.173:2089 | PL | 539ms | Nonems | 29.62Mbps | 30.04Mbps | 3050.6 |
| 45 | vmess | 134.195.196.211:18000 | CA | 762ms | Nonems | 29.26Mbps | 107.48Mbps | 3051.3 |
| 46 | vless | 45.90.59.15:443 | CH | 474ms | Nonems | 29.74Mbps | 28.71Mbps | 3052.2 |
| 47 | vless | 140.248.145.242:443 | US | 268ms | Nonems | 28.69Mbps | 74.7Mbps | 3052.3 |
| 48 | vless | cdn.id.supercell.com:443 | DE | 573ms | Nonems | 32.89Mbps | 28.57Mbps | 3052.5 |
| 49 | ss | 109.104.152.72:19999 | US | 181ms | Nonems | 27.03Mbps | 45.61Mbps | 3055.5 |
| 50 | vless | 144.34.152.97:443 | US | 205ms | Nonems | 25.21Mbps | 76.21Mbps | 3059.5 |
| 51 | vless | c67s2.portablesubmarines.com:443 | US | 252ms | Nonems | 25.2Mbps | 61.88Mbps | 3059.5 |
| 52 | vless | 38.189.62.62:443 | US | 204ms | Nonems | 24.79Mbps | 43.47Mbps | 3060.5 |
| 53 | vmess | 129.146.143.80:48111 | US | 136ms | Nonems | 24.34Mbps | 41.48Mbps | 3061.6 |
| 54 | vless | 198.44.20.164:18451 | US | 275ms | Nonems | 23.92Mbps | 55.31Mbps | 3062.7 |
| 55 | ss | 38.18.231.123:19999 | US | 99ms | Nonems | 23.36Mbps | 93.62Mbps | 3064.2 |
| 56 | vless | 198.44.20.164:443 | US | 268ms | Nonems | 22.73Mbps | 58.31Mbps | 3066.0 |
| 57 | vless | 156.236.76.58:443 | US | 241ms | Nonems | 22.69Mbps | 61.6Mbps | 3066.1 |
| 58 | vless | 204.152.208.75:443 | US | 268ms | Nonems | 22.48Mbps | 47.75Mbps | 3066.7 |
| 59 | vless | 104.223.52.48:443 | US | 269ms | Nonems | 22.2Mbps | 47.79Mbps | 3067.6 |
| 60 | vmess | 129.146.77.248:39495 | US | 179ms | Nonems | 21.93Mbps | 39.79Mbps | 3068.4 |
| 61 | vless | 64.188.1.142:443 | US | 582ms | Nonems | 21.8Mbps | 55.59Mbps | 3068.8 |
| 62 | vless | 62.210.91.2:23576 | FR | 440ms | Nonems | 21.21Mbps | 33.03Mbps | 3070.7 |
| 63 | vless | 38.244.31.207:32655 | US | 196ms | Nonems | 19.43Mbps | 47.12Mbps | 3077.2 |
| 64 | vless | 151.101.21.242:443 | US | 688ms | Nonems | 19.18Mbps | 31.77Mbps | 3078.2 |
| 65 | ss | 38.150.35.70:8444 | US | 159ms | Nonems | 18.81Mbps | 24.76Mbps | 3079.7 |
| 66 | vless | 170.106.178.249:443 | US | 243ms | Nonems | 17.53Mbps | 27.73Mbps | 3085.6 |
| 67 | vless | 192.204.39.35:443 | US | 242ms | Nonems | 16.53Mbps | 25.26Mbps | 3090.7 |
| 68 | vless | 16.106.48.199:2053 | HK | 796ms | Nonems | 14.71Mbps | 17.36Mbps | 3102.0 |
| 69 | vless | 217.156.49.65:2053 | US | 1060ms | Nonems | 14.21Mbps | 19.08Mbps | 3105.6 |
| 70 | ss | 216.36.111.121:8388 | US | 157ms | Nonems | 14.19Mbps | 25.28Mbps | 3105.7 |
| 71 | ss | 152.53.1.57:8388 | AT | 381ms | Nonems | 14.33Mbps | 13.81Mbps | 3108.6 |
| 72 | vless | 137.175.100.108:443 | US | 341ms | Nonems | 13.52Mbps | 51.6Mbps | 3110.9 |
| 73 | vless | 172.67.247.113:2083 | NL | 1357ms | Nonems | 13.08Mbps | 16.24Mbps | 3114.7 |
| 74 | vmess | 23.162.200.198:18000 | CA | 121ms | Nonems | 12.4Mbps | 48.34Mbps | 3121.0 |
| 75 | vless | 108.165.140.148:8443 | KR | 897ms | Nonems | 12.02Mbps | 14.47Mbps | 3124.8 |
| 76 | vless | 195.123.226.21:443 | BG | 643ms | Nonems | 25.32Mbps | 10.37Mbps | 3144.6 |
| 77 | vless | 84.75.64.134:443 | ES | 709ms | Nonems | 21.31Mbps | 10.19Mbps | 3147.2 |
| 78 | vless | 104.19.28.32:443 | JP | 906ms | Nonems | 9.8Mbps | 20.84Mbps | 3153.1 |
| 79 | vless | 43.167.222.161:8443 | JP | 599ms | Nonems | 9.01Mbps | 16.84Mbps | 3166.5 |
| 80 | ss | 43.173.115.131:36666 | US | 261ms | Nonems | 8.56Mbps | 8.04Mbps | 3186.6 |
