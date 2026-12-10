This isn't a bug, so I haven't written a repro script.

The diary labels a night by the evening it began, not by the calendar date of the bedtime. `Night.night_of` in `src/nightjar/models.py:43` does this on purpose. Its docstring says "a 00:15 bedtime on Sunday is Saturday night." It subtracts 12 hours from the local bedtime and takes the date. Your 00:15 on Sunday 15 November therefore shows as Saturday 14 November.

Story S-116 (`docs/stories/S-116.md`, AC1) states the same rule: "a 00:15 bedtime on Sunday counts as Saturday night."

This is the usual way sleep diaries work. Without it, a 23:30 bedtime and a 00:30 bedtime would land on different days even though they're the same night's sleep.

If the label is confusing, that's a copy or UX question, not a defect. You could change the column header to something like "Night of" or show "Sat night → Sun". That would be a change request, and it would need a requirement change because S-116 currently specifies the existing behaviour.