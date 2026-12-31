# گزارش بهبود و تکمیل ریپو — my_project
**تاریخ:** ۲۰۲۶-۱۲-۳۱ · **شاخه:** `arena/bbf19935-my-project` · **نویسنده:** ربات ایجنت (Arena)

> این گزارش همهٔ تغییرات این پاس را مستند می‌کند. همهٔ تست‌های آفلاین (۵۶ تست) در این دستگاه و در خودِ GitHub Actions («Offline tests», ~۳۰s) پاس می‌شوند.
>
> **تحویل:** PR #18 → https://github.com/AbolfazlVahedxyz/my_project/pull/18 · ایمیل این گزارش با پیوست به ahkofti.mofti@gmail.com ارسال شد (Message-ID: `1a2cce0e17529906`).

---

## ۱. باگ‌های واقعی رفع‌شده

| # | فایل | مشکل | رفع |
|---|---|---|---|
| 1 | `v2ray_agent/tester.py` | `shutil.copyfileobj(out, src)` — آرگومان‌ها معکوس بودند؛ خواندن از فایل `wb` شکست می‌خورد، پس **دانلود خودکار xray-core همیشه شکست می‌خورد** | `(src, out)` + `finally` برای پاک‌سازی zip موقت |
| 2 | `v2ray_agent/check_sites.py` | بلاک `try: ss_outbound_shape(bin_path)` اشتباهاً در انتهای `_exit_country` (بعد از `return`) جذب شده بود + `ss_outbound_shape` اصلاً import نشده بود → کد مرده با نام‌های نامعتبر (F821) | حذف شد؛ حالا در `test_config_sites` فقط برای پروتکل `ss` صدا زده می‌شود (نتیجه کش می‌شود) |
| 3 | `.github/workflows/refresh-all.yml` | `window2..4` متغیر `PASSES` را تعریف نمی‌کردند (`seq 1 ""`) → **سه از چهار ویندوز عملاً هیچ کاری نمی‌کردند**؛ به‌علاوه حلقهٔ ۲۵ خطی چهار بار تکرار شده بود | استخراج به اسکریپت مشترک `v2ray_agent/refresh_window.sh`؛ `PASSES` یک‌جا در سطح workflow با `schedule→1 / push→33` تعریف می‌شود |
| 4 | `v2ray_agent/tester.py` + `collector.py` + `iran_check.py` + `audit_sources.py` | دانلود xray و چک ایران و ممیزی منابع CA-bundle سیستم را نادیده می‌گرفتند و فقط از certifi استفاده می‌کردند → شکست TLS در محیط‌های intercept (دقیقاً همان باگ «SSL: CERTIFICATE_VERIFY_FAILED» این دستگاه) | ماژول مشترک جدید `v2ray_agent/netutil.py` (`ca_verify()`: باندل env → باندل سیستم → certifi) در همهٔ مسیرهای `requests` |
| 5 | lint (ruff F/B) | ۷× unused import، ۳× unused variable (`client_port`, `ordered`, `delay`)، ۱× `raise` بدون `from`، ۳× loop variable بلااستفاده | همه رفع شد |

## ۲. امنیت / حریم خصوصی

- **حذف از ردیابی git (باقی‌مانده‌ها همچنان در تاریخچهٔ عمومی هستند — پایین):**
  - `vpn_merge/raw/email_*.txt` — محتوای ایمیل‌های شخصی کاربر در ریپوی **پابلیک**
  - `ci-results/personal_selftest/*` — شامل `keys.log` (جفت کلید x25519/REALITY)، `config.json` و `reality_probe.log` (کلید خصوصی + share link کامل)
  - `.idea/` — فایل‌های IDE
- `personal-server-check.yml` دیگر این diagnostics را به branch کامیت نمی‌کند (با `git add -f`!)؛ حالا فقط به‌عنوان **artifact خصوصی** (۱۴ روز نگهداری) آپلود می‌شوند.
- `.gitignore` ریشه ساخته شد: `__pycache__`, `.venv`, `.idea`, `vpn_merge/raw|out`, `ci-results/personal_selftest`, `out/`.
- ⚠️ **اقدام پیشنهادی شما (انجام نشد چون بازنویسی تاریخچه مخرب است):** فایل‌های بالا در تاریخچهٔ پابلیک باقی‌اند → `git filter-repo` و force-push، یا ریپو را private کنید، یا کلیدهای selftest را چرخانده‌اید فرض کنید. خودِ کلیدها loopback/selftest هستند ولی در ریپوی عمومی روی نمایش‌اند.
- `v2ray_agent/free_server/warp_key.json` (کلید WARP سرور رایگانِ **عمداً مشترک**) دست‌نخورده ماند؛ آگاه باشید که عمومی است.

## ۳. تست‌های جدید (کاملاً آفلاین، ۵۶ تست)

`tests/` — بدون شبکه، با `python -m unittest discover -s tests -v`:
- `test_parser.py` (۳۰) — پارس vless/vmess/trojan/ss/hy2/tuic، base64 blob، لینک‌های چسبیده‌در HTML، کلید dedup پایدار
- `test_xray_config.py` — شکل‌گیری outbound/stream برای همهٔ پروتکل‌ها (`SS_SHAPE` پین شده)
- `test_sources.py` — یکپارچگی رجیستری منابع (یکتایی id، priority، حداقل یک منبع ایران‌تأییدشده)
- `test_reporter.py` — منطق رتبه‌بندی (ok > fail > untested)
- `test_merge_configs.py` / `test_build_report.py` — توابع خالص vpn_merge
- `test_cf_worker.py` — `derive_uuid.py` ↔ خودِ `effectiveUuid()` در `_worker.js` — **byte-for-byte با اجرای node** + shape/determinism/verdict

همچنین: `.github/workflows/offline-tests.yml` جدید — در هر push/PR: sweep کامپایل پایتون، `bash -n`، `node --check`، اجرای همین ۵۶ تست.

## ۴. راستی‌آزمایی زنده‌ای که انجام شد

- `agent.py --sources penvpn-top --no-test --once` → ۳۰ کانفیگ واقعی از منبع زنده جمع‌آوری و در `out/` نوشته شد ✅
- `merge_configs.py` روی فایل‌های واقعی → ۵۰ → ۳۷ کانفیگ تمیز (۱۳ تکراری حذف) ✅
- `xray-core` دانلود شد… با گیت‌وی این دستگاه به CDN انتشار (`release-assets.githubusercontent.com`) بسته است؛ با فیکس `netutil` مسیر تا رسیدن به کد redirect کار می‌کند و در GitHub Actions (که به آن CDN دسترسی دارد) بدون مشکل دانلود می‌شود. **خودِ selftest زنده با xray در همین محیط اجرا نشد** (محدودیت egress، نه باگ کد).
- همهٔ فایل‌های .py کامپایل می‌شوند؛ همهٔ .sh با `bash -n`؛ همهٔ .js با `node --check` ✅

## ۵. زیرساخت/محصول

- `README.md` ریشه: نقشهٔ پروژه‌ها، تست، CI، امنیت، خروجی‌ها ✅
- `.gitignore` ریشه ✅ · `main.dart` تمیز شد ✅
- ۱۷ workflow فعال فعلی حفظ شد (رفتاری تغییر نکرد) به‌جز فیکس‌های بالا.

## ۶. موارد باز که نیاز به تصمیم شما دارند

1. **PR #4** (FreeVPN) — آمادهٔ merge است (CLEAN)؛ **PR #3** (Iran-verified) با `main` تعارض دارد.
2. شکست‌های مکرر **Build Android APK** روی برنچ `arena/8bbb7c2f-my-project` (آخرین ران ۱۳:۳۳، success نشد).
3. ۱۷ workflow، چندتاشان هم‌پوشان — پیشنهاد یکپارچه‌سازی (مثلاً تجمیع Refresh/Live test/WARP).
4. تاریخچهٔ عمومی حاوی فایل‌های حذف‌شده (بخش ۲).
5. `Build Android APK` و flutter در این ریپو تقریباً stub است.


## ۷. ثبت تحویل (۲۰۲۶-۱۲-۳۱)

- commit و push شاخهٔ `arena/bbf19935-my-project` → باز شدن **PR #18** به `main`.
- workflow جدید **Offline tests** روی خودِ GitHub اجرا و **سبز** شد (compile sweep + bash/node syntax + ۵۶ تست).
- ران **«Refresh every artifact»** روی این شاخه به‌صورت دستی cancel شد تا پنج ساعتٔ حلقهٔ push به شاخهٔ PR آسیب نزند (رفتار اصلی repo روی `main` دست‌نخورده است).
- ایمیل گزارش با پیوست این فایل ارسال شد.
