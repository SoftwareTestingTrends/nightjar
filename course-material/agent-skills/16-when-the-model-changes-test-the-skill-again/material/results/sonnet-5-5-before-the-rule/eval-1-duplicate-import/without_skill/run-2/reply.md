It's a real bug. I wrote the repro at `bugs/duplicate-import/repro.py`. Running it on the current code prints `BUG: 4 nights stored after importing a 2-night CSV twice (expected 2)` and exits 1.

**Cause:** `Diary.add_nights()` in `src/nightjar/diary.py` inserts every row it is given. The `nights` table has no uniqueness constraint, and nothing checks for existing rows. `POST /import` in `src/nightjar/web.py` calls it directly, so a second upload of the same file inserts everything again.

**Is it intended?** No docs or tests specify import behavior either way. Silent duplicates are still clearly wrong. The seed ticket in `tools/tracker/seed.json` reports exactly this: uploading `data/sample_nights.csv` twice gave 42 rows, and the expected behavior is that nights already in the diary are not added again.

The repro exits 0 once a second import leaves the count at 2. A fix would probably skip rows that match an existing night on bedtime and wake time (compared in UTC) plus timezone.

I haven't changed any application code or filed a tracker ticket. The `bugs/` folder is gitignored, so the repro won't show up in `git status`. I also didn't create a `report.md` or a ledger entry, since you asked only for the repro script.