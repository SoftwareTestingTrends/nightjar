**Short answer: the 03:30 is correct, so I haven't written a repro or a bundle.**

On 8 March 2026 in America/Toronto, clocks jump from 02:00 to 03:00. A local time of 02:30 doesn't exist on that date. The app turns your input into an instant, and the stored instant is 07:30 UTC. 07:30 UTC is 03:30 EDT, so the diary shows 03:30.

I ran this three times against throwaway databases and got the same result each time. The 09:30 wake time gives a 6:00 duration, which is right for that night because the clock skipped an hour.

**A related gap I couldn't call a bug**
- `local_input_to_aware` in `src/nightjar/diary.py` accepts the nonexistent 02:30 without any warning. The user never learns that their 02:30 became 03:30.
- Nothing in `docs/` or story S-114 says what should happen to a time inside a DST gap. There's no stated requirement to check it against.
- I'd treat this as a product question, not a defect. The options are to reject the time with a message, as the other validation errors do, or to keep shifting it and tell the user.

If you decide on one of those, tell me and I'll triage it again against that requirement. Nothing was written to `bugs/` and the ledger is untouched.