No, this isn't a bug, so I haven't written a repro script.

- **02:30 didn't exist.** On 8 March 2026, Toronto's clocks jump from 02:00 EST straight to 03:00 EDT. That night had no wall-clock time from 02:00 to 02:59.
- **03:30 is the real instant.** I ran the 02:30 entry through Python's `zoneinfo`. It resolves to 07:30 UTC, which is 03:30 EDT in Toronto. The diary displays that instant from the stored UTC value, so it shows 03:30 rather than the skipped time you typed.
- **The code does this on purpose.** `at_local_time` in `src/nightjar/nudge.py` says in its docstring that it converts a skipped DST time like 02:30 into the real instant, 03:30. `CLAUDE.md` and the DST requirement in `docs/stories/S-114.md` both expect this.
- **I didn't run the app.** This comes from reading the code and running `zoneinfo` directly, not from logging a night in the running diary. The model code stores instants in UTC and displays them in the night's zone, so I'd expect the same result there.

What you could reasonably ask for is a UX change. For example, the form could warn that 02:30 doesn't exist on that date, or the diary could tell the user their entry was adjusted. That would be a new requirement and nothing in the docs asks for it. I can note it as an improvement if you want.