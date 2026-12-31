#!/usr/bin/env python3
"""بازسازی warp_key.json از روی warp.conf منتشرشده — بدون ثبت‌نام دوباره.

warp_key.json عمداً در گیت کامیت نمی‌شود (چون license و client_id ثبت WARP را
دارد). ولی CI در هر اجرا به یک کلید نیاز دارد. کلید خصوصی WireGuard از قبل
داخل warp.conf منتشرشده هست، پس همان را برمی‌داریم تا بین اجراها ثابت بماند و
فایل‌های warp_fast* / warp_profile.json ناهمگام نشوند. فقط وقتی warp.conf
وجود ندارد یا کلید معتبری در آن نیست، warp.py gen یک کلید تازه می‌سازد.

    python3 reuse_key.py     # خروجی: warp_key.json در همین پوشه
"""
from __future__ import annotations

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def grab(text: str, name: str) -> str:
    m = re.search(rf"^\s*{name}\s*=\s*(\S+)", text, re.M)
    return m.group(1) if m else ""


def main() -> int:
    conf = HERE / "warp.conf"
    if not conf.exists():
        print("warp.conf نیست؛ reuse نشد")
        return 1
    text = conf.read_text(encoding="utf-8")
    priv, peer = grab(text, "PrivateKey"), grab(text, "PublicKey")
    addr = grab(text, "Address").split("/")[0]
    if not (priv and peer and addr) or priv.startswith("REDACTED"):
        print("warp.conf کلید معتبر ندارد؛ reuse نشد")
        return 1
    data = {
        "private_key": priv,
        "address_v4": addr,
        "peer_public_key": peer,
        "address_v6": "",
        "public_key": "",
        "client_id": "",
        "license": "",
        "reused_from": "warp.conf",
    }
    (HERE / "warp_key.json").write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"warp_key.json از warp.conf بازسازی شد (بدون ثبت‌نام جدید): {priv[:10]}…")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())