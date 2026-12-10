#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one commit-message sentence to /output/entry.txt.
Stdlib only, deterministic: the chosen line is a constant, no
randomness, no network, no input files.
"""

import os

ENTRY = (
    "Refactored the auth module at 3 a.m. because it looked lonely; "
    "it now greets every user by name, including the ones who never signed up."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters.
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(ENTRY))
    if ENTRY.strip() != ENTRY or not ENTRY.strip():
        raise ValueError("entry must not be only whitespace or padded")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
