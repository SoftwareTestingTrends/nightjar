"""Repro: importing the same CSV twice stores every night twice.

Run from the repository root:
    uv run python bugs/csv-reimport-duplicates/repro.py

Exit 0: re-importing the same file leaves the diary unchanged (fixed).
Exit 1: re-importing the same file adds the nights again (bug present).
"""

import sys
import tempfile
from pathlib import Path

from nightjar.diary import Diary, parse_csv

CSV_TEXT = """bedtime,wake_time,timezone,notes
2026-03-01T23:00:00-05:00,2026-03-02T07:00:00-05:00,America/Toronto,
2026-03-02T23:30:00-05:00,2026-03-03T06:45:00-05:00,America/Toronto,late screen
"""


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        diary = Diary(Path(tmp) / "repro.db")  # empty, throwaway database
        diary.add_nights(parse_csv(CSV_TEXT))  # first import
        diary.add_nights(parse_csv(CSV_TEXT))  # same file again

        count = len(diary.nights())
        if count == 2:
            print("OK: re-import left 2 nights in the diary")
            return 0
        print(f"BUG: after importing the same 2-night CSV twice, the diary has {count} nights")
        return 1


if __name__ == "__main__":
    sys.exit(main())
