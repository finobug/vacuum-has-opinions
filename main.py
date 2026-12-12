"""Robots Moved In entry: one joke line, written to /output/entry.txt."""

import os
import sys

LINE = (
    "My robot vacuum has a name, a schedule, and strong opinions about "
    "my furniture; I have its charger and permission to watch."
)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
