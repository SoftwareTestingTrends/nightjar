# D-1: Importing the same CSV twice stores every night twice

Status: confirmed
Tracker: not filed

## Steps to reproduce

1. Start with an empty diary.
2. Import `data/sample_nights.csv` (21 nights) with Import CSV. The page says "Imported 21 nights."
3. Import the same file again. The page says "Imported 21 nights." again.

## Expected

Not specified. No story or requirement says what a repeat import should do. The
report's reading is that the same night should not be stored twice. Product to decide.

## Actual

After the second import the diary holds 42 nights, each one stored twice. The import
message reports 21 nights both times. `diary.add_nights()` inserts every parsed night
with no check for an existing row (`src/nightjar/diary.py`, `add_night` / `add_nights`).

## Reproducibility

3 of 3 runs of `repro.py` (exit 1 each time). Also reproduced through the `/import`
endpoint with the sample CSV: 21 rows after the first import, 42 after the second.

## Repro

Command: `uv run python bugs/D-1-csv-reimport-duplicates/repro.py`

- Exit 1: defect present (two copies of the same night are stored after importing a 1-night CSV twice).
- Exit 0: fixed (one copy stored).

The script uses a throwaway database in a temporary directory, not `nightjar.db`.

## Question for product

Should importing a night that is already in the diary (same bedtime, wake time and
time zone) be skipped, replaced, or reported as a duplicate? Until this is decided, a
fix can't be checked against the expected behaviour, and `repro.py` only encodes the
report's reading.
