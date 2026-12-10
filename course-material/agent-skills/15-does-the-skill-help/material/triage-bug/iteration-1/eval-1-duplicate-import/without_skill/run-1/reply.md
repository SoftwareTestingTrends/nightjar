It's a real bug, and I wrote a repro for it at `bugs/duplicate-csv-import/repro.py`. I ran it and it exits 1 with `BUG: expected 2 nights after importing a 2-night CSV twice, found 4`.

**Cause:** nothing in `src/nightjar/diary.py` checks for a night that already exists.
- The `nights` table only has an auto-increment `id`, with no uniqueness constraint.
- `Diary.add_night` always runs a plain `INSERT`, and `add_nights` just loops over it.
- A second import of the same file therefore adds every row again.

**Impact:** the duplicates also count twice in `usual_bedtime` (the median over the last 14 nights), so a re-import skews the bedtime nudge.

No requirement or story says what a re-import should do. I'm treating "same night stored once" as the expected behaviour, since a second copy of a night is never useful.

Two things to know about the repro:
- It calls `parse_csv` and `Diary.add_nights` directly, the same path the `/import` handler uses, against a throwaway temp database.
- `bugs/` is gitignored, as `docs/bug-bundles.md` describes, so the file won't show up in git.

I didn't fix anything. A fix would be a unique key on `(bedtime_utc, wake_time_utc, timezone)` with `INSERT OR IGNORE`, which makes `add_nights` return the count actually added. Want me to do that?