#!/usr/bin/env python3
"""Same-length in-place patcher for printable key=value lines (v22+).

Usage: byte_patch.py <file> <label> [nsfilter]
  nsfilter: "" (all) | "system" (skip vendor/odm namespace keys) |
            "vendor" (only vendor/odm namespace keys)

STRICT matching (v21 lesson): only full printable-ASCII lines bounded by
newlines are touched. The looser v20 regex also matched key=value fragments
inside compressed EROFS clusters and corrupting those broke decompression.
Identity strings are replaced same-length so no offsets shift; qemu probe
keys are renamed by one char so the prop simply never gets set.
"""
import re
import sys

path, label = sys.argv[1], sys.argv[2]
nsfilter = sys.argv[3] if len(sys.argv) > 3 else ""
data = bytearray(open(path, "rb").read())
targets = [b"sdk_gphone64_x86_64", b"sdk_gphone64", b"emulator64_x86_64",
           b"emulator64", b"emu64xa", b"user/dev-keys"]
rename_keys = (b"qemu.hw.mainkeys", b"vendor.qemu.sf.fake_camera",
               b"vendor.qemu.timezone")


def repl(old):
    if old.startswith(b"sdk_gphone64"):
        return b"Pixel_6".ljust(len(old), b"_")
    if old.startswith(b"emulator64"):
        return b"pixel_6".ljust(len(old), b"_")
    if old == b"emu64xa":
        return b"oriole_"
    if old == b"user/dev-keys":
        return b"user/rel-keys"
    return old


def vendorish(key):
    return any(x in key for x in (b"vendor", b"odm"))


total = 0
for m in re.finditer(rb"(?m)^([A-Za-z0-9_.]+=[^\r\n]{0,300})$", bytes(data)):
    line = m.group(0)
    if any(c < 0x20 or c > 0x7e for c in line):
        continue
    key = line.split(b"=", 1)[0]
    if nsfilter == "system" and vendorish(key):
        continue
    if nsfilter == "vendor" and not vendorish(key):
        continue
    new = line
    for tg in targets:
        if tg in new:
            n = new.count(tg)
            new = new.replace(tg, repl(tg))
            total += n
            print(f"bytepatch {label}: target={tg!r} x{n} line={line[:140]!r}")
    if key in rename_keys:
        new = key[:-1] + b"z" + new[len(key):]
        total += 1
        print(f"bytepatch {label}: keyrename {key!r} line={line[:140]!r}")
    if new != line:
        data[m.start():m.end()] = new
if total:
    open(path, "wb").write(bytes(data))
print(f"bytepatch {label}: total={total} size={len(data)} nsfilter={nsfilter!r}")
