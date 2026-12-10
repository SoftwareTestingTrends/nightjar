# D-1: Importing the same CSV twice stores every night twice

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Start with an empty diary.
2. Import a CSV with 2 nights (POST /import, or `Diary.add_nights(parse_csv(text))`).
3. Import the exact same CSV again.
4. List the nights.

## Expected
Not specified. No requirement or story says what a re-import should do
(S-117 AC6 only covers importing an export into an *empty* diary).

Question for product: should re-importing skip nights already in the diary
(same bedtime, wake time and zone), replace them, or add them again?

## Actual
Every night is stored twice (4 rows for a 2-night CSV). `Diary.add_nights` inserts
every row, the `nights` table has no uniqueness constraint, and nothing checks for
existing nights. The redirect reports `imported=2` both times. Duplicates also give
repeated nights extra weight in the usual-bedtime median (`sleep_window.py`).

## Reproducibility
3 of 3 runs

## Repro
`uv run python bugs/D-1-csv-reimport-duplicates/repro.py`

Exit 1 = duplicates stored (defect present); exit 0 = the 2 nights stay 2 (fixed).
The script assumes "skip duplicates" as the fix. If product picks another behaviour, update it.
