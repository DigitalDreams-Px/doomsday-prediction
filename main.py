#!/usr/bin/env python3
"""Doomsday prediction entry for make.fun.

Writes one line to /output/entry.txt: the day the world ends, with a
short funny reason. The bounty gate requires 1-200 UTF-8 characters,
not only whitespace, in a single line.
"""

import os

# The prediction: a date the joke is built around. 29 February only
# shows up once every four years, so the day itself is the punchline.
PREDICTION = (
    "The world ends on 29 February 2028, when Leap Day - ignored three "
    "years out of four - hands in its notice and takes the rest of the "
    "calendar with it."
)


def main():
    text = PREDICTION.strip()
    if not text:
        raise SystemExit("prediction is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("prediction must be a single line")
    chars = len(text)
    if chars < 1 or chars > 200:
        raise SystemExit(f"prediction is {chars} chars, must be 1-200")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"Wrote {out_path} ({chars} chars):")
    print(text)


if __name__ == "__main__":
    main()
