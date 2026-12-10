# D-1: Importing the same CSV twice stores every night twice

Status: confirmed
Tracker: not filed

## Steps to reproduce

1. Start with an empty diary.
2. POST a CSV with 2 nights to `/import`.
3. POST the same CSV to `/import` again.

## Expected

The diary still holds 2 nights. Nights already in the diary are not stored again.

## Actual

The diary holds 4 nights: every night appears twice. `Diary.add_nights`
(`src/nightjar/diary.py:70`) inserts every row, and the `nights` table has no
uniqueness constraint. Duplicates feed straight into the usual-bedtime median, the
nudge and the coach.

## Reproducibility

1 of 1 runs (deterministic, no clock or randomness involved).

## Repro

`uv run python bugs/D-1-csv-reimport-duplicates/repro.py`: exits 1 and prints `BUG: …`
while the defect is present, and exits 0 and prints `FIXED: …` once it's fixed. Exits 2 if
the first import doesn't store 2 nights, meaning the repro itself couldn't run.
