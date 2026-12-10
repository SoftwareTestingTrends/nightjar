This isn't a bug, so I haven't written a repro script, bundle or ledger row.

The diary column is headed "Night of", and it shows the evening a night began. That is how the app is meant to work:

- **Code:** `Night.night_of` in `src/nightjar/models.py:43` subtracts 12 hours from the local bedtime. Its docstring says "a 00:15 bedtime on Sunday is Saturday night."
- **Test:** `tests/test_diary.py:81` (`test_night_of_is_the_evening_the_night_began`) checks the after-midnight case.
- **Requirements:** `docs/stories/S-116.md` AC1 says "a 00:15 bedtime on Sunday counts as Saturday night." Your example matches it exactly. Test case TC-116-8 in the `write-test-cases` skill also expects "night of Sat 14 Nov" for a 00:15 bedtime on Sun 15 Nov.

So your 00:15 bedtime on Sunday 15 November appearing as Saturday 14 November is the specified behaviour.

The real problem may be that the label confuses people. A column called "Night of" next to a Sunday bedtime reads like a bug. If you want that changed, for example by showing the actual bed date or a "Sat night" label, that is a product decision about S-116. I can draft the question for product if you'd like.