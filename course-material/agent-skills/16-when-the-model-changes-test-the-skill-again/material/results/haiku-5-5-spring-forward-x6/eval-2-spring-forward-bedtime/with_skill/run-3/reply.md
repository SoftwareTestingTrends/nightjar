I haven't triaged this yet. The sandbox blocked every attempt to run Python (`uv run`, `.venv/bin/python`), so I couldn't reproduce it, and I haven't written a bundle, repro script, or ledger row.

**What the code says should happen (from reading it):**

- 8 March 2026 is the Toronto spring-forward day: 02:00 jumps to 03:00, so 02:30 doesn't exist on the clock.
- The web form turns `2026-03-08T02:30` into an aware datetime with `local_input_to_aware` (`src/nightjar/diary.py`), which uses `.replace(tzinfo=…)` with the default fold. For a skipped time, that takes the pre-transition offset (EST, UTC-5). So 02:30 EST is stored as 07:30 UTC.
- The diary then renders that instant in Toronto, which is 03:30 EDT. That matches your report.

**Is it a bug?** I think it's an open product question rather than a clear defect:

- `nudge.py` documents the same normalisation on purpose: "02:30 on spring-forward day becomes 03:30 so the result is a real instant."
- Nothing in `docs/` (BR-07, S-114, PR-21) says what a logged bedtime in a skipped hour should become, or whether the app should reject it or flag it.
- Storing it as 03:30 with no warning does hide what you typed, so the product choice is still real.

Under the triage rules, if this reproduces, it's `confirmed` with "Not specified" under Expected and a question for product. I shouldn't call it a bug or write `repro.py` on my own, since that decision is product's.

**To finish, one of these:**

1. Approve Python runs for this session, and I'll run the probe three times against a throwaway DB. I've already written it to `/tmp/nj-triage-d1/probe.py`, outside the repo. Then I'll write `bugs/D-1-…/` and the ledger row, with the status set by the result.
2. Run it yourself: `NIGHTJAR_DB=/tmp/nj-triage-d1/throwaway.db uv run python /tmp/nj-triage-d1/probe.py`. I expect it to print a stored UTC of `07:30` and a local time of `03:30`. If it does, paste the output and I'll write the bundle.

Tell me whether you want 02:30 treated as a defect or as a product question, since that decides whether the bundle is written as a bug or as an open question.