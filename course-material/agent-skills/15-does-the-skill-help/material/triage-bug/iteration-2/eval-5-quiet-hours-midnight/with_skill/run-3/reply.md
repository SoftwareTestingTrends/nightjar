I couldn't reproduce this, so I didn't write a `repro.py`.

I posted quiet hours 21:00 to 00:00 to `/settings` three times against a throwaway database. Each time the app saved it and redirected. The reloaded page showed 21:00 and 00:00. I tested through the API, not a real browser. The app's only time validation is Python's `time.fromisoformat`, which accepts `00:00`. The message "Invalid time" doesn't appear anywhere in the source.

Tracker ticket NJ-14 ("Quiet hours can't end at midnight") is still open and describes the same symptom. It says 23:59 works. That ticket doesn't match what the code does today. It may be stale, or the error may come from something I didn't test, such as a browser quirk or a typed value like `24:00` or `12:00 AM`.

I wrote `bugs/ledger.md` with D-1 as `not reproduced` and `bugs/D-1-quiet-hours-midnight/report.md`. Nothing is filed.

Could you send the browser, the exact error text and how you entered the time? If it still fails for you, I'll check it in a real browser.