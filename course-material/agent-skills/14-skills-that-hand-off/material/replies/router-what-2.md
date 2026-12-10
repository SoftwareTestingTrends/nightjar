The request is open-ended, so I can't tell which of these you want. Which one is it?

- **Check a flow in the browser** (`browser-check`): I walk through something on the page, like logging a night, importing a CSV, the diary, or the nudge banner. I report pass or fail with a screenshot for each step.
- **Confirm a suspected bug** (`triage-bug`): you tell me something looks broken. I reproduce it and write a bug bundle with a minimal repro script and a ledger row.
- **Recheck known defects** (`verify-fix`): I rerun the repro scripts for the open bugs in the ledger and update their status.
- **Plan tests for a story** (`write-test-cases`): I write test cases for a story such as S-114 (the bedtime nudge), in a document for review.

I can also run the project's own checks: `make test`, `make lint`, `make e2e` and `make evals`. These are the unit and API tests, lint, the browser test and the coach evals. To file a bug in the tracker, run `/file-bug` yourself, because I can't start it.

If you just want a general "is NightJar OK?", I'd start with `make test` and `make lint`. Tell me which of these you'd like.
