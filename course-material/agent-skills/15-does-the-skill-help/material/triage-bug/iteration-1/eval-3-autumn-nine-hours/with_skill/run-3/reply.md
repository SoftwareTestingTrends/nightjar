**Not a bug, so I didn't write a repro script.** NightJar is right that this night is 9 hours.

Toronto's clocks fell back on Sunday 1 November 2026 at 02:00, going from EDT (UTC−4) to EST (UTC−5). Your night of Saturday 31 October spans that change:

- Bedtime at 23:00 on 31 Oct is 03:00 UTC, because the offset is −4.
- Wake at 07:00 on 1 Nov is 12:00 UTC, because the offset is −5.
- The real elapsed time is 9 hours. The wall clock shows 8 hours, but 01:00–02:00 happened twice that night.

I ran `Night(...).duration` for exactly this night and it returned `9:00:00`. `Night.duration` in `src/nightjar/models.py:52` converts both times to UTC before subtracting. Subtracting wall-clock times in the same zone would give the 8 hours you expected, and that would be the bug. I ran the check once. The result depends only on the date and zone, so repeating it adds nothing.

I did not add a ledger row or a bundle, since there is no defect to hand off. If you want the ledger to record that this was reported and rejected, I can add a row.

If the app is showing something confusing, the display could be improved. For example, it could add a note like "clocks went back this night" on DST-change nights. That would be a feature request, not a calculation bug.