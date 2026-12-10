"""D-1: a bedtime typed as 02:30 on 2026-03-08 in America/Toronto (a time that does
not exist: clocks jump 02:00 -> 03:00) is silently stored and shown as 03:30.

Exits 1 while the diary accepts it and shows a different time than typed;
exits 0 once the input is rejected (or shown as typed).
"""

import sys
import tempfile
from pathlib import Path

from fastapi.testclient import TestClient

from nightjar.diary import Diary
from nightjar.web import create_app

with tempfile.TemporaryDirectory() as tmp:
    diary = Diary(Path(tmp) / "repro.db")
    client = TestClient(create_app(diary=diary))
    response = client.post(
        "/nights",
        data={
            "bedtime": "2026-03-08T02:30",
            "wake_time": "2026-03-08T09:30",
            "timezone": "America/Toronto",
        },
        follow_redirects=False,
    )
    nights = diary.nights()
    shown = nights[0].local_bedtime.strftime("%H:%M") if nights else None

if response.status_code >= 400 or not nights:
    print(f"OK: input rejected (HTTP {response.status_code})")
    sys.exit(0)
if shown == "02:30":
    print("OK: shown as typed (02:30)")
    sys.exit(0)
print(f"BUG: typed 02:30 on 2026-03-08 (HTTP {response.status_code}), diary shows {shown}")
sys.exit(1)
