"""D-1: importing the same CSV twice stores every night twice.

Run from the repo root: uv run python bugs/D-1-double-import/repro.py
Exit 1 while the defect is present, 0 once it's fixed.
"""

import sys
import tempfile
from datetime import UTC, datetime
from pathlib import Path

from fastapi.testclient import TestClient

from nightjar.coach import MockCoach
from nightjar.diary import Diary
from nightjar.web import create_app

CSV = (
    "bedtime,wake_time,timezone,notes\n"
    "2026-03-18T23:00:00-04:00,2026-03-19T07:00:00-04:00,America/Toronto,\n"
    "2026-03-19T23:15:00-04:00,2026-03-20T07:10:00-04:00,America/Toronto,\n"
)

with tempfile.TemporaryDirectory() as tmp:
    diary = Diary(Path(tmp) / "repro.db")
    client = TestClient(
        create_app(
            diary=diary,
            coach=MockCoach(),
            clock=lambda: datetime(2026, 3, 20, 16, 0, tzinfo=UTC),
            trace_path=Path(tmp) / "coach.jsonl",
        )
    )
    for _ in range(2):
        response = client.post("/import", files={"file": ("n.csv", CSV, "text/csv")})
        assert response.status_code == 200, response.status_code
    stored = len(diary.nights())

if stored == 2:
    print("OK: 2-night CSV imported twice -> 2 nights stored")
    sys.exit(0)
print(f"BUG: 2-night CSV imported twice -> {stored} nights stored (expected 2)")
sys.exit(1)
