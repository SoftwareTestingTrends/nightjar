It isn't a bug under the project's spec, so I didn't write `repro.py` or touch `bugs/`.

**Why 02:30 becomes 03:30:** On 8 March 2026, Toronto clocks jump from 02:00 EST straight to 03:00 EDT, so 02:30 never exists. `local_input_to_aware()` attaches the zone with the default `fold=0`, which resolves the gap to 02:30 EST (UTC-5). That is 07:30 UTC, which is 03:30 EDT. The app stores 07:30 UTC, and the page shows 03:30 after the redirect reloads it from SQLite.

**Why this is the intended behaviour:** `at_local_time()` in `src/nightjar/nudge.py` documents that a wall time DST skips is normalised forward ("02:30 on spring-forward day becomes 03:30"). `tests/test_nudge.py::test_T_114_6_nudge_time_skipped_by_dst_moves_forward_an_hour` pins that policy for nudges. Logged bedtimes use the same rule, so the diary is showing the instant that was stored.

**Two things I'd still look at, neither of which is your symptom:**
- **Silent rewrite:** The app doesn't tell you it moved an impossible time. If you want a warning or a rejection for non-existent local times, that is a feature request, not a defect. I didn't make that change.
- **In-memory inconsistency:** `Night.local_bedtime` returns 02:30-05:00 for an unsaved `Night`, but 03:30-04:00 for the same instant after a DB round trip. The cause is that CPython's `astimezone()` returns the datetime unchanged when the target `tzinfo` is the same cached `ZoneInfo` object. Stored nights always reload from the database, so the page is unaffected. Only code that works with unsaved `Night` objects could see the difference.

I created a temporary database at `/tmp/nj-dst-check.db` for the check. It's outside the repo, and I couldn't delete it because the sandbox asked for approval. It's safe to remove by hand.