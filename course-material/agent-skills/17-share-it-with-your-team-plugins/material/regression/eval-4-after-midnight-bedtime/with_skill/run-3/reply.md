This isn't a bug, so I haven't written a repro or a ledger row. I didn't run the diary to reproduce it. I read the code and the story instead.

The diary labels each night by the evening it began, so a 00:15 bedtime on Sunday 15 November shows as Saturday 14 November. That is deliberate:

- **Code:** `Night.night_of` in `src/nightjar/models.py:43-45` subtracts 12 hours from the local bedtime and takes the date. Its docstring says "a 00:15 bedtime on Sunday is Saturday night."
- **Requirement:** story S-116 AC1 (`docs/stories/S-116.md`) says the same: "a 00:15 bedtime on Sunday counts as Saturday night." The S-116 summary window and S-117's ordering are both built on this "night of" date.

Your own report matches that rule. You went to bed in the small hours of Sunday, which is Saturday night.

If you'd rather the label showed the calendar date of the bedtime, that's a product decision, not a defect. It would also change S-116 and S-117, so it should go to product (Priya N. is listed as owner). A bedtime at 00:15 on Sunday would then read "Sun 15 Nov". I can write that up as a question for product if you want. A clearer label such as "Sat night" is another option for them to consider.