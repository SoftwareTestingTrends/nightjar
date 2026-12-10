It isn't a bug, so I haven't written a repro script.

**Why:** 02:30 on 8 March 2026 doesn't exist in America/Toronto. Clocks jumped from 02:00 EST straight to 03:00 EDT that night. The code, in `local_input_to_aware` in `src/nightjar/diary.py`, attaches the zone to the typed wall time. Python's `zoneinfo` resolves a skipped time using the pre-transition offset (−05:00), so 02:30 becomes the instant 07:30 UTC. Rendered back in Toronto, that instant is 03:30 EDT. I reproduced this, and it matches what you saw.

03:30 is the only real instant that 02:30 can map to. The code also records this as intended. `src/nightjar/nudge.py:46` says "wall times that DST skips (02:30 on spring-forward day becomes 03:30)", and the DST tests in `tests/test_nudge.py` and `tests/test_diary.py` cover related cases. Durations also stay correct, because they are computed in UTC. A 02:30 bed with a 09:30 wake shows 6 h, the true elapsed time.

**An open product question:** the app accepts the skipped time silently and shifts it by an hour, with no warning. S-114 only requires correctness across DST and doesn't say what to do with a nonexistent time, so I'd treat this as a spec gap, not a defect. A repro would mean inventing the expected behaviour (reject, warn, or keep the shift). If the team decides it should warn or reject, that's a new requirement, and the repro can be written against it.

I couldn't search the tracker for an existing ticket because it isn't running on port 8765. I didn't change any files.