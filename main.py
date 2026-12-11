#!/usr/bin/env python3
"""Entry program for make.fun's "One Line: The Moon's Review of Earth".

Writes exactly one line (140 characters) to the harness output file:
$OUTPUT_PATH if set, else $MAKEFUN_OUTPUT_DIR/entry.txt, else
/output/entry.txt. Python 3.13 standard library only, no network.
"""

import os

# The entry: the Moon as a departing reviewer. The concrete facts only
# the Moon would lead with are the slow drift away from Earth (about
# 3.8 cm a year, so the tides it pulls are a limited-time offer), the
# oceans and restless city lights it has watched blink on, and the one
# species that finally stared back. It ends like a review should, with
# a score: 4/5, fond but already leaving. Exactly 140 characters.
ENTRY_TEXT = (
    "I'm leaving at 3.8cm a year, so enjoy the tides while they last: "
    "gorgeous oceans, restless lights, one species that finally stared "
    "back. 4/5"
)


assert len(ENTRY_TEXT) == 140, "entry must use the full 140-character gate"


def main():
    out_path = os.environ.get("OUTPUT_PATH")
    if not out_path:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
