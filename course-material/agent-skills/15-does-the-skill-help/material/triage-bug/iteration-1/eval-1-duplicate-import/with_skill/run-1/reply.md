It's a real bug. Importing the same CSV twice stores every night twice.

**What I found**
- `Diary.add_nights` in `src/nightjar/diary.py` inserts every row. The `nights` table has no uniqueness constraint and nothing checks for an existing night.
- With 2 distinct nights imported twice, the throwaway database ends up with 4 rows. The repro exited 1 in 3 of 3 runs.
- Duplicate nights also skew the usual-bedtime median that drives the nudge.
- I didn't call the web endpoint. The repro goes through `parse_csv` and `add_nights`, the same code `POST /import` uses.
- Nothing in `docs/` says what a re-import should do. I called this a bug because a diary shouldn't double-count a night. It's worth confirming with whoever owns the requirement, and the report says so.

**Files written** (I didn't run `git check-ignore bugs`, so I haven't confirmed `bugs/` is gitignored as the docs say)
- `bugs/D-1-csv-reimport-duplicates/repro.py` exits 1 while the bug is present and 0 once it's fixed. Run it from the repo root with `uv run python bugs/D-1-csv-reimport-duplicates/repro.py`.
- `bugs/D-1-csv-reimport-duplicates/report.md`
- `bugs/ledger.md` with row D-1: status `confirmed`, tracker `not filed`.

**Next step:** filing changes something the team sees, so I haven't done it. To file it, run:

`/file-bug bugs/D-1-csv-reimport-duplicates`