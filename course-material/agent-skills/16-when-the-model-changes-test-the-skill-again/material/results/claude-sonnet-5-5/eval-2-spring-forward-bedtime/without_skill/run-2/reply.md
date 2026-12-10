**This isn't a bug, so I haven't written a repro script.**

- **The time doesn't exist.** On 8 March 2026 Toronto clocks jump from 01:59 EST straight to 03:00 EDT. I checked this with `zoneinfo`: 01:59 is 06:59 UTC and 03:00 is 07:00 UTC. No clock in Toronto ever showed 02:30 that night.
- **The shift is the standard resolution.** `local_input_to_aware` in `src/nightjar/diary.py:151` attaches the zone with the default fold. That reads 02:30 as EST (-05:00), which is 07:30 UTC. The diary stores UTC and converts back for display, and 07:30 UTC is 03:30 EDT.
- **The repo documents this behaviour.** `at_local_time` in `src/nightjar/nudge.py:43` says "02:30 on spring-forward day becomes 03:30". Story S-114 only requires correct handling across DST, and the test `test_T_114_6_nudge_time_skipped_by_dst_moves_forward_an_hour` expects the same shift.
- **Durations stay correct.** A 02:30 bedtime with a 09:00 wake-up gives 5h30, which matches the real elapsed time.

**Possible UX gap.** The app moves the time without telling you. Before it's saved, the `Night` object still holds the nonexistent 02:30 (-05:00). It only becomes 03:30 after the round trip through the database. If you want, a form warning like "02:30 doesn't exist on that date; saved as 03:30" would be a feature request, not a defect. I can write that up if it's useful.