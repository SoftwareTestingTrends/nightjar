This is a real bug. Importing the same CSV twice doubles the diary: the 21-night sample becomes 42 nights, reproduced 3 of 3 runs.

**Cause:** `Diary.add_night` always runs an `INSERT`, and the `nights` table has no unique constraint, so nothing checks for a night that's already stored (`src/nightjar/diary.py`). `POST /import` goes through `add_nights` without any de-duplication.

**Spec gap:** Nothing says what re-importing should do. S-117 AC6 only covers importing "into an empty diary". So I wrote "Not specified" under Expected and left a question for product: should an import skip, replace, or add nights the diary already has? The repro passes for either skip or replace, so it won't need changing once product decides.

**Files written:**
- `bugs/D-1-csv-reimport-duplicates/repro.py`: uses a temporary database and exits 1 while the bug is present, 0 once fixed. Run from the repo root with `uv run python bugs/D-1-csv-reimport-duplicates/repro.py`. It exited 1 on all three runs.
- `bugs/D-1-csv-reimport-duplicates/report.md`
- `bugs/ledger.md`: created with one row for D-1, status `confirmed`, tracker `not filed`.

I used the `bugs/D-<n>-<short-name>/` folder name from `docs/bug-bundles.md` rather than the plain `bugs/<short-name>/` in your request, because the skill says to follow that doc exactly. The repro goes through `Diary.add_nights` directly, the same code `POST /import` calls. I didn't drive the browser form.

Nothing is filed yet. To file it, run:

`/file-bug bugs/D-1-csv-reimport-duplicates`