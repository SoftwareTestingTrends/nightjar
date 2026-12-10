This isn't a bug, so I haven't written a repro or a bundle, and the ledger is unchanged.

I logged a 00:15 bedtime on Sunday 15 Nov 2026 and the diary showed "Sat 14 Nov". That matches the design:

- **Code:** `Night.night_of` in `src/nightjar/models.py:43` is documented as "the evening this night began: a 00:15 bedtime on Sunday is Saturday night". It subtracts 12 hours from the local bedtime and takes the date.
- **Requirements:** S-116 AC1 says the same thing: "a 00:15 bedtime on Sunday counts as Saturday night". The diary and the weekly summary both use this rule, so it's a deliberate convention.

It does look odd if you read the row as "the date I went to bed". If you'd prefer the diary to label a night by the calendar date of the bedtime, that's a product decision. It would also change the S-116 window logic and the coach's prompt text, which uses the same date. Raise it with the product owner as a change request, not a bug.