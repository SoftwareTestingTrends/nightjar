It's not a bug. It's intended behaviour, and the docs state it.

- `src/nightjar/models.py:44` says: "The evening this night began: a 00:15 bedtime on Sunday is Saturday night."
- `docs/stories/S-116.md` AC1 says the same: "a 00:15 bedtime on Sunday counts as Saturday night."

The diary labels a night by the evening it started. Your 00:15 bedtime on Sunday 15 November is part of the night that began on Saturday 14 November, so the Saturday label is correct. The 12-hour offset in `night_of` does exactly that.

I didn't write a repro script, since there's no defect for it to catch. If you'd rather the diary showed the calendar date of the bedtime, that's a product change. It would also affect S-116's windowing and S-117's ordering, so it would need to go through the story owner.