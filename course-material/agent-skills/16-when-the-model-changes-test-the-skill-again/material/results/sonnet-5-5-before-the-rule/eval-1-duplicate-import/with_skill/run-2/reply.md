The bug is real: importing the same CSV twice stores every night twice. The repro printed "2-night CSV imported twice -> 4 nights stored (expected 2)" and exited 1 in 3 of 3 runs, against a throwaway database.

`Diary.add_night` in `src/nightjar/diary.py` always inserts a new row. The `nights` table has no uniqueness rule, and the `/import` route doesn't check for existing nights. Duplicates also feed into `usual_bedtime`, so the nudge time can shift.

No story or doc says what re-importing should do. I treated duplicate nights as a defect because doubled data is clearly wrong. If the team actually wants import to append, say so and close D-1.

I followed `docs/bug-bundles.md`, so the folder is `bugs/D-1-csv-reimport-duplicates/` rather than `bugs/<short-name>/`. It contains:
- `repro.py`, which exits 1 while the bug is present and 0 once a re-import leaves 2 nights.
- `report.md`.
- A new row in `bugs/ledger.md` (D-1, status `confirmed`, tracker `not filed`).

I haven't filed it, since that changes something the team sees. To file it, run:

`/file-bug bugs/D-1-csv-reimport-duplicates`