# [Diary] Bedtime in the skipped spring-forward hour is silently shifted to 03:30 and Slept is wrong

## Steps to reproduce
1. Log a night in zone America/Toronto with bedtime 2026-03-08 02:30 and wake time 2026-03-08 09:00.
2. Save and look at the saved night and the "Slept" value.

## Expected
02:30 does not exist on 2026-03-08 in America/Toronto (clocks jump from 02:00 to 03:00). The app should warn the user or ask them to correct the time. It should not save a different time without saying so.

## Actual
- The bedtime is saved as 03:30, with no warning.
- Slept shows 5h 30m, which is measured from the shifted bedtime.

## Notes
- Reported by the user; not yet investigated in code.
- Likely related to building the local time for a nonexistent wall time (see `at_local_time` and `Night.duration`).
- Not a duplicate: searches for "DST" and "bedtime" found only NJ-4 (quiet hours), which is unrelated.
