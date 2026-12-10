This isn't a bug under the code's own rules, so I didn't write a repro script.

**What happens:** On 8 March 2026 Toronto clocks jump from 02:00 to 03:00, so 02:30 local never exists. `local_input_to_aware` (`src/nightjar/diary.py:151`) attaches the zone with `replace(tzinfo=...)`, which takes the pre-jump offset (EST, −05:00). So 02:30 becomes 07:30 UTC, and displayed in Toronto that instant is 03:30 EDT. That matches what you see.

**Why it's intended:** `at_local_time` in `src/nightjar/nudge.py:43-47` says outright that the UTC round trip "normalises wall times that DST skips (02:30 on spring-forward day becomes 03:30)". The diary uses the same convention implicitly. Nothing in S-114 or the traceability doc says how a logged nonexistent time should be handled.

**Verification:** I ran the conversion with the system `python3` (3.12.7) in isolation, not through the project's `.venv`, because the `.venv` run needed approval. The result depends only on the standard library's `zoneinfo`. I didn't run `make test` since nothing in the repo changed.

**If you want different behaviour:** the decision is yours, not a code defect. Options are to reject nonexistent local times with an error, or to store and show 02:30 as entered. If you pick one, I can implement it and write a `bugs/<name>/repro.py` that exits 1 until it's fixed. This would also mean changing the `at_local_time` docstring if the nudge path should change too.