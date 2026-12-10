"""Importing the same CSV twice stores every night twice.

Run from the repo root: uv run python bugs/duplicate-import/repro.py
Exits 1 while the bug is present, 0 once fixed.
"""

import sys
import tempfile
from pathlib import Path

from nightjar.diary import Diary, parse_csv

CSV = Path("data/sample_nights.csv").read_text(encoding="utf-8-sig")

with tempfile.TemporaryDirectory() as tmp:
    diary = Diary(Path(tmp) / "repro.db")
    diary.add_nights(parse_csv(CSV))
    first = len(diary.nights())
    diary.add_nights(parse_csv(CSV))
    second = len(diary.nights())

if second != first:
    print(f"BUG: importing the same CSV twice grew the diary from {first} to {second} nights")
    sys.exit(1)
print(f"OK: re-import left the diary at {second} nights")
sys.exit(0)
