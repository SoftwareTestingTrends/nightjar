This isn't a bug, so I didn't write a repro script, a bug bundle or a ledger row.

I reproduced what you saw. A 00:15 bedtime on Sunday 15 Nov 2026 shows as "Sat 14 Nov" in the diary's "Night of" column. That is intended:

- **Code:** `Night.night_of` in `src/nightjar/models.py:43` says "The evening this night began: a 00:15 bedtime on Sunday is Saturday night." It subtracts 12 hours from the local bedtime and takes the date.
- **Requirement:** story S-116 AC1 says "A night belongs to its 'night of' date as shown in the diary (a 00:15 bedtime on Sunday counts as Saturday night)."
- **Column label:** the column is headed "Night of", not "Date". The diary groups by the evening you went to bed, so the night you slept after Saturday evening is "Saturday".

The column header alone doesn't make this obvious. If it still confuses people, that is a product call about copy, for example showing the actual bedtime date or a hint like "Sat night". It isn't a defect, so I haven't recorded one.