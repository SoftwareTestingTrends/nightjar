"""D-1: a bedtime typed inside the spring-forward gap is saved as a different time.

On 2026-03-08 in America/Toronto the clocks jump from 02:00 to 03:00, so 02:30
never happens. Logging a bedtime of 02:30 stores 07:30 UTC, and the diary then
shows 03:30.

Exit 1: the defect is present (typed 02:30, saved and shown as 03:30).
Exit 0: the defect is fixed (the entry is kept as 02:30, or refused with an error).

Run from the repository root:
    uv run python bugs/D-1-dst-gap-bedtime/repro.py
"""

import sys
import tempfile
from pathlib import Path

from nightjar.diary import Diary, local_input_to_aware
from nightjar.models import Night

ZONE = "America/Toronto"
TYPED = "2026-03-08T02:30"  # 02:30 local on spring-forward day: does not exist
WAKE = "2026-03-08T08:00"


def main() -> int:
    with tempfile.TemporaryDirectory() as folder:
        diary = Diary(Path(folder) / "throwaway.db")
        try:
            bedtime = local_input_to_aware(TYPED, ZONE)
            wake_time = local_input_to_aware(WAKE, ZONE)
            diary.add_night(Night(bedtime=bedtime, wake_time=wake_time, timezone=ZONE))
        except ValueError as error:
            print(f"PASS: entry refused with an error: {error}")
            return 0

        shown = diary.nights()[0].local_bedtime.strftime("%H:%M")
        if shown == TYPED[-5:]:
            print(f"PASS: typed {TYPED[-5:]}, shown {shown}")
            return 0
        print(f"FAIL: typed {TYPED[-5:]}, shown {shown}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
