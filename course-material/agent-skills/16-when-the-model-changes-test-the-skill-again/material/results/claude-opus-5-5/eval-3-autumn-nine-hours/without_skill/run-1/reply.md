This isn't a bug, so I haven't written a repro script. 9 hours is the right figure for that night.

Daylight saving time ended in Toronto at 02:00 on Sunday 1 November 2026, and the clocks went back to 01:00. So the hour from 01:00 to 02:00 happened twice that night:

- In bed at 23:00 EDT (UTC−4), which is 03:00 UTC
- Up at 07:00 EST (UTC−5), which is 12:00 UTC
- Time that actually passed: **9 hours**

Subtracting the clock times (07:00 − 23:00 = 8h) ignores the repeated hour. `Night.duration` in `src/nightjar/models.py:52` converts both times to UTC before subtracting, so it counts the extra hour. I ran this night through that same calculation and got `9:00:00`.

Expect the reverse on the night DST starts in spring (8 March 2027). The clocks jump forward an hour, so 23:00 to 07:00 will show 7 hours, and that will also be correct.