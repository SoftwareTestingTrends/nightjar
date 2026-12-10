Yes, it's a real bug. Importing the same CSV twice stores every night twice.

**Cause:** `Diary.add_nights` (`src/nightjar/diary.py:70`) inserts every parsed row with no check for nights already in the diary. The `nights` table has no unique constraint either; its only key is an auto-increment `id`. So `POST /import` (`src/nightjar/web.py:85`) adds a full second copy each time.

**Is it really a bug?** There's an open ticket for it in the tracker seed data, NJ-12 ("[Import] Re-uploading a CSV adds the same nights again"). It expects "nights already in the diary are not added again", so the intended behaviour is clear. I didn't check the live tracker, so its current status there may differ.

**Repro:** `bugs/csv-reimport-duplicates/repro.py`
- It uses a temporary database and posts a 2-night CSV to `/import` twice through the real app. It uses the mock coach and a fixed clock.
- It exits 1 while the bug is present (`BUG: importing a 2-night CSV twice left 4 nights (expected 2)`) and 0 once only 2 nights remain.
- It exits 2 if `/import` itself fails, so an unrelated failure isn't mistaken for this bug.
- Run it with `uv run python bugs/csv-reimport-duplicates/repro.py`. Right now it exits 1, and it passes ruff check and format.

I've only seen it exit 1, because the bug isn't fixed yet; the exit-0 path hasn't been run. I didn't change any app code.

`docs/bug-bundles.md` describes a fuller format for bug folders: `bugs/D-<n>-<short-name>/` with a `report.md` and a row in `bugs/ledger.md`. I used the plain folder name you asked for. If you want the verify-fix skill to pick this bug up, I can rename it to `D-1-csv-reimport-duplicates` and add the report and ledger row.