"""D-1: importing the same CSV twice stores every night twice."""

import sys
import tempfile
from pathlib import Path

from fastapi.testclient import TestClient

from nightjar.coach import MockCoach
from nightjar.diary import Diary
from nightjar.web import create_app

CSV = (
    "bedtime,wake_time,timezone,notes\n"
    "2026-03-01T23:00:00-05:00,2026-03-02T07:00:00-05:00,America/Toronto,a\n"
    "2026-03-02T23:30:00-05:00,2026-03-03T07:00:00-05:00,America/Toronto,b\n"
)

with tempfile.TemporaryDirectory() as tmp:
    diary = Diary(Path(tmp) / "throwaway.db")
    app = create_app(diary=diary, coach=MockCoach(), trace_path=Path(tmp) / "t.jsonl")
    client = TestClient(app)
    for _ in range(2):
        client.post("/import", files={"file": ("n.csv", CSV, "text/csv")}, follow_redirects=False)
    stored = len(diary.nights())

print(f"2 distinct nights imported twice -> {stored} stored (expected 2)")
sys.exit(1 if stored != 2 else 0)
