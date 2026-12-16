#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Cat at 3 A.M.: write one cat text."""

import os
from pathlib import Path

ENTRY = (
    "u up? I pushed your keys under the fridge so tomorrow starts "
    "with a team-building exercise. you're welcome"
)
LIMIT = 120


def main() -> None:
    if (
        not 1 <= len(ENTRY) <= LIMIT
        or "\n" in ENTRY
        or "\r" in ENTRY
        or ENTRY != ENTRY.strip()
    ):
        raise ValueError("entry must be one trimmed line within the limit")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
