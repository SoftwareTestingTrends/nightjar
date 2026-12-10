# D-1: Importing the same CSV twice duplicates every night in the diary

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Start with an empty diary.
2. Import a CSV with 2 nights (`bedtime,wake_time,timezone,notes`).
3. Import the same file again.

## Expected
Not specified. No requirement or story says what a repeat import should do.
Question for product: should re-importing skip rows that already exist (same bedtime, wake time and zone), or is adding them again intended?

## Actual
Every row is inserted again, so the diary shows 4 nights instead of 2, and the page says "Imported 2 nights." both times. `Diary.add_night` is a plain INSERT, and the `nights` table has no uniqueness constraint (`src/nightjar/diary.py`). Duplicated nights also feed the usual-bedtime median, so they can skew the nudge.

## Reproducibility
3 of 3 runs

## Repro
`uv run python bugs/D-1-csv-reimport-duplicates/repro.py`

Exits 1 while a double import leaves more nights than the file contains, and 0 once it doesn't.
