This isn't a bug. The app's 9 hours is correct, and I didn't write `repro.py`.

**Why 9 hours is right:** Toronto's clocks went back at 02:00 on Sunday 1 November 2026. Your night ran from 23:00 EDT (UTC-4, which is 03:00 UTC) to 07:00 EST (UTC-5, which is 12:00 UTC). That's 9 real hours, but only 8 on the wall clock, because the hour from 01:00 to 02:00 happened twice.

I ran your night through the same path the form uses: `local_input_to_aware` for each time, `Diary.add_night` on a throwaway SQLite file, then `Night.duration`. It reported `9.0`. `docs/requirements/S-116.md` (the `docs/stories/S-116.md` file) says durations are real elapsed time, and that a night crossing a daylight-saving change is an hour longer or shorter on the clock. So the code matches the spec.

**Ledger:** I didn't add a row. Rows describe bundles, and the ledger's statuses don't include "not a bug". If you want this kept on record, that's a decision for you.

**Possible follow-up (product, not a defect):** the diary shows 23:00 to 07:00 next to 9h, which can look wrong on fall-back nights. If that confuses people, product could decide whether to add a note on those nights.

**Cleanup:** I left a scratch script at `/tmp/nj-triage/dst_check.py`, which is outside the repo. I couldn't delete it because the removal needed approval. It's safe to delete by hand.