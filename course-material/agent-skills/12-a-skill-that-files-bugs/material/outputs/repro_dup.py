import os
import tempfile
from datetime import UTC, datetime

from nightjar.diary import Diary, parse_csv
from nightjar.nudge import next_nudge

csv_text = "bedtime,wake_time,timezone,notes\n" + "".join(
    f"2026-03-{d:02d}T23:00:00-05:00,2026-03-{d + 1:02d}T07:00:00-05:00,America/Toronto,\n"
    for d in range(10, 14)
)
diary = Diary(os.path.join(tempfile.mkdtemp(), "t.db"))
for i in (1, 2):
    diary.add_nights(parse_csv(csv_text))
    print("after import", i, "nights:", len(diary.nights()))
print("nudge:", next_nudge(diary.user(), diary.nights(), datetime(2026, 3, 20, 12, tzinfo=UTC)))
