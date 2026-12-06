#!/usr/bin/env python3
"""One Line, One Excuse - entry writer (stdlib only).

Writes a single 172-character excuse sentence to entry.txt.
No trailing newline. Deterministic: same bytes on every run.
"""

import os
import sys


ENTRY = (
    "We're delaying the game after our QA team found a bug so perfect, "
    "a duck that quotes Shakespeare, that removing it would be a crime, "
    "and adding more ducks broke the engine."
)


def self_check(text):
    """Return an error string, or None when the text passes."""
    if not isinstance(text, str):
        return "entry is not text"
    if not 1 <= len(text) <= 200:
        return "entry length %d outside 1-200" % len(text)
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if not text.strip():
        return "entry is only whitespace"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry is not valid UTF-8"
    return None


def main():
    error = self_check(ENTRY)
    if error is not None:
        print("self-check failed: %s" % error, file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "wb") as handle:
            handle.write(ENTRY.encode("utf-8"))
    except OSError as exc:
        print("write failed: %s" % exc, file=sys.stderr)
        return 1

    # Verify what was actually written, byte for byte.
    try:
        with open(path, "rb") as handle:
            written = handle.read()
    except OSError as exc:
        print("verify failed: %s" % exc, file=sys.stderr)
        return 1
    if written != ENTRY.encode("utf-8"):
        print("verify failed: written bytes differ from entry", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
