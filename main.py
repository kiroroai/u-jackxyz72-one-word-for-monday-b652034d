#!/usr/bin/env python3
"""One Word for Monday: write the entry word to the output file."""

import os
from pathlib import Path

WORD = "Zonday"

# The gate allows 1-20 characters, one word, no spaces. Fail loudly
# here rather than shipping an entry the gate would refuse.
assert 1 <= len(WORD) <= 20 and " " not in WORD and WORD.strip() == WORD


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # newline="" keeps the bytes exactly WORD, with no trailing newline
    # added or translated by the platform.
    with open(out_dir / "entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
