#!/usr/bin/env python3
"""Write the office one-liner entry to /output/entry.txt."""

import os

ENTRY = (
    "Our office printer only jams when the boss is watching, so I respect it: "
    "it's the only coworker brave enough to stop working the second management shows up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
