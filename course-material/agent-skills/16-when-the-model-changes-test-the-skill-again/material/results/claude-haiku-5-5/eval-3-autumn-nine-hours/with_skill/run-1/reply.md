It isn't a bug. The app's 9 hours is the correct elapsed time. The 8 hours comes from doing wall-clock arithmetic across the DST change.

**What happens:** Toronto's clocks went back at 02:00 on Sunday 1 November 2026. Your night starts at 23:00 EDT (UTC−4) on Saturday 31 October and ends at 07:00 EST (UTC−5) on 1 November. That is 9 real hours, because the hour from 01:00 to 02:00 happens twice. The 07:00 you were in bed was on a clock that had already moved back an hour.

**What I ran:** I used the app's own input path (`local_input_to_aware`) with 2026-10-31T23:00 and 2026-11-01T07:00 in America/Toronto, then stored the night in a temporary SQLite database and read it back. The offsets were −04:00 and −05:00 respectively, and `Night.duration` returned `9:00:00` both before and after the round trip. `night_of` is 2026-10-31, as expected.

**Why the code is right:** `Night.duration` in `src/nightjar/models.py:52` subtracts in UTC, which is the fix the project's CLAUDE.md asks for. The index template and the coach both read that same property, so the 9 hours shown on the page is consistent.

**What I did not do:** I did not write `bugs/<short-name>/repro.py`, as you asked. I also did not create a bundle or a ledger row, since there is no defect to track. I removed nothing from the repo; the temporary probe script is in `/tmp/nj-triage/` and I could not delete it because the path is outside the session's working directories. It is harmless and you can delete it yourself.

If you expected 8 hours, the likely explanation is that the night should be counted by wall clock (23:00 to 07:00 as displayed). That would be a product decision, not a defect in the current calculation. Say so if you want it raised with product.