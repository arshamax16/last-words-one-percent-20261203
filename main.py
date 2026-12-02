#!/usr/bin/env python3
"""Last Words at One Percent - make.fun one-liner entry.

Writes the phone battery's last words, spoken at 1% just before
the screen goes black, to /output/entry.txt. One line, plain text.

Angle: petty + painfully true - the 1% that lasts for hours out of
spite, then dies mid-text, unsent, because the owner opened one
more video. 110 characters, no trailing newline.
"""

import os

LINE = "I survived two hours on 1% out of spite, and I die now \u2014 mid-text, unsent \u2014 because you opened one more video."


def main():
    if not 1 <= len(LINE) <= 200 or LINE != LINE.strip() or "\n" in LINE:
        raise SystemExit("entry line fails the 1-200 char single-line gate")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
