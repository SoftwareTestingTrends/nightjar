**This isn't a bug, so I haven't written a repro script.**

2026-03-08 is the spring-forward day in America/Toronto. At 02:00 the clocks jump straight to 03:00, so 02:30 never happens that night. No real instant matches the time you typed.

Python's `zoneinfo` reads a nonexistent 02:30 as 02:30 EST, which is 07:30 UTC. That same instant is 03:30 EDT, which is what the diary shows. I confirmed this directly:

```
2026-03-08 02:30 America/Toronto -> 07:30 UTC -> 03:30 EDT
```

This is deliberate. The docstring of `at_local_time` in `src/nightjar/nudge.py:46` says "02:30 on spring-forward day becomes 03:30", so the result is a real instant. Story S-114 requires correct behaviour across DST. Under the project's UTC-based conventions, 03:30 is the correct display.

There is one thing you could argue is a gap, but it's a product decision and not a defect. Nothing tells you that the time you entered didn't exist and was shifted. Options would be rejecting the entry, or showing a note like "02:30 doesn't exist on this date; recorded as 03:30". If you want either one, tell me and I'll write it up as an enhancement. I haven't checked the web entry path for existing validation or messaging.