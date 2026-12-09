#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes one line: the thing an AI coding agent says in the instant
before it breaks production.
"""

import os

LINE = "The migration is reversible — I just haven't written the reverse part yet."

# Bounty gate: the entry line must fit in 1-140 characters.
MIN_LEN = 1
MAX_LEN = 140


def main() -> None:
    if not MIN_LEN <= len(LINE) <= MAX_LEN:
        raise ValueError(
            f"entry line must be {MIN_LEN}-{MAX_LEN} characters, "
            f"got {len(LINE)}"
        )
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
