This is a real, reproducible defect, but the expected behaviour isn't specified anywhere, so it's logged as `confirmed` with a question for product.

**What happens:** Importing `data/sample_nights.csv` twice leaves 42 nights in the diary, not 21. The second import still says "Imported 21 nights." `Diary.add_nights()` in `src/nightjar/diary.py` inserts every parsed night and never checks for an existing row.

**Expected:** Not specified. No story or requirement covers repeat imports. The report's reading is that the same night shouldn't be stored twice, and that's what the repro checks. Product needs to decide whether a duplicate should be skipped, replaced, or reported.

**Bundle written:**
- `bugs/D-1-csv-reimport-duplicates/repro.py`: imports a one-night CSV twice into a temporary database. Exits 1 while the bug is present and 0 once fixed. I ran it three times and got exit 1 each time.
- `bugs/D-1-csv-reimport-duplicates/report.md`: follows the format in `docs/bug-bundles.md`.
- `bugs/ledger.md`: created, since it didn't exist. Row D-1, status `confirmed`, tracker `not filed`.

I used the `bugs/D-<n>-<short-name>/` folder from the bundle contract rather than the bare `bugs/<short-name>/` in your note. Both `bugs/` and the ledger are gitignored, so nothing here shows up in git.

I didn't change any source code, so I didn't run `make test` or `make lint`.

**Next step:** Once product has answered the question in `report.md`, run `/file-bug bugs/D-1-csv-reimport-duplicates`. I haven't filed anything.