This isn't a bug, so I didn't write a repro script, bundle or ledger row.

On Saturday 31 October 2026 you were in bed from 23:00 to 07:00 on the clock, but the night was 9 hours long. Toronto's clocks fell back on Sunday 1 November 2026 at 02:00, when the time went from EDT (UTC−4) to EST (UTC−5). That hour happened twice, so you really did spend 9 hours in bed.

I checked this by building that night and reading `Night.duration` (`src/nightjar/models.py:52`):
- Bedtime was 23:00 at UTC−4 and wake time was 07:00 at UTC−5.
- `duration` returned `9:00:00`.

`duration` subtracts in UTC on purpose, so the extra hour is counted. Subtracting the wall-clock times would give the 8 hours you expected, and `CLAUDE.md` lists that as a known mistake.

If the app should show something different for a night that crosses a clock change, that is a product decision. One option is a note such as "includes the extra hour from the clock change". I can write that up as a question for product if you want.