This isn't a bug, so I haven't written a repro script or a bundle.

I reproduced what you saw. A 00:15 bedtime on Sunday 15 Nov 2026 is shown as "Night of Sat 14 Nov". That is the intended behaviour:

- `Night.night_of` in `src/nightjar/models.py:43` is documented as "The evening this night began: a 00:15 bedtime on Sunday is Saturday night." It subtracts 12 hours from the local bedtime on purpose.
- Story S-116 AC1 (`docs/stories/S-116.md`) says the same: "a 00:15 bedtime on Sunday counts as Saturday night". S-117 AC4 orders the diary by these "night of" dates.

The column is headed "Night of", so it names the evening the night began. It doesn't name the calendar date you fell asleep on. The diary does show the real bedtime in the "Bed" column, so the 00:15 time is not lost.

If the heading is confusing, that is a copy or UX question for product. Something like "Evening of" or showing the actual bed date might read better. Changing it would also affect S-116 and S-117, so I'd treat it as a product decision rather than a defect.

I didn't touch `bugs/` or the ledger, since the contract only covers confirmed or not-reproduced defects. If you'd rather have a `not reproduced` ledger row for the record, say so.