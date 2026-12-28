#!/usr/bin/env python3
"""Find the center of a UI node by its text in a uiautomator dump.

Usage: ui_tap.py <dump.xml> <needle>
  needle modes (prefix):
    exact:<text>     node text equals <text>
    endswith:<text>  node text ends with <text>
    <text>           node text contains <text>
Prints "<x> <y>" (tap coordinates) and exits 0, or exits 1 if not found.
"""
import re
import sys


def main():
    if len(sys.argv) < 3:
        return 2
    path, needle = sys.argv[1], sys.argv[2]
    mode = "contains"
    if needle.startswith("exact:"):
        mode, needle = "exact", needle[len("exact:"):]
    elif needle.startswith("endswith:"):
        mode, needle = "endswith", needle[len("endswith:"):]
    try:
        data = open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return 1
    for node in data.split("<node "):
        m = re.search(r'text="([^"]*)"', node)
        if not m:
            continue
        text = m.group(1)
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
