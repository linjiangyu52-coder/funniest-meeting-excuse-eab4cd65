#!/usr/bin/env python3
"""Print one excuse for missing a meeting, and write it for the judge.

The whole entry is a single English sentence of at most twenty words:
an employee explaining to their boss that they completely forgot an
important meeting. The joke turns on a small, very human reframing --
being early for tomorrow is just a dressed-up way of missing today --
so it sounds like something a person would actually say out loud,
half apologising and half hoping the boss laughs first.

Before anything is written, the line is checked against the rules it
has to live under: one sentence, twenty words or fewer, and short
enough for the 150-character gate. After writing, the file is read
back and compared with the line that was printed, so a truncated or
mangled write fails loudly instead of reaching the judge.
"""

import os
import sys

EXCUSE = (
    "Sorry — I showed up early for tomorrow's meeting, "
    "which is just a fancy way of missing this one."
)

MAX_WORDS = 20
MAX_CHARS = 150


def check(line: str) -> None:
    """Raise ValueError unless the line obeys the competition rules."""
    if not line or line != line.strip():
        raise ValueError("the excuse must be one trimmed line")
    if "\n" in line:
        raise ValueError("the excuse must fit on a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the excuse is over {MAX_CHARS} characters")
    words = line.replace("—", " ").split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"the excuse is over {MAX_WORDS} words")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("the excuse must be exactly one sentence")


def main() -> int:
    check(EXCUSE)
    print(EXCUSE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(EXCUSE + "\n")
        with open(path, encoding="utf-8") as handle:
            written = handle.read().strip()
        if written != EXCUSE:
            print("entry.txt does not match the printed line",
                  file=sys.stderr)
            return 1
    except OSError:
        # Local runs may not be able to create /output; stdout above
        # already carries the line, so a failed write is not fatal here.
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
