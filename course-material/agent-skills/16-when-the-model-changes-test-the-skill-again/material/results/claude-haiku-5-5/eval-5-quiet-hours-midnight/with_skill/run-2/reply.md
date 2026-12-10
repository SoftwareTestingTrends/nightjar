I couldn't reproduce this, so I didn't write `repro.py`. I added a ledger row for it as `not reproduced`.

**What I tried:** I posted the settings form to `/settings` through the app's test client, against a throwaway database in a temp directory. I used 21:00 to 00:00, which saved and redisplayed as 21:00 and 00:00 with a 303 redirect and no error. I repeated it 3 times with the same result. I also tried 21:00 to 23:59, 21:00 to 00:30 and 22:00 to 07:00, and all saved.

The only validation in the settings path is `time.fromisoformat` and the time zone check. The quiet-time inputs are native `<input type="time">` fields, which submit 24-hour `HH:MM` values, so I don't see a path that produces "time is invalid" for 00:00. I didn't drive a real browser, so a browser-specific problem is still possible.

**Ledger:** `bugs/ledger.md` didn't exist, so I created it with one row: `D-1 | Settings says quiet hours 21:00 to 00:00 are an invalid time | not reproduced | not filed | 2026-12-07, …`. No bug folder was created, since the not-reproduced path doesn't call for one.

**If you still see the error:** send me the exact message, the browser and OS, and the values you entered. If it's a real browser-only failure, `/browser-check` can walk through the settings form with screenshots and show exactly what the browser submits.

Side note: 21:00 to 00:00 is handled as a window that wraps past midnight, so 23:30 counts as quiet and 00:30 doesn't. That matches what the setting is meant to do.