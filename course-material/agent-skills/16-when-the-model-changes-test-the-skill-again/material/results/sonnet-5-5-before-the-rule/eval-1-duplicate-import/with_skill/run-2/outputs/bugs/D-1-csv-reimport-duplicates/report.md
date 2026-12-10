# D-1: Importing the same CSV twice stores every night twice

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Start with an empty diary.
2. Import a CSV with 2 nights (e.g. `data/sample_nights.csv`, 21 nights, works the same).
3. Import the same file again.

## Expected
Re-importing nights already in the diary doesn't create copies. The diary still has 2 nights.

## Actual
The diary has 4 nights: every row is stored twice, with different ids.
Cause: `Diary.add_night` / `add_nights` (`src/nightjar/diary.py`) always INSERT, and the
`nights` table has no uniqueness constraint on (bedtime, wake time, timezone).
Duplicates also skew `usual_bedtime` (median over the last 14 nights), so the nudge time can shift.

Note: no requirement or story in `docs/` says what re-import should do. I judged this a
defect because a diary with the same night twice is wrong data and the user's intent in
re-importing is not to double it. If the team intends "import appends", say so and close this.

## Reproducibility
3 of 3 runs (exit 1).

## Repro
`uv run python bugs/D-1-csv-reimport-duplicates/repro.py` from the repository root.
Uses a throwaway temp database. Exit 1 = duplicates are stored (bug present); exit 0 = still 2 nights (fixed).
