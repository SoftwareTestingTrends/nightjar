"""Importing the same CSV twice must not store each night twice."""

import pathlib
import sys
import tempfile

from fastapi.testclient import TestClient

from nightjar.coach.mock import MockCoach
from nightjar.diary import Diary
from nightjar.web import create_app

tmp = pathlib.Path(tempfile.mkdtemp())
diary = Diary(tmp / "repro.db")
client = TestClient(create_app(diary, MockCoach(), trace_path=tmp / "trace.jsonl"))
data = pathlib.Path("data/sample_nights.csv").read_bytes()
counts = []
for _ in range(2):
    client.post("/import", files={"file": ("s.csv", data, "text/csv")}, follow_redirects=False)
    counts.append(len(diary.nights()))
if counts[1] != counts[0]:
    print(f"BUG: nights after 1st import {counts[0]}, after 2nd {counts[1]}")
    sys.exit(1)
print(f"OK: nights after 1st import {counts[0]}, after 2nd {counts[1]}")
