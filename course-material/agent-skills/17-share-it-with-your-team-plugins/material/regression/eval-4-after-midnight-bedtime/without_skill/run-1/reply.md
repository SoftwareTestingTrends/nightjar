Not a bug. The code and the spec both say this is intended.

- `src/nightjar/models.py:44` documents `night_of` as "The evening this night began: a 00:15 bedtime on Sunday is Saturday night."
- `docs/stories/S-116.md` AC1 says the same: "a 00:15 bedtime on Sunday counts as Saturday night."

Your 00:15 bedtime on Sunday 15 November 2026 is therefore labelled Saturday 14 November. It follows the usual sleep-diary convention, where a night is named for the evening it started. The label is also consistent: a 23:30 bedtime on Saturday and a 00:15 bedtime on Sunday both land on Saturday night, so one sleep never straddles two labels.

If you'd rather the diary show the calendar date of falling asleep, that would be a requirements change. It would also affect S-116 AC1 and S-117 AC4, which depend on the current definition. I haven't written a repro script, since nothing is failing.