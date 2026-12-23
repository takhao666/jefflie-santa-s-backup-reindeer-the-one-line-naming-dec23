#!/usr/bin/env python3
"""Santa's Backup Reindeer: The One-Line Naming Contest — one-line entry.

The whole entry is the single sentence below; main.py writes it to
/output/entry.txt for the grader.
"""
import os

LINE = "Ctrl-Z, because he's only called when Christmas needs undoing."

assert 0 < len(LINE) <= 150, "keep it to one short line"
assert len(LINE.split()) <= 20, "20 words at most"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
