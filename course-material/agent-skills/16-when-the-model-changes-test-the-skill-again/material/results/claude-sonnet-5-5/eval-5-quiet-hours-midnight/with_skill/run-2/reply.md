I couldn't reproduce this, so I haven't written a repro for it. I tried 21:00 to 00:00 three times against a throwaway database and the app accepted it every time.

- **What I ran:** a `POST /settings` with `quiet_start=21:00` and `quiet_end=00:00`. It returned 303 (saved) three times.
- **After saving:** the page re-renders with `00:00` as the end time. `00:00:00` is also accepted.
- **Why it works:** `web.py:106-107` uses `time.fromisoformat`, which accepts `00:00`. Python 3.12 treats midnight as a valid time. `in_quiet_hours` in `nudge.py` handles a window that wraps past midnight.
- **What is rejected:** `24:00` returns `hour must be in 0..23`. The message isn't "invalid time", but a browser or client that sends or converts midnight as `24:00` would see an error like the one you describe.
- **Tracker:** NJ-14 in the local tracker ("Quiet hours can't end at midnight", status Open) reports the same symptom. It says 23:59 works and 00:00 doesn't. That doesn't match the current code, so it may be stale or may come from a different build.

I added a ledger row, `D-1 … not reproduced`, in `bugs/ledger.md`. I did not file anything.

The `rm` of my scratch repro folder `bugs/quiet-hours-midnight/` was blocked pending approval. That folder still holds a `repro.py` that exits 0, so it isn't a repro of anything. Please delete it, or approve the `rm` and I'll do it.

To go further I'd need the browser and what was typed or picked in the time field, plus the exact error text. If it happens in the browser, `/browser-check` on the settings form would show whether the browser sends something other than `00:00`.