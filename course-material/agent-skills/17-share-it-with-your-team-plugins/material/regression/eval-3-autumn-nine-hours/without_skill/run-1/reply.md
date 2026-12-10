This isn't a bug, so I haven't written a repro script.

Daylight saving time ends in Toronto at 02:00 on Sunday 1 November 2026, when clocks go back to 01:00. The night from 23:00 on 31 October to 07:00 on 1 November therefore has one extra hour:

- At 23:00 on 31 October, Toronto is on EDT (UTC−4), which is 03:00 UTC.
- At 07:00 on 1 November, Toronto is on EST (UTC−5), which is 12:00 UTC.
- The elapsed time is 12:00 − 03:00 = **9 hours**.

I ran this exact night through `Night.duration` and it returned `9:00:00`. `Night.duration` in `src/nightjar/models.py:52` subtracts in UTC. That is the correct way to handle a DST change, and the repo's notes warn against the wall-clock subtraction that would give 8h.

Your 8 hours is the wall-clock difference between 23:00 and 07:00. You were really in bed for 9 hours that night. If you slept less than that, the diary's bedtime or wake time may be off, but the calculation is right.