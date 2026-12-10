"""D-1: a bedtime inside the spring-forward gap is silently saved as a different time.

02:30 on 2026-03-08 does not exist in America/Toronto (clocks jump 02:00 -> 03:00).
The app accepts it without a word and the diary shows 03:30.

Exit 1: the entry was accepted silently (303 redirect) and the diary shows a bedtime
        other than the one typed.
Exit 0: the app rejected the entry or told the user about the change (any non-303
        response), or the diary shows the time that was typed.
Uses an empty throwaway database; never touches nightjar.db.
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

TYPED = "02:30"

with tempfile.TemporaryDirectory() as tmp:
    app = create_app(
        Diary(Path(tmp) / "repro.db"),
        MockCoach(),
        clock=lambda: datetime(2026, 3, 9, 12, tzinfo=UTC),
        trace_path=Path(tmp) / "trace.jsonl",
    )
    client = TestClient(app)
    response = client.post(
        "/nights",
        data={
            "bedtime": f"2026-03-08T{TYPED}",
            "wake_time": "2026-03-08T09:00",
            "timezone": "America/Toronto",
        },
        follow_redirects=False,
    )
    if response.status_code != 303:
        print(f"OK: entry not silently accepted (HTTP {response.status_code})")
        sys.exit(0)

    row = re.search(r'data-testid="diary-row">\s*<td>[^<]*</td>\s*<td>([^<]*)</td>', client.get("/").text)
    shown = row.group(1) if row else "no row"
    if shown == TYPED:
        print(f"OK: diary shows the typed bedtime {TYPED}")
        sys.exit(0)
    print(f"DEFECT: typed bedtime {TYPED}, accepted silently, diary shows {shown}")
    sys.exit(1)
