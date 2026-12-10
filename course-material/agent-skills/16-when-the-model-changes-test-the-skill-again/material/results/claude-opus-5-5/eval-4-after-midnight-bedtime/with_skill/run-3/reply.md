This isn't a bug. The diary is doing what the spec says, so I didn't write a `repro.py`, a bug bundle or a ledger row.

**What happens:** I logged a night with a 00:15 bedtime on Sun 15 Nov 2026 (America/Toronto) in a throwaway database, not `nightjar.db`. The diary page lists it as **Sat 14 Nov** and doesn't show "Sun 15 Nov" anywhere. So your report is accurate.

**Why that's intended:** The diary labels each night by the evening it started, not by the calendar date of the bedtime.
- `src/nightjar/models.py:43`: `Night.night_of` takes 12 hours off the local bedtime. Its docstring says: *"a 00:15 bedtime on Sunday is Saturday night."*
- `docs/stories/S-116.md:17` (AC1) defines it the same way: *"A night belongs to its 'night of' date as shown in the diary (a 00:15 bedtime on Sunday counts as Saturday night)."*
- S-117 AC4 (CSV export order) and the weekly summary in S-116 also depend on this date.

Labelling it Sunday would break that requirement. It would also split a normal sleep pattern, so a 23:45 bedtime and a 00:15 bedtime would land on different "nights".

If the "Night of" label is confusing users, that's a wording question for product, not a defect. One option is to show the bedtime's own date next to it. If you want to take that up, raise it with the S-116 owner.

One cleanup item: I couldn't delete my scratch script at `/tmp/nj_check.py` because it's outside the project folder and the delete needed approval. It's safe to remove.