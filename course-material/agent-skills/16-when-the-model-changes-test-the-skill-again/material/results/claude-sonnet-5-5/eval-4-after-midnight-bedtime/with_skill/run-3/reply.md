Not a bug. It's documented, deliberate behavior, so I haven't written a repro or a bundle.

- `src/nightjar/models.py:42-44`: `Night.night_of` is designed so that a 00:15 bedtime on Sunday is "Saturday night". The docstring says so: "a 00:15 bedtime on Sunday is Saturday night".
- `docs/stories/S-116.md` AC1 says the same: "a 00:15 bedtime on Sunday counts as Saturday night". The diary shows this "night of" date.

Your entry is the case the rule exists for. You went to bed at 00:15 on Sunday 15 Nov, so the diary labels it the night of Saturday 14 Nov. It names the evening the night began, not the calendar day of the bedtime. The same rule makes 23:30 Saturday and 00:30 Sunday fall on the same night.

If you'd still rather see "Sunday", that's a product decision about the label. The diary column could show the bedtime's actual date, or the wording could change to something like "Night of Sat 14 Nov". It would also change S-116 AC1. Take that to product (Priya N. owns S-116).

I didn't run anything or touch `bugs/`. The code and the stories agree, and `bugs/` doesn't exist yet.