"""D-1: importing the same CSV twice stores every night twice.

Exits 1 while the defect is present, 0 once it's fixed.
Run from the repo root: uv run python bugs/D-1-double-import/repro.py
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

CSV = (
    "bedtime,wake_time,timezone,notes\n"
    "2026-03-01T23:30:00-05:00,2026-03-02T07:30:00-05:00,America/Toronto,\n"
    "2026-03-02T23:45:00-05:00,2026-03-03T07:15:00-05:00,America/Toronto,\n"
)

with tempfile.TemporaryDirectory() as tmp:
    diary = Diary(Path(tmp) / "repro.db")
    client = TestClient(
        create_app(
            diary=diary,
            coach=MockCoach(),
            clock=lambda: datetime(2026, 3, 20, 12, 0, tzinfo=ZoneInfo("America/Toronto")),
            trace_path=Path(tmp) / "coach.jsonl",
        )
    )
    for _ in range(2):
        client.post("/import", files={"file": ("nights.csv", CSV.encode(), "text/csv")})
    stored = len(diary.nights())

if stored != 2:
    print(f"BUG: imported the same 2-night CSV twice, diary now holds {stored} nights")
    sys.exit(1)
print("OK: imported the same 2-night CSV twice, diary holds 2 nights")
sys.exit(0)
