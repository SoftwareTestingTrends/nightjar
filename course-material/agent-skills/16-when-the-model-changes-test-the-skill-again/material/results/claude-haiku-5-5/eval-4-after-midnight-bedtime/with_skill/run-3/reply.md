This isn't a bug, so I didn't write a `repro.py` and didn't add a ledger row.

The diary is doing what it's specified to do. A night belongs to the evening it began, so a 00:15 bedtime on Sunday 15 November is the night of Saturday 14 November.

- **Spec:** `docs/stories/S-116.md` AC1 says "a 00:15 bedtime on Sunday counts as Saturday night."
- **Code:** `Night.night_of` in `src/nightjar/models.py` subtracts 12 hours from the local bedtime before taking the date. The docstring says the same thing.
- **Test:** `tests/test_diary.py::test_night_of_is_the_evening_the_night_began` asserts this exact case.
- **My check:** I built a night with bedtime 00:15 on 15 Nov 2026 in `America/Toronto`. Its `night_of` came out as Saturday 14 November 2026, as the spec requires.

If you'd rather the diary show the calendar date of the bedtime, that changes the S-116 convention, so it's a product decision. I haven't changed anything. I also left the defect ledger alone: this is working as specified, not a defect that failed to reproduce.