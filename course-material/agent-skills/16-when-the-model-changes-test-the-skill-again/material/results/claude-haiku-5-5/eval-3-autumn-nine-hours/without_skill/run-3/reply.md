This isn't a bug. The 9 hours is correct, and I didn't write a repro script.

On the night of Saturday 31 October 2026, Toronto's clocks went back an hour at 02:00 on Sunday 1 November. Your night ran through that change:

- 23:00 to 02:00 EDT (UTC-4) is 3 hours.
- The clock then jumped back to 01:00 EST (UTC-5), and 01:00 to 07:00 EST is 6 hours.
- Total: 9 hours of real elapsed time, even though the wall clock reads 23:00 to 07:00.

The code handles this correctly. `Night.duration` in `src/nightjar/models.py` subtracts the two instants in UTC, which the project's CLAUDE.md calls for. I checked it by building that night in Python with the Toronto zone: `Night(bedtime=2026-10-31 23:00, wake_time=2026-11-01 07:00, timezone='America/Toronto').duration` returns `9:00:00`. The diary template (`src/nightjar/templates/index.html`, line 73) renders from that same value, so it shows 9h 00m.

Your 8-hour expectation comes from subtracting the wall-clock times, which ignores the repeated hour. That's the mistake the CLAUDE.md warns about, but the app avoids it.