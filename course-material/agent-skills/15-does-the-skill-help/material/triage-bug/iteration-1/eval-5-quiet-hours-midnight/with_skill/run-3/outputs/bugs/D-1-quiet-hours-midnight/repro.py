"""D-1: quiet hours 21:00-00:00 are rejected by Settings. Exit 1 while present, 0 once fixed."""

import sys
import tempfile
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from fastapi.testclient import TestClient

from nightjar.coach import MockCoach
from nightjar.diary import Diary
from nightjar.web import create_app

with tempfile.TemporaryDirectory() as tmp:
    app = create_app(
        diary=Diary(Path(tmp) / "repro.db"),
        coach=MockCoach(),
        clock=lambda: datetime(2026, 3, 20, 12, 0, tzinfo=ZoneInfo("America/Toronto")),
        trace_path=Path(tmp) / "coach.jsonl",
    )
    client = TestClient(app)
    resp = client.post(
        "/settings",
        data={"timezone": "America/Toronto", "quiet_start": "21:00", "quiet_end": "00:00"},
        follow_redirects=False,
    )
    if resp.status_code == 303:
        print("OK: 21:00-00:00 accepted (303)")
        sys.exit(0)
    print(f"BUG: 21:00-00:00 rejected, status {resp.status_code}")
    sys.exit(1)
