Yes, it's a real bug. Importing the same CSV twice stores every night twice.

**Cause:** the `/import` route passes every parsed row to `Diary.add_nights` (`src/nightjar/diary.py:70`), which inserts each one without checking whether that night is already stored. Nothing in the database prevents it either: the `nights` table has no uniqueness rule. The duplicates then skew the usual-bedtime median, which the nudge and the coach both rely on.

**Repro:** `bugs/D-1-csv-reimport-duplicates/repro.py`. It imports a 2-night CSV twice into a throwaway database through the real app.
- **Now:** it exits 1 and prints `BUG: re-importing the same 2-night CSV gave 4 nights (expected 2)`.
- **Once fixed:** I checked this by running it with a temporary skip-nights-already-stored patch, without changing any source files. It printed `FIXED: re-importing the same CSV left 2 nights` and exited 0.
- **Exit 2:** if the first import doesn't store 2 nights, the script can't tell whether the bug is there, so it exits 2 rather than giving a false answer.

**Extras:**
- **Naming:** I named the folder `D-1-…` to match the repo's bug-bundle convention in `docs/bug-bundles.md`.
- **Extra files:** I also added the `report.md` and `bugs/ledger.md` row that the convention expects, so the verify-fix skill can recheck it later. The `bugs/` folder is gitignored, so nothing is committed.
- **Not filed:** I haven't filed it in the tracker.

**Missing requirement:** none of the docs or stories say what should happen when a night is imported again. A fix needs a decision on what counts as "the same night". Matching bedtime and wake time is the obvious choice. It's also worth deciding whether the import should tell the user how many nights it skipped.