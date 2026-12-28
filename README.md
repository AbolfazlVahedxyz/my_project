# 🇮🇷 VPN شخصی مخصوص ایران — VLESS + REALITY

> **پروتکل:** VLESS + REALITY + XTLS Vision (پورت 443)
> **چرا این؟** تنها روشی که در 2025-2026 به‌طور پایدار از DPI ایران رد می‌شه. ترافیکش دقیقاً مثل باز کردن `www.microsoft.com` دیده می‌شه.
> **هزینه:** فقط یه VPS خارجی ~۵ دلار/ماه — بدون نیاز به دامین و گواهی SSL

---

## ⚡ نصب در ۲ دقیقه (روی VPS)

### ۱. یه VPS خارجی بگیر
- **لوکیشن پیشنهادی:** آلمان (Hetzner)، هلند، فنلاند، سنگاپور — نزدیک‌تر = سریع‌تر
- **مشخصات:** Ubuntu 24.04 یا Debian 12، حداقل ۱GB RAM، ۱ vCPU
- **ارائه‌دهنده‌ها:** Hetzner (~€۳.۷۹)، Vultr (~$۶)، DigitalOcean (~$۶)، Linode (~$۵)
- ⚠️ **مهم:** IP تمیز بگیر. IP‌های AWS/Google/Azure معمولاً تو ایران بلاکن. IP دیتاسنتری تازه از Hetzner/Vultr بهترین شانس رو داره.
- ⚠️ **هرگز** روی VPS داخلی ایران (اروان‌کلاد، پارس‌پک و...) هاست نکن — طبق قانون ملزم به دادن دیتا به نهادهای امنیتی هستن.

### ۲. وصل شو به سرور و اسکریپت رو اجرا کن
```bash
ssh root@YOUR_SERVER_IP

curl -fsSL https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/main/install.sh -o install.sh
chmod +x install.sh
sudo bash install.sh
```

اسکریپت خودش این کارها رو می‌کنه:
- Xray-core رو با نصاب رسمی XTLS نصب می‌کنه
- UUID + کلید REALITY + ShortID تولید می‌کنه
- کانفیگ `VLESS + REALITY + Vision` روی پورت 443 می‌نویسه
- BBR رو فعال می‌کنه (سرعت بیشتر)
- لینک `vless://` و QR Code تحویل می‌ده

> **پارامترها (اختیاری):**
> ```bash
> sudo REALITY_SNI=www.microsoft.com XRAY_PORT=443 bash install.sh
> ```
> SNI باید یه سایت واقعی با TLS 1.3 و HTTP/2 باشه که تو ایران بلاک نباشه. پیش‌فرض‌ها: `www.microsoft.com`، `www.bing.com`، `www.apple.com`

### ۳. لینک رو توی کلاینت وارد کن
لینک خروجی چیزی شبیه اینه:
```
vless://UUID@YOUR_IP:443?encryption=none&flow=xtls-rprx-vision&security=reality&sni=www.microsoft.com&fp=chrome&pbk=PUBLIC_KEY&sid=SHORT_ID&type=tcp#MyVPN
```
همون لینک رو کپی کن یا QR رو با گوشی اسکن کن. تمام.

---

## 📱 کلاینت‌ها (کدوم رو نصب کنم؟)

| پلتفرم | اپ پیشنهادی | لینک دانلود |
|--------|-------------|-------------|
| **Android** | v2rayNG یا Hiddify | GitHub Releases / Google Play |
| **iOS** | Streisand (رایگان) یا Shadowrocket | App Store |
| **Windows** | v2rayN یا Nekoray | GitHub Releases |
| **macOS** | Hiddify یا Streisand | GitHub / App Store |
| **Linux** | NekoRay یا sing-box | GitHub |

📖 راهنمای قدم‌به‌قدم هر پلتفرم: پوشه [`client/`](client/)

---

## 🛠 ابزارها

```bash
# ساخت لینک vless از روی پارامترها (بدون نصب روی سرور)
python3 tools/generate_link.py --uuid UUID --ip YOUR_IP --pbk PUBLIC_KEY --sid SHORT_ID

# مشاهده لینک ذخیره‌شده روی سرور
sudo bash install.sh show

# حذف کامل
sudo bash uninstall.sh
```

---

## 🔒 نکات امنیتی مهم

1. **لینک vless رو با کسی شریک نشو** — هر کسی لینک رو داشته باشه می‌تونه وصل بشه. برای چند کاربر، از پنل 3x-ui استفاده کن (بخش پایین).
2. **Kill Switch رو فعال کن** — توی تنظیمات کلاینت، «Always-on VPN» رو روشن کن تا اگه VPN قطع شد، اینترنت مستقیم وصل نشه و لو نری.
3. **DNS Leak تست کن** — بعد از وصل شدن برو `dnsleaktest.com` — نباید هیچ DNS ایرانی ببینی.
4. **اگه IP بلاک شد:** یه VPS جدید با IP تازه بگیر و اسکریپت رو دوباره اجرا کن. REALITY با حجم بالای ~۱۰۰GB روی یه IP ممکنه توسط ایرانسل/همراه اول graylist بشه — چرخش IP راه‌حل استاندارد این روزهاست.
5. **ساعت سرور رو چک کن** — REALITY به اختلاف ساعت حساسه: `timedatectl` باید درست باشه.

---

## 👨‍👩‍👧‍👦 برای خانواده / چند کاربر — پنل 3x-ui

اگه می‌خوای برای چند نفر کانفیگ جدا بدی (با محدودیت حجم/زمان)، به‌جای اسکریپت ساده از پنل استفاده کن:

```bash
bash <(curl -Ls https://raw.githubusercontent.com/MHSanaei/3x-ui/master/install.sh)
```

بعد توی پنل یه Inbound با این تنظیمات بساز:
- **Protocol:** VLESS
- **Port:** 443
- **Security:** REALITY
- **Flow:** xtls-rprx-vision
- **SNI:** www.microsoft.com

---

## 📂 ساختار پروژه

```
.
├── install.sh            # نصب یک‌کلیکی روی VPS (Ubuntu/Debian)
├── uninstall.sh          # حذف کامل Xray
├── config.json.example   # نمونه کانفیگ سرور
├── tools/
│   └── generate_link.py  # ساخت لینک vless
├── client/
│   ├── android.md
│   ├── ios.md
│   ├── windows.md
│   └── macos.md
├── docs/
│   ├── vps-guide.md      # راهنمای انتخاب VPS
│   └── troubleshooting.md # رفع اشکال
└── README.md
```

---

## ❓ سوالات متداول

**چرا WireGuard/OpenVPN نه؟**
چون DPI ایران امضای handshake اون‌ها رو می‌شناسه و تو چند دقیقه بلاک می‌کنه. REALITY به‌جای handshake VPN، یه handshake واقعی TLS با یه سایت واقعی انجام می‌ده.

**چرا پورت 443؟**
چون پورت HTTPSـه — بلاک کردنش یعنی بلاک کردن کل اینترنت. فایروال‌ها نمی‌تونن بدون اختلال جدی اون رو ببندن.

**سرعت چطوره؟**
بسته به لوکیشن VPS: آلمان/هلند از ایران معمولاً ۲۰ تا ۱۰۰ مگابیت. سنگاپور برای جنوب ایران بهتره.

**اگه موقع اعتراضات/بلک‌اوت اینترنت کامل قطع بشه؟**
هیچ VPNای کار نمی‌کنه چون اصلاً ترافیکی برای تونل کردن نیست. REALITY فقط برای دوره‌های فیلترینگ عادیه.

---

## ⚖️ سلب مسئولیت
این پروژه برای استفاده شخصی و آموزشیه. قوانین استفاده از VPN بسته به کشور متفاوته — خودت مسئولیت استفاده‌ات رو بپذیر.

## 🙏 منابع
- [Xray-core (XTLS)](https://github.com/XTLS/Xray-core)
- [REALITY Protocol](https://github.com/XTLS/REALITY)
- [3x-ui Panel](https://github.com/MHSanaei/3x-ui)
- [v2rayNG](https://github.com/2dust/v2rayNG) · [Hiddify](https://github.com/Hiddify/Hiddify-Next) · [Streisand](https://github.com/StreisandVPN/Streisand)
