#!/usr/bin/env python3
"""Late Again: The One-Line Excuse.

Writes the funniest single excuse for arriving late to
/output/entry.txt. Stdlib only, deterministic, no network.
"""

import os

ENTRY = "Sorry I'm late \u2014 my smart lock decided I was a burglar, so I spent twenty minutes negotiating with my own front door."
# Gate: entry.txt must be UTF-8 text of 1 to 140 characters, not only whitespace.
# This line is 117 characters.


def main():
    # Enforce the gate locally: 1 to 140 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 140 and ENTRY.strip(), "entry out of gate bounds"
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
