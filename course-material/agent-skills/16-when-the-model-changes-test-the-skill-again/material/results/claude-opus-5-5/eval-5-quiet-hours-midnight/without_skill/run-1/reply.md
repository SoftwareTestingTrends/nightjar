I couldn't reproduce this, so I haven't written a repro script. In the current code, quiet hours of 21:00 to 00:00 save without any error.

What I checked:

- **The settings endpoint:** I posted `quiet_start=21:00`, `quiet_end=00:00` to `/settings` against a fresh database. It redirected as normal (303), saved 21:00–00:00, and the settings form shows `00:00` when you reload the page.
- **A real browser (Chromium via Playwright):** the browser accepted `00:00` in the "to" field without complaint. Clicking Save stored 21:00–00:00 with no error on the page.
- **The code:** the word "invalid" doesn't appear anywhere in `src/`. The time fields have no `min`, `max` or `pattern` limits, and the server code (`src/nightjar/web.py:106-107`) reads `00:00` as a normal midnight time. I also checked that `00:00` can't be mistaken for "no time set" when it's saved or loaded.
- **Whether quiet hours then work:** `in_quiet_hours` (`src/nightjar/nudge.py:59`) treats the window as running from 21:00 up to midnight. 20:59 is outside it; 21:00, 23:30 and 23:59 are inside; 00:00 and 00:30 are outside. That's the behaviour you'd expect.

The team's tracker already has this as **NJ-14**, "[Settings] Quiet hours can't end at midnight", and it's still marked Open. The current code doesn't show the problem, so either it was fixed without the ticket being updated, or it depends on something I didn't test, such as another browser or a non-English time format. If you can tell me which browser you saw it in, or what exactly you typed, I can try that.

My throwaway test scripts are in `/tmp`, and nothing in the repo was changed.