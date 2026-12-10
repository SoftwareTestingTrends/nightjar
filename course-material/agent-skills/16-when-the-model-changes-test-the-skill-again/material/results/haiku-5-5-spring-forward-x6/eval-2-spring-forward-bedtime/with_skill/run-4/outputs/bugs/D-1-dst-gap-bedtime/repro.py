"""D-1 repro: a bedtime logged as 02:30 on 8 March 2026 in America/Toronto shows as 03:30.

02:30 does not exist that night: clocks jump 02:00 -> 03:00. Exits 1 while the diary
shows a different time from the one logged. Exits 0 once the logged time is kept,
or the entry is refused. Uses a throwaway database.
"""

import os
import sys
import tempfile

from nightjar.diary import Diary, local_input_to_aware
from nightjar.models import Night

ZONE = "America/Toronto"


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        diary = Diary(os.path.join(tmp, "throwaway.db"))
        try:
            bedtime = local_input_to_aware("2026-03-08T02:30", ZONE)
            wake_time = local_input_to_aware("2026-03-08T09:00", ZONE)
            diary.add_night(Night(bedtime=bedtime, wake_time=wake_time, timezone=ZONE))
        except ValueError as error:
            print(f"fixed: entry refused ({error})")
            return 0
        shown = diary.nights()[0].local_bedtime.strftime("%H:%M")

    if shown == "02:30":
        print("fixed: logged 02:30, diary shows 02:30")
        return 0
    print(f"defect present: logged 02:30 on 2026-03-08 in {ZONE}, diary shows {shown}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
