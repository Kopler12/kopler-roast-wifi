#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal one-line roast of my own Wi-Fi to /output/entry.txt
and self-checks the competition gate: UTF-8 text, 1-180 characters,
not only whitespace.
"""

import os
import sys

ENTRY = (
    "My Wi-Fi has full bars and zero internet \u2014 a confident liar "
    "that only dies when something actually matters, "
    "like a router with stage fright."
)

MAX_CHARS = 180


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("gate FAIL: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"gate FAIL: entry is {len(text)} characters, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    # A one-line roast has to stay one line: no line breaks hiding inside.
    if "\n" in text or "\r" in text:
        print("gate FAIL: entry spans more than one line", file=sys.stderr)
        return 1
    # Gate: UTF-8 text, 1-180 characters, not only whitespace.
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"gate OK: {len(text)} characters -> /output/entry.txt")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
