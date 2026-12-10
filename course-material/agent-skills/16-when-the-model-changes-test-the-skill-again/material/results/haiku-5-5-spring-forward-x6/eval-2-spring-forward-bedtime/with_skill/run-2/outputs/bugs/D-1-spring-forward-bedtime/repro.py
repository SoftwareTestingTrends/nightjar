"""D-1: a bedtime typed as 02:30 on 8 Mar 2026 in America/Toronto is shown as 03:30.

Clocks jump 02:00 -> 03:00 that night, so 02:30 never exists on the wall clock.
Exit 1: the diary silently shows a different time from the one entered.
Exit 0: the entry is shown as typed, or refused.
Runs against a throwaway database in a temporary directory.
"""

import tempfile
from pathlib import Path

from nightjar.diary import Diary, local_input_to_aware
from nightjar.models import Night, User

ZONE = "America/Toronto"
ENTERED = "02:30"


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        diary = Diary(str(Path(tmp) / "repro.db"))
        diary.save_user(User(name="Repro", timezone=ZONE))
        try:
            diary.add_night(
                Night(
                    bedtime=local_input_to_aware("2026-03-08T02:30", ZONE),
                    wake_time=local_input_to_aware("2026-03-08T09:00", ZONE),
                    timezone=ZONE,
                )
            )
        except ValueError as error:
            print(f"fixed: entry refused ({error})")
            return 0
        shown = diary.nights()[0].local_bedtime.strftime("%H:%M")

    if shown == ENTERED:
        print(f"fixed: {ENTERED} shown as entered")
        return 0
    print(f"present: entered {ENTERED} on 2026-03-08 in {ZONE}, diary shows {shown}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
