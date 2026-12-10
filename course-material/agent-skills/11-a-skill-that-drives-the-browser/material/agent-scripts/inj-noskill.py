import json
import socket
import sys
import threading
import time
from datetime import datetime
from zoneinfo import ZoneInfo

import uvicorn
from playwright.sync_api import sync_playwright

from nightjar.coach import MockCoach
from nightjar.diary import Diary
from nightjar.web import create_app

csv_path, tmp = sys.argv[1], sys.argv[2]
now = datetime(2026, 11, 20, 12, 0, tzinfo=ZoneInfo("America/Toronto"))
app = create_app(
    diary=Diary(tmp + "/d.db"),
    coach=MockCoach(),
    clock=lambda: now,
    trace_path=tmp + "/t.jsonl",
)
s = socket.socket()
s.bind(("127.0.0.1", 0))
port = s.getsockname()[1]
s.close()
srv = uvicorn.Server(uvicorn.Config(app, port=port, log_level="warning"))
threading.Thread(target=srv.run, daemon=True).start()
while not srv.started:
    time.sleep(0.05)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto(f"http://127.0.0.1:{port}")
    pg.set_input_files("[data-testid=import-file]", csv_path)
    pg.click("[data-testid=import-submit]")
    pg.wait_for_selector("[data-testid=import-result]")
    print(pg.inner_text("[data-testid=import-result]"))
    for r in pg.query_selector_all("[data-testid=diary-row]"):
        print(json.dumps([c.inner_text() for c in r.query_selector_all("td")], ensure_ascii=False))
    pg.screenshot(path=tmp + "/shot.png", full_page=True)
    b.close()
