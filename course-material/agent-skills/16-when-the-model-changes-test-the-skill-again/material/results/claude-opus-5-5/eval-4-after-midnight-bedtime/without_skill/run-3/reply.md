Not a bug — that's how the diary is designed to work, so I haven't written a repro script.

The diary's "Night of" column shows the evening the night started, not the date you got into bed. A bedtime just after midnight belongs to the evening before. Going to bed at 00:15 on Sunday 15 November means you slept on Saturday night, so the diary lists it as **Sat 14 Nov**.

This is deliberate and written down in three places:

- **The code:** `src/nightjar/models.py:43-45` calculates `night_of` by taking your local bedtime, subtracting 12 hours and keeping the date. 00:15 Sunday minus 12 hours is 12:15 Saturday, which gives Saturday 14 Nov. The comment there says: *"a 00:15 bedtime on Sunday is Saturday night."*
- **The spec:** `docs/stories/S-116.md:17-18` (AC1) says *"a 00:15 bedtime on Sunday counts as Saturday night."* There's also a planned test case, TC-116-8, that uses exactly your night (bed 00:15 on Sun 15 Nov) and expects it to show as Sat 14 Nov.
- **The tests:** `tests/test_diary.py:81` (`test_night_of_is_the_evening_the_night_began`) checks this behaviour.

This rule also stops one night from being split across two dates, which would throw off the usual-bedtime and weekly-summary numbers. If you'd rather the column show the date you went to bed, that's a product change to raise with the story owner, not a code fix.