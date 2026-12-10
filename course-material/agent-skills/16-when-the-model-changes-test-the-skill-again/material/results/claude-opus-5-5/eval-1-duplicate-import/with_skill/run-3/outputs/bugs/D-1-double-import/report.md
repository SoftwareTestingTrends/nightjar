# D-1: Importing the same CSV twice stores every night twice

Status: confirmed
Tracker: not filed

## Steps to reproduce

1. Start with an empty diary.
2. `POST /import` a CSV with 2 nights (header `bedtime,wake_time,timezone,notes`).
3. `POST /import` the same file again.
4. Look at the diary (`Diary.nights()` or the diary list on the page).

## Expected

Not specified: no requirement or story says what a re-import should do. The options
are to skip nights already stored, replace them, or reject the file. PR-21 #2 does say
that a user with fewer than 7 nights gets no usual bedtime and no reminder. The
duplicates break that (see Actual).

Question for product: when a user imports a night that is already in the diary (same
bedtime, wake time and zone), what should happen: skip it silently, skip it and tell
the user how many were skipped, replace it, or reject the import?

## Actual

The diary holds 4 nights: each imported night is stored twice. The page reports
`imported=2` both times. Nothing checks for duplicates: `Diary.add_nights` in
`src/nightjar/diary.py` inserts every row, and the `nights` table has no uniqueness
constraint.

Side effect on the sleep window: if a user imports 4 real nights twice, they have 8
rows. `usual_bedtime` counts rows, so it returns 23:30 instead of `None`. That ends
the cold start early and shows a reminder, which goes against PR-21 #2. Doubled
nights also count twice in the 14-night median.

## Reproducibility

3 of 3 runs (2026-12-07).

## Repro

`uv run python bugs/D-1-double-import/repro.py`

Imports the same 2-night CSV twice through the real `/import` endpoint against a temp
database. Exits 1 (prints `BUG: … diary now holds 4 nights`) while the defect is
present. Exits 0 once the diary holds 2 nights after the second import, whether
the fix skips duplicates or rejects them.
