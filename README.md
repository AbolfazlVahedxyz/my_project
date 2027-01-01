# 🛡️ FreeVPN — فیلترشکن رایگان برای داخل ایران

**بدون ثبت‌نام، بدون کارت بانکی، بدون سرور، بدون نصب کتابخانه.**

سریع‌ترین راه (فقط گوشی، یک دقیقه): این لینک را در **v2rayNG / Hiddify / Streisand**
با «Import from URL» اضافه کن:

```
https://raw.githubusercontent.com/AbolfazlVahedxyz/my_project/main/freevpn/public/sub.txt
```

آینه: `https://cdn.jsdelivr.net/gh/AbolfazlVahedxyz/my_project@main/freevpn/public/sub.txt`

---

راهنمای کامل (سه روش، عیب‌یابی، سرور اختصاصی رایگان روی Cloudflare، امنیت):
👉 **[`freevpn/README.md`](freevpn/README.md)**

مخزن همچنین شامل `v2ray_agent/` است: ایجنتی که کانفیگ‌های V2Ray را جمع، تست و
ایمیل می‌کند (توضیح در [`v2ray_agent/README.md`](v2ray_agent/README.md)).

---

### English (short)

**FreeVPN** is a zero-dependency, Iran-first tunnel kit:

```bash
python3 freevpn/freevpn.py doctor    # diagnose the network
python3 freevpn/freevpn.py up        # local SOCKS5:10808 / HTTP:10809 with auto-failover
python3 freevpn/freevpn.py sub       # serve the subscription to your phone over Wi-Fi
```

It collects configs from 21 public, frequently-updated sources (four of them are
validated **from inside Iran** by their publishers), filters placeholders,
live-tests every candidate with the official `xray-core` engine *from your own
network*, and publishes `sub.txt`, `clash.yaml`, `sing-box` and Telegram MTProto
profiles. It bootstraps `xray-core` through a chain of mirrors (raw GitHub →
jsDelivr → gitmirror → ghproxy → npm registry), so it can install itself even
behind a heavily filtered connection.

`freevpn/relay/` contains a private VLESS-over-WebSocket relay you can deploy to
Cloudflare Workers for free (no VPS, no card) — a fallback nobody else can burn.

Tests: `python3 -m unittest discover -s freevpn/tests` (31) and
`node freevpn/relay/tests.mjs` (13).
