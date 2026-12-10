"""D-1: a bedtime typed as 02:30 on 2026-03-08 (Toronto, a time that doesn't exist) is silently stored as 03:30."""

import sys
import tempfile
from pathlib import Path

from nightjar.diary import Diary, local_input_to_aware
from nightjar.models import Night

TZ = "America/Toronto"
TYPED = "2026-03-08T02:30"

with tempfile.TemporaryDirectory() as tmp:
    diary = Diary(Path(tmp) / "repro.db")
    try:
        night = Night(
            bedtime=local_input_to_aware(TYPED, TZ),
            wake_time=local_input_to_aware("2026-03-08T09:30", TZ),
            timezone=TZ,
        )
        diary.add_night(night)
    except ValueError as error:  # rejecting the impossible time with a message is a valid fix
        print(f"FIXED: input rejected: {error}")
        sys.exit(0)
    shown = diary.nights()[0].local_bedtime.strftime("%Y-%m-%dT%H:%M")

if shown == TYPED:
    print(f"FIXED: typed {TYPED}, diary shows {shown}")
    sys.exit(0)
print(f"BUG: typed {TYPED} ({TZ}), accepted without error, diary shows {shown}")
sys.exit(1)
