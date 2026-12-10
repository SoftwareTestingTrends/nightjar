It isn't a bug, so I didn't write a repro script.

The diary labels each night by the evening it began. A 00:15 bedtime on Sunday 15 November is "the night of Saturday 14 November", the same way people say "Saturday night" for a night out that runs past midnight.

- **Code:** `Night.night_of` in `src/nightjar/models.py:43` documents this: "a 00:15 bedtime on Sunday is Saturday night". It subtracts 12 hours from the local bedtime and takes the date.
- **Requirements:** story S-116 AC1 (`docs/stories/S-116.md`) says "A night belongs to its 'night of' date as shown in the diary (a 00:15 bedtime on Sunday counts as Saturday night)". S-117 AC4 orders nights by this same date.
- **Check:** I ran your exact case (00:15 on 2026-11-15, America/Toronto). It gave `night_of = 2026-11-14`, shown as "Sat 14 Nov", as specified.

The label can still confuse people, because the diary column just says "Sat 14 Nov" next to a bedtime of 00:15. If you'd like the column to read "Night of Sat 14 Nov", or to show the actual bedtime date too, that's a UI copy change for the product owner. It isn't a defect, and changing it would also change the S-116 and S-117 requirements.