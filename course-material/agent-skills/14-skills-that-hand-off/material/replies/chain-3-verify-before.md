No, D-1 is not fixed. The repro exited 1 on all 3 runs. Each run printed `2-night CSV imported twice -> 4 nights stored (expected 2)`.

| ID | Result | Runs | Tracker key |
|---|---|---|---|
| D-1 | still broken | 3 of 3 exited 1 | NJ-12 (D-1 is a duplicate of it) |

- **Ledger and report:** I changed the status in `bugs/ledger.md` and in the bundle's `report.md` from `confirmed` to `still broken`. The ledger's Last checked cell already read "2026-12-07, repro exit 1 (3 of 3)", which matches these runs, so I left it as is.
- **Tracker comment:** I drafted a short comment for NJ-12 at `bug-drafts/D-1-csv-reimport-duplicates-verified.md`. I haven't posted it, because the team sees it. Post it yourself when you're ready.
