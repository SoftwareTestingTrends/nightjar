I couldn't reproduce this, so I didn't write a `repro.py`.

**What I tried:** I posted the settings form to `/settings` three times against a throwaway database, using the real app with the mock coach. Each run submitted 21:00 to 00:00, then 21:00 to 23:59 and 21:00 to 07:00 as controls.
- All nine submissions returned a 303 redirect, which is a successful save, with no "invalid" error.
- After saving 21:00 to 00:00, the page showed both `21:00` and `00:00` back in the form, so the values persisted.

**Why it works in the code:**
- `web.py:106-107` parses the times with `time.fromisoformat`, which accepts `00:00`.
- `in_quiet_hours` treats a start later than the end as a window that wraps past midnight, so 21:00 to 00:00 is handled.
- On Python 3.12, midnight is not falsy, so `_format_time` stores `00:00` correctly.

**What I didn't check:** I tested the server only, not a real browser. The reporter might be seeing the browser's own validation on the `<input type="time">`, which depends on browser and locale. A 12-hour locale or a half-typed value could trigger it. I also don't know what exact error text they saw. If they can send a screenshot, the browser, and the exact message, I can retry with `/browser-check`.

**What I changed:** I added `bugs/ledger.md` with a row `D-1`, status `not reproduced`. There is no bundle folder and nothing to file.