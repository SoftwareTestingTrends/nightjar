It isn't a bug. The diary is doing what the spec says.

I ran `Night` with your bedtime (Sunday 15 Nov 2026, 00:15 Toronto). It gives `night_of = 2026-11-14`, which is Saturday. The code does this on purpose:

- `Night.night_of` in `src/nightjar/models.py` subtracts 12 hours from the local bedtime before taking the date. Its docstring reads: "a 00:15 bedtime on Sunday is Saturday night."
- `tests/test_diary.py::test_night_of_is_the_evening_the_night_began` asserts that a 00:15 bedtime on 8 March is the night of 7 March.
- Story S-116, AC1, says a 00:15 bedtime on Sunday counts as Saturday night. The `write-test-cases` skill's example TC-116-8 expects the same thing.

The "Night of" column in the diary is meant to show the evening the night began, not the calendar date of the bedtime. A 00:15 bedtime is still the tail end of Saturday night.

I didn't write `bugs/<name>/repro.py`, since there is no defect to reproduce. If you want the diary to show the calendar date of the bedtime instead, that's a change to the spec in S-116 and to the `night_of` tests, and I can make it if you say so.