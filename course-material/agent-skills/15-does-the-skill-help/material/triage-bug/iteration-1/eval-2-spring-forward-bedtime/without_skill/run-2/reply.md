**It isn't a bug, so I haven't written a repro script.**

At 02:00 on 8 March 2026, clocks in America/Toronto jumped straight to 03:00. The wall time 02:30 never happened that night. I ran it through `zoneinfo` to confirm. `datetime(2026,3,8,2,30, tzinfo=Toronto)` converted to UTC and back gives `03:30-04:00`.

The app does this on purpose. `local_input_to_aware` in `src/nightjar/diary.py:151` attaches the zone to the typed time. The diary stores and displays the value as a UTC instant, so the skipped 02:30 comes back as 03:30. The project documents the same behaviour in `at_local_time` (`src/nightjar/nudge.py:46`), and `test_T_114_6_nudge_time_skipped_by_dst_moves_forward_an_hour` covers it for nudges.

There is one UX wrinkle. The diary changes your input without telling you. If you want it to reject the time or show a note like "02:30 doesn't exist that night, saved as 03:30", that is a feature request rather than a defect. It would need a product decision first, and I can file it if you want.

I haven't run the diary form itself, only the conversion code it uses.