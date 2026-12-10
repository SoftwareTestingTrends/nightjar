Yes, it reproduces, but whether it's a defect is a product decision. The bundle is written as `confirmed`, so you can decide whether to file it.

**What happens:** 02:30 on Sun 8 March 2026 doesn't exist in America/Toronto, because the clocks jump from 02:00 to 03:00. The form accepts it with no error, stores it as 07:30 UTC, and the diary shows 03:30 EDT. I reproduced this 3 of 3 times through the real `POST /nights` path against a throwaway database.

**Why it's not clear-cut:** The team's own code deliberately maps skipped times forward. The `at_local_time` docstring in `nudge.py` says "02:30 on spring-forward day becomes 03:30", and a test covers a 02:45 nudge moving to 03:00. But no requirement or story says what a *logged* bedtime should show. So I followed the skill: "Not specified" under Expected, plus a question for product:

- (a) keep the time as typed by rejecting it with a message,
- (b) save 03:30 and say so, or
- (c) save 03:30 silently, which is the current behaviour and may already be intended.

**Files written:**
- `bugs/D-1-spring-gap-bedtime/repro.py`: exits 1 while the change is silent, and exits 0 if the form shows 02:30 or rejects the input. It doesn't pick between options (a) and (b). Run 3 of 3 gave exit 1. If product chooses (c), this repro should be retired or changed.
- `bugs/D-1-spring-gap-bedtime/report.md`
- `bugs/ledger.md`: created, since it didn't exist yet. It has D-1 as `confirmed`, tracker `not filed`.

I used the `bugs/D-<n>-<short-name>/` layout from `docs/bug-bundles.md` rather than the `bugs/<short-name>/` path in your request, because the doc says to follow it exactly. `make lint` passes. I didn't run `make test`, since no source code changed.

**Next step:** once product has answered the question, file it with:

`/file-bug bugs/D-1-spring-gap-bedtime`