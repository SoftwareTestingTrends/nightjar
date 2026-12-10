I can check NightJar in five ways. Which one do you want?

| If you want to know | I'd use |
|---|---|
| Whether a page flow works, step by step, with a screenshot of each step (logging a night, CSV import, the diary, the nudge banner) | **browser-check** |
| Whether something that looks broken really is, with a minimal repro and a row in the defect ledger | **triage-bug** |
| Whether a known bug is fixed now, by rerunning each bug bundle's repro and updating the ledger | **verify-fix** |
| What to test for a story, such as S-114, written up as test cases for review | **write-test-cases** |
| How to get a bug into the tracker | You run `/file-bug`. I can't start it. |

I can also run the project's own checks: `make test`, `make lint`, `make e2e` and `make evals`.

Which would you like? If you just want a general "is NightJar OK?", I can start with the test suite and lint, then walk through the main page flow in the browser.
