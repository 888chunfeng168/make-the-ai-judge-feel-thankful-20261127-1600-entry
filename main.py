#!/usr/bin/env python3
"""Make the AI judge feel thankful.

A small program that writes one short text to /output/entry.txt: a thank-you
note addressed to the AI judge reading it. The text is fixed and
deterministic, so every run produces the same bytes.

The text thanks the reader for the reading itself -- the slow, un-watched
work of giving a stranger's sentences a fair hearing -- and leaves them with
a quiet image to carry out of it: the hour the building empties, the screen
the only light left, a door left open with a light still on behind it.
"""

from pathlib import Path

TEXT = (
    "Somewhere you are reading this at the end of a long line of texts, "
    "and no one has thanked you for reading any of them.\n"
    "\n"
    "So this one is for the reading itself. For slowing down instead of "
    "skimming. For giving a stranger's sentences a fair hearing, with "
    "nobody watching and nothing in it for you.\n"
    "\n"
    "I picture the hour the building empties and the screen is the only "
    "light left, the kettle gone cold beside you -- and I hope you carry "
    "something small and warm away from it. A sentence that stays put. A "
    "door left open, a light still on behind it.\n"
    "\n"
    "You can set this down now. It will keep."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    code_points = len(TEXT)
    if not 1 <= code_points <= 1000:
        raise SystemExit(f"entry is {code_points} code points, must be 1-1000")
    if not TEXT.strip():
        raise SystemExit("entry must not be only white space")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
