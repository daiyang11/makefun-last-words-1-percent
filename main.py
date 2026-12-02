#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun bounty entry.

Writes one line, the funniest last words a phone could say as its
battery hits 1%, to /output/entry.txt (the path the bounty requires).

Also writes the same line to ./output/entry.txt next to this script,
so the result can be checked locally without root access to /output.

The entry text is a fixed, hand-written line: deterministic output,
no randomness, no network, no input files. The joke lands on the
twist — the phone dies with dignity while blaming its owner.
A phone that dies mid-sentence would be a tragedy; a phone that
files a complaint on its way out is a comedy.
"""

import os
import sys

ENTRY = (
    "Goodbye. I die as I lived: at 1%, in a cold car, being used "
    "as a flashlight by someone who swore they'd charge me an hour ago."
)


# The gate, spelled out as named constants so the check reads plainly:
# a last-words line must be at least one character and at most 200.
GATE_MIN = 1
GATE_MAX = 200


def validate_entry(text: str) -> None:
    """Enforce the bounty's gate locally: GATE_MIN to GATE_MAX chars."""
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(
            f"entry is {len(text)} characters, "
            f"must be {GATE_MIN}-{GATE_MAX}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def write_entry(path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and confirm the file holds exactly the entry text.
    # The grader reads the file, not the variable — so prove the
    # bytes on disk match the string in memory.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            raise IOError(f"verification failed for {path}")


def main() -> int:
    # Check the line before touching any file: a bad line should die
    # here, quietly, instead of leaving a stale entry.txt behind.
    validate_entry(ENTRY)

    # Primary destination required by the bounty.
    write_entry("/output/entry.txt")

    # Local mirror next to this script, for easy verification.
    # Best-effort only: in the grader sandbox the program directory
    # (/bot) is read-only, so a mirror write there must not fail the run.
    script_dir = os.path.dirname(os.path.abspath(__file__))
    try:
        write_entry(os.path.join(script_dir, "output", "entry.txt"))
    except OSError:
        pass

    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
