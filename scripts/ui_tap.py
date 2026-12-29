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
    tree = ET.parse(path)
    for node in tree.iter("node"):
        if matches(node, mode, value):
            m = re.match(r"\[(\d+),(\d+)\]\[(\d+),(\d+)\]", node.get("bounds") or "")
            if m:
                x1, y1, x2, y2 = map(int, m.groups())
                print("%d %d" % ((x1 + x2) // 2, (y1 + y2) // 2))
                return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
