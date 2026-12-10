**Yes, this is a bug, but the spec doesn't say what the right behaviour is.** It's filed in the ledger as D-1, status `confirmed`, tracker `not filed`.

**What happens:** 02:00 to 03:00 doesn't exist in Toronto on 8 March 2026, so 02:30 never happened. The form accepts 02:30 without any error, stores it as 07:30 UTC, and the diary shows 03:30 EDT. The cause is `local_input_to_aware` in `src/nightjar/diary.py`, which uses `.replace(tzinfo=...)` and so picks the pre-transition offset for a gap time. The user's entry is changed silently.

**Why it's not clearly a bug:** the nudge code (`at_local_time` in `src/nightjar/nudge.py`) deliberately maps 02:30 to 03:30 on spring-forward day. But that's for computed nudge times, not logged input, and no requirement or story covers logged times in a gap. So I wrote "Not specified" under Expected and put a question for product in `report.md`: should the diary reject such a bedtime, or show it as 03:30 like the nudge?

**Repro:** `bugs/D-1-dst-gap-bedtime/repro.py` runs the real storage path against a temp database. It exits 1 while the defect is present, and I ran it three times with exit 1 each time. I chose to exit 0 for either a clear rejection or a matching time, so the script doesn't pick the product answer for you. If product wants a specific behaviour, tighten the check to match.

**Files written:**
- `bugs/D-1-dst-gap-bedtime/report.md`
- `bugs/D-1-dst-gap-bedtime/repro.py`
- `bugs/ledger.md` (created, since it didn't exist)

No application code was changed, so I didn't run `make test` or `make lint`.

**Next step:** once product has answered the question, run `/file-bug bugs/D-1-dst-gap-bedtime`. I haven't filed anything, because filing is visible to the team.