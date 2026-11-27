#!/usr/bin/env python3
"""Write the competition artifact: one line, the thing an agent would never say.

The line itself lives in entry.txt beside this file. main.py reads it, trims
the trailing newline a text editor leaves behind, checks the gate (UTF-8,
1-200 characters, not blank) and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt. Nothing here reads the clock, a random seed
or the network, so every run emits the same bytes.
"""

import os
import sys

MAX_CHARS = 200
SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main() -> int:
    with open(SOURCE, encoding="utf-8") as fh:
        line = fh.read().strip()

    if not line or len(line) > MAX_CHARS:
        sys.stderr.write("entry.txt must hold 1-%d non-blank characters\n" % MAX_CHARS)
        return 1

    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line)

    sys.stderr.write("wrote %s (%d chars)\n" % (path, len(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
