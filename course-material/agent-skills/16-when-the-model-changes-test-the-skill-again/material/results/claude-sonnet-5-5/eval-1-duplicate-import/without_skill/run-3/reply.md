It's a real bug. Importing the same CSV twice stores every night twice.

**Cause:** `Diary.add_nights` in `src/nightjar/diary.py:70` calls `add_night` for each row, and that is a plain `INSERT`. The `nights` table has no uniqueness constraint, and `/import` in `web.py:85` doesn't check for existing rows either. Nothing recognises a night that is already in the diary.

**Repro:** `bugs/csv-reimport-duplicates/repro.py` imports a 2-night CSV twice into a throwaway database. It exits 1 while the bug is present and 0 once there are only 2 nights. I ran it and it exited 1, printing `BUG: 4 nights stored after importing a 2-night CSV twice (expected 2)`. I ran it once, so I haven't confirmed it fails every time. The bug comes from the code path, so I expect it does.

**Related:** the local tracker's seed data (`tools/tracker/seed.json:39`) appears to describe this same problem, from uploading `data/sample_nights.csv` twice. I haven't searched the tracker or filed anything, so check for that ticket before filing a new one.

I haven't fixed it, since you only asked me to investigate. A fix would likely add a `UNIQUE(bedtime_utc, wake_time_utc)` constraint with `INSERT OR IGNORE`, or a check before inserting. The import would then need to report how many rows were skipped. Do you want me to make that change?