**This isn't a bug, so I haven't written a repro script.**

Toronto's clocks jumped from 02:00 straight to 03:00 on 8 March 2026. A bedtime of 02:30 on that night never happened there.

I ran the code path to check. The diary reads your input as 02:30 with Toronto's pre-jump offset (`-05:00`). That is 07:30 UTC, which is 03:30 EDT on the real clock. The diary stores UTC and converts back for display, so it shows 03:30. This is the standard `zoneinfo` result for a skipped time, and no instant is lost or shifted.

The repo treats this as intended. `at_local_time` in `src/nightjar/nudge.py:43` documents it: "02:30 on spring-forward day becomes 03:30". `tests/test_nudge.py::test_T_114_6_nudge_time_skipped_by_dst_moves_forward_an_hour` asserts the same behaviour.

The diary does change your input without telling you. `local_input_to_aware` in `src/nightjar/diary.py:151` doesn't check whether the time exists. If you'd like a warning or a validation error for skipped times, that would be a feature request rather than a defect. I can draft it if you want.

If you actually went to bed an hour after midnight by the clock, the real time is 01:30 EST. Entering 01:30 will store and display 01:30.