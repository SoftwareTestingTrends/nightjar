I couldn't reproduce this, so I don't think it's a bug in the current code, and I haven't written a repro script.

- **Server:** I posted `quiet_start=21:00, quiet_end=00:00` to `/settings` against a fresh database. It returned a 303 redirect (success), and the saved user had `quiet_end=time(0, 0)`. A `23:59` end also saves, as expected.
- **No source for the message:** the string "Invalid time" doesn't appear anywhere in `src/`. The page has no client-side validation either. The only static file is `style.css`, and the time inputs are plain `<input type="time">`.
- **Behaviour:** `in_quiet_hours` in `src/nightjar/nudge.py:59` treats 21:00 to 00:00 as a window that wraps midnight, so it's silent from 21:00 until midnight. That is the right result.
- **Tracker:** this matches NJ-14 ("Quiet hours can't end at midnight") in `tools/tracker/seed.json`, which is still Open. The current code doesn't show that behaviour, so that ticket looks stale or already fixed. I haven't changed it.

If you're still seeing the error, the cause is probably outside this code. Possible causes are an older running server instance or a browser or locale quirk. Tell me the browser, or paste the exact page text, and I'll look again. A more likely cause is a different input than `00:00`, such as `24:00` or a 12-hour format with AM/PM, which `time.fromisoformat` would reject.

I left a scratch probe at `/tmp/probe.py`, outside the repo.