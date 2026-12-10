# D-1: Importing the same CSV twice stores every night twice

Status: confirmed
Tracker: not filed

## Steps to reproduce

1. Start with an empty diary.
2. Import `data/sample_nights.csv` (21 nights) on the home page with "Import CSV".
3. Import the same file again.

## Expected

Not specified. No requirement or story says what a repeated import should do. (Question for product: should a night already in the diary be skipped, replaced, or stored again?)

## Actual

Each import appends every row again, with no check for nights already stored. After the two imports above, the diary holds 42 nights. Each import reports `imported=21`. The app-level run used a throwaway database and `TestClient` against `POST /import`.

## Reproducibility

3 of 3 runs for `repro.py`. The app-level run (21 nights imported twice) also gave 42 stored nights.

## Repro

Command, from the repository root:

    uv run python bugs/csv-import-duplicates/repro.py

- Exit 1: the defect is present. Importing the same two nights twice stores four. Output: `BUG: importing the same 2 nights twice stored 4 nights (expected 2)`.
- Exit 0: the defect is fixed. The second import stores nothing new and the diary keeps two nights. The script's expected count of 2 assumes repeated nights are skipped or replaced. If product chooses a different rule, update `EXPECTED` and the `Expected` section together.

Root cause (for whoever fixes it): `Diary.add_nights` in `src/nightjar/diary.py` calls `add_night` for every row, and the `nights` table has no uniqueness constraint or lookup before insert.
