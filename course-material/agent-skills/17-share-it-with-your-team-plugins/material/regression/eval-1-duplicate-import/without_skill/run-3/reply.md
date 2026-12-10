Yes, this is a real bug. Importing the same CSV twice stores every night twice.

**Cause:** `Diary.add_nights` (`src/nightjar/diary.py:70`) calls `add_night` for each row, and that is a plain `INSERT`. The `nights` table has no unique constraint, so a second import adds the same rows again. The web upload (`web.py:91`) goes through the same path.

**Why it matters:** The duplicates skew the usual bedtime (median of the last 14 nights, minimum 7). That feeds the S-114 nudge and the coach. Duplicates could also trigger a nudge before the user has 7 real nights.

**Repro:** `bugs/duplicate-import/repro.py` imports a 2-night CSV twice into a throwaway database. I ran it and it exits 1 with `BUG: importing the same 2-night CSV twice stored 4 nights (expected 2)`. It should exit 0 once the bug is fixed.

**Not done:**
- I didn't fix it.
- I didn't create a ledger row or `report.md`, since you only asked for the repro.
- `bugs/` is gitignored per `docs/bug-bundles.md`, so the script won't show up in `git status`.

**Fix to consider:** A unique index on `(bedtime_utc, wake_time_utc, timezone)`, with `INSERT OR IGNORE` on import. `add_nights` would then count only the rows actually inserted, so the "Imported N nights" message stays accurate. Whether manually adding the same night twice should also be blocked is your call.