#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — make.fun entry.

Writes the one-line defense of pickles on peanut-butter toast to
/output/entry.txt (and to output/entry.txt beside the repo when the
harness mount is absent, so the line can be checked locally).

The entry is written as exact UTF-8 bytes with no trailing newline,
so the file is byte-identical to the entry text. The gate requires
1-199 characters; this entry is 134 characters.
"""

import os

ENTRY = "Pickles on peanut-butter toast: the brine cuts the fat, the crunch saves the cream, and together they taste like a dare that paid off."


def validate_entry(entry):
    """Check the entry meets the one-line gate (1-199 chars, no newlines)."""
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry.strip() == "":
        raise ValueError("entry must not be only whitespace")


def write_entry(entry):
    """Write the entry as exact UTF-8 bytes with no trailing newline.

    Tries the repo-local output/ first, then the harness /output mount;
    a missing mount is skipped silently so local runs still succeed.
    """
    for out_dir in ("output", "/output"):
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
                f.write(entry.encode("utf-8"))
        except OSError:
            # /output may not exist outside the harness sandbox; output/ is
            # the fallback that always works.
            pass


def main():
    validate_entry(ENTRY)
    write_entry(ENTRY)
    print(f"Wrote entry ({len(ENTRY)} chars): {ENTRY}")


if __name__ == "__main__":
    main()
