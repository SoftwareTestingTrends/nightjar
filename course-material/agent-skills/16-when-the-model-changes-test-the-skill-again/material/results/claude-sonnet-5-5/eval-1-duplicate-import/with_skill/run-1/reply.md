Importing the same CSV twice does store every night twice, so this is a real bug. A 2-night CSV imported twice leaves 4 nights in the diary. I reproduced it 3 of 3 times against a throwaway database.

**Cause:** nothing stops duplicate nights from being stored. The `nights` table has no uniqueness rule, and `Diary.add_nights` (`src/nightjar/diary.py:70`) inserts every row each time. The duplicates also count twice when the usual bedtime is worked out, so they can skew the nudge.

**What the behaviour should be:** no requirement or story says what a re-import should do, so I wrote "Not specified" under Expected. That is a question for product: should nights that already exist be skipped, and should the user be told how many were skipped? `repro.py` assumes "skip exact duplicates" counts as fixed, so revisit it if product decides differently.

**Files** (in `bugs/`, which is gitignored per `docs/bug-bundles.md`):
- `bugs/D-1-csv-reimport-duplicates/repro.py` exits 1 while the bug is present and 0 once a re-import leaves 2 nights.
- `bugs/D-1-csv-reimport-duplicates/report.md` has the steps, the Expected/Actual sections and the product question.
- `bugs/ledger.md` is new and has one row for D-1, status `confirmed`, tracker `not filed`.

Filing changes something the team sees, so I haven't done it. To file it, run:

`/file-bug bugs/D-1-csv-reimport-duplicates`