This isn't a bug. The diary is doing what it was designed to do, so I didn't write a repro script, a bug bundle or a ledger row.

**What the app does:** I saved a night with a 00:15 bedtime on Sunday 15 Nov 2026 (America/Toronto) to a throwaway database. The diary shows it as **Sat 14 Nov**, which matches what you saw.

**Why that's intended:**
- The diary's date column (`src/nightjar/templates/index.html:75`) shows `Night.night_of`, which is meant to be the evening the night began. `src/nightjar/models.py:43-45`:
  ```python
  """The evening this night began: a 00:15 bedtime on Sunday is Saturday night."""
  return (self.local_bedtime - timedelta(hours=12)).date()
  ```
  Your exact case is the example in that comment.
- The requirements say the same thing. Story S-116, AC1 (`docs/stories/S-116.md:15-18`): *"A night belongs to its 'night of' date as shown in the diary (a 00:15 bedtime on Sunday counts as Saturday night)."* S-117 AC4 also sorts nights by this date.

Labelling a night by the evening it started is common in sleep diaries, so going to bed after midnight doesn't split your Saturday night onto Sunday. The rule is to subtract 12 hours from your local bedtime and take that date, so any bedtime before noon counts toward the previous day.

If you think the column should show the date you went to bed instead, that changes the requirement rather than fixing a bug. Product would need to decide it, since S-116's weekly summary depends on the current rule.