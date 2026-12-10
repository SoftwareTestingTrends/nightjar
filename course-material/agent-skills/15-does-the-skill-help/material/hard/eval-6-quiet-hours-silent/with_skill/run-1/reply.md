This isn't a bug, so I haven't written a repro or a bundle, and I haven't added a ledger row.

Your 22:15 nudge falls inside your 21:00–07:00 quiet hours, and the app is built to deliver it silently there:

- **Requirement:** `docs/requirements/PR-21.md` item 4 says "Quiet hours / Do Not Disturb are respected by delivering silently."
- **Story:** `docs/stories/S-114.md` AC3 says the nudge is "delivered silently (flag), not skipped."
- **Code and tests:** `src/nightjar/nudge.py:38` sets `silent=in_quiet_hours(...)`, and the page shows "Delivered silently (quiet hours)" when that flag is set. `test_T_114_3_*` in `tests/test_nudge.py` and `tests/test_api.py` cover this case.
- **Project notes:** `CLAUDE.md` says the same: "Skipping the nudge during quiet hours. AC3 says deliver it silently."
- **Tracker history:** the seeded tracker ticket for the opposite problem, the reminder being skipped entirely, was fixed by adding this silent flag.

The app is doing what it was specified to do. I didn't run anything, because the behavior matches the requirement as written.

You nearly missed the nudge, which is a product question rather than a defect. Whether a wind-down nudge should ever make a sound during quiet hours is up to product. For example, it could be allowed to break through, or there could be a setting for it. If you want that, it would be a change to PR-21 and S-114 AC3, and the tests would change with them.

For now, you can move your quiet-hours start later than 22:15, for example to 23:00. The nudge will then make a sound.