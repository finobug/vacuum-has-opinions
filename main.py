"""Robots Moved In: one joke line about the vacuum that runs the house."""
import os
import sys

LINE = "My robot vacuum has a name, a schedule, and strong opinions about my furniture; I have its charger and permission to watch."
OUT = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(LINE)
