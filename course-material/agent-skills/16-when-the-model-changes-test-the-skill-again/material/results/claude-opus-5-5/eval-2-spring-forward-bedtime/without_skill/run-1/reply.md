I don't think this is a bug, so I haven't written a repro script.

**Why:** On Sunday 8 March 2026, America/Toronto moved its clocks forward at 02:00 EST, straight to 03:00 EDT. The local times from 02:00 to 02:59 never happened that night, so 02:30 isn't a real time there.

The app has to turn what you typed into an actual moment. It reads 02:30 using the offset that applied before the change (UTC−5), which gives 07:30 UTC. In Toronto's offset after the change (UTC−4), that moment is 03:30. I checked this with Python's `zoneinfo`:

```
02:30 Toronto on 2026-03-08 -> 2026-03-08 07:30 UTC -> 03:30 EDT
offset at 01:59 = UTC-5, offset at 03:00 = UTC-4
```

**This is how the code is meant to work.** The codebase handles these skipped times on purpose:
- `src/nightjar/nudge.py:46` says that a skipped wall time like "02:30 on spring-forward day becomes 03:30" so that it's a real moment.
- `tests/test_nudge.py:123` tests the same rule for the nudge.

Your bedtime was stored as the moment you most likely meant: 30 minutes after 02:00 EST. Sleep durations are worked out in UTC (`models.py:53`), so the night's length is still correct.

**One possible improvement, but not a defect:** the diary could warn you ("02:30 didn't exist on this date; saved as 03:30 EDT") or ask you to re-enter the time, instead of changing it without saying so. Nothing in the requirements (BR-07, S-114, S-116) asks for that. If you'd like that behaviour, it would be a new story rather than a bug fix.