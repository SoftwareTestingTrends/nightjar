I couldn't reproduce this, so I haven't written a repro script. As far as I can tell it's not a bug in NightJar.

- **Settings save:** posting `quiet_start=21:00`, `quiet_end=00:00` to `/settings` returns a 303 redirect, the same as `23:59`. No error comes back (`src/nightjar/web.py:94-112`).
- **Round trip:** after saving, the page re-renders with `value="21:00"` and `value="00:00"` (`diary.py:160-165`).
- **Nudge logic:** `in_quiet_hours` (`nudge.py:59-65`) treats 21:00 to 00:00 as a window that wraps midnight, which is correct.
- **The error text:** the string "Invalid time" doesn't appear anywhere in `src/` or `tools/`. The server can't produce it, so it would have to come from the browser or an older build.

The tracker has this as NJ-14 ("Quiet hours can't end at midnight", Open). It has no steps beyond the one-line description, and I couldn't reproduce what it describes.

I didn't try a real browser. If you still see the message, tell me which browser you're using and what you typed. For example, a 12-hour picker may show "12:00 AM", or the typed text may differ from what's submitted. If it reproduces in a browser, I can write the script with Playwright (`make e2e`) and a repro that exits 1 while the bug is present.

I only left a scratch file at `/tmp/try.py`. Nothing in the repo changed.