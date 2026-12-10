This isn't a bug, so I didn't write a repro script.

The diary labels each night by the evening it began. `Night.night_of` in `src/nightjar/models.py:43` subtracts 12 hours from the local bedtime and takes the date. Its docstring says: "a 00:15 bedtime on Sunday is Saturday night". Your 00:15 on Sunday 15 November therefore shows as Saturday 14 November.

This is a documented requirement, not an accident:
- `docs/stories/S-116.md` says "a 00:15 bedtime on Sunday counts as Saturday night".
- `tests/test_diary.py:81` (`test_night_of_is_the_evening_the_night_began`) checks the same rule.

The label can still look wrong, because the diary row only shows "Sat 14 Nov". It doesn't show the actual bedtime date, so nothing tells you the bedtime was after midnight on the 15th. If you'd rather see "Sunday", or want the row to read something like "Sat 14 Nov (bed 00:15 Sun)", that's a product change to the S-116 rule. I can raise it as a change request if you want.