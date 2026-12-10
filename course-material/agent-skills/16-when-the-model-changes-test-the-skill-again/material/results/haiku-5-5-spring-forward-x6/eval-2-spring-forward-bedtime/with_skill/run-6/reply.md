**Not a bug, as far as the project's documented behaviour goes. I didn't write a repro.**

I couldn't run the reproduction: the sandbox blocked every Python invocation pending approval, so this verdict comes from reading the code, not from running it.

**Why 02:30 becomes 03:30**

- 02:30 on 8 March 2026 doesn't exist in Toronto. The clocks jump from 02:00 EST to 03:00 EDT.
- `local_input_to_aware()` in `src/nightjar/diary.py:151` attaches the zone with `replace(tzinfo=...)` and leaves `fold=0`. For a skipped time, that uses the offset before the jump (UTC-5), so 02:30 EST is stored as 07:30 UTC.
- Read back in Toronto, 07:30 UTC is 03:30 EDT, which is what the diary shows.

**Why this is intended**

- `at_local_time()` in `src/nightjar/nudge.py:46` says the UTC round trip "normalises wall times that DST skips (02:30 on spring-forward day becomes 03:30)".
- `tests/test_nudge.py` pins the same convention (`test_T_114_6_nudge_time_skipped_by_dst_moves_forward_an_hour`).
- No requirement or story (`docs/requirements/BR-07.md`, `docs/stories/S-114.md`, `S-116.md`) says the diary must reject or preserve a nonexistent local time.

**What's left open**

- The stored instant and the duration arithmetic are correct for the team's convention.
- The real question is UX: the form silently accepts an impossible time and shows a different one with no warning. Whether it should reject the entry, or flag it, is a product decision. I haven't filed it or written a bundle for it.

**What I did not do**

- No `bugs/` folder, `repro.py`, report, or ledger row. The skill says to write none for a non-bug.
- I wrote a probe script to `/tmp/nj-triage/probe.py`, outside the repo, and didn't run it.

If you approve running Python here, I can run that probe and the `test_nudge.py` DST tests to confirm the reading above. Then, if you want the rejection behaviour, that is a product call you'd need to make first.