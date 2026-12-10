"""Repro: importing the same CSV twice stores every night twice (tracker NJ-12).

Run from the repo root: uv run python bugs/csv-reimport-duplicates/repro.py
Exits 1 while the bug is present, 0 once it's fixed.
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
    "2026-03-01T22:55:00-05:00,2026-03-02T06:50:00-05:00,America/Toronto,\n"
    "2026-03-02T22:50:00-05:00,2026-03-03T06:45:00-05:00,America/Toronto,\n"
)

with tempfile.TemporaryDirectory() as tmp:
    diary = Diary(Path(tmp) / "diary.db")
    now = datetime(2026, 3, 10, 12, 0, tzinfo=UTC)
    app = create_app(diary, MockCoach(), clock=lambda: now, trace_path=Path(tmp) / "t.jsonl")
    client = TestClient(app)
    for _ in range(2):
        response = client.post(
            "/import",
            files={"file": ("nights.csv", CSV, "text/csv")},
            follow_redirects=False,
        )
        if response.status_code != 303:
            print(f"UNEXPECTED: /import returned {response.status_code}")
            sys.exit(2)
    count = len(diary.nights())

if count == 2:
    print("OK: importing a 2-night CSV twice left 2 nights")
    sys.exit(0)
print(f"BUG: importing a 2-night CSV twice left {count} nights (expected 2)")
sys.exit(1)
