**I couldn't reproduce this, so I didn't write a `repro.py`.** The current code accepts quiet hours from 21:00 to 00:00 without any error.

**What I tried** (each check against a throwaway database, never `nightjar.db`):

1. **Saving the form, 3 out of 3 runs:** I sent quiet hours of 21:00 to `00:00` and to `00:00:00` to `/settings` in the real app. Each save redirected normally (303) with no error. The settings stored 21:00 to 00:00, and the page showed `00:00` again when reloaded.
2. **The page itself:** the two quiet-hours fields in `src/nightjar/templates/index.html` have no limits on which times they allow, and the app has no JavaScript that could mark a time as invalid.
3. **The code that checks times:** the only things in the save path that can raise an error are reading the time text and checking the time zone (`src/nightjar/web.py:94-111`, `diary.save_user`). Both accept these values. The quiet-hours check also handles a window that ends at midnight: it treats 21:00–23:59 as quiet and 00:00 onwards as not quiet, which is right.
4. **A real browser:** this wasn't done. Starting the app server needed your approval, and it wasn't granted.

**What might explain the report:**
- **The time zone field:** the Save button sends it along with the quiet hours. An unknown or misspelled zone (e.g. `Toronto` instead of `America/Toronto`) would make the save fail with an error.
- **The browser:** some browsers' own time fields reject `24:00` or behave oddly when you type midnight in 12-hour format (`12:00 AM`).

If the reporter can share the exact error text, their browser and their time zone setting, I can try again.

**Ledger:** following the triage rules, I added a `not reproduced` row (D-1) to `bugs/ledger.md`. I didn't create a bug folder and there's nothing to file. I didn't change any app code or tests, so I didn't run `make test` or `make lint`.