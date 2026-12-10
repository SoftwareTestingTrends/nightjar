This isn't a bug, so I haven't written a repro script.

Daylight saving time ends in America/Toronto on Sunday 1 November 2026, at 02:00, when clocks go back to 01:00. Your night of 31 October into 1 November therefore had an extra hour. Bed at 23:00 is UTC-4 and wake at 07:00 is UTC-5. I checked this, and the real elapsed time is exactly 9:00:00.

NightJar already calculates it this way. `Night.duration` in `src/nightjar/models.py:52` converts both times to UTC before subtracting, so the extra hour is counted. The "8 hours" you expect is the wall-clock difference between 23:00 and 07:00. That wall-clock subtraction is the mistake `CLAUDE.md` warns agents about.

If you'd rather the app showed wall-clock hours on DST-change nights, that would be a product decision, not a fix. Tell me if you want that.