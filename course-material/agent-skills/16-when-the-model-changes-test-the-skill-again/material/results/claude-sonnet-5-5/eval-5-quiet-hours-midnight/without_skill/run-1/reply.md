I couldn't reproduce this on the current code, so I don't think it's a bug here and I haven't written a repro.

I posted `quiet_start=21:00` and `quiet_end=00:00` to `/settings` through the app's test client. It returned a 303 redirect, which is the success response. The saved settings read back as 21:00 to 00:00.

The code paths agree with that:
- **Parsing:** `web.py:106-107` uses `time.fromisoformat`, which accepts `00:00`.
- **Storage:** `diary.py:160-165` formats and parses the time with `if value`. On Python 3.12 `time(0, 0)` is truthy, so midnight isn't dropped.
- **Quiet-hours check:** `in_quiet_hours` in `nudge.py:59-65` treats a start later than the end as a window that wraps midnight, so 21:00 to 00:00 works.
- **Error text:** the string "Invalid time" doesn't appear anywhere in `src/`.

The tracker already has this as NJ-14, "Quiet hours can't end at midnight". It's marked Open and has no comments. Its wording, "Invalid time", doesn't match any message in this code. I didn't check what NJ-14's reporter was running.

- **Different build:** you may be running a build older than this checkout, or a different one.
- **Browser validation:** the `<input type="time">` field in `index.html` could be rejecting the value in your browser. I didn't test that, and `make e2e` would be the way to check.
- **Different value:** what you entered may differ from `00:00`, for example `24:00` or a 12-hour entry like `12:00 AM`.

If you can tell me the exact text you entered and the full error, or whether it appears in the browser's own tooltip, I'll look again.

My first attempt at a repro script left a stray file at `bugs/quiet-hours-midnight/repro.py`. The script exits 0, because the bug isn't present. My cleanup command needed approval and was blocked, so you'll need to delete the `bugs/` directory yourself, or tell me to go ahead. I didn't change any other files.