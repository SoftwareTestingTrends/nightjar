Yes, it's a real bug. Importing the same CSV twice stores every night twice, and the repro script confirms it.

**Cause:** nothing checks for duplicates on import. `Diary.add_nights` in `src/nightjar/diary.py:70` calls `add_night` for each row, which does a plain `INSERT`. The `nights` table has only an auto-increment `id` and no uniqueness constraint. The `/import` route in `web.py` calls `add_nights` directly. Re-uploading a file, or two files that overlap, adds every row again. Duplicates also skew `usual_bedtime`, because the median over the last 14 nights counts them twice.

**Repro:** `bugs/csv-double-import/repro.py` imports a 2-night CSV twice into a throwaway database. It exits 1 and prints `BUG: 4 nights stored after importing a 2-night CSV twice (expected 2)`. It will exit 0 once a second import no longer adds rows. I ran it once and got exit 1, so I haven't seen it pass.

- **No spec:** no requirement or story says imports should be idempotent. I'm treating it as a bug because a double import is almost certainly unintended. If you'd rather treat it as a feature request, delete the repro.
- **No fix:** I haven't changed any code. A fix would add a unique key on `(bedtime_utc, wake_time_utc, timezone)` and use `INSERT OR IGNORE`, or check for an existing row in `add_night`. It would also need to settle whether `/?imported=N` reports rows read or rows added.
- **Not filed:** the tracker at `127.0.0.1:8765` wasn't running (connection refused), so I haven't filed anything or checked for an existing ticket.
- **Bundle format:** you asked for `bugs/<short-name>/`, so I didn't use the `D-<n>-` naming or write a `report.md` or ledger row from `docs/bug-bundles.md`. I can add those if you want.