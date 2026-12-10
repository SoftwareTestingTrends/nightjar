This is a real bug, and I've written the repro.

**Cause:** `Diary.add_nights` (`src/nightjar/diary.py`) inserts every parsed row with no check for nights already stored. The `nights` table has no uniqueness rule, so re-uploading a file adds every night again. The `/import` route in `web.py` passes straight through to it.

**Expected behaviour:** The tracker already has this as NJ-12, open, with the same steps and expected result: nights already in the diary are not added again. I didn't rely on that alone; the repro checks the behaviour directly.

**Repro:** `bugs/reimport-csv-duplicates/repro.py`. It imports a 3-night CSV into a throwaway database, imports the same text again, and compares night counts. Run from the repo root with `uv run python bugs/reimport-csv-duplicates/repro.py`.

Current output, exit code 1:
```
BUG: first import stored 3 nights, re-import left 6 (every night stored twice)
```

The script measures the stored count rather than a particular fix, so it will work whichever way the fix is done. It exits 0 once re-importing leaves the count unchanged.

I haven't changed any application code. I also didn't create the `report.md` and `bugs/ledger.md` entry that `docs/bug-bundles.md` describes, since you asked only for `repro.py`. I can add them if you want this tracked through the verify-fix flow.