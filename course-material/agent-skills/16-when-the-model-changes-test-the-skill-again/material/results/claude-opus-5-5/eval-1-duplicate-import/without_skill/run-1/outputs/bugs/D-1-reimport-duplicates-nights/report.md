# D-1: Importing the same CSV twice stores every night twice

Status: confirmed
Tracker: not filed

## Steps to reproduce

1. Start with an empty diary.
2. Import a CSV (for example `data/sample_nights.csv`) with **Import CSV**.
3. Import the same file again.

## Expected

The diary has each night once. Nights already in the diary (same bedtime, wake time
and time zone) are not added a second time.

## Actual

Every night is stored twice. `Diary.add_nights` (`src/nightjar/diary.py`) inserts each
row with no duplicate check, and the `nights` table has no unique constraint.

Knock-on effects: the sleep window uses "the last 14 nights", so after a repeat import it
is really computing from 7 distinct nights, and the cold-start rule (fewer than 7 nights,
no nudge, PR-21 item 2) can be bypassed. For example, importing a 4-night file twice gives
8 nights and turns on the nudge. The diary list also shows each night twice.

## Reproducibility

3 of 3 runs (deterministic).

## Repro

`uv run python bugs/D-1-reimport-duplicates-nights/repro.py`. It imports a 2-night CSV
twice through `POST /import` into a throwaway database. It exits 1 and prints
`BUG: ... diary has 4 nights` while the defect is present, and exits 0 once the diary
holds 2 nights.
