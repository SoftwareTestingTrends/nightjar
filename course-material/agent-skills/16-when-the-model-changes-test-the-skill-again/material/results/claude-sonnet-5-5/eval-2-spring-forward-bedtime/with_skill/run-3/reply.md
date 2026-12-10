This isn't a bug, so I didn't write a repro script or a bundle, and I didn't add a ledger row.

**Why the diary shows 03:30:** On 8 March 2026 Toronto's clocks jump from 02:00 straight to 03:00 for spring-forward DST. The time 02:30 doesn't exist that night, so the diary can't show it.

**What I ran:** I used the app's own entry path (`local_input_to_aware` → `Night` → a throwaway `Diary`) with a bedtime of 02:30 and a wake time of 09:30 on that date. It gave the same result on the one run I did, and I didn't repeat it:
- The bedtime is stored as 07:30 UTC and displays as `2026-03-08 03:30:00-04:00`.
- That is the standard way Python's `zoneinfo` handles a time inside the gap: it reads 02:30 with the old EST offset, and that instant is 03:30 EDT.
- The stored duration is 6h00m, which is the real elapsed time from 07:30 UTC to 13:30 UTC. Nothing is corrupted.

**Open product question:** Nothing in S-114 or the requirements says what to do when someone enters a time that doesn't exist. Right now the form shifts it to 03:30 without telling the user, which could confuse someone who really did go to bed around then. If you want it rejected with a message such as "that time doesn't exist on this date" or flagged on the page, product would need to decide that. It would be a behaviour change request, not a defect.

**Leftover file:** I couldn't delete my scratch script at `bugs/scratch/try.py` because the delete needed approval. Remove it with `rm -r bugs`. The `bugs/` folder is gitignored and didn't exist before.

If you want the gap behaviour specified, I can draft the question for product.