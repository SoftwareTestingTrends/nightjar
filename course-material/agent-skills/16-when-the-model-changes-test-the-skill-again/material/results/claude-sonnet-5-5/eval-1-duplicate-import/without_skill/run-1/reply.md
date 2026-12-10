It's a real bug, and I've written a repro for it at `bugs/duplicate-import/repro.py`.

**Cause:** nothing in the import path checks for existing nights. `POST /import` in `src/nightjar/web.py:85` calls `Diary.add_nights`, which calls `add_night` for each row. That runs a plain `INSERT`. The `nights` table in `src/nightjar/diary.py` has no uniqueness constraint and no existing-night check. The tracker seed (`tools/tracker/seed.json`) also describes the expected behaviour as "nights already in the diary are not added again".

**Repro:** it imports a 2-night CSV twice through the real `/import` endpoint, using a throwaway database. It exits 1 if the stored count isn't 2. I ran it and got exit 1, with the output `imported a 2-night CSV twice; 4 nights stored (expected 2)`. I haven't run it against a fix, so the exit-0 path is untested.

I haven't changed any code, and I haven't added the `report.md` or ledger entry that `docs/bug-bundles.md` describes. The folder name `duplicate-import` also doesn't follow that page's `D-<n>-<short-name>` convention, because you asked for `bugs/<short-name>/`.

**Possible fix:** add a unique constraint on `(bedtime_utc, wake_time_utc, timezone)` and use `INSERT OR IGNORE`. Then have `add_nights` return the number of rows actually added, so the `?imported=` count stays accurate.