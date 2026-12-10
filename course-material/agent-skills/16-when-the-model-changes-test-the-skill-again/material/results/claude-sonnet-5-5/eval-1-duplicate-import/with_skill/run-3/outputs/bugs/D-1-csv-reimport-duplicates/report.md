# D-1: Importing the same CSV twice stores every night twice

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Start with an empty diary.
2. Import a CSV with 2 nights (`bedtime,wake_time,timezone,notes`).
3. Import the same file again (web: POST `/import`; the repro calls `parse_csv` + `Diary.add_nights` twice, which is what the route does).
4. List the nights.

## Expected
Not specified. No requirement or story says what a re-import should do (S-117 AC6 only covers exporting then importing into an *empty* diary).

Question for product: should re-importing skip nights already in the diary (same bedtime, wake time and zone), replace them, or keep adding them? And should the import message report how many were skipped?

## Actual
Every row is inserted again: 2 nights in the file, 4 stored. `nights` has no uniqueness constraint and `Diary.add_nights` (`src/nightjar/diary.py:70`) inserts unconditionally. Duplicates also feed `usual_bedtime` (median of the last 14 nights), so a doubled file can skew the nudge.

## Reproducibility
3 of 3 runs

## Repro
`uv run python bugs/D-1-csv-reimport-duplicates/repro.py`

Exits 1 while a second import adds duplicates (prints `BUG: ... 4 stored ...`), 0 once the diary still holds 2 nights. The repro assumes "skip duplicates" as the fix; if product picks another behaviour, update the repro.
