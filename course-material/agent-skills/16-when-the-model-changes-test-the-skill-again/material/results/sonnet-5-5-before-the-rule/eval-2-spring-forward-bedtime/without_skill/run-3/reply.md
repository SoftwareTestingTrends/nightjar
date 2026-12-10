This isn't a bug, so I haven't written a repro script.

**Why:** Toronto clocks jumped from 02:00 straight to 03:00 on 8 March 2026. The time 02:30 never happened that night. The diary has to store a real instant, so it converts your input to UTC. 02:30 is read with the pre-change offset (EST, UTC−5), which is 07:30 UTC. Shown back in Toronto time, that is 03:30 EDT. The path is `local_input_to_aware` in `src/nightjar/diary.py:151`, then `Night.local_bedtime` in `src/nightjar/models.py:39`.

`src/nightjar/nudge.py:46-47` documents the same rule: "02:30 on spring-forward day becomes 03:30". The T-114-6 tests in `tests/test_nudge.py` cover it. Nothing in `docs/` or `CLAUDE.md` says a skipped local time should be rejected or kept as typed.

I read the code but didn't run the conversion, and I couldn't reach the tracker (connection refused), so I didn't check it for an existing report.

**A possible UX gap:** the diary shifts the time without telling you. If you want that handled differently, for example a message saying "02:30 doesn't exist on that date, saved as 03:30" or a validation error, that is a new requirement. I can write it up as an enhancement if you'd like.