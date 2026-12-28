#!/usr/bin/env python3
"""
ساخت لینک vless:// از روی پارامترها — بدون نیاز به سرور.

مثال:
    python3 tools/generate_link.py \
        --uuid 12345678-1234-1234-1234-123456789abc \
        --ip 1.2.3.4 \
        --pbk PUBLIC_KEY \
        --sid a1b2c3d4e5f60718

    # تولید UUID و ShortID جدید هم می‌تونه:
    python3 tools/generate_link.py --gen-keys
"""
import argparse
import secrets
import uuid


def gen_keys():
    print(f"UUID        : {uuid.uuid4()}")
    print(f"SHORT_ID    : {secrets.token_hex(8)}")
    print("PUBLIC/PRIVATE KEY رو روی سرور با این دستور بگیر:")
    print("  xray x25519")


def build_link(uuid_, ip, port, sni, pbk, sid, remark, fp="chrome"):
    return (
        f"vless://{uuid_}@{ip}:{port}"
        f"?encryption=none&flow=xtls-rprx-vision&security=reality"
        f"&sni={sni}&fp={fp}&pbk={pbk}&sid={sid}&type=tcp#{remark}"
    )


def main():
    p = argparse.ArgumentParser(description="ساخت لینک VLESS + REALITY")
    p.add_argument("--gen-keys", action="store_true", help="فقط تولید UUID و ShortID")
    p.add_argument("--uuid", help="UUID کاربر")
    p.add_argument("--ip", help="IP سرور")
    p.add_argument("--port", type=int, default=443)
    p.add_argument("--sni", default="www.microsoft.com")
    p.add_argument("--pbk", help="کلید عمومی REALITY (از xray x25519)")
    p.add_argument("--sid", help="ShortID")
    p.add_argument("--remark", default="MyVPN-Iran")
    p.add_argument("--fp", default="chrome", help="فینگرپرینت TLS: chrome / firefox / safari / edge")
    args = p.parse_args()

    if args.gen_keys:
        gen_keys()
        return

    missing = [n for n, v in [("--uuid", args.uuid), ("--ip", args.ip), ("--pbk", args.pbk), ("--sid", args.sid)] if not v]
    if missing:
        p.error(f"پارامترهای لازم نیست: {', '.join(missing)}  (یا از --gen-keys استفاده کن)")

    link = build_link(args.uuid, args.ip, args.port, args.sni, args.pbk, args.sid, args.remark, args.fp)
    print(link)

    # QR اگه کتابخونه qrcode نصب باشه
    try:
        import qrcode  # type: ignore
        qr = qrcode.QRCode(border=1)
        qr.add_data(link)
        qr.make()
        qr.print_ascii(invert=True)
    except ImportError:
        pass


if __name__ == "__main__":
    main()
