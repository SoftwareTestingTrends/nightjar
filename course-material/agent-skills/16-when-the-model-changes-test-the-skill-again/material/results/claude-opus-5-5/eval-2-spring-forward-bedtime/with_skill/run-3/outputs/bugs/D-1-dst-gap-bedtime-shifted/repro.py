"""D-1: a bedtime inside the spring-forward gap is silently saved as a different time.

Logs 2026-03-08 02:30 in America/Toronto (a wall time DST skips) through the real
form endpoint, against a throwaway database. Exits 1 if the night is accepted and
the diary shows a bedtime other than the 02:30 that was entered; exits 0 otherwise
(e.g. the entry is rejected with a 4xx).
"""

import sys
import tempfile
from pathlib import Path

from fastapi.testclient import TestClient

from nightjar.coach import MockCoach
from nightjar.diary import Diary
from nightjar.web import create_app

with tempfile.TemporaryDirectory() as tmp:
    diary = Diary(Path(tmp) / "repro.db")
    client = TestClient(create_app(diary=diary, coach=MockCoach(), trace_path=Path(tmp) / "t.jsonl"))
    response = client.post(
        "/nights",
        data={
            "bedtime": "2026-03-08T02:30",
            "wake_time": "2026-03-08T09:00",
            "timezone": "America/Toronto",
        },
        follow_redirects=False,
    )
    nights = diary.nights()

if not nights:
    print(f"OK: entry not saved (HTTP {response.status_code}); no silent shift")
    sys.exit(0)

shown = nights[0].local_bedtime.strftime("%H:%M")
if shown != "02:30":
    print(f"DEFECT: entered 02:30, accepted (HTTP {response.status_code}), diary shows {shown}")
    sys.exit(1)

print(f"OK: diary shows {shown}, as entered")
sys.exit(0)
