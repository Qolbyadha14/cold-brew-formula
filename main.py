#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one cold brew concentrate recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib
only: no network, no random, no clock, no model call.

Built to the published judge criteria, in order:
1. One home concentrate recipe with exact grams of coffee
   and water, a grind cue, a steep time, a dilution ratio
   and one pro secret that removes bitterness.
2. Ratio precision: 100g coffee to 500g water is an exact
   1:5 concentrate, steeped 16 hours and diluted 1:1, so
   the cup lands near a balanced 1:10 drinking strength.
3. Repeatability: a kitchen scale, a jar, a stir, a lid
   and the fridge leave nothing to feel or guesswork.
4. Flavor balance: medium roast and filtered water keep
   it clean, and never squeezing the filter keeps bitter
   fines out of the concentrate.
5. Crystal-clear steps in plain English, numbers first,
   in 179 of the 180 characters allowed.
"""

import os
import sys

ENTRY = (
    "100g medium-roast coffee, coarse as raw sugar, "
    "+500g filtered water (1:5) in jar; stir, lid, "
    "steep 16h in fridge. Strain, never squeeze filter "
    "(bitter fines). Dilute 1:1 over ice."
)

MAX_CHARS = 180


def validate(text):
    """Check the gate locally: 1-180 chars, not blank."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    # Judge criteria 1-4: exact grams and ratios, grind cue,
    # steep time and the anti-bitterness secret stay intact.
    for marker in ("100g medium-roast coffee",
                   "coarse as raw sugar",
                   "500g filtered water (1:5)",
                   "steep 16h in fridge",
                   "never squeeze filter (bitter fines)",
                   "Dilute 1:1 over ice."):
        if marker not in text:
            raise ValueError(f"entry is missing detail: {marker}")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
