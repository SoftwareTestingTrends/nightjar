I couldn't reproduce this, so I don't think it's a bug in the code, and I haven't added a repro for it. I did leave one stray file behind (see the end).

**What I tested:** I posted quiet hours of 21:00 to 00:00 to `/settings` against the real app. It saved and redirected (HTTP 303), with no "invalid" error. I got the same result for 21:00 to 23:59 and 21:00 to 01:00.

**Why the code accepts it:**
- `web.py:106-107` parses both values with `time.fromisoformat`, and `"00:00"` is valid.
- `diary.save_user` only validates the timezone. It doesn't check the quiet-hours values.
- `nudge.in_quiet_hours` treats a start later than the end as a window that wraps past midnight. I ran 21:00 to 00:00 through it, and 21:00, 22:30 and 23:59 all count as quiet.

So the app has no code path that would call 21:00 to 00:00 invalid.

**Where the message might come from:**
- A stale or different build than this checkout.
- The browser's `<input type="time">`, which can reject a value it can't parse. For example, some locales use a 12-hour picker where "00:00" or "12:00 AM" is awkward. The server never sees that.
- Another field. A bad timezone is rejected with a `ValueError`, and that error is shown in the same banner. The timezone field is the first thing I'd check.

If you can send the exact error text, the browser and locale, and what's in the timezone field, I can look again. Use `browser-check` to walk through the settings form in a real browser. That would show whether the browser is rejecting it.

**One leftover file:** I wrote a draft repro at `bugs/quiet-hours-end-midnight/repro.py`. It exits 0 (it passes), so it isn't a bug repro, and I tried to delete it. The delete needed your approval, so the file is still there. Please remove it or tell me to.