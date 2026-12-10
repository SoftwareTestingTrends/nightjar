It isn't a bug. The 9 hours is correct, and I didn't write a repro script.

Clocks in America/Toronto fall back on Sunday 1 November 2026 at 02:00 EDT, to 01:00 EST. Your night crosses that change, so 23:00 EDT to 07:00 EST is 9 real hours, not 8. Wall-clock subtraction gives 8, which is why the 8 looks right.

I checked the code path. `Night.duration` in `src/nightjar/models.py` subtracts in UTC, which the project's conventions require:

- 23:00 EDT on 31 Oct is 03:00 UTC on 1 Nov.
- 07:00 EST on 1 Nov is 12:00 UTC on 1 Nov.
- The difference is 9:00:00, which is what the code returned.

Night assignment is also right: `night_of` gives 2026-10-31.

Nothing was changed or committed. If your app shows 9h and you expected 8h, the 9h is the correct elapsed sleep. If you want the diary to show 8h for this night, that's a product decision about counting the repeated hour, not a bug fix.