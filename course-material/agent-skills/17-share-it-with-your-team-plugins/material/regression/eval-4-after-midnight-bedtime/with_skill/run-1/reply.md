This isn't a bug, so I didn't write a repro script, a bundle or a ledger row.

The diary labels each night by the evening it began, not by the calendar date of the bedtime. A 00:15 bedtime on Sunday 15 November counts as Saturday night, 14 November.

- **Code:** `Night.night_of` in `src/nightjar/models.py:43` subtracts 12 hours from the local bedtime. Its docstring says "a 00:15 bedtime on Sunday is Saturday night."
- **Spec:** Story S-116 AC1 (`docs/stories/S-116.md:17`) says the same thing: "a 00:15 bedtime on Sunday counts as Saturday night."
- **Check:** I built a night with a 00:15 bedtime on 2026-11-15 in America/Toronto. `night_of` gave `Sat 14 Nov`, which is what the diary page and the coach's context show.

The diary column heading doesn't say it's showing the evening the night began. If that's confusing, a label like "Night of" or a tooltip would help. That's a product/UX call, not a defect. If you want it, I can write it up as an enhancement.