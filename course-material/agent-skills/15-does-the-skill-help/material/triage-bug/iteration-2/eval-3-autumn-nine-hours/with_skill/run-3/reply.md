This isn't a bug, so I haven't written a repro script, a bundle or a ledger row.

Clocks in Toronto fall back on Sunday 1 November 2026, at 02:00 EDT to 01:00 EST. Your night from Saturday 31 October at 23:00 to Sunday 1 November at 07:00 crosses that change, so the clock hour from 01:00 to 02:00 happens twice. That makes the night 9 hours of real elapsed time, even though the clock times are only 8 hours apart.

I checked this against the code. `Night.duration` in `src/nightjar/models.py:52` converts both times to UTC before subtracting. For your night it returned `9:00:00`. The bedtime has a UTC offset of -4h (EDT) and the wake time -5h (EST), which confirms the shift.

If you'd rather see 8h, that would be a product decision about showing wall-clock time instead of time actually slept. Nothing in the requirements asks for that. The project notes say to avoid wall-clock subtraction.