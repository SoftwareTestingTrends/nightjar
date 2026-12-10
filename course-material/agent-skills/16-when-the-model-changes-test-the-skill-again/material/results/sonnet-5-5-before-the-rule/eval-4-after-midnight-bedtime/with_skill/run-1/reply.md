Documented, intended behavior (the column is "Night of", docstring and test and S-116 all say so). Not a bug, so I'm writing no repro, bundle or ledger row.

**Not a bug.** The diary column is headed **"Night of"**, and it shows the evening the night *began*. Your 00:15 bedtime on Sunday 15 Nov belongs to the night that started Saturday evening, so the diary shows Sat 14 Nov. That is what the design says:

- `src/nightjar/models.py:44`: "a 00:15 bedtime on Sunday is Saturday night."
- `tests/test_diary.py:81` checks this rule explicitly.
- `docs/stories/S-116.md` says a night belongs to its "night of" date as shown in the diary, and gives the 00:15 case as the example.

I didn't run anything, since the code and docs show the behaviour is deliberate.

If the label is what trips people up, that's a UX or copy suggestion rather than a defect. Something like "Night starting" or a tooltip could help. That would be a change request for the team to decide on.