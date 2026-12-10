I couldn't reproduce this, so I'm treating it as not a bug. I didn't file a repro script as the deliverable, but a leftover test script is still on disk (details below).

**What I tried:** I posted `data/sample_nights.csv` (21 nights) twice to the real `/import` endpoint. Each run used a fresh throwaway database. After the first import there were 21 nights, and after the second there were still 21. I ran this 3 times with the same result.

**Why it doesn't happen:** `Diary.add_nights` (`src/nightjar/diary.py:70`) skips any night whose UTC bedtime and wake time already exist in the diary. The import route calls it, so a re-import adds 0 new nights. The redirect banner should say `imported=0`.

**Possible causes of what you saw:**
- Two nights that look alike but differ in bedtime or wake time are stored as separate nights. That includes the same night entered with a slightly different time, or one added by hand and then imported.
- If you're seeing a duplicate in the UI, check whether the banner said `imported=0` on the second import. I haven't looked at how the page renders the list.
- If you have a specific CSV that does duplicate, send it and I'll try it. I only tested the sample file.

**Ledger:** I added `D-1 … not reproduced` to `bugs/ledger.md`. I wrote no bundle, because the ledger-only route is what the skill specifies for a non-reproduction.

**Leftover file:** The test script `bugs/double-import/repro.py` is still there. It exits 0 because the bug isn't present, so it's misleading as a repro. My delete command needed approval and I didn't run it. Please remove it with `rm -r bugs/double-import`, or tell me to retry. `bugs/` is gitignored.