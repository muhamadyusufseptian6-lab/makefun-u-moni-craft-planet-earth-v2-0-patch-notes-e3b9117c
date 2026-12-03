#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — entry program.

Writes one patch-note line for Planet Earth v2.0 to entry.txt.

The line: a [FIXED] note about socks vanishing in dryers, recast as a
soft-delete bug from a background job running since 2019. One idea
developed to absurdity, twist in the last words, straight changelog face.

Deterministic, standard library only. Usage:
    python3 main.py [output_dir]   (default output_dir is /output)
"""

import os
import sys

ENTRY = (
    "[FIXED] Socks no longer disappear in the dryer \u2014 they were "
    "soft-deleted by a background job that has been running since 2019."
)


def main(argv):
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-180
    # characters, not only whitespace, on a single line.
    if not (1 <= len(ENTRY) <= 180):
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-180")
    if "\n" in ENTRY or not ENTRY.strip():
        raise SystemExit("entry must be a single non-blank line")
    output_dir = argv[1] if len(argv) > 1 else "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
