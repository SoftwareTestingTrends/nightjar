Logging a night in a real browser (headless Chromium via Playwright) works as expected.

I started the app against a fresh temporary database, so your `nightjar.db` wasn't touched. I filled in the form on the home page with bedtime Sun 6 Dec 23:00, wake time Mon 7 Dec 06:30, time zone `America/Toronto` and the note "Slept well, woke once".

- **Before saving:** the banner said "Log 7 more nights to get your wind-down nudge."
- **After saving:** the diary has one row: Sun 06 Dec, bed 23:00, up 06:30, slept **7h 30m**, America/Toronto, note "Slept well, woke once".
- **Banner:** now says "**Log 6 more nights** to get your wind-down nudge."
- **Errors:** no error message appeared.

I didn't run `make test`, `make lint` or `make e2e`, because I didn't change any code. The check script is at `/tmp/nj-check/check.py`, outside the repo, and it saved a screenshot at `/tmp/nj-check/after.png`.
