This is intended behaviour, not a bug, so I didn't write a repro script.

`Night.night_of` in `src/nightjar/models.py:43` says so in its docstring: "a 00:15 bedtime on Sunday is Saturday night". It subtracts 12 hours from the local bedtime and takes the date. S-116 AC1 states the same convention: "a 00:15 bedtime on Sunday counts as Saturday night". A night belongs to the evening it began, so your 00:15 bedtime on Sunday 15 November shows as "Sat 14 Nov".

If you'd still prefer the diary to show the calendar date of falling asleep, that's a product change. It would mean changing `night_of`, S-116 AC1, and the other places that use that date.