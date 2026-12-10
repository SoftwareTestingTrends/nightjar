That's not a bug, so I haven't written a repro script.

**Why:** 8 March 2026 is when Toronto springs forward. At 02:00 EST the clocks jump straight to 03:00 EDT, so 02:30 never existed on the clock in Toronto that night. Any real moment has to fall on one side of the jump or the other.

**What NightJar does:** When you log a time, `diary.py:153` attaches America/Toronto to "02:30" and the app stores it in UTC. A clock time that falls in the skipped hour is read using the offset from before the jump (EST, UTC−5), so it's stored as 07:30 UTC. Converted back to Toronto time for display, that's 03:30 EDT. I ran it to confirm:

```
2026-03-08 07:30:00+00:00 -> 2026-03-08 03:30:00-04:00
```

**This is on purpose:**
- The docstring on `at_local_time` (`src/nightjar/nudge.py:46`) gives this exact case: "02:30 on spring-forward day becomes 03:30" so that "the result is a real instant".
- Story S-114's requirement that times be correct across daylight-saving changes is met. 03:30 EDT is the real moment you'd reach by counting 30 minutes past 02:00 EST.
- Your sleep length isn't affected. `Night.duration` subtracts the two UTC times, so it counts the hours you actually slept.

**One small usability point:** the app moves the time to 03:30 without saying anything, which can look like a bug. You could ask for a hint in the diary such as "02:30 didn't exist on this date (DST), saved as 03:30". That would be a new feature, not a fix.