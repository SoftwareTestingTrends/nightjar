# D-1: Importing the same CSV twice stores every night twice

Status: still broken
Tracker: duplicate of NJ-12

## Steps to reproduce
1. Start with an empty diary.
2. Import a CSV with 2 nights (`bedtime,wake_time,timezone,notes`).
3. Import the same file again.

The same thing happens through the page (`POST /import`), since it calls `Diary.add_nights` directly.

## Expected
Nights already in the diary are not added again: 2 nights after the second import.

## Actual
Every night is stored a second time: 4 nights. `Diary.add_nights` (`src/nightjar/diary.py:70`) inserts every row, the `nights` table has no uniqueness constraint, and the import banner reports "Imported 2 nights." again. Duplicates skew the usual-bedtime median and the coach's view of the diary.

## Reproducibility
3 of 3 runs

## Repro
`uv run python bugs/D-1-csv-reimport-duplicates/repro.py`

Exits 1 while the defect is present (prints the stored count), 0 once a re-import leaves 2 nights.
