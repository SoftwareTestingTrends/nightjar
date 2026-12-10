I couldn't reproduce this, so I don't think it's a bug in the current code. I also left no repro script, apart from a probe file I couldn't delete (see below).

**What I tested:** I sent `POST /settings` with `quiet_start=21:00` and `quiet_end=00:00` to a fresh throwaway database, using the app's own test client.
- The app accepted it with a 303 redirect.
- It saved `21:00:00` and `00:00:00`.

**What I read in the code:**
- `src/nightjar/web.py` parses both times with `time.fromisoformat`, which accepts `00:00`.
- `in_quiet_hours` in `src/nightjar/nudge.py` treats a start later than the end as a window that wraps midnight. So 21:00–00:00 is handled correctly.
- The message "Invalid time" doesn't appear anywhere in `src/`.

**Where the report probably came from:** `tools/tracker/seed.json` has an entry saying "21:00 to 00:00 is rejected with 'Invalid time'. Entering 23:59 works." I didn't query the live tracker, so I don't know whether that entry has been updated or closed. Either someone has already fixed the problem, or the error comes from somewhere I didn't test.

**What would change my answer:** I only tested the server side. A browser's own time-field validation, or an older running build, could still show that message. If you see it in the browser, send me the exact text and what you typed (for example, whether the page was showing 12:00 AM) and I'll check the page itself.

**Cleanup needed:** I created `bugs/quiet-hours-midnight/repro.py` to test this, and my delete command was blocked pending your approval. It exits 0, so it isn't a valid bug repro and shouldn't stay. Please remove it with `rm -r bugs`, or let me run that.