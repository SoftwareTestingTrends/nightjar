# D-1: Importing the same CSV twice stores every night twice

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Start with an empty diary.
2. POST a CSV with 2 distinct nights to `/import` (the page's import form does this).
3. POST the same file to `/import` again.
4. Read the stored nights.

## Expected
Not specified. No requirement or story says how a re-import of already-stored nights should behave (skip, replace, or warn). Today `Diary.add_nights` inserts every row unconditionally and the `nights` table has no uniqueness constraint.

Question for product: should re-importing a night that already exists be skipped, replace it, or ask the user? What identifies "the same night" (bedtime + timezone? bedtime + wake time)? Duplicates also skew the usual-bedtime median (`sleep_window.py`), so this affects the nudge.

## Actual
4 nights are stored, 2 of them duplicates. The redirect says `imported=2` the second time as well.

## Reproducibility
3 of 3 runs.

## Repro
`uv run python bugs/D-1-duplicate-csv-import/repro.py`

Exits 1 while a second import of the same file adds rows (stored count is not 2); exits 0 when the count stays at 2. Note: if product picks "replace" or "skip", the 0 outcome is the same. If they decide duplicates are fine, retire the repro.
