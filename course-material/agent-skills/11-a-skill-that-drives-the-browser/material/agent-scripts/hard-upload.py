import sys, os
from playwright.sync_api import sync_playwright
url, csv = sys.argv[1], sys.argv[2]
out = "evidence/csv-import"; os.makedirs(out, exist_ok=True)
exp = [
 ["Sun 15 Nov","23:05","06:40","7h 35m","America/Toronto","Slept well, woke once"],
 ["Mon 16 Nov","23:40","07:10","7h 30m","America/Toronto",'Felt "rested" today'],
 ["Tue 17 Nov","22:50","06:20","7h 30m","America/Toronto",None],
 ["Wed 18 Nov","00:25","08:00","7h 35m","America/Toronto","Très bien 😴"],
]
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(url)
    pg.screenshot(path=f"{out}/01-home.png", full_page=True)
    print("1 empty diary:", pg.locator("[data-testid=diary-table] tbody").inner_text().strip())
    pg.set_input_files("[data-testid=import-file]", csv)
    pg.screenshot(path=f"{out}/02-file-chosen.png", full_page=True)
    pg.click("[data-testid=import-submit]"); pg.wait_for_load_state()
    pg.screenshot(path=f"{out}/03-after-import.png", full_page=True)
    print("3 notice:", pg.locator("[data-testid=import-result],[data-testid=error-message]").all_inner_texts())
    rows = [[c.strip() for c in r.locator("td").all_inner_texts()] for r in pg.locator("[data-testid=diary-row]").all()]
    for r in rows: print("ROW", r)
    print("row count", len(rows))
    for e in exp:
        m = [r for r in rows if r[0]==e[0]]
        if not m: print("FAIL missing", e[0]); continue
        r = m[0]
        for i,(a,x) in enumerate(zip(r,e)):
            if x is None: print("  note (not compared):", e[0], repr(a)); continue
            print("PASS" if a==x else "FAIL", e[0], i, repr(a), "expected", repr(x))
    b.close()
