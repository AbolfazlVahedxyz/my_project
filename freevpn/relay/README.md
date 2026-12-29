# ☁️ FreeVPN edge relay — سرور اختصاصی رایگان روی Cloudflare Workers

این یک تونل **VLESS over WebSocket** است که خودِ Cloudflare اجرا می‌کند:

* **رایگان** — پلن رایگان Workers روزی ۱۰۰٬۰۰۰ درخواست می‌دهد؛ برای یک نفر
  (و حتی ۱۰ نفر) بی‌نهایت زیاد است.
* **بدون VPS و بدون کارت بانکی** — نه سرور می‌خواهی، نه IP، نه دامنه.
* **اختصاصی** — فقط UUID تو کار می‌کند؛ کسی نمی‌تواند «بسوزاندش».
* **مقاوم** — روی TLS واقعی کلادفلر سوار است و مسیر WebSocket دارد، یعنی برای
  DPI ایران شبیه ترافیک HTTPS معمولی است.

---

## ۱) روش داشبورد (بدون ترمینال)

1. وارد [dash.cloudflare.com](https://dash.cloudflare.com) شو (ثبت‌نام رایگان).
2. **Workers & Pages → Create → Worker** → نامی بده → **Deploy**.
3. **Edit code** → محتوای `worker.js` + `vless.js` را جای‌گذاری کن
   (می‌توانی `vless.js` را داخل `worker.js` کپی کنی و خط `import` را حذف کنی).
4. **Settings → Variables and Secrets → Add**:
   * `UUID` = یک UUID (از `node -e "console.log(crypto.randomUUID())"`
     یا هر تولیدکنندهٔ UUID آنلاین، **مخفی نگهش دار**)
   * اختیاری: `WORKER_NAME` = `MyVPN`
5. آدرس ورکر را باز کن: `https://<name>.<subdomain>.workers.dev/`
   صفحهٔ فارسی می‌گوید آماده است و لینک اشتراک را نشان می‌دهد.

## ۲) روش ترمینال (wrangler)

```bash
cd freevpn/relay
npx wrangler login
npx wrangler secret put UUID        # مقدار UUID را بچسبان
npx wrangler deploy
npx wrangler tail                   # دیدن لاگ زنده (اختیاری)
```

برای تست محلی قبل از دیپلوی:

```bash
npx wrangler dev --var UUID=$(node -e "console.log(crypto.randomUUID())")
```

---

## ۳) وصل کردن کلاینت

آدرس اشتراک:

```
https://<worker>.<subdomain>.workers.dev/sub
```

در **v2rayNG / Hiddify / NekoBox / Streisand**:
«Import from URL» → همان آدرس.

ساب شامل چند نسخه است:

| نسخه | چه وقت استفاده شود |
|---|---|
| `FreeVPN edge 1` | حالت عادی؛ آدرس سرور = دامنهٔ خود ورکر |
| `… · 104.16.0.0` و بقیه | وقتی دامنهٔ `workers.dev` در شبکه‌ات DNS-بلاک است: آدرس TCP یکی از IPهای کلادفلر است، ولی SNI/Host همان دامنهٔ ورکر می‌ماند |

اگر باز هم وصل نشد، در همان ساب یک IP کلادفلر دیگر را امتحان کن یا از
[`edge/Clean-IPs`](https://github.com/NiREvil/vless/blob/main/sub/Cf-ipv4.json) یک
`clean IP` بگیر و در کلاینت دستی جایگزین کن.

---

## ۴) چند نکتهٔ مهم

* **UUID را جایی منتشر نکن.** هرکس UUID را داشته باشد از تونل تو استفاده می‌کند.
  اگر لو رفت: `npx wrangler secret put UUID` با مقدار جدید و در کلاینت دوباره Import.
* مسیر WebSocket پیش‌فرض `/ws` است (`SUBPATH` فقط مسیر ساب را عوض می‌کند).
* اگر دامنهٔ اختصاصی داری، در Cloudflare یک **Custom Domain** برای Worker بساز؛
  دامنهٔ شخصی معمولاً از `workers.dev` کمتر بلاک می‌شود.
* این تونل فقط TCP را عبور می‌دهد (VLESS command=1)؛ برای UDP (بازی/تماس) از
  Hysteria2/TUIC در همان فهرست `freevpn/public/sub.txt` استفاده کن.
* مصرف: هر درخواست HTTP = یک inbound worker request. برای مرور معمولی روزانه
  بسیار کمتر از سهمیهٔ رایگان است.

---

## ۵) تست‌ها

```bash
node freevpn/relay/tests.mjs     # ۱۳ تست: UUID، پارس هدر VLESS، لینک ساب
```

پارس‌کنندهٔ هدر VLESS (IPv4 / IPv6 / domain) در `vless.js` جدا و خالص نوشته شده
تا بدون Cloudflare هم قابل تست باشد.
