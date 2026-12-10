import tempfile
from pathlib import Path

from fastapi.testclient import TestClient

from nightjar.diary import Diary
from nightjar.web import create_app

d = Path(tempfile.mkdtemp())
db = Diary(d / "t.db")
c = TestClient(create_app(db, trace_path=d / "t.jsonl"))
data = Path("data/sample_nights.csv").read_bytes()
for _ in range(2):
    r = c.post("/import", files={"file": ("n.csv", data, "text/csv")}, follow_redirects=False)
    print(r.status_code, r.headers.get("location"), len(db.nights()))
