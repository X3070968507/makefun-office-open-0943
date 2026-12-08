#!/usr/bin/env python3
"""Write the office one-liner entry to /output/entry.txt."""

import os

ENTRY = (
    "Our office printer only jams when the boss is watching — finally, a coworker "
    "with the courage to quit on the spot instead of pretending to work like the rest of us."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
