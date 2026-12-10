"""Setting quiet hours 21:00 to 00:00 should be accepted. Exit 1 = bug present, 0 = fixed."""

import sys
import tempfile
from pathlib import Path

from fastapi.testclient import TestClient

from nightjar.coach import MockCoach
from nightjar.diary import Diary
from nightjar.web import create_app

with tempfile.TemporaryDirectory() as tmp:
    diary = Diary(Path(tmp) / "repro.db")
    app = create_app(diary=diary, coach=MockCoach(), trace_path=Path(tmp) / "t.jsonl")
    client = TestClient(app)
    resp = client.post(
        "/settings",
        data={"timezone": "America/Toronto", "quiet_start": "21:00", "quiet_end": "00:00"},
        follow_redirects=False,
    )
    user = diary.user()
    saved = (str(user.quiet_start), str(user.quiet_end))
    ok = resp.status_code == 303 and saved == ("21:00:00", "00:00:00")
    print(f"POST /settings 21:00-00:00 -> {resp.status_code}, saved {saved}")
    sys.exit(0 if ok else 1)
