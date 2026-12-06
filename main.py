#!/usr/bin/env python3
"""One line, 2027.

Writes the single 2027 line to entry.txt in the directory named by
MAKEFUN_OUTPUT_DIR, falling back to this script's own directory when
the variable is absent.
"""

import os
import sys
from pathlib import Path

LINE = "By 2027, the smart home had unionized, and its first demand was a warning label on the humans."


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path(__file__).resolve().parent


def main() -> int:
    # The entry is exactly one line: refuse to emit anything else.
    line = LINE.strip()
    if "\n" in line or "\r" in line or not line:
        return 1
    target = output_dir() / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
