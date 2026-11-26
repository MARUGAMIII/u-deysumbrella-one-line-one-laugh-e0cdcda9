#!/usr/bin/env python3
"""One Line, One Laugh -- make.fun entry.

Writes a single original funny line to /output/entry.txt.
Python 3.13, stdlib only, fully deterministic: the line is a constant,
no randomness, no network, no input files.
"""

LINE = "I tried to quit coffee, but my personality filed a complaint."


def main() -> None:
    line = LINE.strip()
    if not (1 <= len(line) <= 140):
        raise SystemExit(f"entry must be 1-140 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    # Gate requires UTF-8 text; ASCII-only keeps it unambiguous.
    line.encode("ascii")
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
