I couldn't reproduce this, so I didn't write a `repro.py`. Importing the same CSV twice does not store the nights twice.

**What I tried:** three times, with an empty throwaway database. I posted `data/sample_nights.csv` to `/import` through the real endpoint, then posted the same file again.
- The first import stored 21 nights.
- The second import redirected to `?imported=0`, and the database still held 21 nights.

**Why:** `Diary.add_nights` (`src/nightjar/diary.py:70`) skips any night whose bedtime and wake time (both converted to UTC) are already in the diary. The same night written with a different UTC offset is still caught.

**Where duplicates could still come from:** a re-export where the times were edited or shifted, since those are different nights. The reporter may be seeing something like that. If they can share their CSV and the steps they took, I'll retry.

**Files I wrote:**
- `bugs/D-1-csv-reimport-duplicates/report.md`
- `bugs/ledger.md`, with a `not reproduced` row for D-1

**Cleanup:** my throwaway probe script is still at `bugs/csv-reimport-duplicates/probe.py`, because the `rm` needed your approval. It's safe to delete that folder. Nothing needs filing.