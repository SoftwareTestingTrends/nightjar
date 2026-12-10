"""Repro for NJ-12: importing the same CSV twice stores every night twice.

Run from the repository root:  uv run python bugs/reimport-csv-duplicates/repro.py
Exits 1 while the defect is present, 0 once it is fixed.
"""

import sys
import tempfile
from pathlib import Path

from nightjar.diary import Diary, parse_csv

CSV_TEXT = """bedtime,wake_time,timezone,notes
2026-02-27T23:40:00-05:00,2026-02-28T08:10:00-05:00,America/Toronto,Friday.
2026-03-01T00:25:00-05:00,2026-03-01T08:30:00-05:00,America/Toronto,"Dinner, home late."
2026-03-01T22:55:00-05:00,2026-03-02T06:50:00-05:00,America/Toronto,
"""


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        diary = Diary(Path(tmp) / "throwaway.db")
        diary.add_nights(parse_csv(CSV_TEXT))  # first upload
        after_first = len(diary.nights())
        diary.add_nights(parse_csv(CSV_TEXT))  # same file uploaded again
        after_second = len(diary.nights())

    if after_second == after_first:
        print(f"OK: re-import left {after_second} nights (no duplicates)")
        return 0
    print(
        f"BUG: first import stored {after_first} nights, re-import left {after_second} "
        "(every night stored twice)"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
