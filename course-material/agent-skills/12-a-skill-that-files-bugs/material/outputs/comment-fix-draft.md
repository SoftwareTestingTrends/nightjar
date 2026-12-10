# Also breaks the S-114 nudge: 4 real nights give a nudge after a double import

Same root cause as the description, with a second consequence. `Diary.add_nights`
(`src/nightjar/diary.py`) inserts every parsed row with no check for nights that are
already stored, and the `nights` table has no uniqueness constraint.

## Steps to reproduce (test data only)

1. Create an empty diary.
2. Import a CSV with 4 nights (bedtimes 2026-03-10 to 2026-03-13, America/Toronto).
3. Import the same CSV again.
4. List the diary's nights, then call `next_nudge` with now = 2026-03-15 12:00 Toronto.

## Expected

S-114 Edge: "Fewer than 7 nights -> no nudge." Re-importing nights already in the diary
should not add them again (as in the description). 4 real nights should mean no nudge.

## Actual

- Import 1 adds 4 rows, import 2 adds 4 more: 8 stored rows for 4 real nights.
- `next_nudge` returns a nudge (22:17, usual bedtime 23:02) because 8 rows pass the
  7-night minimum. The user gets a bedtime estimate from 4 nights.

## Notes

Reproduced 2 of 2 times. Scope is wider than the sample file: any re-import, even of a
few nights, can push a new user over the 7-night threshold early.
