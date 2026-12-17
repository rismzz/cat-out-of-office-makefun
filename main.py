#!/usr/bin/env python3
"""Cat's Out-of-Office (program/v1).

Writes a single line (1-200 chars) to /output/entry.txt.
"""
import os

# Revised for cat voice + end punch: opposable thumbs explains why the cat
# can't type, and "blamed on gravity" lands the counter-push denial (159 chars).
LINE = "Auto-reply: my human is on vacation and took the opposable thumbs, so I can't answer email — urgent items will be pushed off the counter and blamed on gravity."


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
