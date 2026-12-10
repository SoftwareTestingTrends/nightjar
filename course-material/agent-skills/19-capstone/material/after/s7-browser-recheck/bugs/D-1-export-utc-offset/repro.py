"""D-1: export writes UTC offsets instead of the night's own offset (S-117 AC3)."""

import csv
import io
import os
import sys
import tempfile
from datetime import datetime
from zoneinfo import ZoneInfo

from nightjar.diary import Diary
from nightjar.models import Night

tz = ZoneInfo("America/Toronto")
with tempfile.TemporaryDirectory() as d:
    diary = Diary(os.path.join(d, "t.db"))
    diary.add_night(
        Night(
            datetime(2026, 3, 1, 0, 25, tzinfo=tz),
            datetime(2026, 3, 1, 7, 30, tzinfo=tz),
            "America/Toronto",
        )
    )
    row = list(csv.DictReader(io.StringIO(diary.export_csv())))[0]
expected = "2026-03-01T00:25:00-05:00"
print(f"bedtime exported as {row['bedtime']}, expected {expected}")
sys.exit(0 if row["bedtime"] == expected else 1)
