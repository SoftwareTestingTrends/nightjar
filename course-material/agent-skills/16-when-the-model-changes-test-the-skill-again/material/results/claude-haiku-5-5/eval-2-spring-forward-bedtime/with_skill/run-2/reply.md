**Yes, it reproduces, but whether it's a defect depends on a product decision. I've filed it as confirmed with Expected marked "Not specified".**

- **What happens:** On 8 March 2026 Toronto clocks jump from 02:00 EST to 03:00 EDT, so 02:30 doesn't exist that day. The app stores the typed time as 07:30 UTC and shows it as 03:30 EDT, with no error or warning.
- **Why I didn't reject it as "not a bug":** No requirement or story says what should happen to a typed time in a DST gap. The only documented DST rule (`nudge.at_local_time`, T-114-6) normalises computed nudge times to 03:30, not user-entered ones. The triage rules say a reproducible report with no spec stays `confirmed`, and deciding the behaviour is product's call.
- **Question for product:** Should a typed bedtime in a gap be rejected, kept with a warning, or stored and shown normalised? Wake times have the same question.

**Files written:**
- `bugs/D-1-dst-gap-bedtime/repro.py`: uses a throwaway temp database. Exits 1 while the diary shows a different time from the one typed, and 0 once the input is rejected or shown as typed. The "fixed" condition is my choice and should be checked against product's answer. Ran 3 times: exit 1 each time.
- `bugs/D-1-dst-gap-bedtime/report.md`: bundle per `docs/bug-bundles.md`, status `confirmed`, tracker `not filed`.
- `bugs/ledger.md`: created, since it didn't exist yet, with the D-1 row.

I used the `bugs/D-<n>-<short-name>/` folder from the bundle contract rather than `bugs/<short-name>/` as your request said.

**Next step:** run `/file-bug bugs/D-1-dst-gap-bedtime` when you want it filed.

I left a scratch file at `.tmp/probe/probe_dst.py` because the shell asked for approval to delete it. It's safe to remove. I made no code changes and didn't run `make test`.