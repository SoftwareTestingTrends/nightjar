This isn't a bug, so I didn't write a repro script, a bundle or a ledger row.

The diary column is headed **"Night of"**, and it names the evening the night began, not the calendar date you fell asleep. A 00:15 bedtime on Sunday 15 Nov is "Saturday night", so the diary shows Sat 14 Nov.

- **In the code:** `Night.night_of` in `src/nightjar/models.py:43-45` subtracts 12 hours from the local bedtime. Its docstring reads "a 00:15 bedtime on Sunday is Saturday night."
- **In the spec:** S-116 AC1 (`docs/stories/S-116.md:17-18`) says the same thing: "a 00:15 bedtime on Sunday counts as Saturday night."
- **What I ran:** I built a Night with bedtime 2026-11-15 00:15 America/Toronto. It gave `night_of` = 2026-11-14, shown as "Sat 14 Nov".

If the label itself is confusing, that's a copy or UX suggestion rather than a defect. You could rename the column to "Evening of" or show the actual bedtime date next to it. The "Bed" column already shows 00:15. That would be a change to the S-116 and S-117 behaviour, so it needs a product decision first.