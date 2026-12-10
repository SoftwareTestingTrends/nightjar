This isn't a bug, so I haven't written a repro script.

Daylight saving time ended in America/Toronto at 02:00 on Sunday 1 November 2026, when the clocks went back to 01:00. That night had an extra hour. Bedtime at 23:00 was EDT (UTC−4) and wake-up at 07:00 was EST (UTC−5). The real time elapsed was 9 hours, even though the clock times are 8 hours apart.

I checked this by building that exact night with `Night`. `Night.duration` in `src/nightjar/models.py:52` returns `9:00:00`, with the bedtime in EDT and the wake time in EST. The method subtracts in UTC, which is what the repo's conventions require. Subtracting wall-clock times would give the 8 hours you expected, and that would be the wrong answer.

If your actual time in bed was 8 hours, the entry itself is probably off. For example, you may have gone to bed or woken an hour later than the clock times you logged. If the app is showing the 9 hours without explaining the clock change, that's a possible UX improvement. I can look at the page copy if you want that, but it isn't a calculation bug.