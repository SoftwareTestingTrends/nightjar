I couldn't reproduce this, so I haven't confirmed it as a bug. The repro script I wrote while checking is still on disk and needs deleting (details below).

**What I tried:** I posted `quiet_start=21:00, quiet_end=00:00` to `/settings` against a throwaway database, three times. Each run returned HTTP 303 and saved `quiet_end=00:00:00`.

**What the code shows:** `web.py:106-107` uses `time.fromisoformat`, which accepts `00:00`. `diary.py` saves and reloads midnight correctly, because `time(0,0)` is truthy on Python 3.12. The text "Invalid time" appears nowhere in `src/`.

**Two things that might explain the report:**
- The local tracker has a seeded ticket, "[Settings] Quiet hours can't end at midnight", describing the same symptom. It says 23:59 works. Nothing in this code matches it, so it may describe an older build.
- The error might come from the browser's own handling of the time field, which my API-level check wouldn't see. I haven't tried it in a real browser. If you can tell me the browser and exactly what you typed, or run `/nightjar-qa:browser-check` on the settings form, I can take another look.

**Cleanup needed:** I wrote the probe script `bugs/D-1-quiet-hours-midnight-end/repro.py`, but the `rm` was blocked pending approval. Since this isn't a confirmed bug, please delete that folder. Because it sits in the gitignored `bugs/`, it can stay without harm, but leaving it would suggest a bug was confirmed. If you'd rather I remove it, approve the `rm` and I'll run it. As written, the script would exit 0 today.

**Ledger:** I added row D-1 to `bugs/ledger.md` with status `not reproduced`. There is no `report.md`, and nothing is filed in the tracker, so there is no `file-bug` step to run.