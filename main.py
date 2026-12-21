#!/usr/bin/env python3
"""Toddler negotiation one-liner for make.fun.

The gag: bedtime is refused not for the toddler's sake, but because
Teddy is scared and the toddler has promoted herself to his mama.
Duty beats sleep, and arguing means arguing with a mother.
"""
import os

LINE = "No bed yet. Teddy is scared, and tonight I am his mama."


def entry_path():
    return os.environ.get("ENTRY_PATH", "/output/entry.txt")


def write_entry(path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def validate(path):
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    assert text == LINE + "\n", "entry must hold the exact line"
    assert text.count("\n") == 1, "one line only"
    assert 0 < len(LINE) <= 280, "line length out of range"
    assert "Teddy" in LINE and "mama" in LINE, "anchors missing"
    return True


def main():
    path = entry_path()
    write_entry(path)
    validate(path)
    print(LINE)


if __name__ == "__main__":
    main()
