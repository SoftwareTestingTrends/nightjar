# D-1: Importing the same CSV twice stores every night twice

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Start with an empty diary (throwaway database).
2. Import a CSV with 2 distinct nights (`POST /import`, or `parse_csv` + `Diary.add_nights`).
3. Import the same CSV again.
4. List the nights.

## Expected
The diary holds 2 nights. Re-importing a night that is already stored (same bedtime,
wake time and zone) should not add a second copy.

## Actual
The diary holds 4 nights. `Diary.add_nights` (`src/nightjar/diary.py`) inserts every row,
and the `nights` table has no uniqueness constraint or duplicate check.
Duplicates also skew the usual-bedtime median that drives the nudge.

Note: `docs/` doesn't state a requirement for re-import. The expectation above is a
judgement call (a diary shouldn't double-count a night); worth confirming with the product owner.

## Reproducibility
3 of 3 runs.

## Repro
`uv run python bugs/D-1-csv-reimport-duplicates/repro.py` from the repository root.
Exit 1 = defect present (prints the stored count, 4); exit 0 = fixed (count is 2).
