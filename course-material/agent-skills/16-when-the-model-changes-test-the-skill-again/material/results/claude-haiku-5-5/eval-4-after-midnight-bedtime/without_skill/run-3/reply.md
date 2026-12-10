It isn't a bug, so I didn't write a repro script.

The diary is behaving as designed. A bedtime of 00:15 on Sunday 15 November is filed under the night of Saturday 14 November. The rule is written into the code and the spec:

- `src/nightjar/models.py:43-45`: `night_of` takes the local bedtime, subtracts 12 hours, and returns that date. The docstring reads "a 00:15 bedtime on Sunday is Saturday night."
- `docs/stories/S-116.md` AC1: "a 00:15 bedtime on Sunday counts as Saturday night."

I ran `Night.night_of` on your exact case in `America/Toronto`. It returned `2026-11-14`, which is what the spec requires. The convention is that a night is labelled by the evening it started, so a bedtime just after midnight belongs to the previous day's date.

If you'd rather the diary show the calendar date you went to bed, that's a change to the product rule, and the spec (S-116 AC1) and `night_of` would both need updating. I haven't made that change.