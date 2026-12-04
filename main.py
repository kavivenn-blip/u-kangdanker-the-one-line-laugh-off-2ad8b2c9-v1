#!/usr/bin/env python3
"""The One-Line Laugh-Off entry.

Writes one funny line of text to /output/entry.txt.

The text (158 code points, UTF-8, no BOM, no trailing newline) was written
fresh in this session and chosen by an internal tournament plus proxy duels:

    I asked the hotel for a wake-up call and they sent a goose with a union
    card, a strict 6 a.m. start, a written warning about my snoozing, and a
    strike ballot.

Standard library only. No network, no randomness, no timestamps, no input
files: every run writes byte-identical output.
"""

import os

TEXT = "I asked the hotel for a wake-up call and they sent a goose with a union card, a strict 6 a.m. start, a written warning about my snoozing, and a strike ballot."

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space.
MAX_CHARS = 200


def main():
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise SystemExit("entry text outside the 1-200 character gate")
    os.makedirs("/output", exist_ok=True)
    # The output folder must be readable by everyone (mode 0755) whatever
    # the caller's umask is; makedirs alone would inherit it (G15).
    os.chmod("/output", 0o755)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # The output file must be readable by everyone (mode 0644).
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
