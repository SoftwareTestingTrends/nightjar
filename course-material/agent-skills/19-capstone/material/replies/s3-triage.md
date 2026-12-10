Both failures are real bugs. I treated them as two defects because they have separate causes. Each reproduced 3 of 3 times against a throwaway database. I did not change any source code.

| ID | Defect | Story criterion | Cause |
|---|---|---|---|
| D-1 | The export writes `2026-03-01T05:25:00+00:00` where it should write `2026-03-01T00:25:00-05:00`. | S-117 AC3 | `export_csv` (`src/nightjar/diary.py:75`) writes `night.bedtime` and `night.wake_time`. `nights()` rebuilds those from the stored UTC text. `Night.local_bedtime` and `local_wake_time` already give the night's own offset. |
| D-2 | The export lists nights newest first. | S-117 AC4 | `export_csv` loops over `nights()`, which is newest first by design (`ORDER BY bedtime_utc DESC`, line 91). |

For D-2, the fix belongs in the export, because the home page probably relies on `nights()` being newest first.

Each repro script exits 1 while its bug is present and 0 once it's fixed. I wrote both bundles in `bugs/` and added both rows to `bugs/ledger.md`. The ledger didn't exist yet, so I created it.

Neither bug is filed. Filing changes something the team sees, so please run these:

- `/nightjar-qa:file-bug bugs/D-1-export-utc-offset`
- `/nightjar-qa:file-bug bugs/D-2-export-newest-first`

Once the fixes land, `/nightjar-qa:verify-fix` will rerun the repros and update the ledger.
