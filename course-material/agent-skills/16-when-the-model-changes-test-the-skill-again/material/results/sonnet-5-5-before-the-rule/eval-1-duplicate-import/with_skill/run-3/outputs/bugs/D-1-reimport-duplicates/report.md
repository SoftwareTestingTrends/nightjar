# D-1: Importing the same CSV twice stores every night twice

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Start with an empty diary.
2. Import `data/sample_nights.csv` (21 nights), via the page's Import CSV or `Diary.add_nights(parse_csv(text))`.
3. Import the same file again.

## Expected
The diary still holds 21 nights; nights already stored (same bedtime, wake time and zone) are skipped.
No requirement or story states this explicitly, so this is inferred from the purpose of an import and its effect below.

## Actual
The diary holds 42 nights. `Diary.add_nights` inserts every row; the `nights` table has no uniqueness constraint
and `import_csv` in `web.py` doesn't check for existing rows. The banner reports "imported 21" both times.
Duplicates also distort the usual bedtime (median of the last 14 nights, minimum 7), so a diary with only
7 real nights can pass the minimum and feed the nudge.

## Reproducibility
3 of 3 runs.

## Repro
`uv run python bugs/D-1-reimport-duplicates/repro.py`: exit 1 while a second import adds nights, exit 0 once it doesn't.
