"""D-1: a bedtime typed in the skipped spring-forward hour is saved an hour later, silently.

Exit 1 while the defect is present: the form saves 02:30 on Sun 8 Mar 2026 in
America/Toronto with no error and the diary shows 03:30.
Exit 0 once the form either shows 02:30 or rejects the input with an error.
Runs against an empty, throwaway database.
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

TZ = "America/Toronto"
TYPED = "02:30"

with tempfile.TemporaryDirectory() as folder:
    diary = Diary(Path(folder) / "empty.db")
    client = TestClient(
        create_app(
            diary=diary,
            coach=MockCoach(),
            clock=lambda: datetime(2026, 3, 20, 12, 0, tzinfo=ZoneInfo(TZ)),
            trace_path=Path(folder) / "coach.jsonl",
        )
    )
    response = client.post(
        "/nights",
        data={
            "bedtime": "2026-03-08T02:30",
            "wake_time": "2026-03-08T09:00",
            "timezone": TZ,
            "notes": "",
        },
        follow_redirects=False,
    )

    if response.status_code == 400:
        print("FIXED: the form rejected the skipped time with an error (exit 0)")
        sys.exit(0)

    nights = diary.nights()
    if response.status_code != 303 or len(nights) != 1:
        print(f"UNEXPECTED: status {response.status_code}, {len(nights)} nights saved (exit 1)")
        sys.exit(1)

    shown = nights[0].local_bedtime.strftime("%H:%M")
    if shown == TYPED:
        print(f"FIXED: typed {TYPED}, diary shows {shown} (exit 0)")
        sys.exit(0)

    print(f"BUG PRESENT: typed {TYPED} on 2026-03-08 in {TZ}, saved with no error, diary shows {shown} (exit 1)")
    sys.exit(1)
