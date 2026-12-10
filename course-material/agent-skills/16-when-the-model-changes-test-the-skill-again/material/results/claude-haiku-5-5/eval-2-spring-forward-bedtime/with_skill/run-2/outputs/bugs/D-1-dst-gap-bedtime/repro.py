"""D-1 repro: a bedtime typed inside a daylight-saving gap is silently moved.

On 8 March 2026 Toronto clocks jump from 02:00 EST straight to 03:00 EDT, so
02:30 never happens that day. Exits 1 while the defect is present (the diary
stores a different time from the one typed, with no error). Exits 0 once the
app either rejects the input or shows the time as typed.
"""

import pathlib
import sys
import tempfile
from datetime import timedelta

from nightjar.diary import Diary, local_input_to_aware
from nightjar.models import Night

TZ = "America/Toronto"
TYPED = "2026-03-08T02:30"  # does not exist on the clock that day


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        diary = Diary(pathlib.Path(tmp) / "repro.db")  # throwaway database
        try:
            bedtime = local_input_to_aware(TYPED, TZ)
            wake_time = bedtime + timedelta(hours=8)
            diary.add_night(Night(bedtime=bedtime, wake_time=wake_time, timezone=TZ))
        except ValueError as error:
            print(f"FIXED: input rejected ({error})")
            return 0

        shown = diary.nights()[0].local_bedtime.strftime("%Y-%m-%d %H:%M")
        if shown == TYPED.replace("T", " "):
            print(f"FIXED: typed {TYPED} is shown as {shown}")
            return 0
        print(f"BUG: typed {TYPED}, diary shows {shown} with no warning")
        return 1


if __name__ == "__main__":
    sys.exit(main())
