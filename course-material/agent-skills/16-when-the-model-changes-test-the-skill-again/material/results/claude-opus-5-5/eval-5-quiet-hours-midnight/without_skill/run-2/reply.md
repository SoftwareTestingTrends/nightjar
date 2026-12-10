I couldn't reproduce this, so I didn't write a repro script. Setting quiet hours from 21:00 to 00:00 works in the current code.

**What I tried** (each against a fresh, throwaway database):
- **Posting the form directly** to `/settings` with `quiet_start=21:00, quiet_end=00:00`: the app redirected normally with no error and saved 21:00 to 00:00. I tried 21:00–07:00, 00:00–07:00 and 23:00–00:30 the same way, and all were accepted.
- **Filling in the actual settings form in a real browser (Chromium):** the browser accepted the times, the save went through, and the "to" field showed `00:00` after the page reloaded.

The code agrees. The app reads each time with `time.fromisoformat` (`src/nightjar/web.py:106-107`), which accepts `00:00`. The time is stored as `"00:00"` and read back correctly. The quiet-hours check (`nudge.py:59-65`) handles a window that crosses midnight, so a nudge at, say, 22:15 would be marked silent.

**Where the report may come from:**
- The team tracker already has this as **NJ-14** ("[Settings] Quiet hours can't end at midnight", still Open). It says the app rejects it with "Invalid time". The current code doesn't, so that ticket may be out of date. It would be worth rechecking it and closing it if nobody can reproduce it.
- One thing that would still give an error: typing **`24:00`** instead of `00:00`, for example through the API. Python's time parser rejects `24:00` with "Invalid isoformat string". I didn't test this myself. If that's what the person typed, accepting `24:00` would be a small feature request, not this bug.

If you can share exactly what was entered, or which browser and page showed the error, I can look again.