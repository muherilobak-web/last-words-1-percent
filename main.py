#!/usr/bin/env python3
"""Last Words at One Percent.

Writes the single line a phone battery says at 1% before the screen
goes black. Deterministic: no random, no clock, no network, no file
reads. Standard library only.
"""

import os

LINE = "Great, you're using my last light to find my charger."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
