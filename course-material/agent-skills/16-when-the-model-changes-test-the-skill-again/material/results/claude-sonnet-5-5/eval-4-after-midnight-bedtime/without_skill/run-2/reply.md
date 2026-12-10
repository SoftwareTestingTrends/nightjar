This isn't a bug, so I haven't written a repro script.

The diary labels each night by the evening it began, and that is deliberate. `Night.night_of` in `src/nightjar/models.py:43` says so in its docstring: "a 00:15 bedtime on Sunday is Saturday night." It works by subtracting 12 hours from the local bedtime and taking the date. Your 00:15 on Sunday 15 November becomes 12:15 on Saturday 14 November, so the row reads "Sat 14 Nov".

The stories agree. S-116 AC1 says "a 00:15 bedtime on Sunday counts as Saturday night". This is how people usually talk about it too: going to bed just after midnight is still "Saturday night".

If you'd rather the diary show the calendar date you fell asleep, that would be a product change to the "night of" convention. It would also affect the coach's summaries and S-116/S-117. I can look at what that would involve if you want.