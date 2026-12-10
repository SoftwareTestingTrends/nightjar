# [Export] CSV export lists nights newest first when the diary has several nights

## Steps to reproduce

1. Start with an empty diary.
2. Add three consecutive nights in America/Toronto (test data): bedtime 23:00 on 1, 2 and 3 March 2026.
3. Export the diary as CSV (`GET /export`, or `Diary.export_csv()`).
4. Read the row order.

## Expected

S-117 AC4: "Nights are in "night of" order, oldest first." The 1 March night is the first row and the 3 March night the last.

## Actual

Newest first: the 3 March night is the first row and the 1 March night the last.

## Evidence

`uv run python bugs/D-2-export-newest-first/repro.py` exits 1 and prints the order it saw:
`export order: ['2026-03-04', '2026-03-03', '2026-03-02']` (descending; the dates are UTC dates because of the separate time-zone defect, only the order matters).

## Environment

NightJar on main at commit a0648d1, Python 3.12, uv, local SQLite diary.

## Notes

Likely cause (not fixed): `export_csv` iterates `self.nights()`, which is implemented newest first (`ORDER BY bedtime_utc DESC`, `src/nightjar/diary.py:91`). The home page probably relies on that order, so the fix belongs in the export (reverse or sort by `night_of`), not in `nights()`.

Reproduced 4 of 4 times (3 earlier runs in the bug bundle, 1 rerun now). Related: none. NJ-7 and NJ-12 are CSV import tickets and are not the same bug.
