"""Repro: Settings rejects quiet hours 21:00 to 00:00. Exit 1 = bug present, 0 = fixed."""

import sys
import tempfile
from datetime import UTC, datetime
from pathlib import Path

from fastapi.testclient import TestClient

from nightjar.coach import MockCoach
from nightjar.diary import Diary
from nightjar.web import create_app

with tempfile.TemporaryDirectory() as tmp:
    diary = Diary(Path(tmp) / "throwaway.db")
    app = create_app(
        diary=diary,
        coach=MockCoach(),
        clock=lambda: datetime.now(UTC),
        trace_path=Path(tmp) / "coach.jsonl",
    )
    response = TestClient(app).post(
        "/settings",
        data={"timezone": "America/Toronto", "quiet_start": "21:00", "quiet_end": "00:00"},
        follow_redirects=False,
    )
    saved = diary.user()
    ok = response.status_code == 303 and saved.quiet_end is not None
    print(
        f"POST /settings 21:00-00:00 -> HTTP {response.status_code}; "
        f"saved quiet_end={saved.quiet_end}"
    )
    sys.exit(0 if ok else 1)
