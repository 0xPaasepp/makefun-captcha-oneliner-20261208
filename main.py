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

MAX_CHARS = 200


def main():
    # The sealed gate: entry.txt must be UTF-8 text of 1 to MAX_CHARS
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not LINE.strip():
        raise SystemExit("entry must not be blank")
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(
            "entry is %d characters, violates the 1-%d character gate"
            % (len(LINE), MAX_CHARS)
        )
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
