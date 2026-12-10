Importing the same CSV twice does store every night twice, so I've confirmed it as D-1. It reproduced 3 of 3 times against a throwaway database, never `nightjar.db`.

**What happens:** A 2-night CSV imported twice leaves 4 nights in the diary. The code has no duplicate check. `Diary.add_nights` inserts every row, and the `nights` table has no uniqueness constraint (`src/nightjar/diary.py:70`). The import route reports `imported=2` both times. Repeated nights also count extra in the usual-bedtime median.

**Expected behaviour is not specified.** No requirement says what a re-import should do. S-117 AC6 only covers importing an export into an empty diary. The report has "Not specified" under Expected, plus a question for product: skip duplicates, replace them, or add them again? `repro.py` assumes "skip duplicates", and it needs updating if product chooses differently.

**Where the files are:** I put the bundle at `bugs/D-1-csv-reimport-duplicates/` instead of `bugs/<short-name>/`, because `docs/bug-bundles.md` requires the `D-<n>-` prefix.
- `repro.py` exits 1 while duplicates are stored and 0 once the 2 nights stay 2.
- `report.md` is the write-up.
- `bugs/ledger.md` is new, with one row: status `confirmed`, tracker `not filed`.

I did not run the test suite, since I changed no code.

**Next step:** filing changes something the team sees, so I haven't started it. To file it, run:

`/nightjar-qa:file-bug bugs/D-1-csv-reimport-duplicates`