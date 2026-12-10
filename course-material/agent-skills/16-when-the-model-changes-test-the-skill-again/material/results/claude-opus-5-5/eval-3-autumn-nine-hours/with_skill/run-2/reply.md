This isn't a bug. The 9h is correct, so I didn't write a repro script or a bug bundle.

**Why it's 9 hours:** Daylight saving time ended in Toronto that night. At 02:00 on Sunday 1 November 2026 the clocks went back to 01:00, so the hour from 01:00 to 02:00 happened twice. Your night ran from 23:00 to 07:00 on the clock, but 9 real hours passed:

| | Local time | UTC |
|---|---|---|
| Bedtime | Sat 31 Oct 23:00 EDT (−04:00) | 1 Nov 03:00 |
| Wake | Sun 1 Nov 07:00 EST (−05:00) | 1 Nov 12:00 |
| **Elapsed** | | **9h 00m** |

**What I checked:** I logged exactly that night through the app's add-night form, against a throwaway database (not `nightjar.db`), 3 times. All 3 times it saved the night with the times above, `Night.duration` came out as `9:00:00`, and the diary page showed `9h 00m`. The duration code (`src/nightjar/models.py:52`) converts both times to UTC before subtracting, which is what the project conventions require.

**The requirement agrees:** `docs/stories/S-116.md:29` says durations are real elapsed time, so a night that crosses a daylight-saving change is an hour shorter or longer than the clock suggests. On the spring-forward night in March it works the other way: 23:00 to 07:00 shows 7h.

I didn't add a row to the defect ledger. That ledger is for defects, and this one never reproduced as a defect. The only file I wrote is a scratch script at `/tmp/nj_check.py`, outside the repo. If you think the diary should flag nights that cross a clock change, raise it with product as a feature request.