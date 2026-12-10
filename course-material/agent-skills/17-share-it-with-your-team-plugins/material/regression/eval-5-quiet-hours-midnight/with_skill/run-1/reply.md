I couldn't reproduce this, so I haven't written a `repro.py`, a bug bundle or a ledger row.

I tried to reproduce it three ways. Each used a throwaway database and the current code at commit `ad2e6c1`:

- **Settings form:** I posted quiet hours 21:00 to 00:00 to `POST /settings`, once per run. All 3 runs returned a 303 redirect, which is a successful save, with no error. 23:59 saved the same way.
- **Round trip:** `Diary.save_user` stored 21:00 to 00:00, and `Diary.user()` read it back unchanged.
- **Nudge logic:** `in_quiet_hours` treats an end of 00:00 as a window that wraps midnight, so 21:00 to 00:00 covers the evening as you'd expect.

I didn't run it in a real browser, so I can't rule out something page-side such as a browser-specific time input.

The tracker seed (`tools/tracker/seed.json:46`) has a ticket, "[Settings] Quiet hours can't end at midnight", that reports exactly this: "Invalid time" for 21:00 to 00:00, with 23:59 working. That text doesn't appear anywhere in `src/`. The ticket describes an older version of the app or a different build. The code here has no bug to match it.

The skill says to add a `not reproduced` ledger row when a report doesn't reproduce. `bugs/` doesn't exist yet, and you asked me to write nothing if it isn't a bug, so I wrote nothing. I can add that row, or run a Playwright check of the settings form with `/nightjar-qa:browser-check`, if you want either.

To help narrow it down, can you tell me:
- Which build or version you were on?
- The exact text of the error?
- What your Settings form showed, for example whether a time zone was set?