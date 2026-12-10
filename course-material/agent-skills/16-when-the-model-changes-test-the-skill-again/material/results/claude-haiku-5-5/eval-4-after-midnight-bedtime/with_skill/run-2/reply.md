It isn't a bug, so I didn't write `repro.py`, a bundle, or a ledger row.

The diary is behaving as specified. A night is labelled by the evening it began, so a 00:15 bedtime on Sunday 15 November is the Saturday 14 November night.

- **Spec:** Story S-116 AC1 says: "A night belongs to its 'night of' date as shown in the diary (a 00:15 bedtime on Sunday counts as Saturday night)."
- **Code:** `Night.night_of` in `src/nightjar/models.py:43` subtracts 12 hours from the local bedtime before taking the date. Its docstring states the same rule.
- **Test:** `tests/test_diary.py:81` (`test_night_of_is_the_evening_the_night_began`) checks the same case for a 00:15 Sunday bedtime. `make test`'s diary and API tests pass (20 passed).
- **Check:** I ran the real model with a 00:15 Sunday 15 Nov 2026 bedtime in Toronto. It gave `night_of` = Sat 14 Nov 2026, as intended.

If you want the diary to label nights by the calendar date of the bedtime instead, that's a change to the convention. It would need product to decide it, and it would also change S-116 AC1 and that test. I haven't changed either.