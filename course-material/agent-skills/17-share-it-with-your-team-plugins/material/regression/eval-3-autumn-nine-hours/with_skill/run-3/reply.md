This isn't a bug, so I haven't written a repro, a bundle or a ledger row.

Clocks in Toronto went back one hour at 02:00 on Sunday 1 November 2026, when daylight saving time ended. That made the night of Saturday 31 October 25 hours long. Going to bed at 23:00 (UTC−4) and waking at 07:00 (UTC−5) is 9 hours elapsed. The 8 hours you counted is the difference between the two clock readings, and that ignores the extra hour.

I checked this by building a `Night` for those times in `America/Toronto`. The two offsets came out as −4h and −5h, `Night.duration` returned `9:00:00`, and `night_of` returned 2026-10-31. `Night.duration` converts both times to UTC before subtracting (`src/nightjar/models.py:52`), which is the approach `CLAUDE.md` asks for.

If you'd like the diary to show the wall-clock span (8h) instead, say so. That would be a product decision, and it would mean showing less sleep than actually happened.