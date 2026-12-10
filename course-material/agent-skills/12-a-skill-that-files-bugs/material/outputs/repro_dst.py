import re
import tempfile
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from fastapi.testclient import TestClient

from nightjar.coach import MockCoach
from nightjar.diary import Diary
from nightjar.web import create_app

d = Path(tempfile.mkdtemp())
app = create_app(
    diary=Diary(d / "t.db"),
    coach=MockCoach(),
    clock=lambda: datetime(2026, 3, 20, 12, tzinfo=ZoneInfo("America/Toronto")),
    trace_path=d / "c.jsonl",
)
c = TestClient(app)
r = c.post(
    "/nights",
    data={"bedtime": "2026-03-08T02:30", "wake_time": "2026-03-08T09:00",
          "timezone": "America/Toronto", "notes": ""},
    follow_redirects=False,
)
print("status", r.status_code)
t = c.get("/").text
text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t))
i = text.find("Slept")
print(text[max(0, i - 100): i + 300])
