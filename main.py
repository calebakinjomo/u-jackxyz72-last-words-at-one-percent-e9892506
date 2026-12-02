#!/usr/bin/env python3
"""Last Words at One Percent — make.fun entry.

Writes the single line a phone battery says at 1% before the screen
goes black, to /output/entry.txt.

Gate (per the bounty): UTF-8 text, 1-200 characters, not whitespace-only.
The entry is written with no trailing newline so the file holds exactly
the line the battery said — nothing more.
"""

import hashlib
import os
import sys

ENTRY = "You opened the camera at 1%. Bold move. Goodbye."

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def gate_ok(text):
    """Return (ok, reason): the entry must be 1-200 chars, UTF-8, non-blank."""
    if not isinstance(text, str):
        return False, "entry is not text"
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return False, "entry must be %d-%d chars, got %d" % (
            MIN_CHARS,
            MAX_CHARS,
            len(text),
        )
    if not text.strip():
        return False, "entry must not be whitespace-only"
    if any(ord(ch) < 32 for ch in text):
        return False, "entry must be a single line (no control characters)"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False, "entry is not UTF-8 encodable"
    return True, ""


def main():
    ok, reason = gate_ok(ENTRY)
    if not ok:
        print("gate failed: %s" % reason, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    data = open(OUTPUT_PATH, "rb").read()
    print("entry: %s" % ENTRY)
    print("chars: %d" % len(ENTRY))
    print("bytes: %d" % len(data))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
