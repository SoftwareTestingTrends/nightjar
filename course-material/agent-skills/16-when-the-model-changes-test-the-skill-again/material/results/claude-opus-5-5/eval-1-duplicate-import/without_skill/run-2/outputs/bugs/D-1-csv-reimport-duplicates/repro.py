"""D-1: importing the same CSV twice stores every night twice.

Run from the repo root: uv run python bugs/D-1-csv-reimport-duplicates/repro.py
Exit 1 while the defect is present, 0 once fixed, 2 if the repro itself couldn't run.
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
    "2026-03-17T23:00:00-04:00,2026-03-18T07:00:00-04:00,America/Toronto,\n"
    "2026-03-18T23:15:00-04:00,2026-03-19T07:05:00-04:00,America/Toronto,\n"
).encode()
NOW = datetime(2026, 3, 20, 12, 0, tzinfo=ZoneInfo("America/Toronto"))


def import_csv(client: TestClient) -> None:
    client.post("/import", files={"file": ("nights.csv", CSV, "text/csv")})


with tempfile.TemporaryDirectory() as tmp:
    diary = Diary(Path(tmp) / "repro.db")
    app = create_app(
        diary=diary, coach=MockCoach(), clock=lambda: NOW, trace_path=Path(tmp) / "t.jsonl"
    )
    client = TestClient(app)

    import_csv(client)
    after_first = len(diary.nights())
    if after_first != 2:
        print(f"REPRO ERROR: first import stored {after_first} nights, expected 2")
        sys.exit(2)

    import_csv(client)
    after_second = len(diary.nights())

if after_second == after_first:
    print(f"FIXED: re-importing the same CSV left {after_second} nights")
    sys.exit(0)
print(f"BUG: re-importing the same 2-night CSV gave {after_second} nights (expected 2)")
sys.exit(1)
