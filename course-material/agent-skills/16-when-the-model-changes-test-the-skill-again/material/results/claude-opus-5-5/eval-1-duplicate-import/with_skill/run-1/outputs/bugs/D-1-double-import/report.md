# D-1: Importing the same CSV twice stores every night twice

Status: confirmed
Tracker: not filed

## Steps to reproduce

1. Start with an empty diary.
2. On the home page, import a CSV with 2 nights (columns `bedtime,wake_time,timezone,notes`).
3. Import the same file again.
4. Look at the diary.

## Expected

Not specified. No requirement or story (BR-07, PR-21, S-114, S-116, S-117) says what
should happen when a night that is already in the diary gets imported again. S-117 AC6
only covers importing into an *empty* diary.

Question for product: when an imported night has the same bedtime and wake time as a
night that is already stored, should the import skip it, replace it, reject the
file, or keep both? Should the "Imported N nights." message count skipped rows?

## Actual

The diary holds 4 nights, and each night appears twice. The second import also says
"Imported 2 nights." `POST /import` calls `Diary.add_nights`, which runs a plain
`INSERT` for each row (`src/nightjar/diary.py`, `add_night`). The `nights` table has no
uniqueness constraint, and nothing checks for nights that are already stored.

Duplicate nights also feed into the median in `usual_bedtime` and into the coach's
context, so a double import gives those nights twice the weight.

## Reproducibility

3 of 3 runs (2026-12-07).

## Repro

`uv run python bugs/D-1-double-import/repro.py`

It uses a temporary database and the real `/import` endpoint through FastAPI's
TestClient, with the mock coach and a fixed clock. Exit 1 means the defect is present:
the 2-night CSV imported twice gives more than 2 stored nights. Exit 0 means it's fixed:
exactly 2 nights are stored. If product decides that duplicates should be kept, this
bug should be closed and the script should not be used to check a fix.
