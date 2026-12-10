I couldn't reproduce this, so I don't think it's a bug in the app, and the repro I wrote is still on disk and needs deleting.

**What I tried.** I sent `POST /settings` with `quiet_start=21:00` and `quiet_end=00:00` to the real app, using a temp database. It returned 303 and saved `21:00:00–00:00:00`.

**Why it works.**
- `time.fromisoformat("00:00")` parses fine.
- `time(0, 0)` counts as set on Python 3.12, so the save and reload code doesn't drop it.
- `in_quiet_hours` handles a window ending at midnight. With `start <= end` false, it treats the window as wrapping midnight, so 21:00–00:00 covers 21:00 up to midnight.
- The only "invalid" errors this form can raise are a bad time zone or a time string that doesn't parse.

I didn't test the browser form itself. The page uses `<input type="time">`, which accepts `00:00`.

**Cleanup.** Because it isn't a bug, I shouldn't have left a repro. Run `rm -r bugs` to remove `bugs/quiet-hours-midnight/repro.py`; my own `rm` needed your approval and wasn't run.

**What would help.** The exact error text and what the time zone field held. A blank or mistyped time zone, for example, would show an error that looks like a time problem. If you're on a locale where the picker shows 12-hour time, "12:00 AM" may also be the thing getting entered. Send me what you see and I'll check that case. I'll write a repro if it turns out to be real.