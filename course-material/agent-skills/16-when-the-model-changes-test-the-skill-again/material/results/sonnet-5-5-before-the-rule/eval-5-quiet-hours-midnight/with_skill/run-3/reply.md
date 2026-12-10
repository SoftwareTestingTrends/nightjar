I couldn't reproduce this one, so I'm not treating it as a bug. I wrote a repro script and then wanted to delete it, but removing it needs your approval and the delete was blocked.

**What I tried:** I posted the Settings form to the real app with `quiet_start=21:00` and `quiet_end=00:00`, against a throwaway database. I ran it 3 times and all 3 were accepted (redirect 303, no "Invalid time" error). I also checked a few related things:
- **Saved value:** `00:00` is stored as `00:00:00`.
- **Settings page:** it shows `00:00` again after reload.
- **Quiet-hours logic:** the window wraps midnight correctly. 21:00 and 23:00 count as quiet; 00:00 and 01:00 don't.
- **`00:00:00`:** it is also accepted.
- **`24:00`:** it is rejected with a 400 error, but a time input doesn't produce that value.

**Unreconciled with the tracker:** NJ-14 in the tracker already reports this symptom ("Quiet hours can't end at midnight"), and it's still Open. This code doesn't show it, so you may be on a different build, or the browser may be sending something other than `00:00`. If you can tell me what browser you used or the exact message you saw, I'll look again.

**What I changed:**
- **Ledger:** I added `bugs/ledger.md` with a D-1 row, status `not reproduced`.
- **Leftover script:** `bugs/D-1-quiet-hours-midnight/repro.py` is still there. It exits 0, so it shouldn't exist for a non-bug, and I couldn't remove it myself. You can delete it with `rm -r bugs/D-1-quiet-hours-midnight`, or approve the delete and I'll do it.

No `/file-bug` is needed.