"""Importing the same CSV twice stores every night twice. Exit 1 = bug present, 0 = fixed."""

import sys
import tempfile
from pathlib import Path

from fastapi.testclient import TestClient

from nightjar.coach import MockCoach
from nightjar.diary import Diary
from nightjar.web import create_app

CSV = (
    "bedtime,wake_time,timezone,notes\n"
    "2026-11-17T22:50:00-05:00,2026-11-18T06:20:00-05:00,America/Toronto,\n"
    "2026-11-18T23:10:00-05:00,2026-11-19T06:45:00-05:00,America/Toronto,\n"
)
EXPECTED = 2

with tempfile.TemporaryDirectory() as tmp:
    diary = Diary(Path(tmp) / "repro.db")
    app = create_app(diary=diary, coach=MockCoach(), trace_path=Path(tmp) / "trace.jsonl")
    client = TestClient(app)
    for _ in range(2):
        response = client.post(
            "/import", files={"file": ("n.csv", CSV, "text/csv")}, follow_redirects=False
        )
        assert response.status_code == 303, response.status_code
    stored = len(diary.nights())

print(f"imported a 2-night CSV twice; {stored} nights stored (expected {EXPECTED})")
sys.exit(1 if stored != EXPECTED else 0)
