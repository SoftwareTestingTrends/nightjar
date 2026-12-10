**I couldn't reproduce this in the current code, so I didn't write a `repro.py`.** A script that exits 0 today wouldn't show a bug.

- **Settings save:** I posted `quiet_start=21:00, quiet_end=00:00` to `/settings` on a clean database. It returned 303 (saved) and stored `00:00`. `23:59` also saves.
- **No "Invalid time" message:** that string doesn't exist anywhere in `src/` or the templates, and the form has no client-side validation. The only time parsing is `time.fromisoformat` in `web.py:106-107`, which accepts `"00:00"`.
- **Nudge behaviour:** 21:00–00:00 is treated as a window that wraps midnight, so quiet hours are evaluated correctly (`nudge.py:59-65`).
- **Existing ticket:** the tracker's seed data has this as NJ-14, "Quiet hours can't end at midnight" (status Open). Either it was already fixed without the ticket being closed, or it came from somewhere else.

I only tested the server side. If you still see the error in the browser, tell me which browser and the exact message. A non-standard time value from the input, or an older running instance of the app, could produce it. `make run` on current code would show whether it's a stale server.

I left a scratch probe at `/tmp/probe.py` outside the repo and changed nothing in the project.