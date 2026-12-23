#!/usr/bin/env python3
"""Your Phone at 3%: One-Line Comedy.

Writes one line to /output/entry.txt, in plain English, within
make.fun's 140-character cap. The grader reads /output/entry.txt,
so the file holds exactly the line, with no trailing newline.
"""

import os

LINE = "3% battery. I held your secrets, your photos, your 2 a.m. texts. Goodbye. Tell the charger I loved it."


def main() -> None:
    # The grader runs this as: python3 -P -s /bot/main.py (Python 3.13),
    # so this file imports only the standard library.
    assert len(LINE) <= 140, f"line is {len(LINE)} chars, over the 140 cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
