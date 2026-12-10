Yes, it's a real bug, and I wrote a repro script for it at `bugs/csv-double-import/repro.py`.

**Cause:** `Diary.add_nights()` in `src/nightjar/diary.py:70` inserts every parsed row, and `add_night()` does a plain `INSERT`. The `nights` table has no uniqueness constraint, so nothing stops a second import from storing the same nights again. The `/import` route in `web.py` calls this path directly.

**Why it matters:** a duplicated night counts twice in the "usual bedtime" median that the nudge and coach use. A re-import therefore skews the bedtime estimate as well as cluttering the diary.

**Repro:** it imports a 2-night CSV into a throwaway database twice and checks that 2 nights are stored. It exits 1 if it finds more and 0 otherwise. I ran it, and it exits 1 and prints `BUG: 2-night CSV imported twice stored 4 nights (expected 2)`. The fixed state (exit 0) hasn't been run, since there's no fix yet.

- **Fix not applied:** I didn't change the code. The likely fix is to skip rows that already match on `bedtime_utc`, `wake_time_utc` and `timezone`, for example with a `UNIQUE` index and `INSERT OR IGNORE`. An existing database would also need its duplicates cleaned up first.
- **Requirement unclear:** no doc or test says whether re-imports should be ignored, so I judged this a bug from the data-integrity effect.
- **Location:** you asked for `bugs/<short-name>/`, so I used that instead of the `bugs/D-<n>-<short-name>/` layout in `docs/bug-bundles.md`. I didn't write a `report.md` or a ledger row.