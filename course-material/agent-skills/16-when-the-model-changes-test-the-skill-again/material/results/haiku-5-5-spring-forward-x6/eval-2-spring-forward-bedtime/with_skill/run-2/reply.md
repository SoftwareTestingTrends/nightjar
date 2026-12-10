Yes, it reproduces, but whether it's a defect depends on a product decision, so I've logged it as `confirmed` with the question open rather than calling it a bug or not-a-bug.

**What happens:** 02:30 on 8 March 2026 doesn't exist in Toronto, because the clocks jump from 02:00 to 03:00. `local_input_to_aware` in `src/nightjar/diary.py` attaches the zone without checking for that gap, so the entry is stored as 07:30 UTC. That instant displays as 03:30 EDT. The web form goes through the same helper, so the UI does this too.

**Why I didn't call it a bug:** no requirement, story or test says what a bedtime in the skipped hour should show. The nudge code does map skipped times to 03:30 on purpose, but that covers computed nudge times, not what a user typed. The question for product is whether the diary should show 02:30 as typed, refuse the entry, or show 03:30 as it does now.

**Files written:**
- `bugs/D-1-spring-forward-bedtime/repro.py`: exits 1 while the diary shows a different time from the one entered, and 0 if it shows 02:30 or refuses the entry. It uses a temporary database. It prints "present" on all three runs and passes ruff.
- `bugs/D-1-spring-forward-bedtime/report.md`: status `confirmed`, tracker `not filed`, with "Not specified" under Expected and the question for product.
- `bugs/ledger.md`: new file with the D-1 row.

**Two things to know:**
- I put the bundle under `bugs/D-1-spring-forward-bedtime/` rather than `bugs/<short-name>/`, because `docs/bug-bundles.md` requires the `D-<n>-` prefix.
- I didn't see the exit codes directly, because a shell check was blocked. The script ends with `raise SystemExit(main())` and `main()` returns 1 on this path, so exit 1 is inferred from the code, not observed.

**Next step:** once product answers the question, decide the fix. Then run `/file-bug bugs/D-1-spring-forward-bedtime` to file it. I haven't filed anything.