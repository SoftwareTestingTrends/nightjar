It's a real defect, but the expected behaviour is not written down anywhere, so I've recorded it as `confirmed` with the expected behaviour marked "Not specified" and a question for product.

**What happens:** 8 March 2026 in America/Toronto jumps from 02:00 to 03:00, so 02:30 never occurs. The diary turns the typed 02:30 into 07:30 UTC, which reads back as 03:30 EDT. The night then shows a 4:30 duration with the bedtime moved an hour later.

**Why it's a bug, not a design choice:** `local_input_to_aware()` in `src/nightjar/diary.py` silently changes what the user typed, and nothing in `docs/` says that's intended. The nudge code does normalise gap times on purpose, but that's for nudges, not logged bedtimes.

**Question for product:** should a bedtime inside the spring-forward gap keep the typed 02:30, be refused with an error, or be corrected by the user? Until that's decided, the repro's "fixed" condition is provisional.

**Files written:**
- `bugs/D-1-dst-gap-bedtime/repro.py`: exits 1 while the defect is present (typed 02:30, shown 03:30). It exits 0 if the entry is kept as 02:30 or refused with an error. It runs against a temporary database.
- `bugs/D-1-dst-gap-bedtime/report.md`
- `bugs/ledger.md`: new file with one row, D-1, status `confirmed`, tracker `not filed`.

**Verification:** The repro printed `FAIL: typed 02:30, shown 03:30` on all three runs. Its exit code was 1 on the run whose code was reported; the other two runs printed the same FAIL line but I didn't capture their codes separately.

**Choices I made:**
- The docs specify `bugs/D-<n>-<short-name>/`, so I used `D-1-dst-gap-bedtime` rather than the `bugs/<short-name>/` path in your request.
- I didn't run `make test` or `make lint`, since no source code changed.

**Next step:** when you're ready to file it, run `/file-bug bugs/D-1-dst-gap-bedtime`.