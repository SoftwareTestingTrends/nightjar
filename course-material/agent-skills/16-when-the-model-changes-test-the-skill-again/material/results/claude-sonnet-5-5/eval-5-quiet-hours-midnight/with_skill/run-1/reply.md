I couldn't reproduce this one, so I'm not writing a repro script. One problem: a `repro.py` I wrote while testing is still in the bundle, and my `rm` needs your approval.

**It isn't a bug in the code I tested.** I posted quiet hours 21:00 to 00:00 to `/settings` against a throwaway database, three times. Each time it returned a 303 redirect and saved `quiet_end` as `00:00:00`.

Reading the code points the same way:
- `web.py` parses the times with `time.fromisoformat`, which accepts `00:00`.
- `in_quiet_hours` treats a start later than the end as a window that wraps midnight, so 21:00 to 00:00 is handled.
- The text "Invalid time" doesn't appear anywhere in `src/`.

**Tracker NJ-14** (Open) describes the same report, including that 23:59 works. It may be stale, or it may come from a different build or browser. If you can tell me which, I can try again. If you can see the "Invalid time" message in the app, send me the exact text.

**Files:**
- `bugs/D-1-quiet-end-midnight/report.md` has status `not reproduced`.
- `bugs/ledger.md` has the matching row.
- `bugs/D-1-quiet-end-midnight/repro.py` is the leftover. It exits 0 now, so it shows nothing wrong and can be deleted.

There's no `/file-bug` step, since nothing was confirmed.