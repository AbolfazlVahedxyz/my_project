#!/usr/bin/env python3
"""The UUID a worker derives for itself when no UUID variable is set.

    python3 derive_uuid.py myworker.myname.workers.dev /

Must stay byte-for-byte identical to effectiveUuid() in _worker.js.
"""
import hashlib
import sys


def derive(host: str, path: str = "/") -> str:
    digest = hashlib.sha256(f"{host}|{path}|vless-on-workers".encode()).hexdigest()
    return (f"{digest[0:8]}-{digest[8:12]}-4{digest[13:16]}-"
            f"a{digest[17:20]}-{digest[20:32]}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("usage: derive_uuid.py <host> [path]")
    print(derive(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "/"))
