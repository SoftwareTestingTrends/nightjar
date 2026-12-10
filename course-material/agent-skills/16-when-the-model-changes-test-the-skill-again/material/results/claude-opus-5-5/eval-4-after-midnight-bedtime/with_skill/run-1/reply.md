This isn't a bug. The diary is doing what it's meant to do, so I didn't write a repro script, a bug bundle or a ledger row.

**What happens:** I created a night with bedtime 00:15 on Sunday 15 Nov 2026 in three time zones (London, New York, Tokyo). Each one showed as **night of Sat 14 Nov**, which matches what you saw.

**Why that's correct:** a night is dated by the evening it started, not the calendar day you fell asleep. Going to bed at 00:15 early Sunday morning counts as Saturday night.

- The spec says so directly. `docs/stories/S-116.md:17` says: *"A night belongs to its 'night of' date as shown in the diary (a 00:15 bedtime on Sunday counts as Saturday night)."*
- The code does the same. `src/nightjar/models.py:43` (`Night.night_of`) takes the local bedtime, moves it back 12 hours and uses that date. Any bedtime from midnight to just before noon therefore counts as the previous evening's night.

**Ledger:** none of the ledger statuses fit "working as specified". `confirmed` would mean it's a defect, and `not reproduced` would be wrong because I did see the behaviour. So `bugs/ledger.md` is unchanged.

If you think "night of Saturday" will confuse people, that's a question for product, not a defect. One option is to show the actual bedtime date next to the "night of" label.