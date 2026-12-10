"""Importing the same CSV twice stores every night twice.

Exits 1 while the bug is present, 0 once fixed. Run from the repo root:
    uv run python bugs/duplicate-import/repro.py
"""

import sys
import tempfile
from pathlib import Path

from nightjar.diary import Diary, parse_csv

CSV = (
    "bedtime,wake_time,timezone,notes\n"
    "2026-03-10T23:00:00-04:00,2026-03-11T07:00:00-04:00,America/Toronto,a\n"
    "2026-03-11T23:30:00-04:00,2026-03-12T07:00:00-04:00,America/Toronto,b\n"
)

with tempfile.TemporaryDirectory() as tmp:
    diary = Diary(Path(tmp) / "repro.db")
    diary.add_nights(parse_csv(CSV))
    diary.add_nights(parse_csv(CSV))
    stored = len(diary.nights())

if stored != 2:
    print(f"BUG: importing the same 2-night CSV twice stored {stored} nights (expected 2)")
    sys.exit(1)
print("OK: re-importing the same CSV did not duplicate nights")
