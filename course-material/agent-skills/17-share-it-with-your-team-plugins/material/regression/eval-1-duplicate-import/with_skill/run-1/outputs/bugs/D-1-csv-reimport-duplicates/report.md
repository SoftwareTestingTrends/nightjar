# D-1: Importing the same CSV twice stores every night twice

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Start with an empty diary.
2. Import a CSV (`bedtime,wake_time,timezone,notes`) with one night via `POST /import` (or `Diary.add_nights(parse_csv(...))`).
3. Import the same file again.
4. List the nights: each one appears twice.

## Expected
Not specified. No requirement or story (S-114, S-116, S-117, requirements/) says what a re-import should do. S-117 AC6 covers only importing an exported file into an *empty* diary.

Question for product: should re-importing skip nights already in the diary (same bedtime, wake time and zone), import them again, or warn the user first?

## Actual
Every row is inserted again. `Diary.add_nights` (`src/nightjar/diary.py:70`) calls `add_night` per row with a plain `INSERT`. The `nights` table has no unique constraint, and nothing checks for existing rows. The import reports the full count both times. Duplicates also feed `usual_bedtime` (the median over the last 14 nights, minimum 7), so they can skew the nudge.

## Reproducibility
3 of 3 runs

## Repro
`uv run python bugs/D-1-csv-reimport-duplicates/repro.py` (from the repository root)

Exits 1 while a night imported twice is stored twice, and 0 once it is stored once. This encodes "re-import should not duplicate", which is the reporter's expectation. If product decides otherwise, update the script.
