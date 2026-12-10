That's not a bug, so I haven't written a repro script.

The diary sorts each night under the evening it started, not the calendar day you got into bed. The "Night of" column in the diary means exactly that. Going to bed at 00:15 on Sunday 15 November belongs to Saturday night, so **Sat 14 Nov** is the intended result.

This is in the code and the spec:

- **Code:** `src/nightjar/models.py:43-45`. `Night.night_of` takes your local bedtime, subtracts 12 hours and uses that date. Its docstring gives your example: *"a 00:15 bedtime on Sunday is Saturday night."* 00:15 Sun 15 Nov minus 12 h is 12:15 Sat 14 Nov, which gives Sat 14 Nov.
- **Spec:** `docs/stories/S-116.md:17-18` (AC1) says a night belongs to its "night of" date as shown in the diary, *"a 00:15 bedtime on Sunday counts as Saturday night."*
- **Tests:** `tests/test_diary.py:81` (`test_night_of_is_the_evening_the_night_began`) checks the same rule. Test case TC-116-8 uses your exact date and time and expects "night of Sat 14 Nov".

Sleep diaries usually work this way, because otherwise one evening's sleep would land on two different dates depending on whether you went to bed before or after midnight.

If you think the column should show the calendar date of the bedtime, that would be a change to the requirement, not a bug fix. It would need a product decision, since S-116's weekly summary relies on the current rule.