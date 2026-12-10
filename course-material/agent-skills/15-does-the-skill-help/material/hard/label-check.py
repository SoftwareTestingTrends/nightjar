"""Check the sixth report's label on NightJar before any agent runs.

Run from a NightJar checkout: uv run python label-check.py
"""

from datetime import datetime, time
from zoneinfo import ZoneInfo

from nightjar.models import Night, User
from nightjar.nudge import next_nudge

tz = ZoneInfo("America/Toronto")
nights = [
    Night(datetime(2026, 11, d, 23, 0, tzinfo=tz), datetime(2026, 11, d + 1, 7, 0, tzinfo=tz), "America/Toronto")
    for d in range(1, 15)
]
now = datetime(2026, 11, 19, 10, 0, tzinfo=tz)
for q in [(time(21, 0), time(7, 0)), (None, None)]:
    u = User("sam", "America/Toronto", *q)
    print("quiet hours", q, "->", next_nudge(u, nights, now))
