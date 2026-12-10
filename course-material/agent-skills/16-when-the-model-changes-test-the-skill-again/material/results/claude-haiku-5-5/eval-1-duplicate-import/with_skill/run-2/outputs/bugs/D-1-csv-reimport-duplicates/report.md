# D-1: Importing the same CSV twice stores every night twice

Status: confirmed
Tracker: not filed

## Steps to reproduce

1. Start with an empty diary (a new, throwaway database).
2. Import `data/sample_nights.csv` (21 nights). The diary now holds 21 nights.
3. Import the same `data/sample_nights.csv` again.
4. List the nights.

The import path is `POST /import`, which calls `Diary.add_nights` (`src/nightjar/web.py:91`).
The repro calls `Diary.add_nights` directly with the same parsed CSV, which is the same
code path without the HTTP layer. I did not drive the browser form.

## Expected

Not specified.

Question for product: when a CSV contains nights the diary already holds, should the
import skip them, replace them, or add them? Neither S-117 nor PR-21 covers re-import.

## Actual

The second import adds all 21 nights again. The diary holds 42 nights, and each night
appears twice with the same bedtime, wake time and time zone. Nothing in the code
checks for an existing night: `Diary.add_night` always runs an `INSERT`, and the
`nights` table has no unique constraint.

## Reproducibility

3 of 3 runs (each run: 21 nights after one import, 42 after the second).

## Repro

Command, from the repository root:

    uv run python bugs/D-1-csv-reimport-duplicates/repro.py

Exit code 1 means the defect is present: it prints `DEFECT: 21 nights after one import,
42 after importing the same file again`. Exit code 0 means the defect is fixed: it
prints the night count after two imports, and that count equals the count after one.
The script uses a temporary database and never touches `nightjar.db`. The check does not
depend on which resolution product picks, because a fix that skips or replaces duplicates
both leave 21 nights.
