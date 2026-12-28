# 🪟 Windows — راهنمای اتصال

## گزینه ۱: v2rayN (پیشنهادی، رایگان)
1. از [GitHub Releases](https://github.com/2dust/v2rayN/releases) دانلود و Extract کن (نیاز به نصب نداره)
2. `v2rayN.exe` رو اجرا کن
3. راست‌کلیک روی آیکون سینی → **Import VLESS link** → لینک رو پیست کن
4. روی سرور راست‌کلیک → **Start** یا دابل‌کلیک
5. ✅ آیکون آبی = وصلی

## گزینه ۲: Nekoray (رایگان)
1. از [GitHub](https://github.com/MatsuriDayo/nekoray/releases) دانلود کن
2. **Add profile from clipboard** → لینک رو پیست کن
3. مطمئن شو `flow = xtls-rprx-vision` باشه
4. دابل‌کلیک برای اتصال

## گزینه ۳: Hiddify
- از [hiddify.com](https://hiddify.com) دانلود کن → **Add from Clipboard**

## ⚙️ تنظیمات مهم
- **Routing Mode:** روی **Global** بذار
- **System Proxy:** فعال باشه تا مرورگرها از VPN استفاده کنن
- **TUN Mode:** اگه بعضی اپ‌ها (بازی، تلگرام دسکتاپ) کار نکردن، TUN رو روشن کن

## 🔍 تست
- `whatismyipaddress.com` → IP سرور
- `dnsleaktest.com` → بدون DNS ایرانی
