**This isn't a bug, so I haven't written a repro script.**

On 8 March 2026, Toronto clocks jump from 02:00 EST straight to 03:00 EDT. The time 02:30 never happens that night, so the diary can't show it as entered.

I ran the diary's input path to see what happens:

- **Saved:** `local_input_to_aware('2026-03-08T02:30', 'America/Toronto')` gives `02:30-05:00`, which is 07:30 UTC. That's the standard way Python's `zoneinfo` treats a time in the skipped hour.
- **Displayed:** 07:30 UTC is 03:30 EDT, which is what the diary shows. The stored instant is a real moment, and it displays correctly.

The code already treats this as intended. The comment at `src/nightjar/nudge.py:46` says "02:30 on spring-forward day becomes 03:30". The tests `test_T_114_6_toronto_spring_forward_day` and `test_T_114_6_nudge_time_skipped_by_dst_moves_forward_an_hour` cover the nudge side of this. No requirement or acceptance criterion in `docs/` says the diary should handle skipped times differently.

There is a product gap, though. The web form silently moves a time you typed instead of warning you or rejecting it, and you only find out when you see 03:30. If you want that changed, for example a validation error such as "02:30 doesn't exist on 8 March in America/Toronto", that's a feature request to raise as a requirement. I haven't filed anything, and the tracker wasn't running anyway.