# my_project — V2Ray Config Agent & friends

مجموعه‌ای از ابزارهای فارسی/انگلیسی برای «پیدا کردن، تست و انتشار کانفیگ‌های
V2Ray رایگان» و «یک Cloudflare Worker رایگان به‌عنوان پروکسی شخصی».
(Everything below also works in English — see the per-folder READMEs.)

> **وضعیت / Status:** ریپو فعال است؛ تست‌های آفلاین با
> `python -m unittest discover -s tests -v` اجرا می‌شوند (هیچ شبکه‌ای نیاز نیست).

---

## 📦 پروژه‌های داخل ریپو

| مسیر | چیست | شروع سریع |
|---|---|---|
| `v2ray_agent/` | ایجنت اصلی: جمع‌آوری از ده‌ها منبع، پارس، حذف تکراری، تست زنده با xray-core، گزارش/ایمیل | `cd v2ray_agent && pip install -r requirements.txt && python3 agent.py --once` |
| `v2ray_agent/cf_worker/` | Cloudflare Worker به‌صورت VLESS-over-WebSocket + اسکریپت‌های تست/ساخت پروفایل | `python3 cf_worker/build_cf_profile.py --help` |
| `v2ray_agent/free_server/` | سرور WARP رایگان (ساخت کلید، اسکن endpoint، رتبه‌بندی سرعت، sing-box خروجی) | `python3 free_server/warp.py --help` |
| `v2ray_agent/personal_server/` | راه‌اندازی سرور شخصی + selftest با loopback | `cat personal_server/setup.sh` |
| `vpn_merge/` | ادغام و پاک‌سازی لیست‌های پراکندهٔ کانفیگ (ایمیل/فایل) به یک لیست تمیز | `python3 merge_configs.py --help` |
| `tests/` | تست‌های آفلاین (parser، ساختار کانفیگ xray، رجیستری منابع، derive_uuid↔_worker.js، رتبه‌بندی گزارش) | `python -m unittest discover -s tests -v` |

## 🧪 تست و کیفیت

```bash
pip install -r v2ray_agent/requirements.txt
python -m unittest discover -s tests -v   # ۵۶+ تست، بدون شبکه
ruff check --select F .                    # lint (اختیاری)
```

CI: `Offline tests` در هر push/PR اجرا می‌شود (compile sweep + bash/node syntax + unittest).

## ⚙️ GitHub Actions (خلاصه)

Workflowها هنر دارند و هرکدام یک وظیفه دارند: رفرش دوره‌ای آرتیفکت‌ها
(`Refresh every artifact`)، تست زنده (`V2Ray live test`)، بررسی شخصی
(`Personal server check`)، تست worker (`CF Worker proxy`)، WARP (`Free server`,
`WARP speed rank`) و … .

نکته: `Refresh every artifact` روی branch پیش‌فرض با cron هر ۲۰ دقیقه یک پاس
اجرا می‌کند. حلقهٔ واقعی در `v2ray_agent/refresh_window.sh` است و با `PASSES`
کنترل می‌شود (قبل از این، PRها چهار کپی از حلقه را نگه می‌داشتند و سه تا از
چهار ویندوز `PASSES` تعریف‌نشده داشتند و عملاً هیچ کاری نمی‌کردند).

## 🔐 نکات امنیتی

- `ci-results/personal_selftest/` دیگر commit نمی‌شود (حاوی کلیدهای خصوصی
  selftest است)؛ این خروجی‌ها فقط به‌صورت artifact خصوصی آپلود می‌شوند.
- `vpn_merge/raw/` (محتوای ایمیل‌های شخصی) از ردیابی git خارج شد و در
  `.gitignore` است. **این فایل‌ها در تاریخچهٔ git عمومی باقی مانده‌اند** — برای
  حذف کامل، تاریخچه را با `git filter-repo` پاک کنید یا ریپو را private کنید.
- `v2ray_agent/free_server/warp_key.json` کلید یک سرور WARP **مشترک و عمداً
  عمومی** است؛ اگر مایل نیستی عمومی باشد، آن را حذف و کلید جدید بساز.
- هیچ secret واقعی نباید در این ریپو باشد؛ workflowها از `GITHUB_TOKEN` داخلی
  (خودکار) و env استفاده می‌کنند.

## 📁 خروجی‌ها

خروجی‌های منتشرشده در خود ریپو هستند (مثل `sub*.txt`, `resilient_*.json`) و توسط
CI تازه می‌شوند. برای import در v2rayNG / Hiddify / NekoBox:
`v2ray_agent/sub.txt`.

---

📚 مستندات بیشتر: `v2ray_agent/README.md` · `v2ray_agent/START_HERE.md` ·
`v2ray_agent/cf_worker/README_FA.md` · `v2ray_agent/free_server/README_FA.md`
