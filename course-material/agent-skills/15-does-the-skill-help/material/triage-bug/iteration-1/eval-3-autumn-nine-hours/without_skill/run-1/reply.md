This isn't a bug, so I haven't written a repro script.

Daylight saving time in America/Toronto ends on Sunday 1 November 2026, at 02:00, when the clocks go back to 01:00. Your night of Saturday 31 October, from 23:00 to 07:00, crosses that change. The 01:00–02:00 hour happens twice, so 23:00 to 07:00 on the wall clock is 9 hours of real time.

I checked this in Python. Your bedtime is at UTC−4 and your wake time is at UTC−5. In UTC the gap is exactly 9:00:00.

`Night.duration` in `src/nightjar/models.py:52` converts both times to UTC before subtracting. That's the approach the repo's notes call for, and the 9h it gives is correct. A body in bed for those hours really slept through an extra hour on the clock.

If the diary should show the wall-clock span of 8h on DST-change nights, that would be a product decision rather than a fix. I can look at that if you want it.