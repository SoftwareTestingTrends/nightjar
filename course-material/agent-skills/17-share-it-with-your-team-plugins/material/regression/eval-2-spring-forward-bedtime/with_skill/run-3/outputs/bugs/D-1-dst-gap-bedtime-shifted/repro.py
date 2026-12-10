"""D-1: a bedtime typed as 02:30 on 2026-03-08 in America/Toronto (a time that does
not exist: clocks jump 02:00 -> 03:00) is silently stored and shown as 03:30.

Exit 1 while the diary silently changes the time; exit 0 once it either rejects the
input with a ValueError or shows back what the user typed.
"""

import sys
import tempfile
from pathlib import Path

from nightjar.diary import Diary, local_input_to_aware
from nightjar.models import Night

ZONE = "America/Toronto"

with tempfile.TemporaryDirectory() as tmp:
    diary = Diary(Path(tmp) / "repro.db")
    try:
        night = Night(
            bedtime=local_input_to_aware("2026-03-08T02:30", ZONE),
            wake_time=local_input_to_aware("2026-03-08T09:30", ZONE),
            timezone=ZONE,
        )
        diary.add_night(night)
    except ValueError as error:
        print(f"OK: nonexistent time rejected ({error})")
        sys.exit(0)
    shown = diary.nights()[0].local_bedtime.strftime("%H:%M")

if shown == "02:30":
    print("OK: diary shows 02:30 as typed")
    sys.exit(0)
print(f"BUG: logged 02:30 (nonexistent in {ZONE} on 2026-03-08), diary shows {shown}, no warning")
sys.exit(1)
