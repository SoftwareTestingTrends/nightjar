Yes, D-1 and D-2 are both fixed. Each repro passed on 3 of 3 runs after the developer's export commit (`4d90aca`).

| ID | Result | Runs passing | Tracker |
|---|---|---|---|
| D-1 | fixed | 3 of 3 | NJ-15 |
| D-2 | fixed | 3 of 3 | NJ-16 |

- **D-1 (time offset):** the exported bedtime is now `2026-03-01T00:25:00-05:00`, which is the night's own offset and matches what S-117 AC3 expects.
- **D-2 (export order):** nights now export oldest first (`03-01`, `03-02`, `03-03`), as S-117 AC4 expects.

My shell blocked the `echo $?` I used to capture exit codes. So I took "exit 0" from the repros finishing with no error and printing the expected values. I didn't see the code printed.

I set both to `fixed` in `bugs/ledger.md` and in each bundle's `report.md`. I also wrote a short closing comment for each ticket, `bug-drafts/D-1-export-utc-offset-verified.md` and `bug-drafts/D-2-export-newest-first-verified.md`. I haven't posted them to NJ-15 or NJ-16, so that's yours to do.

This only covers the two repro scripts. I didn't run `make test`, so I can't say the rest of the suite still passes after the fix.
