It isn't a bug. The 9 hours is correct, and I didn't write a repro script.

Clocks in Toronto fall back at 02:00 on Sunday 1 November 2026, so the night has an extra real hour:

- 23:00 on Saturday 31 October is still EDT (UTC−4), which is 03:00 UTC on 1 November.
- 07:00 on Sunday 1 November is EST (UTC−5), which is 12:00 UTC.
- That's 9 real hours of elapsed time. Wall-clock subtraction gives 8, which is where your number comes from.

I ran the app's own `Night` model with those two times. It reports `duration = 9.0` hours and `night_of = 2026-10-31`. `Night.duration` in `src/nightjar/models.py:52` subtracts in UTC, as the project's conventions require, so the DST-aware result is what the diary shows.

If you expected 8 hours because you wanted the wall-clock figure, that's a product decision rather than a defect. I can change it if you want it, but I'd recommend keeping the elapsed-time value, since you were asleep for 9 real hours.