It isn't a bug, so I didn't write a repro script.

The diary is working as designed. A night is labelled with the evening it began, not the calendar date of the bedtime. The code says so in `src/nightjar/models.py`: "a 00:15 bedtime on Sunday is Saturday night". It computes `night_of` as the local bedtime minus 12 hours, so 00:15 Sunday 15 November becomes 12:15 Saturday 14 November, which gives Saturday 14 November. I ran that calculation on your exact night and got `2026-11-14 Saturday`.

The spec agrees. `docs/stories/S-116.md` (AC1) says a 00:15 bedtime on Sunday counts as Saturday night. There is also a test, `test_night_of_is_the_evening_the_night_began` in `tests/test_diary.py`, that asserts the same thing.

If you'd rather the diary show the calendar date of the bedtime, that's a change to the requirement, not a bug fix. It would also affect S-116's window and the "Night of" column in the diary table. I haven't made that change.