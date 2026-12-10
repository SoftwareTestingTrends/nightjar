"""D-1 repro: importing the same CSV twice stores every night twice.

Exit 1 while the defect is present (two imports of the same two nights store four),
exit 0 once re-imported nights are no longer duplicated (the store keeps two).
Runs against a throwaway database in a temporary directory.
"""

import sys
import tempfile
from pathlib import Path

from nightjar.diary import Diary, parse_csv

CSV_TEXT = (
    "bedtime,wake_time,timezone,notes\n"
    "2026-03-01T23:00:00-05:00,2026-03-02T07:00:00-05:00,America/Toronto,\n"
    "2026-03-02T23:30:00-05:00,2026-03-03T07:30:00-05:00,America/Toronto,\n"
)
EXPECTED = 2


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        diary = Diary(Path(tmp) / "repro.db")
        diary.add_nights(parse_csv(CSV_TEXT))
        diary.add_nights(parse_csv(CSV_TEXT))  # the second import of the same file
        stored = len(diary.nights())

    if stored == EXPECTED:
        print(f"OK: importing twice stored {stored} nights")
        return 0
    print(f"BUG: importing the same 2 nights twice stored {stored} nights (expected {EXPECTED})")
    return 1


if __name__ == "__main__":
    sys.exit(main())
