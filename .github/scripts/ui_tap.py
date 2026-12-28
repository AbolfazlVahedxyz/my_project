#!/usr/bin/env python3
"""Find the center of a UI node by its text in a uiautomator dump.

Usage: ui_tap.py <dump.xml> <mode>
Modes (Persian needles are hardcoded here so they never pass through
the YAML/shell layers, which mangle non-ASCII arguments):
  testbtn    node containing the Test-All button text
  connect    node whose text is exactly the Connect button label
  testing    node containing the "testing in progress" text
  winner     node containing the "fastest on your internet" status
  connected  node containing the "VPN connected" status
  exact:<t>  node text equals <t>   (ASCII labels, e.g. exact:OK)
  <text>     node text contains <text>
Prints "<x> <y>" (tap coordinates) and exits 0, or exits 1 if not found.
"""
import html
import re
import sys

MODES = {
    "testbtn": ("contains", "رو تست کن و"),
    "connect": ("exact", "🚀 وصل شو"),
    "testing": ("contains", "در حال تست"),
    "winner": ("contains", "روی اینترنت تو"),
    "connected": ("contains", "وصل است"),
}


def main():
    if len(sys.argv) < 3:
        return 2
    path, needle = sys.argv[1], sys.argv[2]
    if needle in MODES:
        mode, needle = MODES[needle]
    elif needle.startswith("exact:"):
        mode, needle = "exact", needle[len("exact:"):]
    elif needle.startswith("endswith:"):
        mode, needle = "endswith", needle[len("endswith:"):]
    else:
        mode = "contains"
    try:
        data = open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return 1
    for node in data.split("<node "):
        m = re.search(r'text="([^"]*)"', node)
        if not m:
            continue
        text = html.unescape(m.group(1))
        if mode == "exact":
            matched = text == needle
        elif mode == "endswith":
            matched = text.endswith(needle)
        else:
            matched = needle in text
        if not matched:
            continue
        b = re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', node)
        if b:
            x1, y1, x2, y2 = (int(v) for v in b.groups())
            print("%d %d" % ((x1 + x2) // 2, (y1 + y2) // 2))
            return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
