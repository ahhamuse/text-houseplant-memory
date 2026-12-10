"""The Houseplant's Long Memory — make.fun entry.

Writes one line to /output/entry.txt: the note a houseplant leaves for
the person who forgot to water it. Deterministic: the same line every run.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. The line below is 82 characters.
"""

import os

LINE = "No rush \u2014 I've only been drooping since Tuesday, and honestly, it's growing on me."
OUTPUT_PATH = "/output/entry.txt"


def main() -> str:
    """Write the plant's note and return the path written."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    return OUTPUT_PATH


if __name__ == "__main__":
    main()
