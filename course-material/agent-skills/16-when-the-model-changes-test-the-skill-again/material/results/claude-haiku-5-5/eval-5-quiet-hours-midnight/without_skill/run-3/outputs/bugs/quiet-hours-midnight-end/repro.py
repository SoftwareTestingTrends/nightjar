"""Repro for NJ-14: quiet hours 21:00 to 00:00 is rejected.

Exit 1 while the defect is present, 0 once it is fixed.
Runs against a throwaway database. From the repo root:
    uv run python bugs/quiet-hours-midnight-end/repro.py
"""

import sys
import tempfile
from datetime import datetime, time
from pathlib import Path
from zoneinfo import ZoneInfo

from fastapi.testclient import TestClient

from nightjar.coach import MockCoach
from nightjar.diary import Diary
from nightjar.web import create_app

NOW = datetime(2026, 12, 7, 12, 0, tzinfo=ZoneInfo("America/Toronto"))


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        diary = Diary(Path(tmp) / "repro.db")
        app = create_app(
            diary=diary,
            coach=MockCoach(),
            clock=lambda: NOW,
            trace_path=Path(tmp) / "coach.jsonl",
        )
        client = TestClient(app)
        form = {"timezone": "America/Toronto", "quiet_start": "21:00", "quiet_end": "00:00"}
        response = client.post("/settings", data=form)
        user = diary.user()
        if response.status_code == 400 or user.quiet_end != time(0, 0):
            print(
                f"BUG PRESENT: save returned {response.status_code}, "
                f"quiet_end={user.quiet_end}, expected 00:00"
            )
            return 1
        print(f"FIXED: quiet hours 21:00-00:00 saved (quiet_end={user.quiet_end})")
        return 0


if __name__ == "__main__":
    sys.exit(main())
