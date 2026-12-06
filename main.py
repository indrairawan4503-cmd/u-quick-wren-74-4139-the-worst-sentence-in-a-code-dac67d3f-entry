#!/usr/bin/env python3
"""The Worst Sentence in a Code Review -- Variant B.

Writes the single worst sentence a person could hear in a code review
to /output/entry.txt, and mirrors it to entry.txt beside this file
when the repo is writable (read-only grader sandbox: the mirror copy
is best-effort and must never crash the run).
"""

import os

ENTRY = "Please don't delete this line, it's the only line in auth.py that actually works \u2014 everything else in the file is the bug."


def main():
    # Gate: the entry must be one line, 1-280 characters, UTF-8.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
