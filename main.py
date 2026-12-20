#!/usr/bin/env python3
"""Write one mom-text one-liner to /output/entry.txt (deterministic, stdlib only)."""

import os

LINE = (
    "DONT TELL YOUR SISTER BUT YOURE MY FAVORITE.. "
    "HOW DO I REMOVE YOUR SISTER FROM THIS GROUP CHAT. LOVE MOM"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
