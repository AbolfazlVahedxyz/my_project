# همهٔ لینک‌ها — یک‌جا

آخرین به‌روزرسانی: ۲۰۲۶-۱۲-۳۰ · برنچ: `arena/7b375255-my-project`

---

## ۰) سرور شخصی خودت، مجانی، بدون کارت — روی Cloudflare

نه VPS، نه دامنه، نه پول. یک Worker روی حساب رایگان Cloudflare که فقط مال خودت است.

۰. سریع‌ترین راه — یک کلیک: <https://deploy.workers.cloudflare.com/?url=https://github.com/AbolfazlVahedxyz/my_project>
۱. یا دستی: <https://dash.cloudflare.com/sign-up> ثبت‌نام کن (کارت نمی‌خواهد)
۲. Workers & Pages → Create → Worker → Deploy
۳. Edit code → کل [`cf_worker/_worker.js`](cf_worker/_worker.js) را جای کد بچسبان → Deploy
۴. (اختیاری) Settings → Variables: `UUID` = یک uuid v4 تازه، `PATH` = `/`  → Deploy
   بدون این‌ها هم کار می‌کند؛ UUID را خودش می‌سازد و روی صفحه نشان می‌دهد.
۵. آدرس worker را باز کن؛ همان‌جا لینک کانفیگت هست
۶. پروفایل چندآدرسی با failover:

```bash
python3 cf_worker/build_cf_profile.py --host <worker>.workers.dev --uuid <UUID> --out cf_profile.json
```

راهنمای کامل + عیب‌یابی همراه اول/ایرانسل: [`cf_worker/README_FA.md`](cf_worker/README_FA.md)

---

## ۰.۵) بدون هیچ حساب: Tor با بریج

بریج‌های **obfs4** همین الان در ایمیلت هستند (از `bridges@torproject.org`، فایل QR هم دارد).
Orbot (اندروید) یا Tor Browser → Connection → بریج را بچسبان → Connect.
کند است ولی حساب و کارت نمی‌خواهد: [`tor_bridge/README_FA.md`](tor_bridge/README_FA.md)

---

## ۱) سرور رایگان — صفر تومان (بدون حساب، بدون کارت)

آماده‌ترین گزینه. کلیدش بدون هیچ ثبت‌نامی ساخته شده و از داخل تونل، محتوای واقعی
تیک‌تاک (دو بار) و اینستاگرام (دو بار) تست شده است.

| فایل | لینک |
|---|---|
| کانفیگ اصلی (Hiddify / WireGuard) | https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/arena/7b375255-my-project/v2ray_agent/free_server/warp.conf |
| جایگزین ۱ تا ۵ | `warp_alt2.conf` … `warp_alt6.conf` در همان پوشه |
| لیست ۹۹ endpoint سالم | https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/arena/7b375255-my-project/v2ray_agent/free_server/warp_endpoints.txt |
| کانفیگ xray (برای v2rayNG-مانند) | https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/arena/7b375255-my-project/v2ray_agent/free_server/warp_xray.json |
| راهنما | https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/arena/7b375255-my-project/v2ray_agent/free_server/README_FA.md |

**نحوهٔ استفاده:** Hiddify → Add profile → Import from clipboard (محتوای `warp.conf`)
یا اپ WireGuard → Import tunnel from file.
اگر وصل نشد: `warp_alt2.conf` تا `warp_alt6.conf` را به ترتیب امتحان کن.

---

## ۲) پروفایل ضدـقطع (failover خودکار) — این را برای «همش قطع» بزن

یک پروفایل که **۴۰ سرور** را همزمان نگه می‌دارد، هر ۳۰ ثانیه همه را تست می‌کند
و تا سرور فعال بمیرد، خودش روی سرور سالم بعدی می‌رود. دیگر لازم نیست دستی عوض کنی.

| فایل | لینک |
|---|---|
| برای Hiddify / sing-box (موبایل و دسکتاپ) | https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/arena/7b375255-my-project/v2ray_agent/resilient_singbox.json |
| برای xray روی کامپیوتر | https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/arena/7b375255-my-project/v2ray_agent/resilient_xray.json |

**Hiddify:** `+` → Add profile → Import from file → فایل `resilient_singbox.json`
**کامپیوتر:** `xray run -c resilient_xray.json` → پروکسی `127.0.0.1:10808` (socks) و `:10809` (http)

اندازه‌گیری واقعی (۹۰ ثانیه، ۳۰ درخواست پشت سر هم): **۳۰ از ۳۰ موفق**، صفر قطعی،
و در همین مدت ۱۰ بار محتوای کامل تیک‌تاک (۴۵۸KB) و اینستاگرام (۴۰۲KB) دانلود شد.

---

## ۲.۵) لیست عمومی ضدـفلیک — ۳۸ کانفیگ

فقط کانفیگ‌هایی که در **چند اجرای مستقل** زنده ماندند و هر بار محتوای واقعی
گوگل/یوتیوب/تلگرام/جمینای/تیک‌تاک/اینستاگرام را آوردند (تیک‌تاک و اینستا دو بار).

```
https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/arena/7b375255-my-project/v2ray_agent/sub_stable.txt
```

این لینک را در v2rayNG / Hiddify به‌عنوان **Subscription** بگذار؛ هر اجرا خودش
به‌روز می‌شود (Update بزن).

---

## ۳) سرور شخصی — برای وقتی که خواستی مالِ خودت را داشته باشی

هزینهٔ واقعی ۳ تا ۷ دلار در ماه، ولی کانفیگ **اختصاصی** است: IP تازه، کلید تازه،
هیچ‌کس دیگری روی آن نیست. سرتاسر تست شده (VLESS+REALITY و SS2022، هر دو ۶/۶ سایت
با تیک‌تاک و اینستای دو بار).

| چیز | لینک |
|---|---|
| اسکریپت نصب (یک دستور) | https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/arena/7b375255-my-project/v2ray_agent/personal_server/setup.sh |
| راهنما + کجا بخری | https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/arena/7b375255-my-project/v2ray_agent/personal_server/README_FA.md |

```bash
curl -fsSL https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/arena/7b375255-my-project/v2ray_agent/personal_server/setup.sh -o setup.sh && sudo bash setup.sh
```

---

## ۴) خودت تست کن (بدون خرید)

**کانفیگ رایگان، روی خط خودت — با همان گیت تیک‌تاک/اینستا:**
```bash
git clone https://github.com/AbolfazlVahedxyz/my_project.git
cd my_project/v2ray_agent && pip install requests
python3 verify_mine.py --wg free_server/warp.conf
```

**سرور ۳ دلاری، بدون خرید (روی کامپیوتر خودت ساخته و تست می‌شود):**
```bash
python3 personal_server/selftest.py
```

**روی سرور واقعی، وقتی خریدی:**
```bash
python3 verify_mine.py --sub http://IP-سرور:8080/sub.txt
```

**یا با یک کلیک در گیت‌هاب:** Actions → *Personal server check* → Run workflow —
نتیجه در `ci-results/personal_selftest/` ذخیره می‌شود.

### ابزار تست

هر کانفیگ یا لینک ساب را با همان گیت سخت روی خط خودت امتحان می‌کند:

```bash
git clone https://github.com/AbolfazlVahedxyz/my_project.git
cd my_project/v2ray_agent && pip install requests
python3 verify_mine.py --sub https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/arena/7b375255-my-project/v2ray_agent/sub_stable.txt
```

---

## ۵) یادآوری صادقانه

- WARP رایگان است ولی در ایران بعضی اپراتورها آن را throttle می‌کنند؛ اگر کند شد
  `warp_alt*.conf` بعدی را امتحان کن.
- لیست عمومی هر لحظه می‌تواند عوض شود؛ اگر یک روز هیچ‌کدام باز نشد، Update بزن.
- هیچ‌کدام از این‌ها «همیشه‌سبز» نیستند — تنها چیزی که IP و کلیدش مال خودت است
  گزینهٔ ۳ است.
