# 🛡️ FreeVPN — فیلترشکن رایگان که از داخل ایران کار می‌کند

بدون ثبت‌نام، بدون کارت بانکی، بدون سرور، بدون `pip install`.
سه راه دارد؛ هر کدام را خواستی انتخاب کن — **راه ۱ ساده‌ترین است و صفر نصب دارد.**

| راه | برای چه کسی | چقدر زمان می‌برد | سختی |
|---|---|---|---|
| **۱. اشتراک آماده** | فقط گوشی/تبلت داری | ۱ دقیقه | ⭐ |
| **۲. اجرای محلی** | لپ‌تاپ/PC داری (ویندوز، مک، لینوکس) | ۳ دقیقه | ⭐⭐ |
| **۳. سرور اختصاصی رایگان** | می‌خواهی همیشه یک پشتیبان داشته باشی که کسی نتواند بسوزاندش | ۵ دقیقه | ⭐⭐⭐ |

---

## وضعیت ساخت خودکار

[![FreeVPN publish](https://github.com/AbolfazlVahedxyz/my_project/actions/workflows/freevpn-publish.yml/badge.svg?branch=main)](https://github.com/AbolfazlVahedxyz/my_project/actions/workflows/freevpn-publish.yml)

اشتراک بالا با گیت‌هاب اکشنز ساخته می‌شود: هر ۲۰ دقیقه منابع دوباره خوانده
می‌شوند، ۸۰ کانفیگ اول به‌صورت زنده تست می‌شوند و فقط سالم‌ها داخل
`freevpn/public/` نوشته می‌شوند.

---

## راه ۱ — اشتراک آماده (فقط گوشی، بدون نصب چیزی)

اشتراک هر ۲۰ دقیقه خودش به‌روز می‌شود. یک بار اضافه کن، تمام.

```
https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/main/freevpn/public/sub.txt
```

اگر این آدرس در شبکه‌ات باز نشد، آینهٔ آن را امتحان کن:

```
https://cdn.jsdelivr.net/gh/AbolfazlVahedxyz/my_project@main/freevpn/public/sub.txt
```

**در اندروید (v2rayNG):**
1. اپ `v2rayNG` را نصب کن (اگر از Play Store ساخته نشد، فایل APK را از کانال تلگرام پروژه بگیر).
2. `＋` بالا → **Import config from URL** → آدرس بالا را بچسبان → `Import`.
3. روی `PROXY` (گروه `url-test`) یک بار بزن → **Connect**.

**در آیفون (Streisand / Shadowrocket / Hiddify):**
`Streisand → Add → Add from URL →` آدرس بالا.

**در ویندوز/مک (Hiddify / v2rayN / Clash Verge):**
لینک `/clash.yaml` یا `/singbox.json` را به‌جای `sub.txt` بده.

> پروکسی‌های تلگرام (وقتی هیچ چیز دیگری کار نمی‌کند):
> `freevpn/public/telegram_proxies.txt` → هر لینک `tg://proxy...` را باز کن، تلگرام خودش اضافه می‌کند.

---

## راه ۲ — اجرای محلی روی لپ‌تاپ (با سوییچ خودکار)

این نسخه کانفیگ‌ها را **از شبکهٔ خودت** (یعنی از داخل ایران) تست می‌کند و بعد یک
پروکسی محلی بالا می‌آورد؛ اگر یک کانفیگ بمیرد، خودش در چند ثانیه می‌رود روی کانفیگ
بعدی. مرورگر و تلگرام را یک بار روی پروکسی تنظیم می‌کنی و دیگر دست نمی‌زنی.

```bash
cd freevpn
python3 freevpn.py doctor      # چه چیزهایی از این شبکه در دسترس است؟
python3 freevpn.py up          # پروکسی محلی: SOCKS5 127.0.0.1:10808 · HTTP 127.0.0.1:10809
```

روی گوشی هم می‌خواهی (همان وای‌فای):

```bash
python3 freevpn.py sub         # یک صفحهٔ محلی با لینک اشتراک می‌سازد
```

خروجی چیزی شبیه این است:

```
http://192.168.1.7:8888/       ← صفحهٔ راهنما (از مرورگر گوشی باز کن)
http://192.168.1.7:8888/sub    ← لینک اشتراک برای v2rayNG
```

### تنظیم مرورگر/سیستم روی پروکسی محلی

| سیستم | کار |
|---|---|
| ویندوز | Settings → Network & Internet → Proxy → Manual → `127.0.0.1:10809` |
| مک | System Settings → Network → Proxies → Web Proxy + Secure Web Proxy |
| لینوکس / ترمینال | `export http_proxy=http://127.0.0.1:10809 https_proxy=http://127.0.0.1:10809` |
| کروم | `google-chrome --proxy-server="http://127.0.0.1:10809"` |

> `xray-core` اگر نبود، خودکار دانلود می‌شود — از گیت‌هاب، و اگر گیت‌هاب بسته بود از
> آینه‌های `ghproxy/ghfast/gitmirror` و در آخر از رجیستری npm. یعنی حتی با اینترنت
> فیلترشده هم می‌تواند خودش را نصب کند.

### اجرای دائمی (خودکار با روشن شدن سیستم)

```bash
python3 freevpn.py service install      # systemd (لینوکس) / launchd (مک) / Task Scheduler (ویندوز)
python3 freevpn.py service status
python3 freevpn.py service uninstall
```

---

## راه ۳ — سرور اختصاصی رایگان خودت (بدون VPS، بدون کارت بانکی)

کانفیگ‌های عمومی مشترک‌اند و ممکن است روزی بسوزند. با یک حساب Cloudflare (رایگان،
بدون کارت) می‌توانی **سرور شخصی خودت** را در ۲ دقیقه بالا بیاوری:

```bash
cd freevpn/relay
npx wrangler login
npx wrangler secret put UUID      # node -e "console.log(crypto.randomUUID())"
npx wrangler deploy
```

بعد آدرس `https://freevpn-edge.<subdomain>.workers.dev/sub` را در کلاینت Import کن.
جزئیات و روش «بدون ترمینال» (داشبورد Cloudflare): [`relay/README.md`](relay/README.md)

این سرور مال خودت است: فقط تو UUID آن را می‌دانی، برای تو و چند نفر از دوستانت
کافی است و اگر روزی کند شد، UUID را عوض می‌کنی.

---

## 🧠 چطور کار می‌کند

```
۲۱ منبع عمومی (GitHub)           xray-core (تست زنده)              خروجی
┌─────────────────────┐        ┌──────────────────┐        ┌────────────────────┐
│ Raydikal IRAN READY │        │ SOCKS + HTTP     │        │ sub.txt (base64)   │
│ PenVPN (ping-sorted)│  ───▶  │   inbound        │  ───▶  │ clash.yaml         │
│ CAA iran-verified   │        │   ↓              │        │ singbox.json       │
│ MahsaFree (MTN/MCI) │        │ یک کانفیگ واقعی  │        │ telegram_proxies   │
│ ۱۵ منبع دیگر…       │        │   ↓              │        │ report.md / index  │
└─────────────────────┘        │ 204 از CDNها     │        └────────────────────┘
                               └──────────────────┘
```

1. **جمع‌آوری** — ۲۱ منبع که خودشان ساعت‌به‌ساعت به‌روز می‌شوند؛ چهارتای اول را
   خودِ ناشر از داخل ایران تست می‌کند (این مهم‌ترین فیلتر است: سروری که از آلمان
   جواب می‌دهد ممکن است برای ISP ایرانی مرده باشد).
2. **پاک‌سازی** — حذف تکراری، حذف placeholderها (`127.0.0.1`، IP خصوصی، reality
   بدون کلید عمومی)، اولویت به پروتکل‌های مقاوم‌تر (VLESS/REALITY > Trojan > HY2 > …).
3. **تست زنده** — با موتور رسمی `xray-core` یک تونل واقعی بالا می‌آید و از داخل
   همان شبکهٔ تو به `generate_204` درخواست می‌فرستد. فقط پاسخ موفق = سالم.
4. **خروجی** — اشتراک استاندارد + پروفایل Clash/sing-box + پروکسی تلگرام.
5. **نگهداری** — `freevpn.py up` هر ۴۵ ثانیه سلامت تونل را چک می‌کند و در صورت
   قطعی، خودکار سوییچ می‌کند.

---

## 📋 دستورها

| دستور | کار |
|---|---|
| `freevpn.py doctor` | عیب‌یابی: اینترنت مستقیم، آینه‌ها، xray، کش |
| `freevpn.py refresh` | جمع‌آوری + تست زنده + ساخت همهٔ خروجی‌ها |
| `freevpn.py up` | پروکسی محلی با سوییچ خودکار (قلب برنامه) |
| `freevpn.py up --once` | فقط بهترین کانفیگ را پیدا/تست کن و خارج شو |
| `freevpn.py sub` | سرو اشتراک روی شبکهٔ محلی برای گوشی |
| `freevpn.py list` | دیدن کانفیگ‌های رتبه‌بندی‌شده |
| `freevpn.py status` | وضعیت پروکسی در حال اجرا |
| `freevpn.py check` | تست یک آدرس از طریق پروکسی در حال اجرا |
| `freevpn.py url` | چاپ لینک‌های اشتراک آماده |
| `freevpn.py selftest` | تست کامل موتور بدون اینترنت (تونل لوکال) |
| `freevpn.py sources` | لیست منابع |
| `freevpn.py service install\|uninstall\|status` | اجرای خودکار |

نکته‌های پرکاربرد:

```bash
python3 freevpn.py refresh --no-test              # سریع، بدون تست (وقتی عجله داری)
python3 freevpn.py refresh --max-test 120         # تست بیشتر = لیست سالم‌تر = کندتر
python3 freevpn.py refresh --sources radikal-iran,caa-iran
python3 freevpn.py up --http-port 8080 --socks-port 1080
FREEVPN_LANG=en python3 freevpn.py up             # پیام‌ها انگلیسی
FREEVPN_HOME=/path python3 freevpn.py up          # پوشهٔ دادهٔ دیگر
```

---

## 🩺 عیب‌یابی

| نشانه | علت رایج | راه‌حل |
|---|---|---|
| `doctor` می‌گوید آینه‌ها جواب نمی‌دهند | DNS یا بلاک کامل گیت‌هاب | `FREEVPN_GITHUB_TOKEN=...` و/یا DNS را روی `1.1.1.1`/`8.8.8.8` بگذار؛ بعد دوباره `doctor` |
| «هیچ کانفیگی از این شبکه جواب نداد» | تست‌ها از این شبکه بسته‌اند (مثلاً فقط تلگرام باز است) | با `--no-test` لیست را بساز، روی گوشی امتحان کن؛ یا راه ۳ را بالا بیاور |
| `پورت اشغال است` | کلاینت دیگری روی ۱۰۸۰۸/۱۰۸۰۹ است | `--socks-port 20808 --http-port 20809` |
| وصل است ولی صفحه باز نمی‌شود | پروکسی سیستم ست نشده / DNS | بخش «تنظیم مرورگر» بالا؛ در فایرفاکس `about:config` → `network.proxy.socks_remote_dns=true` |
| سرعت کم است | کانفیگ عمومی شلوغ است | `refresh --max-test 120` و بعد `up`؛ یا راه ۳ (سرور شخصی) |
| xray دانلود نمی‌شود | همهٔ آینه‌ها بسته | فایل `xray` را دستی در `~/.freevpn/bin/` بگذار یا `FREEVPN_XRAY=/path/to/xray` |

اگر چیز عجیبی دیدی: `FREEVPN_DEBUG=1 python3 freevpn.py <دستور>` و لاگ‌ها در
`~/.freevpn/freevpn.log` و `~/.freevpn/xray.log`.

---

## ⚠️ محدودیت‌ها و امنیت (این را بخوان)

- **کانفیگ عمومی = مشترک.** صاحب آن سرور ترافیک را می‌بیند (همان‌قدر که ISP می‌بیند).
  برای بانک، ایمیل اصلی، حساب‌های کاری و هر چیز حساس **از این کانفیگ‌ها استفاده نکن**.
  برای کارهای حساس: راه ۳ (سرور خودت) یا یک سرویس پولی معتبر.
- سایت‌های HTTPS با این تونل امن می‌مانند (TLS دست‌نخورده است)، ولی نام دامنه‌هایی
  که باز می‌کنی برای صاحب سرور قابل دیدن است.
- کانفیگ‌های عمومی هر لحظه ممکن است بمیرند — این طبیعی است؛ برای همین سوییچ
  خودکار و به‌روزرسانی هر ۲۰ دقیقه ساخته شده.
- این ابزار چیزی را «هک» نمی‌کند و از هیچ سرویس پولی سوءاستفاده نمی‌کند؛ فقط
  کانفیگ‌هایی را که خودِ ناشرانشان عمومی کرده‌اند جمع، تست و مرتب می‌کند.

---

## 🧪 تست‌ها

```bash
python3 -m unittest discover -s freevpn/tests -v     # ۳۱ تست پایتون
node freevpn/relay/tests.mjs                          # ۱۳ تست ورکر
python3 freevpn/freevpn.py selftest                   # تونل واقعی روی loopback
```

تست‌های integration اگر `xray` روی سیستم نباشد خودکار skip می‌شوند
(برای اجرای اجباری: `FREEVPN_TEST_XRAY=/path/to/xray`).

---

## 📁 ساختار

```
freevpn/
├── freevpn.py            # CLI (doctor / refresh / up / sub / list / service / url)
├── fvcore/
│   ├── sources.py        # رجیستری ۲۱ منبع (چهار منبع ایران‌تأییدشده)
│   ├── net.py            # دانلودر چندآینه‌ای (raw → jsDelivr → gitmirror → ghproxy → API)
│   ├── httpx.py          # کلاینت HTTP/S بدون وابستگی، با پشتیبانی CONNECT
│   ├── links.py          # شیم روی v2ray_agent/parser.py + فیلترهای ایران + MTProto
│   ├── collect.py        # جمع‌آوری، حذف تکراری، رتبه‌بندی
│   ├── xraycore.py       # دانلود/اجرای xray-core و ساخت کانفیگ کلاینت
│   ├── health.py         # تست زنده (تأخیر + IP و کشور خروجی)
│   ├── runner.py         # پروکسی دائمی + سوییچ خودکار
│   ├── export.py         # sub.txt / clash.yaml / singbox.json / HTML / تلگرام
│   └── service.py        # systemd / launchd / Task Scheduler
├── relay/                # سرور رایگان اختصاصی روی Cloudflare Workers
├── public/               # خروجی‌های منتشرشده (لینک اشتراک، هر ۲۰ دقیقه به‌روز)
└── tests/                # ۳۱ تست
```

بدون هیچ وابستگی بیرونی: فقط کتابخانهٔ استاندارد پایتون ۳.۹+ (و برای تست‌های
ورکر، Node 18+).

---

## 🙏 منابع و اعتبارها

[XTLS/Xray-core](https://github.com/XTLS/Xray-core) (موتور تونل)،
[0xRadikal/Free-v2ray-Configs](https://github.com/0xRadikal/Free-v2ray-Configs)،
[penij/v2ray](https://github.com/penij/v2ray)،
[CAA-Family/CAA_V2ray](https://github.com/CAA-Family/CAA_V2ray)،
[mahsanet/MahsaFreeConfig](https://github.com/mahsanet/MahsaFreeConfig)،
[SoliSpirit](https://github.com/SoliSpirit)،
[MhdiTaheri/V2rayCollector](https://github.com/MhdiTaheri/V2rayCollector)،
[ALIILAPRO/v2rayNG-Config](https://github.com/ALIILAPRO/v2rayNG-Config)،
[mirrorrepomagic](https://github.com/mirrorrepomagic/free-v2ray-public-list)،
[tgmtproxy](https://github.com/tgmtproxy/telegram-mtproto-proxy-list)
و بقیهٔ کسانی که کانفیگ‌هایشان را عمومی می‌کنند.
