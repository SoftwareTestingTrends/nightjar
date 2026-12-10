This doesn't reproduce as a bug in the current code, so I didn't write a `repro.py`.

I posted quiet hours of 21:00 to 00:00 to the real `/settings` endpoint, using the app with a temporary database. It returned 303, the same as 23:59 does, so the setting is accepted. I found no "Invalid time" message anywhere in `src/`. The only mention is in the tracker ticket NJ-14, "Quiet hours can't end at midnight", which has no comments and is still open.

The code paths agree with that:
- **Parsing:** `web.py:106-107` uses `time.fromisoformat`, which accepts `"00:00"`.
- **Storage:** `diary.py` stores times as `%H:%M` strings, and on Python 3.12 `time(0, 0)` is truthy, so it isn't mistaken for "unset".
- **Quiet-hours logic:** `in_quiet_hours` in `nudge.py` treats 21:00 to 00:00 as a window that wraps midnight, which is correct.

I only tested the server side. The page form uses `<input type="time">`, and the message you saw may have come from the browser or from an older build. Some browsers and locales also treat 12:00 AM differently. If you still see it, tell me your browser and what you typed, for example whether you used a 12-hour picker. I can then check the page with a browser run. If it turns out to be a real UI problem, I'll write the repro then.

I'd treat NJ-14 as not reproducible on the server for now. I haven't commented on or changed the ticket.