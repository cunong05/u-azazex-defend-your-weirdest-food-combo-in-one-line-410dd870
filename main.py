#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — make.fun entry.

Writes the one-line defense of pickles on peanut-butter toast to
/output/entry.txt (and to output/entry.txt beside the repo when the
harness mount is absent, so the line can be checked locally).

The entry is written as exact UTF-8 bytes with no trailing newline,
so the file is byte-identical to the entry text. The gate requires
1-199 characters; this entry is 134 characters.
"""

ENTRY = "Pickles on peanut-butter toast: the brine cuts the fat, the crunch saves the cream, and together they taste like a dare that paid off."

if __name__ == "__main__":
    import os

    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if ENTRY.strip() == "":
        raise ValueError("entry must not be only whitespace")

    for out_dir in ("output", "/output"):
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
                f.write(ENTRY.encode("utf-8"))
        except OSError:
            # /output may not exist outside the harness sandbox; output/ is
            # the fallback that always works.
            pass
    print(f"Wrote entry ({len(ENTRY)} chars): {ENTRY}")
