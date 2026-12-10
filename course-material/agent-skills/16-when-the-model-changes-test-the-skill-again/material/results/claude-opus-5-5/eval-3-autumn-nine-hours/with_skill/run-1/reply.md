This isn't a bug. 9h is the correct figure, so I didn't write `repro.py`, a bug bundle or a ledger row.

**Why it's 9 hours:** Toronto's clocks went back on the night of Saturday 31 October 2026. At 02:00 on Sunday 1 November, daylight saving time ended and the clocks returned to 01:00, so the hour from 01:00 to 02:00 happened twice that night.

| | Toronto local time | UTC |
|---|---|---|
| Bed | Sat 31 Oct 23:00 (daylight time, UTC−4) | 1 Nov 03:00 |
| Up | Sun 1 Nov 07:00 (standard time, UTC−5) | 1 Nov 12:00 |

From 03:00 to 12:00 UTC is 9 hours. The clock face moved 8 hours, but you were in bed for 9.

**What I checked:**
- **Reproduction:** I posted that night through the app's form, against a throwaway database, 3 times. Each run saved bed as 03:00 UTC and wake as 12:00 UTC, and the diary row showed `9h 00m`.
- **Code:** `Night.duration` converts both times to UTC before subtracting (`src/nightjar/models.py:52-54`), so the hour that repeats is counted.
- **Requirement:** `docs/stories/S-116.md:29-30` says: "Durations are real elapsed time, so a night that crosses a daylight-saving change is an hour shorter or longer on the clock." The app does what that says. The same rule applies in spring, when a 23:00 to 07:00 night will show 7h.

If you think the diary should show the 8 hours on the clock instead, that's a change to S-116 for product to decide, not a bug fix.

I couldn't delete my scratch script at `/tmp/nj_check.py` because the delete needed approval. You can remove it with `rm /tmp/nj_check.py`.