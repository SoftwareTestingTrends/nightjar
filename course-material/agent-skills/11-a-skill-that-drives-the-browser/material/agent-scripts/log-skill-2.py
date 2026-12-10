import sys, os, datetime as dt
from zoneinfo import ZoneInfo
from playwright.sync_api import sync_playwright
url = sys.argv[1]
d = "evidence/log-night"; os.makedirs(d, exist_ok=True)
today = dt.datetime.now(ZoneInfo("America/Toronto")).date()
y = today - dt.timedelta(days=1)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(url)
    pg.screenshot(path=f"{d}/01-home.png", full_page=True)
    print("BANNER0:", pg.get_by_test_id("nudge-panel").inner_text())
    pg.get_by_test_id("bedtime-input").fill(f"{y}T23:00")
    pg.get_by_test_id("wake-input").fill(f"{today}T06:30")
    pg.get_by_test_id("timezone-input").fill("America/Toronto")
    pg.get_by_test_id("notes-input").fill("Slept well, woke once")
    pg.screenshot(path=f"{d}/02-filled.png", full_page=True)
    pg.get_by_test_id("add-night-submit").click(); pg.wait_for_load_state()
    pg.screenshot(path=f"{d}/03-after.png", full_page=True)
    print("ERROR:", pg.get_by_test_id("error-message").all_inner_texts())
    print("ROWS:", pg.get_by_test_id("diary-row").all_inner_texts())
    print("BANNER:", pg.get_by_test_id("nudge-panel").inner_text())
    b.close()
