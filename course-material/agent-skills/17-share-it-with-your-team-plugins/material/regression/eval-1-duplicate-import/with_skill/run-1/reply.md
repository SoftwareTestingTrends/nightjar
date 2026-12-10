It's a real bug: importing the same CSV twice stores every night twice. My repro script exited 1 in 3 of 3 runs.

**Cause:** `Diary.add_nights` (`src/nightjar/diary.py:70`) inserts each row with a plain `INSERT`. The `nights` table has no unique constraint, and nothing checks for nights already in the diary. The duplicates also feed `usual_bedtime`, so they can skew the nudge.

**Expected behaviour is not specified.** No story or requirement says what a re-import should do. S-117 AC6 only covers importing an exported file into an empty diary. I wrote "Not specified" under Expected in the report and added a question for product: should a re-import skip existing nights, import them again, or warn the user? The repro script assumes the reporter's expectation (a re-import should not duplicate). If product decides otherwise, the script needs updating.

**Files, all under `bugs/`:**
- `D-1-csv-reimport-duplicates/repro.py` imports one night twice into a throwaway database. It prints `1 night imported twice -> 2 stored (expected 1)` and exits 1. It will exit 0 once nights are stored once.
- `D-1-csv-reimport-duplicates/report.md`
- `ledger.md` (new), with D-1 as `confirmed` and the tracker as `not filed`.

I used `bugs/D-1-csv-reimport-duplicates/` rather than `bugs/<short-name>/` because `docs/bug-bundles.md` requires the `D-<n>-` prefix.

I haven't filed anything in the tracker. To file it, run:

`/nightjar-qa:file-bug bugs/D-1-csv-reimport-duplicates`