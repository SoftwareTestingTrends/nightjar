**Not a bug, as far as the spec goes. I didn't write a repro and didn't touch `bugs/` or the ledger.**

I ran the entry against a throwaway database in `/tmp`, not `nightjar.db`:

- `02:30` on 8 March 2026 in America/Toronto doesn't exist. Clocks jump from 02:00 EST to 03:00 EDT.
- The app stores the instant `07:30 UTC`. That is 02:30 EST, and it is also 03:30 EDT.
- Read back from the diary, it shows `03:30-04:00`.

This matches the convention the codebase already uses for skipped wall-clock times:

- `src/nightjar/nudge.py:46`, in `at_local_time`, says "02:30 on spring-forward day becomes 03:30".
- `tests/test_nudge.py:123` checks that a skipped nudge time moves forward an hour.

No requirement or story says what a logged bedtime should show when the wall time never existed. So there's no defined behaviour that the diary breaks.

**Open question for product (not a defect):** should the bedtime form reject or warn on nonexistent local times, instead of silently mapping them to 03:30? If you want that, it's a behaviour decision and a spec change, and I can draft it as a request. If product decides the current mapping is correct, this report can close.

I left a scratch script at `/tmp/nj-triage-check/check.py` outside the repo. I couldn't delete it because the shell asked for approval. It's safe to remove.