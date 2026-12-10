# D-1: Importing the same CSV twice stores every night twice

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Start with an empty diary.
2. Import a CSV with 2 nights (`POST /import`, or `Diary.add_nights(parse_csv(...))`).
3. Import the same file again.
4. List the nights.

## Expected
Not specified. No requirement or story says what a re-import of already-stored nights
should do (skip, update, or warn). Question for product: should a night that already
exists (same bedtime, wake time and zone) be skipped on import, and should the user be
told how many were skipped?

## Actual
Every row is inserted again: 2 nights imported twice gives 4 stored nights.
Cause: the `nights` table has no uniqueness constraint and `Diary.add_nights`
(`src/nightjar/diary.py:70`) inserts every row unconditionally.
Side effect: duplicates count twice toward the usual bedtime (`sleep_window.py`),
so they can skew the median and the nudge.

## Reproducibility
3 of 3 runs.

## Repro
`uv run python bugs/D-1-csv-reimport-duplicates/repro.py`
Exit 1 = the defect is present (more than 2 nights stored). Exit 0 = fixed (re-import
leaves 2 nights). The repro assumes "skip exact duplicates" as the fix; if product
chooses a different behaviour, revisit the check.
