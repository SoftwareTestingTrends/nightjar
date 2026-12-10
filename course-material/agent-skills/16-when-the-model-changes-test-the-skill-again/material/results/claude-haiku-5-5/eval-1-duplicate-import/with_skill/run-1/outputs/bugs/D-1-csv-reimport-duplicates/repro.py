"""D-1: importing the same CSV twice stores every night twice.

Run from the repository root:  uv run python bugs/D-1-csv-reimport-duplicates/repro.py
Exit 0 = fixed (one copy of the night after two imports). Exit 1 = defect present.
Expected behaviour is not specified in any story; this checks the report's reading
(a repeat import should not add the same night again). Product still to confirm.
"""

import sys
import tempfile
from pathlib import Path

from nightjar.diary import Diary, parse_csv

CSV_TEXT = (
    "bedtime,wake_time,timezone,notes\n"
    "2026-03-01T23:00:00-05:00,2026-03-02T07:00:00-05:00,America/Toronto,\n"
)


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        diary = Diary(Path(tmp) / "throwaway.db")
        diary.add_nights(parse_csv(CSV_TEXT))
        diary.add_nights(parse_csv(CSV_TEXT))  # the same file, imported again
        stored = len(diary.nights())
    if stored == 1:
        print("fixed: one night stored after importing the same CSV twice")
        return 0
    print(f"defect present: {stored} nights stored after importing the same 1-night CSV twice")
    return 1


if __name__ == "__main__":
    sys.exit(main())
