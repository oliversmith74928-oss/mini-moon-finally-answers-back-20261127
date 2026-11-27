#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun entry.

Writes the Moon's one-line comeback to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only. Deterministic: identical bytes on every run.
Writes only to MAKEFUN_OUTPUT_DIR, never into the repository.
"""

import os

ENTRY = (
    "Four billion years of wishes, howls, and promises to change \u2014 "
    "and not one of you has ever wished me a good night."
)
# The line is 113 characters: inside the 1-240 limit, a single line,
# and it lands as one comeback — the Moon, wry and old, pointing out
# that after four billion years of being wished upon, nobody has ever
# wished it a good night back.


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Guard: the entry must stay a single line within the 1-240 limit.
    assert 1 <= len(ENTRY) <= 240 and "\n" not in ENTRY
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
