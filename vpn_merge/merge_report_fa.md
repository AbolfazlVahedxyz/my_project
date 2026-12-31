# گزارش ادغام و اصلاح لیست‌های V2Ray

**تاریخ:** ۲۰۲۶-۱۲-۲۹ · **منبع:** ایمیل‌های VPN جیمیل + لیست‌های مخزن

## چه چیزی ادغام شد

| منبع | مسیر | تعداد کانفیگ |
|---|---|---:|
| ایمیل «لیست نهایی تأییدشده» ۰۹:۴۱ | پیوست `sub_personal.txt` | ۱۵ |
| ایمیل «کانفیگ‌های مخصوص اینستاگرام» ۰۹:۲۰ | پیوست `instagram_configs.txt` | ۲۰ |
| لیست عمومی مخزن | `v2ray_agent/sub.txt` | ۲۴ |
| لیست شخصی قبلی مخزن | `v2ray_agent/sub_personal.txt` | ۲۵ |
| **جمع** | | **۸۴** |

پس از حذف تکراری‌ها: **۳۷ کانفیگ یکتا** (۴۷ تکراری حذف شد).

## ایرادهایی که پیدا و رفع شد

- ۴۷ کانفیگ تکراری در ۴ لیست با برچسب‌های متفاوت — یکی شد.
- سه لینک اشتراک مختلف در ایمیل‌ها (سه برنچ متفاوت) — همه به یک لینک ثابت روی `main` تغییر کرد.
- پیوست APK ایمیل «ستاره NG» توسط جیمیل برگشت خورد (سیاست امنیتی گوگل برای فایل اجرایی) — از این به بعد فقط لینک دانلود.
- ۹ کانفیگ vless بدون `encryption=none` و/یا با `type=raw` — نرمال‌سازی شد (`raw` → `tcp`).
- ۸ کانفیگ بدون پینگ ایران به انتهای لیست منتقل و علامت‌گذاری شدند (تست‌نشده از ایران).
- برچسب تبلیغاتی روی یک vmess («سرور رایگان و پرسرعت…») با برچسب تمیز جایگزین شد.
- ایمیل‌های تقریباً یکسان هر چند دقیقه — ابزار `v2ray_agent/merge_configs.py` اضافه شد تا هر بار یک لیست واحد ساخته شود.

## لیست نهایی (مرتب بر اساس پینگ ایران)

| # | پروتکل | سرور | کشور | پینگ ایران | اینستاگرام | کد |
|---:|---|---|---|---:|---|---|
| 1 | VLESS | `108.165.164.112:9443` | 🇩🇪 | 71 ms | ✓ | A00EB9 |
| 2 | VLESS | `188.114.99.0:443` | 🇺🇸 | 76 ms | ✓ | 3EAD1D |
| 3 | VLESS | `62.210.91.10:23576` | 🇫🇷 | 80 ms | ✓ | 475D58 |
| 4 | VLESS | `62.210.91.2:23576` | 🇫🇷 | 81 ms | ✓ | 165A21 |
| 5 | VLESS | `193.111.124.129:443` | 🇫🇷 | 82 ms | ✓ | E0B77B |
| 6 | SS | `82.38.31.187:8080` | 🇳🇱 | 84 ms | ✓ | B10C19 |
| 7 | SS | `82.38.31.210:8080` | 🇳🇱 | 85 ms | ✓ | D0A757 |
| 8 | VLESS | `130.12.242.106:443` | 🇬🇧 | 86 ms | ✓ | EA7629 |
| 9 | VLESS | `51.158.203.6:9149` | 🇳🇱 | 86 ms | ✓ | 20D5F5 |
| 10 | SS | `82.38.31.211:8080` | 🇳🇱 | 87 ms | ✓ | 5CFE52 |
| 11 | SS | `82.38.31.185:8080` | 🇳🇱 | 88 ms | ✓ | E338FE |
| 12 | VLESS | `51.158.206.26:23576` | 🇳🇱 | 90 ms | ✓ | 41F8ED |
| 13 | VLESS | `51.158.206.34:23576` | 🇳🇱 | 91 ms | ✓ | 2A97EE |
| 14 | SS | `leviko-nl6222.shopingggg.ir:8080` | 🇳🇱 | 94 ms | ✓ | 97FF88 |
| 15 | VLESS | `151.115.90.48:7298` | 🇵🇱 | 96 ms | ✓ | A9C03D |
| 16 | VLESS | `185.95.231.156:443` | 🇺🇸 | 160 ms | ✓ | 0FC6C0 |
| 17 | VMESS | `:eyJhZGQiOiAiMjMuMTYyLjIwMC4xOTgiLCAiYWlkIjogIjAiLCAiaG9zdCI6ICJhdmdvYmVhdC5vcmciLCAiaWQiOiAiZjhjOGRjM2QtMGQzNy00NmIwLThiMzQtYTcyMzI4ODJmY2ZlIiwgIm5ldCI6ICJ0Y3AiLCAicGF0aCI6ICIiLCAicG9ydCI6ICIxODAwMCIsICJwcyI6ICJbSVIgMTY3bXMgSUfinJNdIENBIPCfh6jwn4emIHwgQFJheWRpa2FseCB8IDcxNDg2NCIsICJzbmkiOiAiYXZnb2JlYXQub3JnIiwgInRscyI6ICIiLCAidHlwZSI6ICJub25lIiwgInYiOiAiMiIsICJzY3kiOiAiYXV0byJ9` |  | تست‌نشده | — | — |
| 18 | VMESS | `:eyJhZGQiOiAiMTM0LjE5NS4xOTYuMjExIiwgImFpZCI6ICIwIiwgImhvc3QiOiAiIiwgImlkIjogImY4YzhkYzNkLTBkMzctNDZiMC04YjM0LWE3MjMyODgyZmNmZSIsICJuZXQiOiAidGNwIiwgInBhdGgiOiAiIiwgInBvcnQiOiAiMTgwMDAiLCAicHMiOiAiW0lSIDE3M21zIElH4pyT4pyTXSBDQSDwn4eo8J+HpiB8IEBSYXlkaWthbHggfCBBN0Q0NTIiLCAic25pIjogIjEzNC4xOTUuMTk2LjIxMSIsICJ0bHMiOiAiIiwgInR5cGUiOiAibm9uZSIsICJ2IjogIjIiLCAic2N5IjogImF1dG8ifQ==` |  | تست‌نشده | — | — |
| 19 | VMESS | `:eyJhZGQiOiAiODQuMTcuNDEuMiIsICJhaWQiOiAiMCIsICJhbHBuIjogIiIsICJmcCI6ICIiLCAiaG9zdCI6ICJzZXJ2ZXIyMi45OTY2MzM4Lnh5eiIsICJpZCI6ICJmOGM4ZGMzZC0wZDM3LTQ2YjAtOGIzNC1hNzIzMjg4MmZjZmUiLCAibmV0IjogInRjcCIsICJwYXRoIjogIi9zZXJocmRmdHNoZz9lZD0yNTYwIiwgInBvcnQiOiAiMTgwMDAiLCAicHMiOiAiVk1FU1MgW0lSIDIxNW1zXSBJR+KckyA4NC4xNy40MS4yOjE4MDAwIiwgInNjeSI6ICJhdXRvIiwgInNuaSI6ICIiLCAidGxzIjogIiIsICJ0eXBlIjogIm5vbmUiLCAidiI6ICIyIn0=` |  | تست‌نشده | — | — |
| 20 | SS | `173.244.56.9:443` | 🇺🇸 | 219 ms | ✓ | E2EDF3 |
| 21 | SS | `173.244.56.6:443` | 🇺🇸 | 220 ms | ✓ | C86ABA |
| 22 | SS | `49.51.39.148:443` | 🇺🇸 | 226 ms | ✓ | DBEC27 |
| 23 | VLESS | `15.204.97.216:23576` | 🇺🇸 | 233 ms | ✓ | 47E914 |
| 24 | VLESS | `15.204.97.219:23576` | 🇺🇸 | 245 ms | ✓ | 1EC5C2 |
| 25 | VLESS | `0592efg.us8.h1clayd.click:443` | 🇺🇸 | 246 ms | ✓ | 7C5E74 |
| 26 | VLESS | `129.225.187.42:20000` | 🇯🇵 | 321 ms | ✓ | F7E916 |
| 27 | VMESS | `:eyJ2IjogIjIiLCAicHMiOiAiW0lSIDMzMW1zIElH4pyT4pyTXSBVUyDwn4e68J+HuCB8IEBSYXlkaWthbHggfCA2NjM1OEUiLCAiYWRkIjogImdodXMwNi53ZXN0bWdyZWVuLmNvbSIsICJwb3J0IjogIjQ0MyIsICJ0eXBlIjogIm5vbmUiLCAiaWQiOiAiNDBhODZhYjEtZDAzMy00MGIxLWIyOGItMTI5YTU3M2ViNTZkIiwgImFpZCI6ICIwIiwgIm5ldCI6ICJ3cyIsICJwYXRoIjogIi93ZXMiLCAiaG9zdCI6ICJnaHVzMDYud2VzdG1ncmVlbi5jb20iLCAidGxzIjogInRscyIsICJzY3kiOiAiYXV0byJ9` |  | تست‌نشده | — | — |
| 28 | VMESS | `:eyJ2IjogIjIiLCAicHMiOiAiW0lSIDMzOW1zIElH4pyT4pyTXSBVUyDwn4e68J+HuCB8IEBSYXlkaWthbHggfCAyMUVCNEEiLCAiYWRkIjogImdodXMwMi53ZXN0bWdyZWVuLmNvbSIsICJwb3J0IjogIjQ0MyIsICJ0eXBlIjogIm5vbmUiLCAiaWQiOiAiMzZhNDY3NTUtMjMzNi00NjRmLThkOWEtNDYzY2I2NDcwZjAxIiwgImFpZCI6ICIwIiwgIm5ldCI6ICJ3cyIsICJwYXRoIjogIi93ZXMiLCAiaG9zdCI6ICJnaHVzMDIud2VzdG1ncmVlbi5jb20iLCAidGxzIjogInRscyIsICJzY3kiOiAiYXV0byJ9` |  | تست‌نشده | — | — |
| 29 | VMESS | `:eyJ2IjogIjIiLCAicHMiOiAiW0lSIDM0OG1zIElH4pyT4pyTXSBVUyDwn4e68J+HuCB8IEBSYXlkaWthbHggfCA3MEI2RUMiLCAiYWRkIjogImdodXMxOS53ZXN0bWdyZWVuLmNvbSIsICJwb3J0IjogIjQ0MyIsICJ0eXBlIjogIm5vbmUiLCAiaWQiOiAiYjFjYzQ4YzktMWIwNi00ZTcyLWFlODktZDA3ZTBjNDUxMDA5IiwgImFpZCI6ICIwIiwgIm5ldCI6ICJ3cyIsICJwYXRoIjogIi93ZXMiLCAiaG9zdCI6ICJnaHVzMTkud2VzdG1ncmVlbi5jb20iLCAidGxzIjogInRscyIsICJzY3kiOiAiYXV0byJ9` |  | تست‌نشده | — | — |
| 30 | SS | `82.38.31.198:8080` | 🇳🇱 | تست‌نشده | — | — |
| 31 | VLESS | `109.122.249.117:4059` | 🇩🇪 | تست‌نشده | — | — |
| 32 | VLESS | `11a3aet.al1.safetunn.shop:443` | 🇳🇱 | تست‌نشده | — | — |
| 33 | VLESS | `172.232.139.125:443` | 🇸🇪 | تست‌نشده | — | — |
| 34 | VLESS | `209.200.246.148:443` | 🇨🇦 | تست‌نشده | — | — |
| 35 | VLESS | `80.47.13.5:8443` | 🇵🇱 | تست‌نشده | — | — |
| 36 | VLESS | `82.41.188.158:443` | 🇩🇪 | تست‌نشده | — | — |
| 37 | VLESS | `xinnusvpn.duckdns.org:8443` | 🇳🇱 | تست‌نشده | — | — |

## نحوهٔ استفاده

1. لینک اشتراک واحد (روی `main`، ثابت می‌ماند):
```
https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/main/v2ray_agent/sub_personal.txt
```
2. در v2rayNG / Hiddify / NekoBox: `Add subscription` → لینک را بچسبان → `Update`.
3. اگر همه با یک کلیک لازم است: فایل `merged_v2ray.txt` را به‌صورت `Import config from file` وارد کن.
4. برای بازتولید همین لیست از منابع تازه:
```
python3 v2ray_agent/merge_configs.py vpn_merge/raw v2ray_agent --out vpn_merge/out
```

## نکتهٔ صادقانه

این کانفیگ‌ها **عمومی** هستند (منبع Raydikalx و مخازن آزاد) و «اختصاصی» نیستند؛ ممکن است هر لحظه بخوابند. لیست هر ۵ دقیقه خودکار بازتست می‌شود و کانفیگ‌های مرده حذف می‌شوند. اگر خط اختصاصی می‌خواهی، تنها راهش اجرای `v2ray_agent/personal_server/setup.sh` روی VPS خودت است.
