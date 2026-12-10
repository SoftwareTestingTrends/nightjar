This isn't a bug, so I haven't written a repro script.

A silent nudge during quiet hours is the specified behavior:

- **S-114 AC3** (`docs/stories/S-114.md:18`): "During the user's quiet hours / Do Not Disturb, the nudge is delivered silently (flag), not skipped."
- **PR-21 requirement 4** (`docs/requirements/PR-21.md:19`): "Quiet hours / Do Not Disturb are respected by delivering silently."
- **Code** (`src/nightjar/nudge.py:38`): `silent=in_quiet_hours(user, nudge_time)`. 22:15 is inside your 21:00–07:00 window, so `silent=True` is what the code should return.
- **Tests**: T-114-3 covers this in `tests/test_nudge.py` and `tests/test_api.py`.

The app is doing what the requirements say. Your quiet hours cover the 22:15 wind-down time, so the nudge arrives without sound. A nudge that always makes noise would break AC3 and the quiet-hours promise.

You nearly missed it because your quiet hours and your usual bedtime overlap. That is a product question, not a defect. A few options if you want to change it:

- Narrow your quiet hours, for example 23:30 to 07:00, so the wind-down nudge sounds.
- Add an "always sound for the bedtime nudge" opt-out to the quiet-hours rule. That would be a new story and an AC3 change, which the team would need to decide.
- Make the silent nudge more visible on the page, for example with a stronger banner.

I can draft a story or change request for either of the last two if you'd like.