"""D-1: a bedtime typed as 02:30 on 2026-03-08 (America/Toronto, a time that does
not exist: clocks jump 02:00 -> 03:00) is silently saved and shown as 03:30.

Exit 1 while the diary silently changes the time; exit 0 once the input is rejected
(HTTP 400 with a message) or the diary shows what the user typed.
Run from the repo root: uv run python bugs/D-1-dst-gap-bedtime-shifted/repro.py
"""

import sys
import tempfile
from pathlib import Path

from fastapi.testclient import TestClient

from nightjar.diary import Diary
from nightjar.web import create_app

with tempfile.TemporaryDirectory() as tmp:
    diary = Diary(Path(tmp) / "repro.db")
    client = TestClient(create_app(diary=diary), follow_redirects=False)
    response = client.post(
        "/nights",
        data={
            "bedtime": "2026-03-08T02:30",
            "wake_time": "2026-03-08T09:00",
            "timezone": "America/Toronto",
        },
    )
    nights = diary.nights()
    if response.status_code >= 400 and not nights:
        print(f"OK: input rejected with HTTP {response.status_code}")
        sys.exit(0)
    shown = nights[0].local_bedtime.strftime("%H:%M")
    if shown == "02:30":
        print("OK: diary shows 02:30 as typed")
        sys.exit(0)
    print(f"BUG: typed 02:30, accepted (HTTP {response.status_code}), diary shows {shown}")
    sys.exit(1)
