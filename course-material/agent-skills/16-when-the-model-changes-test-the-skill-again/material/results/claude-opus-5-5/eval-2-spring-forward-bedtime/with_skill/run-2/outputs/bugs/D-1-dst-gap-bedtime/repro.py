"""D-1: a bedtime inside the spring-forward gap is silently shifted by an hour.

02:30 on 2026-03-08 does not exist in America/Toronto (clocks jump 02:00 -> 03:00).
The diary accepts it without a word and shows 03:30. Exit 1 while that happens;
exit 0 once the app either rejects the entry or keeps 02:30.
"""

import re
import sys
import tempfile
from datetime import UTC, datetime
from pathlib import Path

from fastapi.testclient import TestClient

from nightjar.coach import MockCoach
from nightjar.diary import Diary
from nightjar.web import create_app

with tempfile.TemporaryDirectory() as tmp:
    app = create_app(
        diary=Diary(Path(tmp) / "repro.db"),
        coach=MockCoach(),
        clock=lambda: datetime(2026, 3, 10, 12, 0, tzinfo=UTC),
        trace_path=Path(tmp) / "trace.jsonl",
    )
    client = TestClient(app)
    response = client.post(
        "/nights",
        data={
            "bedtime": "2026-03-08T02:30",
            "wake_time": "2026-03-08T09:00",
            "timezone": "America/Toronto",
        },
        follow_redirects=False,
    )
    if response.status_code != 303:
        print(f"OK: entry rejected (HTTP {response.status_code}), not silently shifted")
        sys.exit(0)
    page = client.get("/").text
    rows = re.findall(r'<tr data-testid="diary-row">(.*?)</tr>', page, re.S)
    cells = re.findall(r"<td>(.*?)</td>", rows[0], re.S) if rows else []
    shown = cells[1].strip() if len(cells) > 1 else "?"
    if shown == "02:30":
        print("OK: diary shows the entered bedtime 02:30")
        sys.exit(0)
    print(
        "BUG: entered bedtime 02:30 (does not exist in America/Toronto on 2026-03-08)"
        f" was accepted silently; diary shows {shown}"
    )
    sys.exit(1)
