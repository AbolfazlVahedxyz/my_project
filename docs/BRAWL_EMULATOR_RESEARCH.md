# تحقیق: Brawl Stars روی امولاتور چطور اجرا می‌شود؟

تاریخ تحقیق: 2026-12-31 — بر اساس جستجو در وب، Reddit، GitHub و سورس پروژه‌ها، به‌علاوهٔ شواهد خودمان (game test v24–v42 و boot-probe راند ۱–۹).

## نتیجهٔ یک‌خطی

بازی روی **امولاتور رسمی اندروید (ranchu/goldfish)** به‌خاطر تشخیص کرنلی («qo.G» — `ro.kernel.qemu=1` داخلی init، `uname -m=x86_64`، `ro.hardware=ranchu`) در ~۳ ثانیه می‌میرد و با هیچ prop spoofingی درست نمی‌شود. مسیرهایی که واقعاً بازی را اجرا می‌کنند یا (۱) امولاتورهای PC تجاری با سیستم دست‌کاری‌شدهٔ خودشان‌اند (BlueStacks/LDPlayer/MuMu — با پچ وندور بعد از هر آپدیت بازی)، یا (۲) امسال: **کانتینرهای host-kernel** مثل **Droidloom+Teto** که اصلاً QEMU نیستند. تست CI جدید ما هر دو مسیر مدرن (Droidloom و Redroid) را با بازی واقعی می‌سنجد.

## ۱) چرا مسیر رسمی (Android Emulator / ranchu) مرده است

- شواهد ما: روی `google_apis` x86_64 با ترجمهٔ ARM، بازی با پیام `qo.G: !...` حدود ۳ ثانیه بعد از لانچ می‌میرد؛ ما همهٔ اهرم‌ها را امتحان کردیم (۸ فایل prop، bootimage fingerprint، density، `ro.boot.qemu=0`، قفل vbmeta/flash، غیرفعال‌کردن `qemu-props`، توکن cmdline) — بازی در همهٔ حالت‌ها مرد (v24.1 تا v42).
- پروب کرنلی (راند ۹): `ro.kernel.qemu=1` از داخل init ست می‌شود و با cmdline خالی/صفر عوض نمی‌شود؛ `-cpu max` فقط اسم مدل در cpuinfo را عوض می‌کند و `uname -m` همیشه `x86_64` می‌ماند.
- تأیید خارجی: مقالهٔ DEV دربارهٔ «چطور اپ‌ها امولاتور را تشخیص می‌دهند» دقیقاً همین لایه‌بندی را شرح می‌دهد: props قابل جعل‌اند، ولی `ro.kernel.qemu` از cmdline کرنل می‌آید، `ro.hardware` را init از `androidboot.hardware` می‌گیرد و `/proc/cpuinfo` را کرنل گزارش می‌کند؛ نتیجه‌گیری‌اش: برای دورزدن باید رام/کرنل سفارشی داشت که اصلاً QEMU را advertise نکند. این دقیقاً همان چیزی است که کانتینرها دارند.

## ۲) مردم روی PC چطور اجراش می‌کنند (تجاری‌ها)

الگوی ثابت در Reddit (r/BlueStacks و r/LDPlayerEmulator): **بعد از تقریباً هر آپدیت بزرگ بازی، Brawl Stars روی همهٔ امولاتورها خراب می‌شود** (صفحهٔ سیاه/خاکستری یا خروج فوری) و تا وقتی وندور (BlueStacks/LDPlayer) پچ بدهد، باید صبر کرد. راه‌حل‌هایی که کاربران گزارش کرده‌اند:

- BlueStacks نسخهٔ **Pie64** (یا نسخهٔ 64-bit/11)، تعویض renderer گرافیکی به **OpenGL**، ساخت instance تازه و نصب مجدد بازی — چندین گزارش «درست شد» با همین ترکیب.
- LDPlayer 9: ری‌استارت امولاتور، پاک‌کردن کش/دادهٔ بازی، یا instance تازه؛ تیم LDPlayer عملاً بعد از هر آپدیت بازی «فیکس» منتشر می‌کند.
- MuMu و بقیه هم همین مسیر را دارند؛ هیچ‌کدام روی CI لینوکسی قابل اجرا نیستند (Windows/Mac محورند) — برای تست خودکار ما قابل استفاده نیستند، ولی ثابت می‌کنند مشکل از خود بازی+تشخیص است، نه از دستگاه.

نکتهٔ معماری مهم: این امولاتورهای PC روی **Android-x86 دست‌کاری‌شدهٔ خودشان** سوارند (نه ranchu)؛ به همین دلیل کرنلشان `ro.kernel.qemu` ندارد و پروفایل دستگاه را از پایه شبیه گوشی واقعی می‌سازند.

## ۳) چرا Waydroid روی لینوکس جواب نمی‌دهد

- در r/linux_gaming و r/waydroid کاربران صریح می‌گویند: «نسخه‌های ARM بازی‌های Supercell تشخیص امولاتور دارند؛ Brawl Stars روی Waydroid هرگز اجرا نشد» و Play Store هم به‌خاطر نبود ARM آن را «ناسازگار با دستگاه» نشان می‌دهد (Waydroid issue #1951)؛ تزریق libhoudini/libndk با `waydroid_script` مشکل نصب را حل می‌کند ولی تشخیص خود بازی می‌ماند.
- Clash Royale/Clash of Clans (که نسخهٔ x86 دارند) روی Waydroid راحت اجرا می‌شوند — فرق بازی‌ها در همین‌جا مشخص است.

## ۴) مسیر مدرن: Droidloom + Teto (پروژهٔ کلیدی تحقیق)

- ریپو: `denialwm/droidloom` (GitHub، ~۱٬۰۴۲ ستاره، نسخهٔ 0.1.0-75 در 2026-12-29). اندروید ۱۷ userspace روی **کرنل خود لینوکس** در نیم‌اسپیس‌ها با binderfs خصوصی — نه VM، نه امولاتور. بوت حدود یک ثانیه.
- ترجمهٔ ARM: **Teto** (`denialwm/teto`) مترجم ARM64→x86_64 متن‌باز مبتنی بر Berberis/Digitalis است که داخل ایمیج Droidloom به‌صورت built-in می‌آید (بدون blobهای بستهٔ houdini/libndk) و سایت پروژه صریحاً از «game fixes داخلی» حرف می‌زند؛ اسکرین‌شات رسمی README اجرای Brawl Stars، Clash of Clans و Neverness to Everness را روی دسکتاپ x86_64 نشان می‌دهد.
- در Reddit هم همین پروژه به‌عنوان «تنها راه اجرای Brawl Stars روی لینوکس» معرفی شده: «AOSP Android 17 + ترجمهٔ داخلی teto + فیکس اختصاصی Brawl Stars».
- بسته‌بندی هدلس: `byzeni/droidloom-docker` همین را داخل یک کانتینر privileged با sway هدلس + noVNC می‌آورد (نیازمند GPU اینتل/AMD و کرنل با binderfs) — الگوی مناسبی برای CI است، ولی در رانر ما GPU نداریم؛ به همین دلیل تست ما Droidloom را bare-metal روی ubuntu-24.04 با sway هدلس و در صورت نبود `/dev/dri` با `vkms` امتحان می‌کند.

## ۵) مسیر دوم: Redroid

- `remote-android/redroid`: اندروید داخل Docker روی کرنل هاست (بدون QEMU)؛ ایمیج‌های آماده `libndk_translation` داخلی دارند. نیازمندی‌ها: binderfs، `ashmem`/memfd، IPv6، ION/DMA-BUF heaps.
- برای Brawl Stars گزارش موفقی پیدا نشد — ولی از نظر تئوری `ro.kernel.qemu` ندارد، پس ارزش تست واقعی دارد؛ اگر بمیرد، لاگ و props آن دقیقاً می‌گوید چه چیزی لو رفته (احتمالاً native bridge / x86 ABI).

## ۶) تشخیص بازی دقیقاً چه چیزهایی را می‌سنجد؟ (مدل ذهنی)

یک دتکتور امولاتور متن‌باز برای بازی‌های Unity (`MrUnimaxYT/EmulatorDetector-for-Unity`) سیگنال‌ها و وزن‌های معمول را فهرست می‌کند: `ro.kernel.qemu`/`ro.boot.qemu` (۶۰)، `goldfish`/`ranchu`/`vbox86` در hardware (۶۰)، مارکرهای SDK/Genymotion در Build (۵۰)، فایل‌های مخصوص QEMU (۵۰)، x86 در ABI (۳۰)، native bridge از نوع houdini/ndk_translation (۳۰)، hypervisor flag در cpuinfo (۱۵)، نبود شتاب‌سنج (۱۵). نتیجهٔ عملی: هوک‌های Frida/Magisk روی `SystemProperties.get` که در XDA آموزش داده می‌شوند فقط لایهٔ Java props را می‌پوشانند و در برابر چک‌های native/کرنلی بازی کافی نیستند — دقیقاً همان تجربهٔ ما با spoof کامل props.

## ۷) تست واقعی ما (از این به بعد)

workflow جدید `droidloom-game-test.yml` + اسکریپت `scripts/droidloom_game_test.sh`:

1. دانلود بازی واقعی arm64 با apkeep.
2. **تلاش ۱ — Droidloom:** نصب از ریپوی رسمی (`droidloom-runtime/-image/-gapps`)، سشن wayland هدلس (sway)، setup بدون polkit با helper رسمی، `droidloomctl start`، لاگ props از طریق adb داخلی (`device:droidloom`)، نصب splits بازی، لانچ، پایش زندهٔ پروسس بازی به‌مدت ۶۰ ثانیه + `droidloomctl crashes/logs` + اسکرین‌شات.
3. **تلاش ۲ — Redroid (fallback):** کانتینر privileged، دامپ props، نصب و لانچ، پایش `pidof` + logcat (دنبال `qo.G`/`FATAL EXCEPTION`) + اسکرین‌شات.
4. معیار موفقیت: پروسس بازی دست‌کم ۴۰ ثانیه زنده بماند و در لاگ اثر کرش تشخیص نباشد (`LAUNCH_STABLE`). گزارش هر ران در `docs/DROIDLOOM_GAME_TEST_REPORT.md` کامیت می‌شود.

## منابع

- DEV — How apps spot an Android emulator (part 1): build props and kernel tells: https://dev.to/engnzdl/how-apps-spot-an-android-emulator-part-1-build-props-and-kernel-tells-ng1
- Reddit r/BlueStacks — Brawl Stars is not working again: https://www.reddit.com/r/BlueStacks/comments/1cb0sra/brawl_stars_is_not_working_again_on_bluestacks/
- Reddit r/LDPlayerEmulator — Brawl stars doesn't work after update: https://www.reddit.com/r/LDPlayerEmulator/comments/1cb69ry/brawl_stars_doesnt_work_after_update_pls_fix/
- Reddit r/linux_gaming — How to play Brawl Stars on Linux (اشاره به Droidloom): https://www.reddit.com/r/linux_gaming/comments/1igljrz/how_to_play_brawl_stars_on_linux/
- GitHub denialwm/droidloom: https://github.com/denialwm/droidloom — سایت: https://denialwm.org/droidloom/ — manual: https://manual.denialwm.org/docs/droidloom/
- GitHub denialwm/teto: https://github.com/denialwm/teto
- GitHub byzeni/droidloom-docker (هدلس Docker): https://github.com/byzeni/droidloom-docker
- GitHub remote-android/redroid: https://github.com/remote-android/redroid — داک: https://github.com/remote-android/redroid-doc
- GitHub waydroid_script (تزریق houdini/libndk): https://github.com/casualsnek/waydroid_script — ایشوی #1951: https://github.com/waydroid/waydroid/issues/1951
- GitHub MrUnimaxYT/EmulatorDetector-for-Unity (سیگنال‌های تشخیص): https://github.com/MrUnimaxYT/EmulatorDetector-for-Unity
- XDA — Emulator detection bypass techniques: https://xdaforums.com/t/advanced-android-emulator-bypass-techniques-for-high-security-apps-cashapp-revolut-healthcare-more.4704704/

---

## نتیجه نهایی تست واقعی (CI — ۷ اجرا، آخرین: v7 / run 52944639494)

**حکم قطعی: روی هیچ‌یک از مسیرهای قابل‌تست در CI، بازی به پروسس پایدار نمی‌رسد.**

| مسیر | نتیجه واقعی | شاهد |
|---|---|---|
| QEMU/x86 رسمی (ranchu) | بسته‌شده: مرگ ~۳ ثانیه با `qo.G` — تشخیص در سطح کرنل (`ro.kernel.qemu` داخلی init، `uname -m=x86_64`) | کمپین v1–v42 + probe 1–9 |
| Droidloom روی رانر GitHub | `ENV_BLOCKED` قطعی: نیازمند GPU واقعی (AMD/Intel/NVIDIA/Adreno/Mali)؛ رانر فقط vkms دارد — روی میزبان self-hosted با GPU باید تست شود | خطای دقیق setup در هر ۷ اجرا |
| Redroid 12/13 (64only) | `UnsatisfiedLinkError`: کتابخانه `libsupercell_brawlstars.so` یافت نشد (فقط split‏ `armeabi-v7a` وجود دارد) | run 5/6/7 |
| Redroid 12/13 استاندارد | `dlopen ... is for EM_ARM (40) instead of EM_386 (3)` — native bridge ۳۲بیتی روی این ایمیج‌ها خراب است | run 5/6/7 |
| Redroid 11 استاندارد | کتابخانه با libnb لود می‌شود اما پروسس ~۰٫۳ ثانیه بعد از هر شروع، بی‌صدا (بدون استثنای جاوا) می‌میرد و سیستم فوراً respawn می‌کند — حلقه بی‌نهایت مرگ/شروع؛ هیچ pid واحدی حتی یک بازه ۱۰ ثانیه‌ای دوام نیاورد (pid در هر poll عوض شد: 9774→10323→…→12519) | run 5/6/7؛ معیار v7 = «همان pid در ≥۴ poll» → `same_pid_polls=1` |
| Redroid 11 + clear-task (r11hold) | clear-task هم کمکی نکرد؛ pidها همچنان churn شدند | run 7 |

نکته روش‌شناسی: در run 6 یک `LAUNCH_STABLE` کاذب ثبت شد چون نمونه‌برداری pidof، پروسس‌های موقتِ حلقه respawn را «زنده» شمرد. در v7 معیار به «بقای همان pid» اصلاح شد و حکم صحیح `CRASHED_EARLY` صادر شد. جزئیات کامل هر ۷ اجرا: `docs/DROIDLOOM_GAME_TEST_REPORT.md` (۸۰۳۳ خط).

نتیجه عملی: اجرای Brawl Stars فقط روی (۱) گوشی واقعی، (۲) امولاتورهای تجاری با ایمیج اختصاصی وصله‌شده توسط وندور (BlueStacks/LDPlayer/MuMu — و هر آپدیت بازی معمولاً تا وصله وندور می‌شکندشان)، یا (۳) Droidloom روی میزبان لینوکسی با GPU واقعی ممکن است. Redroid روی x86 به‌علت نبود/خرابی native bridge سی‌ودوبیتی و مرگ بی‌صدای نیتیو زیر libnb، مسیر بن‌بست است.
