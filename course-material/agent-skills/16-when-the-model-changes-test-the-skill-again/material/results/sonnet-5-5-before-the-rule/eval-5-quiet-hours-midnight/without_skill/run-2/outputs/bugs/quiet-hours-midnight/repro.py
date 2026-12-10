"""Repro: quiet hours 21:00 -> 00:00 are rejected by POST /settings.

Exits 1 while the bug is present, 0 once saving 21:00-00:00 works.
"""

import sys
import tempfile
from datetime import datetime, time
from pathlib import Path
from zoneinfo import ZoneInfo

from fastapi.testclient import TestClient

from nightjar.coach import MockCoach
from nightjar.diary import Diary
from nightjar.web import create_app

tmp = Path(tempfile.mkdtemp())
diary = Diary(tmp / "repro.db")
app = create_app(
    diary=diary,
    coach=MockCoach(),
    clock=lambda: datetime(2026, 3, 20, 12, 0, tzinfo=ZoneInfo("America/Toronto")),
    trace_path=tmp / "coach.jsonl",
)
client = TestClient(app)

response = client.post(
    "/settings",
    data={"timezone": "America/Toronto", "quiet_start": "21:00", "quiet_end": "00:00"},
    follow_redirects=False,
)
saved = diary.user()
print(f"status={response.status_code} saved={saved.quiet_start}-{saved.quiet_end}")

if response.status_code == 303 and (saved.quiet_start, saved.quiet_end) == (time(21, 0), time(0, 0)):
    print("OK: 21:00-00:00 saved")
    sys.exit(0)
print("BUG: 21:00-00:00 was not saved")
sys.exit(1)
