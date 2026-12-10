This isn't a bug, so I haven't written a repro script.

Daylight saving time ended in Toronto on Sunday 1 November 2026. At 02:00 the clocks went back to 01:00, so that night had a repeated hour. Going to bed at 23:00 and waking at 07:00 by the wall clock is 9 hours of real elapsed time, not 8.

I checked this against the code. `Night.duration` converts both times to UTC before subtracting, which is the right approach, and a night from 23:00 on 31 October to 07:00 on 1 November in America/Toronto gives `9:00:00`. `CLAUDE.md` lists this as a known pitfall, and the code handles it as intended.

If your actual sleep was shorter than that, the diary has no way to know. It only measures the time from bedtime to wake time. The extra hour is real, so you did spend 9 hours in bed.