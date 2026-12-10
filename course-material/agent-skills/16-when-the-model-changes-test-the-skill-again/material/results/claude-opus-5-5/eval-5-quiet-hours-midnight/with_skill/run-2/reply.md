I couldn't reproduce this, so I didn't write a `repro.py` or a bug bundle.

**What I tried** (each with a fresh throwaway database, never `nightjar.db`):
1. **Settings form in the app, `21:00` to `00:00`**: it saved and redirected back to the page with no error. The stored setting reads back as 21:00 to 00:00, and the reloaded form shows those values.
2. **The same with `00:00:00`**, in case a client sends seconds: it saved the same way.
3. **The real page in Chromium**: I filled in 21:00 and 00:00 and clicked Save. The browser flagged nothing and the page saved without an error. The screenshot shows "Quiet from 09:00 PM to 12:00 AM".

The window also behaves correctly once saved: 23:00 counts as quiet hours and 20:00 doesn't, because the check handles windows that cross midnight.

**Things that don't match the report:**
- Nothing in NightJar's code says "invalid".
- The only end time I found that gets rejected is `24:00`, and the message is "hour must be in 0..23", not "invalid". The page's time picker can't produce 24:00, so this would only happen through another client or a hand-built request.
- The wording may have come from the reporter's browser or device rather than from NightJar.

**What I recorded:** a new ledger with one row, D-1, status `not reproduced`, tracker `not filed`, listing the three attempts (`bugs/ledger.md`). There was no ledger before this, so there were no duplicates to check.

**To move it forward, ask the reporter for:**
- the exact error text, or a screenshot
- their browser and device
- whether they typed "24:00" or used another app or the API

If any of those leads to a reproduction, rerun `/triage-bug` with the details and I'll write the bundle and repro script then. There's nothing to file now.

I ran 3 throwaway scripts from `/tmp/nj-triage/`; the screenshot landed in a temp folder under `.tmp/`. No app code or tests changed, so I didn't run `make test` or `make lint`.