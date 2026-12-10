import sys, os
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from playwright.sync_api import sync_playwright

url = sys.argv[1]
out = "evidence/log-a-night"
os.makedirs(out, exist_ok=True)
today = datetime.now(ZoneInfo("America/Toronto")).date()
yest = today - timedelta(days=1)


def shot(page, n):
    page.screenshot(path=f"{out}/{n}.png", full_page=True)


with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page()
    page.goto(url)
    print("1 banner:", page.get_by_test_id("nudge-cold-start").inner_text())
    print("1 diary:", page.get_by_test_id("diary-table").inner_text().replace("\n", " | "))
    shot(page, "01-home-empty")
    page.get_by_test_id("bedtime-input").fill(f"{yest}T23:00")
    page.get_by_test_id("wake-input").fill(f"{today}T06:30")
    page.get_by_test_id("timezone-input").fill("America/Toronto")
    page.get_by_test_id("notes-input").fill("Slept well, woke once")
    shot(page, "02-form-filled")
    page.get_by_test_id("add-night-submit").click()
    page.wait_for_load_state()
    shot(page, "03-after-submit")
    if page.get_by_test_id("error-message").count():
        print("error:", page.get_by_test_id("error-message").inner_text())
    rows = page.get_by_test_id("diary-row")
    print("rows:", rows.count())
    for i in range(rows.count()):
        print("row:", rows.nth(i).inner_text().replace("\t", " | "))
    cold = page.get_by_test_id("nudge-cold-start")
    print("banner:", cold.inner_text() if cold.count() else "none")
    b.close()
