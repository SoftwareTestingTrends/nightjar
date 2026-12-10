# Comment on NJ-12: root cause and minimal repro

## Steps to reproduce

1. Start with an empty diary.
2. Import a CSV with 2 nights (`bedtime,wake_time,timezone,notes`).
3. Import the same file again (same result through the page, `POST /import`).

## Expected

Nights already in the diary are not added again: 2 nights after the second import.

## Actual

4 nights stored; the banner says "Imported 2 nights." again.

## Evidence

- Minimal repro (test data only): `uv run python bugs/D-1-csv-reimport-duplicates/repro.py` prints `2-night CSV imported twice -> 4 nights stored (expected 2)` and exits 1.
- Cause: `Diary.add_nights` (`src/nightjar/diary.py:70`) inserts every row and the `nights` table has no uniqueness constraint.
- Impact beyond the extra rows: duplicates skew the usual-bedtime median and the coach's view of the diary.

## Environment

Local checkout of main, `uv run`, empty throwaway database.

## Notes

Reproduced 3 of 3 times. Confirms NJ-12 independently with a 2-row CSV instead of the demo file.
