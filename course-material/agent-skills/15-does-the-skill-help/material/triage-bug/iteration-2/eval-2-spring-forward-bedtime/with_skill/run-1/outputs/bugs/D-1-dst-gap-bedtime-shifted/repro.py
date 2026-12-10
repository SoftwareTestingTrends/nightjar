"""D-1: a bedtime logged at 02:30 on 2026-03-08 in America/Toronto is shown as 03:30.

02:30 doesn't exist that night (clocks jump 02:00 -> 03:00). The app accepts it
silently and shows a different time. Exit 1 while the user's input is silently
changed; exit 0 once it's either rejected with an error or shown as entered.
"""

import sys
import tempfile
from pathlib import Path

from nightjar.diary import Diary, local_input_to_aware
from nightjar.models import Night

ZONE = "America/Toronto"
ENTERED = "02:30"

with tempfile.TemporaryDirectory() as tmp:
    diary = Diary(Path(tmp) / "repro.db")
    try:
        diary.add_night(
            Night(
                bedtime=local_input_to_aware("2026-03-08T02:30", ZONE),
                wake_time=local_input_to_aware("2026-03-08T09:30", ZONE),
                timezone=ZONE,
            )
        )
    except ValueError as error:
        print(f"OK: nonexistent time rejected with an error: {error}")
        sys.exit(0)
    shown = diary.nights()[0].local_bedtime.strftime("%H:%M")

if shown == ENTERED:
    print(f"OK: diary shows {shown}, as entered")
    sys.exit(0)
print(f"BUG: entered {ENTERED} ({ZONE}, 2026-03-08), diary shows {shown} with no warning")
sys.exit(1)
