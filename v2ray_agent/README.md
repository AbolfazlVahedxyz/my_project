# 🤖 V2Ray Config Agent

ایجنتی برای **جست‌وجوی کانفیگ‌های V2Ray/Xray رایگان در کل اینترنت، تست زنده با
موتور رسمی xray-core، گرفتن پینگ، و ارسال لیست سالم به ایمیل**.

> 🛡️ **دنبال یک فیلترشکن آماده و بدون نصب هستی؟**
> پوشهٔ [`freevpn/`](../freevpn/README.md) را ببین: اشتراک آماده (هر ۲۰ دقیقه
> به‌روز)، پروکسی محلی با سوییچ خودکار، و یک سرور اختصاصی رایگان روی
> Cloudflare Workers. این ایجنت (`v2ray_agent`) موتور جمع‌آوری/تست/گزارش است؛
> FreeVPN همان ایده را برای مصرف مستقیم کاربر بسته‌بندی می‌کند.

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

## 🧱 ساختار کد

| فایل | نقش |
|---|---|
| `agent.py` | نقطهٔ ورود، CLI، حلقهٔ اجرا، ارسال ایمیل |
| `collector.py` | مدل `Source`، دریافت از GitHub/وب، کش، حذف تکراری |
| `sources.py` | ثبت منابع |
| `parser.py` | پارس لینک‌های اشتراک و حتل‌های base64 |
| `tester.py` | موتور تست xray-core + دانلود باینری رسمی + selftest |
| `reporter.py` | رتبه‌بندی، گزارش، ساخت ایمیل |

### پروتکل‌های پشتیبانی‌شده در تست

`vmess`، `vless`، `trojan`، `shadowsocks`، `hysteria2`، `tuic`

---

## ⚠️ نکات مهم و محدودیت‌ها

- **محدودیت شبکهٔ محیط Arena**: این sandbox فقط به `github.com`، `api.github.com`،
  `registry.npmjs.org` و `pypi.org` دسترسی خروجی دارد، بنابراین تست زندهٔ
  کانفیگ‌ها (اتصال به سرورهای V2Ray) اینجا ممکن نیست. به همین دلیل ایمیل ارسال‌شده
  رتبه‌بندی را بر اساس **منابعی که خودشان از داخل ایران تست می‌کنند** انجام می‌دهد.
  برای گرفتن **پینگ زنده**، ایجنت را روی سیستم خودتان (مثلاً کرج) اجرا کنید:
  `./run.sh --once --download-xray --tested-from "Karaj, IR"`.
- اگر در محیط شما TLS با گواهی سفارشی رهگیری می‌شود، `REQUESTS_CA_BUNDLE` را به
  گواهی سیستم (مثلاً `/etc/ssl/certs/ca-certificates.crt`) بگذارید.
- کانفیگ‌های رایگان عمومی هستند و می‌توانند هر لحظه از کار بیفتند یا مسدود شوند؛
  برای حساب‌های حساس استفاده نکنید.
- آخرین تست قبل از ارسال: `--selftest` و `--no-test`.

---

## 🔒 امنیت

- هیچ کلید/رمزی در مخزن ذخیره نمی‌شود؛ فقط متغیرهای محیطی خوانده می‌شوند.
- `cache/`، `out/`، `bin/` و `reports/` در `.gitignore` هستند.

---

## 🩺 سلامت منابع (واقعیت تلخ)

```bash
python3 audit_sources.py            # وضعیت هر منبع: زنده؟ چند روز کهنه؟ چند کانفیگ؟
python3 audit_sources.py --json
```

اندازه‌گیری ۲۰۲۶-۱۲-۲۹ نشان داد بیشتر «منبع»های معروف یک **استخر مشترک** هستند:

| منبع | سرور یکتا | هم‌پوشانی با `radikal-verified` |
|---|---:|---:|
| `radikal-verified` | ۲۷۱۲ | ۱۰۰٪ |
| `mahdibland/Eternity` | ۲۰۰ | ۹۷٪ |
| `caa-iran` | ۴۵۴ | ۶۶٫۵٪ |
| `collector-vless` | ۴۷۳ | ۳۱٪ |
| `ALIILAPRO/sub.txt` | ۲۹۳ | ۲۲٪ |
| `mahdibland/EternityAir` | ۶۰ | ۰٪ |
| `penvpn-top` | ۱۹ | ۰٪ |

یعنی لیست‌های «مختلف» عملاً همان سرورها را می‌دهند؛ همان‌ها هم بین همه تقسیم
می‌شوند و در چند ساعت مسدود/اشباع می‌شوند. به همین دلیل:

* منابع کم‌هم‌پوشانی (`mahdibland-eternityair`، `aliilapro-sub`) به `sources.py` اضافه شدند؛
* `radikal-verified` به اولویت آخر (۳۰) رفت؛
* «تست‌شده از ایران» فقط ادعای منبع است، نه تأیید واقعی. تأیید واقعی = تونل xray
  (`check_sites.py` / `personal_agent.py`).

## 🧪 تست روی خط خودت (مهم‌ترین قدم)

```bash
# روی کامپیوتر خودت در ایران؛ VPN فعلی را خاموش کن
bash make_my_config.sh            # لینوکس/مک
make_my_config.bat                # ویندوز
```
`personal_agent.py --local` هر کاندید را با تونل واقعی xray باز می‌کند، اینستاگرام/
یوتیوب/تلگرام را چک می‌کند و فقط آن‌هایی که روی **خط خودت** جواب می‌دهند را در
`sub_personal.txt` می‌نویسد.

## 🏠 سرور اختصاصی (تنها چیزی که واقعاً پایدار است)

```bash
# روی VPS تازه (Ubuntu/Debian)
sudo bash personal_server/setup.sh          # نصب + کلید تازه + لینک ساب
sudo bash personal_server/setup.sh rotate   # چرخاندن کلیدها (لینک ثابت می‌ماند)
sudo bash personal_server/setup.sh show
```
VLESS+REALITY روی ۴۴۳ و Shadowsocks-2022 روی ۸۴۴۳ می‌سازد و لینک ثابت
`http://SERVER_IP:8080/sub.txt` می‌دهد؛ هیچ‌کس دیگری از آن استفاده نمی‌کند.
