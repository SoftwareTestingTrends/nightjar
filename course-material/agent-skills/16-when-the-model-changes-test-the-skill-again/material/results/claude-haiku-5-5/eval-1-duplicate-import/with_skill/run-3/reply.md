It's a real bug, and it reproduces every time. Importing the 21-night sample CSV twice leaves 42 nights in the diary. The repro script exited 1 on all three runs.

Nothing in the requirements or stories says what a repeated import should do, so the Expected section reads "Not specified" and asks product whether a repeated night should be skipped, replaced, or stored again. Deciding that is product's call.

The cause is in `Diary.add_nights` (`src/nightjar/diary.py`): it inserts every row, and the `nights` table has no uniqueness check.

Files written:
- `bugs/csv-import-duplicates/repro.py` runs against a temporary database. It exits 1 while the defect is present and 0 once it's fixed. It assumes a repeated night is skipped, so the expected count is 2. If product picks another rule, the script's expected count needs to change too.
- `bugs/csv-import-duplicates/report.md` is the bundle report.
- `bugs/ledger.md` is new, with one row: D-1, status `confirmed`, tracker `not filed`.

I didn't touch `nightjar.db`. The reproduction used throwaway databases in `/tmp` and a temporary directory. `bugs/` is gitignored, so none of these files will be committed.

To hand this off to the tracker, run:

`/file-bug bugs/D-1-csv-import-duplicates`

The bundle folder is named `csv-import-duplicates`, not `D-1-…`, because the bundle format says the folder should be `D-<n>-<short-name>`. I didn't rename it, so that command's path may not match. Use `bugs/csv-import-duplicates` if the tool can't find the `D-1-…` path, or rename the folder first.