# 🤖 V2Ray Config Agent

ایجنتی برای **جست‌وجوی کانفیگ‌های V2Ray/Xray رایگان در کل اینترنت، تست زنده با
موتور رسمی xray-core، گرفتن پینگ، و ارسال لیست سالم به ایمیل**.

---

## ✨ چه کاری انجام می‌دهد

1. **جمع‌آوری** از منابع مختلف (مخازن GitHub، صفحات وب، و جست‌وجوی زندهٔ GitHub).
2. **پارس و یکپارچه‌سازی** پروتکل‌های `vmess`، `vless`، `trojan`، `ss`،
   `hysteria2` و `tuic` + حتل‌های base64 (ساب).
3. **حذف تکراری** با محاسبهٔ «اعتبار» (اگر یک کانفیگ در چند منبع معتبر باشد،
   اولویت بالاتری می‌گیرد).
4. **تست زنده** با `xray-core`: ساخت کانفیگ واقعی، بالا آوردن SOCKS proxy،
   ارسال درخواست به `https://www.gstatic.com/generate_204` و اندازه‌گیری پینگ
   (۳ بار، میانه).
5. **رتبه‌بندی**: سالم و کم‌پینگ اول، بعد کانفیگ‌های تست‌شده از داخل ایران.
6. **خروجی**: `configs.txt` (لیست خام برای v2rayNG/Hiddify/NekoBox)،
   `report.md`، `report.html`، `report.json` و **ایمیل**.

---

## 🚀 نصب و اجرا

```bash
cd v2ray_agent
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt

# فقط جمع‌آوری و گزارش (بدون تست زنده)
.venv/bin/python agent.py --once

# جمع‌آوری + دانلود xray-core + تست زنده + گزارش
.venv/bin/python agent.py --once --download-xray

# حلقهٔ اجرای دوره‌ای (هر ۱ ساعت)
.venv/bin/python agent.py --loop --interval 3600 --download-xray

# اجرای ایجنت روی یک سرور/سیستم داخل ایران (مثلاً کرج) برای تست واقعی از آنجا
.venv/bin/python agent.py --once --download-xray --tested-from "Karaj, IR"
```

اگر `xray-core` روی سیستم هست، مسیر آن را با `--xray-bin` بدهید یا در `PATH`
بگذارید. در غیر این صورت `--download-xray` نسخهٔ رسمی را از GitHub می‌گیرد.

### تست خودشکل (selftest)

برای اطمینان از درستی کل زنجیرهٔ تست (بدون نیاز به سرور خارجی) یک سرور xray
لوکال بالا می‌آید و کلاینت لوکال را تست می‌کند:

```bash
.venv/bin/python agent.py --selftest --download-xray
```

---

## 📧 ایمیل

دو راه دارد:

1. **SMTP** — متغیرهای `SMTP_HOST`، `SMTP_PORT`، `SMTP_USER`، `SMTP_PASSWORD`،
   `SMTP_FROM` را بگذارید و `--email-to you@example.com` را اضافه کنید.
2. **فایل** — `--email-file email.json` ساختار ایمیل (subject/body_text/body_html)
   را می‌سازد تا با کانال دیگری (مثلاً Gmail API) ارسال شود.

---

## 📚 منابع

منابع در `sources.py` تعریف می‌شوند. هر منبع یک برچسب `iran_verified` دارد:
یعنی خودش کانفیگ‌ها را **از داخل ایران** تست می‌کند.

| اولویت | منبع | توضیح |
|---:|---|---|
| 1 | `penvpn-top` | PenVPN — تست‌شده از داخل ایران، **مرتب بر اساس پینگ** |
| 2 | `radikal-iran` | Raydikal — IRAN READY (TCP از ایران + انتقال ۵۰۰KB در ۸ ثانیه) |
| 3 | `radikal-fast` | Raydikal — FAST (median delay کمتر از ۸۰۰ms) |
| 4 | `caa-iran` | CAA_V2ray — لیست تأییدشده برای ایران |
| 5‑6 | `mahsafree-*` | MahsaFreeConfig (MTN / همراه اول) |
| 6 | `radikal-verified` | Raydikal — VERIFIED (درخواست واقعی پروکسی موفق) |
| 7 | `penvpn-all` | PenVPN — همهٔ کانفیگ‌های برتر |
| 8‑10 | `collector-*` | V2ray-Collector (VLESS/VMess/SS) |
| 11‑12 | `configfree-web`، `tconfig-web` | صفحات وب |
| 20‑21 | `github-search*` | جست‌وجوی زندهٔ GitHub |

برای افزودن منبع جدید کافی است یک `Source(...)` به `sources.py` اضافه کنید.

```bash
.venv/bin/python agent.py --list-sources      # نمایش منابع
.venv/bin/python agent.py --once --sources penvpn-top,radikal-iran
```

---

## 📁 خروجی‌ها

```
reports/<date>/
  configs.txt        # لیست خام (ورودی مستقیم به v2rayNG / Hiddify)
  configs_iran.txt   # لیست تمرکز‌شده بر ایران
  report.md          # گزارش خوانا
  report.html        # گزارش HTML
  report.json        # دادهٔ خام + نتیجهٔ تست
  email.json         # ساختار ایمیل (با --email-file)
```

---

## 🤖 ایجنت کانفیگ اختصاصی‌ساز (`personal_agent.py`)

لیستی می‌سازد که فقط مال شماست و **تازه** تست شده — نه کش ۲۴ ساعته، نه کانفیگ شانسی:

| دستور | کار |
|---|---|
| `python3 personal_agent.py` | ساخت از منابع تست‌شده-داخل-ایران + گیت ایران (≥۲ نود تهران) + اینستاگرام ×۲ |
| `python3 personal_agent.py --local` | **تست قطعی روی خط خودتان**: اینستاگرام ×۲ + یوتیوب + تلگرام، خروجی غیرایرانی معلوم |
| `python3 personal_agent.py --check --local` | بازبینی لیست فعلی روی خط خودتان (مرده همان لحظه حذف می‌شود) |
| `python3 personal_agent.py --loop --local --serve` | نگهبان دائمی + سرویس روی شبکه شما (`http://IP:8765/sub.txt` برای گوشی) |
| `python3 verify_mine.py` | میان‌بُر همان `--local --check` |
| `./make_my_config.sh` / `make_my_config.bat` | اجرای یک‌کلیکه حالت لوکال + سرویس |

خروجی: `sub_personal.txt` با اسم `[IR 85ms IG✓✓]` (یا `[LOCAL ...]` در حالت لوکال)،
گزارش کامل در `out/personal_agent_report.md` و تاریخچه در `out/personal_agent_state.json`.
در هر اجرا، هر کانفیگ تازه برای ورود باید هر دو گیت را پاس کند؛ کانفیگ مرده همان دور حذف می‌شود.

### سرور اختصاصی واقعی (کلید مال خودتان)
`personal_server/setup.sh` روی VPS شما یک سرور Xray جدا می‌سازد (VLESS+REALITY روی ۴۴۳ +
SS2022 روی ۸۴۴۳) با UUID و کلید X25519 تازه که هیچ‌کس دیگری ندارد، و لینک ثابت
`http://SERVER:8080/sub.txt` می‌دهد. چرخاندن کلید (`rotate`) لینک را عوض نمی‌کند:

```bash
sudo bash personal_server/setup.sh            # نصب روی VPS
sudo bash personal_server/setup.sh rotate     # چرخاندن کلیدها
DRY_RUN=1 bash personal_server/setup.sh       # فقط تست ساخت فایل‌ها (بدون نصب)
```

---
## 🧱 ساختار کد

| فایل | نقش |
|---|---|
| `agent.py` | نقطهٔ ورود، CLI، حلقهٔ اجرا، ارسال ایمیل |
| `collector.py` | مدل `Source`، دریافت از GitHub/وب، کش، حذف تکراری |
| `sources.py` | ثبت منابع |
| `parser.py` | پارس لینک‌های اشتراک و حتل‌های base64 |
| `tester.py` | موتور تست xray-core + دانلود باینری رسمی + selftest |
| `reporter.py` | رتبه‌بندی، گزارش، ساخت ایمیل |
| `personal_agent.py` | ایجنت اختصاصی‌ساز: ساخت/بازبینی/نگهبان/سرویس لیست شخصی (`--local` = تست قطعی روی خط خودتان) |
| `verify_mine.py` | میان‌بُر تست لوکال (`--local --check`) |
| `personal_server/setup.sh` | ساخت سرور اختصاصی واقعی روی VPS با کلید تازه (REALITY + SS2022) |

### پروتکل‌های پشتیبانی‌شده در تست

`vmess`، `vless`، `trojan`، `shadowsocks`، `hysteria2`، `tuic`

---

## ⚠️ نکات مهم و محدودیت‌ها

- **محدودیت شبکهٔ محیط Arena**: این sandbox فقط به `github.com`، `api.github.com`،
  `registry.npmjs.org` و `pypi.org` دسترسی خروجی دارد، بنابراین تست زندهٔ
  کانفیگ‌ها (اتصال به سرورهای V2Ray) اینجا ممکن نیست. تست زنده روی
  **GitHub Actions** اجرا می‌شود و دو گیت سخت‌گیرانه دارد — کانفیگ فقط وقتی
  منتشر می‌شود که **هر دو** را پاس کند:
  ۱) تازه (کش ۱۵ دقیقه‌ای) از حداقل **۲ نود داخل ایران** (check-host.net، تهران)
  به پورت سرور وصل شده باشد، و ۲) با تونل واقعی xray-core صفحهٔ واقعی
  **اینستاگرام** را باز کرده باشد (HTTP 200 + محتوای واقعی اینستاگرام).
  رتبه‌بندی بر اساس **پینگ ایران** است و اسم هر کانفیگ در اپ با
  `[IR 85ms IG✓]` شروع می‌شود تا پینگش قبل از وصل شدن معلوم باشد.
  توجه به محدودیت صداقت: نودهای check-host دیتاسنتری‌اند و فقط TCP را چک
  می‌کنند؛ ISP موبایل ایران (MCI/MTN) ممکن است فینگرپرینت پروتکل را بلاک کند.
  برای تست قطعی روی خط خودتان، روی همان خط (کرج/ترموکس/کامپیوتر) اجرا کنید:
  `SKIP_IRAN_CHECK=1 python3 refresh_personal.py`
  در این حالت خودِ تونل از داخل ایران تست می‌شود و فقط کانفیگ‌هایی می‌مانند
  که روی خط شما اینستاگرام را باز می‌کنند.
- اگر در محیط شما TLS با گواهی سفارشی رهگیری می‌شود، `REQUESTS_CA_BUNDLE` را به
  گواهی سیستم (مثلاً `/etc/ssl/certs/ca-certificates.crt`) بگذارید.
- کانفیگ‌های رایگان عمومی هستند و می‌توانند هر لحظه از کار بیفتند یا مسدود شوند؛
  برای حساب‌های حساس استفاده نکنید.
- آخرین تست قبل از ارسال: `--selftest` و `--no-test`.

---

## 🔒 امنیت

- هیچ کلید/رمزی در مخزن ذخیره نمی‌شود؛ فقط متغیرهای محیطی خوانده می‌شوند.
- `cache/`، `out/`، `bin/` و `reports/` در `.gitignore` هستند.
