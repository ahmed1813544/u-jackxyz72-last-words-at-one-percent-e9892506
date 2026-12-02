#!/usr/bin/env python3
"""Last Words at One Percent.

Writes the single line a phone battery says at 1% before the screen
goes black, to entry.txt in the output directory.

Stdlib only, no network, deterministic: the same line every run.
"""

import os

LINE = "The charger was in your bag the whole time. I died for nothing."
# The gate allows 1 to 200 characters; this line is 63, one line, no label.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
