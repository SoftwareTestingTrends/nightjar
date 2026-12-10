I couldn't reproduce this on the current code, so I don't think it's a bug and I'm not delivering a repro script. I did write a probe script at `bugs/quiet-end-midnight/repro.py` while testing, and I couldn't delete it because the shell asked for approval and it wasn't granted. Please remove the `bugs/` directory. It isn't part of the answer.

I posted `quiet_start=21:00` and `quiet_end=00:00` to `/settings`. It returned a 303 redirect (accepted), and the saved values read back as `21:00:00-00:00:00`.

- **Parsing:** `time.fromisoformat("00:00")` is valid, and `web.py:106-107` and `diary.py:160-165` handle midnight correctly.
- **Nudge logic:** `in_quiet_hours` treats a window that ends at 00:00 as wrapping midnight, so 21:00–00:00 gives the right silent window.

The tracker's `seed.json` has an entry describing this ("rejected with 'Invalid time'. Entering 23:59 works"). It may be stale or already fixed, so I didn't act on it.

If you still see the error, tell me the exact message and what you typed. "Invalid time" doesn't appear anywhere in this repo, so it may be coming from your browser's time input or from a different build. I can look at that if you send the details.