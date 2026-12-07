#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry: exactly one line, at most 280 characters."""
import os
import sys

LINE = "My qubits live at fifteen millikelvin \u2014 colder than deep space \u2014 and one warm glance from the room still ruins their whole day. Honestly? Same."

def main():
    if "\n" in LINE or len(LINE) > 280:
        print("entry line must be exactly one line of at most 280 characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
