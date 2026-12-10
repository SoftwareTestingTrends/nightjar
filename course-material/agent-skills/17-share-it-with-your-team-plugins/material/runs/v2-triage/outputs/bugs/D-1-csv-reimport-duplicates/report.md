# D-1: Importing the same CSV twice duplicates every night in the diary

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Start with an empty diary.
2. Import a CSV with 3 nights (`bedtime,wake_time,timezone,notes`) via `POST /import` (or `parse_csv` + `Diary.add_nights`).
3. Import the exact same file again.
4. List the diary's nights.

## Expected
Not specified. No requirement or story in `docs/` says what a re-import should do (skip duplicates, replace, or warn).
Question for product: should re-importing a file skip already-present nights, and should the "Imported N nights" notice report only the new ones?

## Actual
Every row is inserted again: 6 nights in the diary instead of 3, and the notice says "Imported 3 nights" both times.
Cause: `Diary.add_night` is a plain `INSERT` and the `nights` table has no uniqueness constraint on (bedtime, wake_time, timezone), so nothing detects repeats (`src/nightjar/diary.py:57-73`).
Side effects worth noting: duplicated rows count towards the 7-night minimum and the 14-night window in `usual_bedtime`, so a user with only 4 real nights gets a usual bedtime and a nudge after a double import.

## Reproducibility
3 of 3 runs.

## Repro
`uv run python bugs/D-1-csv-reimport-duplicates/repro.py` uses a throwaway temp database. It exits 1 while the diary ends up with more than 3 nights, and 0 once the re-import adds nothing.
