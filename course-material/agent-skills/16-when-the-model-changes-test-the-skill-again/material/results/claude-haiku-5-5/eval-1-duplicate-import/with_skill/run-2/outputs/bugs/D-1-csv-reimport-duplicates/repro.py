"""D-1: importing the same CSV twice stores every night twice.

Runs against a throwaway database. Exit 1 while the defect is present, 0 once fixed.
Run from the repository root:  uv run python bugs/D-1-csv-reimport-duplicates/repro.py
"""

import sys
import tempfile
from pathlib import Path

from nightjar.diary import Diary, parse_csv

SAMPLE = Path(__file__).resolve().parents[2] / "data" / "sample_nights.csv"


def main() -> int:
    text = SAMPLE.read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as tmp:
        diary = Diary(Path(tmp) / "repro.db")
        diary.add_nights(parse_csv(text))
        after_first = len(diary.nights())
        diary.add_nights(parse_csv(text))
        after_second = len(diary.nights())

    if after_second != after_first:
        print(
            f"DEFECT: {after_first} nights after one import, "
            f"{after_second} after importing the same file again"
        )
        return 1
    print(f"OK: {after_second} nights after importing the same file twice")
    return 0


if __name__ == "__main__":
    sys.exit(main())
