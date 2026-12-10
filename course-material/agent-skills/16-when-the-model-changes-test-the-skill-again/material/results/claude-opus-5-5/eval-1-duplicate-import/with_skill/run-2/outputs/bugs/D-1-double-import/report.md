# D-1: Importing the same CSV twice stores every night twice

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Start with an empty diary.
2. `POST /import` a CSV with 2 nights (header `bedtime,wake_time,timezone,notes`).
3. `POST /import` the same file again.
4. Count the nights in the diary.

## Expected
Not specified. No requirement or story (BR-07, PR-21, S-114, S-116, S-117) says what
re-importing nights that are already in the diary should do. S-117 AC6 only covers
importing into an *empty* diary.

Question for product: when an import contains a night that is already in the diary
(same bedtime, wake time and time zone), should it be skipped, replace the existing
one, or be rejected? And should the "Imported N nights." message count skipped rows?

## Actual
The diary holds 4 nights: each night is stored twice, and the page says
"Imported 2 nights." both times. `Diary.add_nights` (`src/nightjar/diary.py`) inserts
every row with no duplicate check, and the `nights` table has no unique constraint.

Impact: a duplicated night counts twice in the usual-bedtime median (PR-21: last 14
nights, minimum 7). That can skew the nudge time and can end the cold start
early. It would also inflate the S-116 weekly summary counts once that's built.

## Reproducibility
3 of 3 runs (2026-12-07).

## Repro
`uv run python bugs/D-1-double-import/repro.py`: uses a throwaway temp database and the
real `/import` route. Exits 1 while the defect is present (prints "diary now holds 4
nights") and 0 once importing the same CSV twice leaves 2 nights.
