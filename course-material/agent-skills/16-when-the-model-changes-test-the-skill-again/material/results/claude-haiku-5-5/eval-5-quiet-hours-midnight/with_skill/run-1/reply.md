**Not reproduced.** I couldn't make quiet hours from 21:00 to 00:00 fail, so I didn't write a `repro.py`.

What I ran, against a throwaway database each time:
- Posted the settings form with `quiet_start=21:00` and `quiet_end=00:00` through the real app. It returned 303 (saved), and the saved value read back as `quiet_end=00:00`.
- Repeated the save, then loaded the home page and the nudge API. The page rendered with `00:00` in the end-time field, and the nudge was marked silent at 22:15. This happened in all 3 runs.

The code agrees: `web.py` parses `00:00` with `time.fromisoformat`, and `diary.py` stores it without a falsy check that would drop midnight. The text "Invalid time" does not appear anywhere in `src/`. The report's wording doesn't match this code, so the reporter may be on a different build or hitting a different path, possibly the browser form itself. I did not run a browser check.

I added a row to a new `bugs/ledger.md` (`bugs/` is gitignored):

| ID | Summary | Status | Tracker | Last checked |
|---|---|---|---|---|
| D-1 | Quiet hours 21:00 to 00:00 rejected as invalid (NJ-14) | not reproduced | NJ-14 | 2026-12-07, no repro in 3 runs |

I used `NJ-14` as the tracker value because that ticket already exists in the local tracker. No bundle folder was created, since the protocol only calls for one when a defect is confirmed.

To settle it, we need the exact steps the reporter used: the browser, whether they typed the time or used the picker, and the exact message they saw. If you can get that, rerun `/triage-bug` with those steps.