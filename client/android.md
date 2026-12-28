# 📱 Android — راهنمای اتصال

## گزینه ۱: v2rayNG (پیشنهادی، رایگان)
1. از [GitHub Releases](https://github.com/2dust/v2rayNG/releases) آخرین APK رو دانلود و نصب کن
2. لینک `vless://` رو کپی کن
3. اپ رو باز کن → دکمه **＋** → **Import config from clipboard**
4. روی سرور بزن → **Start** (آیکون V)
5. ✅ وصل شدی — برای تست برو `instagram.com`

## گزینه ۲: Hiddify (رایگان، همه‌پلتفرمی)
1. از [Google Play](https://play.google.com/store/apps/details?id=app.hiddify.com) یا GitHub نصب کن
2. **＋ New Profile** → **Add from Clipboard** → لینک رو پیست کن
3. **Connect**

## ⚙️ تنظیمات مهم
- **Routing:** روی **Global** بذار (نه Rule-based) — وگرنه بعضی اپ‌ها از VPN رد نمی‌شن
- **Kill Switch / Always-on:** تنظیمات گوشی → VPN → Always-on رو فعال کن تا اگه VPN قطع شد اینترنت مستقیم وصل نشه
- **Split Tunneling:** برای اپ‌های ایرانی (بانک، اسنپ، دیوار) که IP خارجی رو بلاک می‌کنن، اون اپ‌ها رو از VPN مستثنی کن

## 🔍 تست
- `whatismyipaddress.com` → باید IP سرور خارجی رو نشون بده، نه IP ایران
- `dnsleaktest.com` → هیچ DNS ایرانی نباید دیده بشه
