"""D-1: quiet hours 21:00 to 00:00 are rejected as an invalid time.

Exits 1 while the defect is present, 0 once it is fixed.
Run from the repository root:
    uv run python bugs/D-1-quiet-hours-midnight-end/repro.py
"""

import sys
import tempfile
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from fastapi.testclient import TestClient

from nightjar.coach import MockCoach
from nightjar.diary import Diary
from nightjar.web import create_app

tmp = Path(tempfile.mkdtemp())  # throwaway database, never nightjar.db
client = TestClient(
    create_app(
        diary=Diary(tmp / "repro.db"),
        coach=MockCoach(),
        clock=lambda: datetime(2026, 3, 20, 12, 0, tzinfo=ZoneInfo("America/Toronto")),
        trace_path=tmp / "coach.jsonl",
    )
)
response = client.post(
    "/settings",
    data={"timezone": "America/Toronto", "quiet_start": "21:00", "quiet_end": "00:00"},
    follow_redirects=False,
)
user = Diary(tmp / "repro.db").user()
ok = response.status_code == 303 and user.quiet_end is not None and user.quiet_end.hour == 0
print(
    f"POST /settings 21:00-00:00 -> HTTP {response.status_code}; "
    f"saved quiet_end={user.quiet_end}; {'accepted' if ok else 'rejected'}"
)
sys.exit(0 if ok else 1)
