# [Export] CSV export writes times with +00:00 instead of the night's own UTC offset

## Steps to reproduce

1. Start with an empty diary.
2. Add one night in America/Toronto: bedtime 2026-03-01 00:25 local, wake 07:30 local.
3. Export the diary as CSV (`GET /export`, or `Diary.export_csv()`).
4. Read the `bedtime` and `wake_time` values.

## Expected

S-117 AC3: "Times are ISO 8601 with the UTC offset that applied in that night's own time zone, for example `2026-03-01T00:25:00-05:00`."

## Actual

`bedtime` is `2026-03-01T05:25:00+00:00`. The instant is correct, but the offset is UTC, so the local time is lost. `wake_time` has the same problem.

## Evidence

`uv run python bugs/D-1-export-utc-offset/repro.py` exits 1 and prints:
`bedtime exported as 2026-03-01T05:25:00+00:00, expected 2026-03-01T00:25:00-05:00`

## Environment

NightJar main (a0648d1), local run, SQLite throwaway database, test data only.

## Notes

Likely cause, not fixed: `Diary.nights()` rebuilds datetimes from the UTC text, and `export_csv` (`src/nightjar/diary.py:75`) writes `night.bedtime` / `night.wake_time`. `Night.local_bedtime` / `local_wake_time` already convert to the night's zone.

Searched the tracker for: export, UTC offset, CSV timezone, CSV, offset, UTC, S-117, diary, time. No duplicate. NJ-11 (Done) is a different timezone bug (duration across DST).

Reproduced 3 of 3 times. Related: NJ-11 (different bug, same area of time zone handling).
