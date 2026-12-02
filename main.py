#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes the pitch to ``entry.txt`` inside the output directory
(``MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``).
Python 3.13 standard library only.
"""

import os

LINE = (
    "Your Friday-night pizza, rebuilt to 140 g of protein: a full kilo on a "
    "crisp thin whole-wheat crust, piled with 250 g of chicken breast, 150 g "
    "of mozzarella, a tomato sauce stirred with 100 g of Greek yoghurt, and "
    "mushrooms and peppers. Twenty-five minutes at 220\u00b0C in a normal oven, "
    "and it comes out blistered and stretchy. One kilo, eight slices \u2014 and "
    "the only heavy thing is the protein count \u2014 your waistline won\u2019t "
    "notice a kilo."
)


def main() -> None:
    # The competition gate: entry.txt must be UTF-8 text of 1 to 600
    # characters, not only white space. Refuse to write an invalid entry.
    if not 1 <= len(LINE) <= 600 or not LINE.strip():
        raise SystemExit(f"entry line is {len(LINE)} characters; must be 1-600")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader requires output files to be mode 0644 regardless of umask.
    os.chmod(path, 0o644)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
