"""D-1 repro: a bedtime logged inside the spring-forward gap is shown an hour later.

America/Toronto skips 02:00-03:00 on 2026-03-08, so a bedtime of 02:30 never happened.
The web form path (local_input_to_aware -> Diary -> local_bedtime) stores it and shows 03:30.

Exit 1: the diary silently shows a different time from the one entered (defect present).
Exit 0: the entry is rejected with a clear error, or the shown time matches what was entered.

Runs against a throwaway database in a temp directory. Run from the repo root:
    uv run python bugs/D-1-dst-gap-bedtime/repro.py
"""

import sys
import tempfile
from pathlib import Path

from nightjar.diary import Diary, local_input_to_aware
from nightjar.models import Night

ENTERED = "2026-03-08T02:30"
ZONE = "America/Toronto"


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        diary = Diary(Path(tmp) / "repro.db")
        try:
            night = Night(
                bedtime=local_input_to_aware(ENTERED, ZONE),
                wake_time=local_input_to_aware("2026-03-08T08:00", ZONE),
                timezone=ZONE,
            )
            diary.add_night(night)
        except ValueError as error:
            print(f"OK: entry {ENTERED} {ZONE} rejected with an error: {error}")
            return 0

        shown = diary.nights()[0].local_bedtime
        shown_text = f"{shown:%H:%M}"
        if shown_text == ENTERED[-5:]:
            print(f"OK: entered {ENTERED[-5:]}, diary shows {shown_text}")
            return 0
        print(f"BUG: entered {ENTERED[-5:]} {ZONE} on 2026-03-08, diary shows {shown_text}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
