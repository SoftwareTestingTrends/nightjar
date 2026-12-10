Not a bug. This behavior is deliberate and documented.

- `src/nightjar/models.py:44` states the rule in the `night_of` docstring: "a 00:15 bedtime on Sunday is Saturday night."
- `docs/stories/S-116.md` (AC1) says the same thing: "a 00:15 bedtime on Sunday counts as Saturday night."

The diary labels a night by the evening it began. Going to bed at 00:15 on Sunday 15 November is the night that started on Saturday 14 November, so "Sat 14 Nov" is correct. The code does this by subtracting 12 hours from the local bedtime and taking the date.

I didn't write a `repro.py`, since there is no defect to reproduce. If you'd rather the diary label by calendar date of bedtime, that would be a product change to S-116 and `night_of`, not a bug fix. The row could also show both dates, for example "Sat 14 Nov (into Sun)". Tell me if you want either of those.