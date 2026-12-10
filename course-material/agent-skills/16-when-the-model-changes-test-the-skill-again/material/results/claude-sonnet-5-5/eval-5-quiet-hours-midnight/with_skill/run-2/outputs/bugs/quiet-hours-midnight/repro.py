"""Repro: saving quiet hours 21:00-00:00 via /settings is rejected."""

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
    now = datetime(2026, 3, 20, 12, 0, tzinfo=ZoneInfo("America/Toronto"))
    app = create_app(
        diary=Diary(Path(tmp) / "t.db"),
        coach=MockCoach(),
        clock=lambda: now,
        trace_path=Path(tmp) / "coach.jsonl",
    )
    r = TestClient(app).post(
        "/settings",
        data={"timezone": "America/Toronto", "quiet_start": "21:00", "quiet_end": "00:00"},
        follow_redirects=False,
    )
    ok = r.status_code == 303
    print(f"POST /settings 21:00-00:00 -> {r.status_code}" + ("" if ok else " (rejected)"))
    sys.exit(0 if ok else 1)
