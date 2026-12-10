This isn't a bug, so I didn't write a repro script or a bundle.

The diary is behaving as specified. Story S-116 AC1 says: "A night belongs to its 'night of' date as shown in the diary (a 00:15 bedtime on Sunday counts as Saturday night)." The code in `src/nightjar/models.py:43-45` does the same thing. `night_of` takes the local bedtime, subtracts 12 hours, and uses that date. So 00:15 on Sun 15 Nov becomes 12:15 on Sat 14 Nov, which gives "Sat 14 Nov". The project's test-case notes (TC-116-8) and `test_night_of_is_the_evening_the_night_began` also expect this.

I checked by running the test (9 passed, including the night-of test) and by building the exact case: bedtime 00:15 Sun 15 Nov 2026 in America/Toronto gives `night_of` = 2026-11-14.

If you think the labelling rule itself is wrong, that's a product decision and would need a change to S-116 AC1 first. I haven't touched `bugs/ledger.md` because the skill only defines ledger rows for reports that were checked and failed to reproduce, and you asked for no bundle here.