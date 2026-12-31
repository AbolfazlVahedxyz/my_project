# از اینجا شروع کن

سه مسیر داری. هر سه **بدون پول و بدون کارت** هستند. یکی را بردار؛ لازم نیست همه را.

---

## ۱) سریع‌ترین بدون هیچ حسابی — ۳۰ ثانیه (اگر Hiddify داری)

Hiddify را باز کن → `+` → **Add profile from link** → این را بچسبان:

```
https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/arena/7b375255-my-project/v2ray_agent/free_server/warp.conf
```

→ Connect.

**اگر ایمپورت خالی آمد یا کند بود، این را بگیر** (همان کانفیگ، ولی با endpoint اندازه‌گیری‌شده و `MTU = 1360`):
```
https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/arena/7b375255-my-project/v2ray_agent/free_server/warp_profile.json
```
⬅️ این یکی را **Import from file** کن (نه from link): فایل `.conf` را Hiddify به‌عنوان
subscription می‌خواند و خالی می‌ماند. پروفایل JSON با «Import from file» درست می‌آید.
اندازه‌گیری: ۱۰ مگابایت با ۶۹٫۵ مگابایت بر ثانیه، تیک‌تاک ۴۵۰KB در ۰٫۴۴ ثانیه.
اگر باز هم کند بود، `warp_fast2.conf` و `warp_fast3.conf` هم هستند
([`free_server/SPEED_FA.md`](free_server/SPEED_FA.md)).

اگر روی اپراتور تو کار نکرد، برو سراغ ۲.

---

## ۲) بدون هیچ حساب، مقاوم‌تر — Tor با بریج

بریج‌های **obfs4** تو در ایمیلت هستند (ایمیل «Re: get bridges» از torproject، همراه
فایل `qrcode.png`). هیچ حسابی لازم نیست.

**اندروید:** Orbot نصب کن → Config → Bridge → **اسکن QR** از همان فایل ایمیل → Connect → VPN mode
**کامپیوتر:** Tor Browser → ≡ Settings → Connection → Add bridge → متن بریج را بچسبان → Connect

بعد `https://check.torproject.org` را باز کن؛ باید بنویسد «Congratulations».

کند است (برای یوتیوب نه، برای تلگرام/وب/خبر بله) ولی از همه مقاوم‌تر است.

---

## ۳) بهترین سرعت — سرور اختصاصی خودت روی Cloudflare

این تنها گزینه‌ای است که سرور **مال خودت** می‌شود و مثل کانفیگ عمومی نمی‌میرد.

```
https://deploy.workers.cloudflare.com/?url=https://github.com/AbolfazlVahedxyz/my_project
```

وارد حساب Cloudflare شو → Deploy → آدرس worker را باز کن → لینک `vless://` را کپی کن
→ در Hiddify ایمپورت کن. (ثبت‌نام با ایمیل، بدون کارت.)

بعد از اینکه worker بالا آمد، در GitHub → Actions → **Verify a deployed worker** →
فقط آدرس worker را بده؛ خودم با تیک‌تاک و اینستاگرام تستش می‌کنم و نتیجه را می‌نویسم.

---

## چیزها خودشان آپدیت می‌شوند

لیست V2Box هر ۱۰ دقیقه، لیست اصلی هر ۵ دقیقه، WARP هر ساعت — جدول کامل و
توضیح اینکه چرا «همیشه» نیست: [`REFRESH_FA.md`](REFRESH_FA.md)

## اگر هیچ‌کدام نشد

بساز و بگو کدام مسیر، در کدام مرحله. یا بنویس «قطع شد» — با همان تست ۳۰ درخواستی
می‌سنجم و می‌گویم مشکل از سرور است یا از خط تو.

## چک کردن Worker خودت (اختیاری، بدون دکمه)

اگر Worker خودت را روی کلودفلر ساختی، فقط این را پر کن و کامیت کن:

```bash
# v2ray_agent/.verify-target
host=my-worker.my-name.workers.dev
uuid=
```

workflow «Verify a deployed worker» خودش اجرا می‌شود، از داخل خودِ Worker صفحهٔ واقعی می‌گیرد و نتیجه را در `v2ray_agent/ci-results/verify_worker/` می‌نویسد. اگر `uuid` را خالی بگذاری، از روی نام host حساب می‌شود.
