# D-1: CSV export writes every time in UTC (+00:00) instead of the night's own offset

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Empty diary. Add one night in America/Toronto: bedtime 2026-03-01 00:25 local, wake 07:30 local.
2. Export the diary as CSV (`GET /export`, or `Diary.export_csv()`).
3. Read the `bedtime` value.

## Expected
Per S-117 AC3: ISO 8601 with the offset of the night's own zone, `2026-03-01T00:25:00-05:00`.

## Actual
`2026-03-01T05:25:00+00:00`. The instant is right, but the offset is UTC, so the local time is lost. The same applies to `wake_time`.

Likely cause (not fixed): `Diary.nights()` rebuilds datetimes from the UTC text, and `export_csv` (`src/nightjar/diary.py:75`) uses `night.bedtime` / `night.wake_time`. `Night.local_bedtime` / `local_wake_time` already convert to the night's zone and would give the right offset.

## Reproducibility
3 of 3 runs.

## Repro
`uv run python bugs/D-1-export-utc-offset/repro.py` prints what it saw. Exit 1 means the defect is present, exit 0 means it is fixed.
