This isn't a bug, so I haven't written a repro script.

Daylight saving time ended in America/Toronto at 02:00 on Sunday 1 November 2026, when clocks went back to 01:00. That means the night you describe contains the 01:00–02:00 hour twice. Between 23:00 on Saturday 31 October and 07:00 on Sunday 1 November, 9 hours really did elapse, even though the clock times are 8 hours apart.

I confirmed this by building that night with `Night` in `src/nightjar/models.py`. `duration` returned `9:00:00`. It subtracts the two times in UTC, which is what `CLAUDE.md` asks for, so the extra hour is counted on purpose.

If you want the diary to show 8 hours on a night like this, that is a product decision about how to display it, not a calculation fix. I'd suggest adding a note to the UI, something like "includes the extra hour from the clock change". I can look at that if you'd like.