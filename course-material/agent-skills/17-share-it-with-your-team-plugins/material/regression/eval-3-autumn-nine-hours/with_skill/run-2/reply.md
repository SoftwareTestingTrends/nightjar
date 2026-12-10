This isn't a bug, so I didn't write a `repro.py`, a bundle or a ledger row.

Daylight saving time in America/Toronto ended on Sunday 1 November 2026. At 02:00 that morning the clocks went back to 01:00, so the hour from 01:00 to 02:00 happened twice. Your night from 23:00 (UTC-4) to 07:00 (UTC-5) was 9 hours of real elapsed time, even though the clock times are 8 hours apart.

I ran `Night.duration` three times on those exact times, and it gave `9:00:00` each time, with the night attributed to 2026-10-31. `Night.duration` in `src/nightjar/models.py` subtracts in UTC on purpose, which is what `CLAUDE.md` asks for.

If you only slept 8 hours, check what was logged. A bedtime or wake time that was entered or stored in the wrong zone would produce a different number. I can look at the stored row if you give me the entry.