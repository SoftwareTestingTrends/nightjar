Importing the same CSV twice does store every night twice. I reproduced it in 3 of 3 runs on a throwaway database, importing a 2-night file twice left 4 nights stored.

The cause is in `Diary.add_nights` (`src/nightjar/diary.py:70`). It inserts every row, and the `nights` table has no uniqueness constraint, so nothing skips a night that's already there. The repro calls the same parse and insert path as the `/import` route instead of going through the web endpoint. Duplicates also feed `usual_bedtime`, so a doubled file can skew the nudge.

No requirement or story says what a re-import should do. S-117 AC6 only covers importing an exported file into an empty diary. I marked it `confirmed` with "Not specified" under Expected. The question for product is whether a re-import should skip existing nights, replace them, or keep adding them. The repro assumes "skip", so update it if product picks something else.

**Files, all under `bugs/`:**
- `D-1-csv-reimport-duplicates/repro.py`: exits 1 while the bug is present and 0 once it's fixed.
- `D-1-csv-reimport-duplicates/report.md`
- `ledger.md`: new row D-1, status `confirmed`, tracker `not filed`.

I didn't run `make test` or `make lint` because I changed no source or tests.

Filing changes something the team sees, so I haven't done it. To file it, run:

`/file-bug bugs/D-1-csv-reimport-duplicates`