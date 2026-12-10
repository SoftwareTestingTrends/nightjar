# D-2: CSV export lists nights newest first instead of oldest first

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Empty diary. Add three consecutive nights in America/Toronto (bedtime 23:00 on 1, 2 and 3 March 2026).
2. Export the diary as CSV (`GET /export`, or `Diary.export_csv()`).
3. Read the row order.

## Expected
Per S-117 AC4: "night of" order, oldest first.

## Actual
Newest first (the 3 March night is the first row, the 1 March night last).

Likely cause (not fixed): `export_csv` iterates `self.nights()`, which is documented and implemented as newest first (`ORDER BY bedtime_utc DESC`, `src/nightjar/diary.py:91`). The home page presumably relies on that order, so the fix belongs in the export (reverse or sort by `night_of`), not in `nights()`.

## Reproducibility
3 of 3 runs.

## Repro
`uv run python bugs/D-2-export-newest-first/repro.py` prints what it saw. Exit 1 means the defect is present, exit 0 means it is fixed. (Its printed dates are UTC dates because of D-1; only the order matters.)
