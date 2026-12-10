No, this isn't a bug, so I haven't written a repro script.

**Why 02:30 shows as 03:30:** 8 March 2026 is the day clocks spring forward in America/Toronto. At 02:00 EST they jumped straight to 03:00 EDT, so 02:30 never happened that night.

When you enter that time, the app reads 02:30 with the offset that was in force just before the change (−05:00). That gives 07:30 UTC, which is the moment a clock that hadn't changed yet would have shown as 02:30. The diary saves times in UTC and shows them in that night's time zone, and 07:30 UTC is 03:30 EDT. So it's the same moment, written the only way a Toronto clock could actually show it.

**The data is still correct.** I ran the app's own input conversion on your entry:
- Bedtime 02:30 → stored as `2026-03-08T07:30:00+00:00`, which displays as 03:30 EDT.
- With a wake time of 09:30, the logged sleep is **6 h 00 min**, which is right because the clock lost an hour. A 01:30 bedtime with the same wake time gives 7 h 00 min, also right.

This matches how the project already treats times that don't exist. The nudge code (`src/nightjar/nudge.py:46`) says on purpose that "02:30 on spring-forward day becomes 03:30" so the result is a real moment in time. No requirement or story (BR-07, PR-21, S-114/116/117) says such entries should be rejected or handled any other way.

**One thing you could change:** the form shifts the time without telling you, which can look like a mistake. A small fix would be to show a note on the add-night form like "02:30 doesn't exist on this date (clocks went forward); saved as 03:30 EDT", or to reject the entry. If the team wants that, it would be a new requirement rather than a defect.