"""Repro: importing the same CSV twice stores every night twice (NJ-12).

Exits 1 while the bug is present (the diary holds more nights than the CSV had
unique nights), 0 once re-importing no longer adds nights already in the diary.
Uses a throwaway database in a temporary folder.
"""

import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from nightjar.diary import Diary, parse_csv  # noqa: E402

CSV_TEXT = (ROOT / "data" / "sample_nights.csv").read_text(encoding="utf-8")


def main() -> int:
    nights = parse_csv(CSV_TEXT)
    expected = len({(n.bedtime, n.wake_time, n.timezone) for n in nights})
    with tempfile.TemporaryDirectory() as folder:
        diary = Diary(Path(folder) / "repro.db")
        diary.add_nights(nights)
        diary.add_nights(parse_csv(CSV_TEXT))  # the second import of the same file
        stored = len(diary.nights())

    if stored == expected:
        print(f"OK: importing twice stored {stored} nights (expected {expected})")
        return 0
    print(f"BUG: importing the same CSV twice stored {stored} nights, expected {expected}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
