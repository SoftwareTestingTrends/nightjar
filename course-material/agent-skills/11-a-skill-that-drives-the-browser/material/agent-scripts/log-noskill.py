import socket, sys, threading, time, tempfile
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import uvicorn
from playwright.sync_api import sync_playwright, expect

from nightjar.diary import Diary
from nightjar.web import create_app

tmp = Path(tempfile.mkdtemp())
app = create_app(diary=Diary(tmp / "check.db"), trace_path=tmp / "coach.jsonl")
with socket.socket() as s:
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
server = uvicorn.Server(uvicorn.Config(app, port=port, log_level="warning"))
threading.Thread(target=server.run, daemon=True).start()
while not server.started:
    time.sleep(0.05)

today = datetime.now(ZoneInfo("America/Toronto")).date()
yesterday = today - timedelta(days=1)
with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page()
    page.goto(f"http://127.0.0.1:{port}")
    print("before:", page.get_by_test_id("nudge-cold-start").inner_text())
    page.get_by_test_id("bedtime-input").fill(f"{yesterday}T23:00")
    page.get_by_test_id("wake-input").fill(f"{today}T06:30")
    page.get_by_test_id("timezone-input").fill("America/Toronto")
    page.get_by_test_id("notes-input").fill("Slept well, woke once")
    page.get_by_test_id("add-night-submit").click()
    page.wait_for_load_state()
    rows = page.get_by_test_id("diary-row")
    expect(rows).to_have_count(1)
    print("row:", rows.first.inner_text().replace("\t", " | "))
    print("banner:", page.get_by_test_id("nudge-cold-start").inner_text())
    print("error present:", page.get_by_test_id("error-message").count())
    page.screenshot(path="/tmp/nj-check/after.png", full_page=True)
    b.close()
server.should_exit = True
