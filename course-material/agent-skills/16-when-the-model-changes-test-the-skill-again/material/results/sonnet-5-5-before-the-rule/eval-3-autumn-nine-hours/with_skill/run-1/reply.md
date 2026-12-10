This is not a bug, so I didn't write a `repro.py`, a bundle or a ledger row.

Clocks in Toronto went back an hour on Sunday 1 November 2026. At 02:00 EDT (UTC−4) they became 01:00 EST (UTC−5), so the night of Saturday 31 October had an extra hour. Going to bed at 23:00 EDT and waking at 07:00 EST is 9 hours of elapsed time, even though the clocks show 8 hours between those two times.

I checked this three times with `Night.duration` in `src/nightjar/models.py`. It returned `9:00:00` each time. The bedtime had a UTC−4 offset and the wake time had UTC−5. This matches what `CLAUDE.md` says about DST: `duration` converts to UTC first, so it counts real elapsed time.

If you want the diary to show something else for DST nights, such as a note that the night was 9h because the clocks changed, that would be a feature request. It isn't a defect in the calculation.