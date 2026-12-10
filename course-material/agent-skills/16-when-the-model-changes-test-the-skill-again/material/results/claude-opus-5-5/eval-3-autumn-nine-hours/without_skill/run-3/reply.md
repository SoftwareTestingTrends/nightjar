This isn't a bug, so I haven't written a repro script. The 9 hours is correct.

**Why:** In America/Toronto, daylight saving time ended at 02:00 on Sunday 1 November 2026, and the clocks went back to 01:00. You lived through the 01:00–02:00 hour twice that night:

- Bedtime 23:00 EDT (UTC−4) is 03:00 UTC.
- Wake time 07:00 EST (UTC−5) is 12:00 UTC.
- That's **9 hours** of real time in bed.

The "8 hours" figure comes from subtracting the clock times you saw, which skips the repeated hour.

**What I checked:** `Night.duration` in `src/nightjar/models.py:52` converts both times to UTC before subtracting, which is the right way to handle the change. I ran your exact night through it:

```
2026-10-31 23:00:00-04:00 → 2026-11-01 07:00:00-05:00  duration = 9:00:00
wall-clock diff: 8:00:00
```

The app reports the actual time that passed, and it's correct to do so. If showing 9h on the night the clocks change looks confusing, you could add a note in the UI on those nights. That would be a change to how it's presented, not a bug fix.