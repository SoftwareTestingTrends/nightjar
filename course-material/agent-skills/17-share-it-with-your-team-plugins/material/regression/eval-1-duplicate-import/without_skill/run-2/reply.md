It's a real bug. Importing the same CSV twice stores every night twice.

**Cause:** `Diary.add_nights` in `src/nightjar/diary.py` calls `add_night` for each row, and that is a plain `INSERT`. The `nights` table has no uniqueness constraint, and nothing checks whether a night is already there. The `/import` route in `web.py` goes through the same path. The tracker already has this as NJ-12 ("Re-uploading a CSV adds the same nights again"), still open.

**Repro:** `bugs/reimport-duplicates/repro.py`
- It builds a throwaway database and imports a 2-night CSV twice.
- It exits 1 while the bug is present and 0 once only 2 nights are stored.
- I ran it. It printed `BUG: expected 2 nights after importing a 2-night CSV twice, found 4` and exited 1.
- I haven't run it against a fix, so I haven't seen the exit-0 path.

I didn't change any app code, run `make test` or `make lint`, or touch the tracker. The repro script is the only new file. I didn't create a full bundle (`report.md`, ledger row), since you only asked for the script.

A fix would probably be a unique index on `(bedtime_utc, wake_time_utc, timezone)` with `INSERT OR IGNORE`. `add_nights` should then return the number of rows actually added. The "imported N" message would then show only the new rows. Say if you want me to make that change.