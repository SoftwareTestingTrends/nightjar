I couldn't find a bug here. 9h is the correct figure for that night, so I didn't write a `repro.py`, a bug bundle or a ledger row.

**Why:** Daylight saving time ended in America/Toronto at 02:00 on Sunday 1 November 2026, during that night. The clocks went back from 02:00 to 01:00, so the hour from 01:00 to 02:00 happened twice. That makes it a 9-hour night: 23:00 to 07:00 is 8 hours on the clock, but 9 hours passed.

| | Local time | UTC |
|---|---|---|
| Bedtime | Sat 31 Oct 23:00 EDT (−04:00) | 03:00 |
| Wake | Sun 1 Nov 07:00 EST (−05:00) | 12:00 |
| **Time in bed** | 8h on the clock | **9h real** |

**What I ran:** I added the night through the same conversion the app's form uses, saved it to a temporary database (not `nightjar.db`), and loaded the home page. The diary showed `9h 00m` and the stored duration was `9:00:00`. `Night.duration` gets this by converting both times to UTC before subtracting.

**The requirement agrees:** the S-116 non-functional requirement (`docs/stories/S-116.md:29`) says *"Durations are real elapsed time, so a night that crosses a daylight-saving change is an hour shorter or longer on the clock."*

If you think the diary should show clock time instead, that's a requirements change for product to decide.