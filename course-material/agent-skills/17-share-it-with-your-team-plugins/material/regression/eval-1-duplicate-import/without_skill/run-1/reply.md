It's a real bug, and I've written a repro for it. I didn't fix it.

**Cause:** `Diary.add_nights` (`src/nightjar/diary.py`) inserts every parsed row, and the `nights` table has no uniqueness rule. Nothing checks for an existing night. `POST /import` in `web.py` calls `add_nights` directly, so uploading the same file twice doubles the diary.

**Why it matters:** the doubled rows skew `usual_bedtime`, which is a median over the last 14 nights. Two copies of each night shrink the window to about 7 distinct nights, and the nudge is computed from that.

**Caveat:** no requirement or doc says what re-importing should do, so "skip nights that already exist" is my inference rather than a written rule. I think it's the clear expectation for a diary import. If you'd rather allow duplicates, the repro isn't valid.

**Repro:** `bugs/duplicate-import/repro.py` imports `data/sample_nights.csv` twice into a throwaway temp database. It exits 1 while the diary grows, and 0 once the second import leaves the count unchanged. I ran it and it printed `BUG: importing the same CSV twice grew the diary from 21 to 42 nights` and exited 1. I haven't seen the exit-0 path run.

`bugs/` is gitignored, so the script won't show up in `git status`. I didn't make a `report.md` or ledger entry as the bug-bundle doc describes, since you only asked for the repro. I also didn't run `make test` or `make lint`, since I changed no code.

A likely fix is a `UNIQUE(bedtime_utc, wake_time_utc)` constraint with `INSERT OR IGNORE`, and returning the number of rows actually inserted so the "Imported N nights" message stays accurate.