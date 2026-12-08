#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner.

Writes a single line a CAPTCHA challenge says to a human proving they
are not a robot to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Pure standard library.
"""

import os

LINE = (
    "Please click every square containing a crosswalk. "
    "There is no crosswalk. I know. "
    "Clicking anyway is the most human thing you've done today."
)


def main():
    # The sealed gate: entry.txt must be UTF-8 text of 1 to 200
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not (1 <= len(LINE) <= 200 and LINE.strip()):
        raise SystemExit("entry violates the 1-200 character gate")
    if "\n" in LINE:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
