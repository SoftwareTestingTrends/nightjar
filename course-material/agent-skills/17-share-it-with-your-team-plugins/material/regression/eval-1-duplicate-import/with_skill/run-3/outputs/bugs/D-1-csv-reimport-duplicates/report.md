# D-1: Importing the same CSV twice stores every night twice

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Start with an empty diary.
2. Import a CSV with 2 nights (`Diary.add_nights(parse_csv(text))`, the same path `POST /import` uses in `src/nightjar/web.py`).
3. Import the same CSV again.
4. Read `Diary.nights()`.

## Expected
Not specified. No requirement or story says what a re-import should do (S-117 AC6 only covers export then import into an *empty* diary). Likely expectation: the 2 nights are stored once.

Question for product: should re-importing skip nights already in the diary (same bedtime, wake time and zone), or is keeping duplicates acceptable? If skipping, should the "imported N" message count only new nights?

## Actual
4 nights are stored. `add_night` is a plain `INSERT` and the `nights` table has no uniqueness constraint (`src/nightjar/diary.py`), so every import appends all rows. Duplicates also feed `usual_bedtime` (median over the last 14 nights), so it can skew the nudge.

## Reproducibility
3 of 3 runs.

## Repro
`uv run python bugs/D-1-csv-reimport-duplicates/repro.py`: exits 1 while a double import stores 4 nights, 0 once it stores 2. The pass criterion assumes the likely expectation above, so revisit it if product decides otherwise.
