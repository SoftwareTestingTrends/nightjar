"""D-2: export lists nights newest first instead of oldest first (S-117 AC4)."""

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
    for day in (1, 2, 3):
        diary.add_night(
            Night(
                datetime(2026, 3, day, 23, 0, tzinfo=tz),
                datetime(2026, 3, day + 1, 7, 0, tzinfo=tz),
                "America/Toronto",
            )
        )
    rows = list(csv.DictReader(io.StringIO(diary.export_csv())))
order = [r["bedtime"][:10] for r in rows]
print(f"export order: {order}")
sys.exit(0 if order == sorted(order) else 1)
