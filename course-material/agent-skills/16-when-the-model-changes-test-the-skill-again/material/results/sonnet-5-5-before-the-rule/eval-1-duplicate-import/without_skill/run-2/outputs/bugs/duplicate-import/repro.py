"""Importing the same CSV twice must not store each night twice.

Run from the repo root: uv run python bugs/duplicate-import/repro.py
Exits 1 while the bug is present, 0 once fixed.
"""

import sys
import tempfile
from pathlib import Path

from nightjar.diary import Diary, parse_csv

CSV = (
    "bedtime,wake_time,timezone,notes\n"
    "2026-02-27T23:40:00-05:00,2026-02-28T08:10:00-05:00,America/Toronto,a\n"
    "2026-03-01T00:25:00-05:00,2026-03-01T08:30:00-05:00,America/Toronto,b\n"
)

with tempfile.TemporaryDirectory() as tmp:
    diary = Diary(Path(tmp) / "repro.db")
    diary.add_nights(parse_csv(CSV))
    diary.add_nights(parse_csv(CSV))
    count = len(diary.nights())

if count == 2:
    print("OK: 2 nights after importing a 2-night CSV twice")
    sys.exit(0)
print(f"BUG: {count} nights stored after importing a 2-night CSV twice (expected 2)")
sys.exit(1)
