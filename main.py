"""It Works on My Machine: One Line Excuse.

Writes one line, at most 200 characters: the excuse after "it works
on my machine", to /output/entry.txt.
"""

import os

LINE = (
    "It works on my machine: mine still has DEBUG_LEGACY=1 from "
    "March, set at 2 a.m., documented nowhere, and load-bearing "
    "in ways I fear to test."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
