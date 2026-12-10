# S-117 retro: one change, story to verified fix

Seven sessions, joined only by files, all with the `nightjar-qa` plugin loaded (Claude Code 2.1.337,
Sonnet 5.5). Session 4 ran once for each bug. The transcripts are in the course's capstone material.

| Session | Skill | What happened |
|---|---|---|
| 1. "Write the test cases" | write-test-cases | 27 cases in `docs/test-cases/S-117.md`, checker 13 passed, 0 failed; 9 open questions, each with a proposed answer |
| 2. Browser check | browser-check | AC1 to AC4 with the sample diary (21 nights). AC3 fails (every time ends `+00:00`) and AC4 fails (newest first). The date cases didn't run |
| 3. "Can you triage these?" | triage-bug | D-1 (offsets) and D-2 (order) confirmed, each repro exits 1 three times; bundles and ledger rows; two `/nightjar-qa:file-bug` commands for a person to run |
| 4. `/nightjar-qa:file-bug` ×2 | file-bug | 9 and 10 searches, no duplicate (NJ-11 related), two drafts, stopped for approval; a person filed NJ-15 and NJ-16 |
| 5. "Record the keys" | none | Keys written to the bundles and the ledger, following `docs/bug-bundles.md` |
| 6. "Are D-1 and D-2 fixed?" | verify-fix | Both fixed, "3 of 3"; closing comments drafted, not posted |
| 7. Browser recheck | browser-check | AC1 to AC4 pass on the fixed build |

## Which skill needs work next: browser-check

Both browser checks were asked for AC1 to AC4, 15 of the 27 cases. `browser-check` found both
bugs, but it can test only what its helper (`with_app.py`) can set up:

- **No clock.** The helper can't set "now", so the date cases (TC-117-2 to 4) never ran.
  NightJar's `create_app(clock=…)` already accepts one.
- **One data file.** The helper loads one CSV, and the sample diary is already in order, so after
  the fix AC4 only showed that the export doesn't scramble a sorted diary. The test-data reference
  describes the data sets the cases need (clock-change nights, nights logged out of order), and the
  helper can't build them.

Next changes, in order:

1. A `--now` option for the helper.
2. A way for the helper to build the reference data sets.
3. A `browser-check` step that lists which of the requested cases this run can and can't execute,
   before it starts.

To measure the change, run the same browser request before and after, and count how many of the
requested cases actually ran.

## Also worth fixing

- **Exit codes.** Claude Code turned down 16 commands across the eight recorded sessions, and nine
  of them, in triage, filing and verification, contained `$?`. In session 6 the agent never saw an
  exit code, so "exit 0 (3 of 3)" in the ledger is an inference, and the agent said so. A short
  script that runs a repro three times and prints each exit code would be one allowed command.
- **Comment drafts.** The tracker refused `verify-fix`'s closing comment for NJ-15, because the
  draft didn't start with a `# ` heading line. `file-bug`'s comment drafts have the same gap.
  `verify-fix` and `file-bug` should both write that line.
- **Recording keys** after a person files has no skill. The agent followed the bundle guide.

## Still open for product

- Line endings: the export writes LF, and open question 5 proposes CRLF, as standard CSV does.
- Open question 9: S-117 traces to BR-07, which is about a wind-down routine and doesn't mention
  export.
