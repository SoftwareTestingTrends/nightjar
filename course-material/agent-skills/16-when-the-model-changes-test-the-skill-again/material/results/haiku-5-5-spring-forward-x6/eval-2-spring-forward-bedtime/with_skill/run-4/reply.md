**Yes, it reproduces, and I've logged it as a confirmed bug, D-1. It's a judgment call, though.** Nothing in the requirements or stories says what a bedtime inside the spring-forward gap should show, so I followed the triage rule: reproduces but unspecified means `confirmed`, with a question for product. Product may decide it's working as designed.

**What happens:** On 8 March 2026, Toronto clocks jump from 02:00 to 03:00, so 02:30 never exists that night. The form accepts it, stores it as 07:30 UTC, and the diary shows 03:30 EDT. No warning is shown. The nudge code already handles this gap by moving the time forward an hour (`nudge.at_local_time`, tested by T_114_6), so 03:30 matches that convention. The convention is for computed nudge times, though, not for logged times.

**Repro:** Reproduced 3 of 3 runs, including through `POST /nights` in a temporary database.

**Files:**
- `bugs/D-1-dst-gap-bedtime/repro.py`: exits 1 while the diary shows a different time from the one logged. It exits 0 once the logged time is kept or the entry is refused. Run from the repo root with `uv run python bugs/D-1-dst-gap-bedtime/repro.py`.
- `bugs/D-1-dst-gap-bedtime/report.md`: bundle report. Expected reads "Not specified", and it includes two product questions: keep, shift, or refuse gap times; and whether the fall-back hour should get the same treatment.
- `bugs/ledger.md`: new file with the D-1 row (status `confirmed`, tracker `not filed`).

**Choices I made:**
- I used `D-1-dst-gap-bedtime` rather than the `bugs/<short-name>/` path in your message, because `docs/bug-bundles.md` defines the `D-<n>-<short-name>` layout.
- I defined "fixed" as either keeping the logged time or refusing it, since the spec doesn't pick one.

**Not done:** I didn't file anything. To file it, run `/file-bug bugs/D-1-dst-gap-bedtime`. I also left a scratch file at `/tmp/nj_probe.py` outside the repo, because deleting it needed approval. It is safe to delete.