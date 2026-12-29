#!/usr/bin/env python3
"""Find a UI element in a `uiautomator dump` XML file and print its tap center.

Usage: ui_tap.py <dump.xml> <mode> <value>
Modes:
  rid            resource-id ends with <value>  (e.g. buttonToggle)
  text           text exactly equals <value>
  text_contains  text contains <value>
Prints "<x> <y>" (device pixels) on stdout; exits 1 if not found.
Used by scripts/emulator_test.sh running on the GitHub Actions emulator.
"""
import os
import re
import sys
import xml.etree.ElementTree as ET


def matches(node, mode, value):
    if mode == "rid":
        return value in (node.get("resource-id") or "")
    if mode == "text":
        return (node.get("text") or "") == value
    if mode == "text_contains":
        return value in (node.get("text") or "")
    if mode == "desc_contains":
        return value in (node.get("content-desc") or "")
    return False


def main():
    path, mode, value = sys.argv[1], sys.argv[2], sys.argv[3]
    # Strict mode (UI_TAP_STRICT=1, SCREEN_H=<px>): only accept matches whose
    # center is inside the visible screen. Off-screen nodes (scrolled out of
    # a ScrollView) have centers outside [0, SCREEN_H]; tapping them is a
    # no-op, so callers prefer to scroll and retry instead.
    strict = os.environ.get("UI_TAP_STRICT") == "1"
    screen_h = int(os.environ.get("SCREEN_H") or "2400")
    fallback = None
    tree = ET.parse(path)
    for node in tree.iter("node"):
        if matches(node, mode, value):
            m = re.match(r"\[(-?\d+),(-?\d+)\]\[(-?\d+),(-?\d+)\]", node.get("bounds") or "")
            if m:
                x1, y1, x2, y2 = map(int, m.groups())
                cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
                if fallback is None:
                    fallback = (cx, cy)
                if not strict or (cx >= 0 and 0 <= cy <= screen_h):
                    print("%d %d" % (cx, cy))
                    return 0
    if strict:
        return 1
    if fallback is not None:
        print("%d %d" % fallback)
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
