It isn't a bug. The app is right to say 9 hours, and I did not write a repro script or a bundle.

The night runs through the fall-back of daylight saving time. Toronto's clocks go back an hour at 02:00 on Sunday 1 November 2026, so the night from 23:00 Saturday to 07:00 Sunday is 9 real hours.

- Bedtime: 2026-10-31 23:00 EDT (UTC-4)
- Wake: 2026-11-01 07:00 EST (UTC-5)
- Elapsed time: 9.0 hours, which is what `Night.duration` returns.

Your 8 hours is the wall-clock difference, which ignores the repeated hour. The code subtracts in UTC specifically to avoid that, as its comment in `models.py` says. I ran this check once directly against the `Night` model with the same `local_input_to_aware` the web form uses, not three times. It is a deterministic calculation, so one run settles it.

I added nothing to the repo. `bugs/` and `bugs/ledger.md` don't exist, and `git status` shows only the `.tmp/` folder that was already there. I also could not remove my scratch script at `/tmp/nj_dst_check.py` because the sandbox asked for approval for a path outside the project. It is harmless and can be deleted by hand.

If you want the night to show 8 hours, that would be a product decision about how to count a night that crosses the clock change, not a defect fix.