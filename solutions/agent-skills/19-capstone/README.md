# Solutions: Capstone: a testing toolkit for NightJar

## Easy: something that wasn't checked

I'd pick the date in the file name. My report said that three date test cases never ran, because the skill couldn't change the clock. If your agent ran the date cases, pick another item from your list.

I'd tell my team before the release, and I'd say what could go wrong: "The export's file name uses today's date. We haven't tested it just before and after midnight, or for a user who has changed time zone. A wrong date there would be confusing, but no sleep data would be lost."

That tells the team what the risk is, so they can decide whether to wait. "Some date cases weren't checked" wouldn't help them.

You close this gap in Part 8, when you give `browser-check` a clock.

## Medium: list the test cases first

I added this step to `browser-check`, before step 1, and changed the other numbers:

```markdown
1. If the request names test cases, list every one of them before you open the
   browser: ID, can run or can't run, and why. A case can't run if it needs data
   or a setting that you don't have. Copy each "can't run" case into "What you
   didn't check" at the end, so the reader doesn't take it for a PASS.
```

I haven't recorded a session with this step. When you read your list, look for two mistakes. The agent may say that a test case can't run when `--now` would make it possible. It may also say that one can run, and then leave it out of the report. Count the IDs in the list and in the report, and compare them with the document.

## Hard: run the repro three times

My script is [`run_repro.py`](run_repro.py). To try it, copy it into the plugin:

```bash
mkdir -p plugins/nightjar-qa/skills/verify-fix/scripts
git show origin/main:solutions/agent-skills/19-capstone/run_repro.py > plugins/nightjar-qa/skills/verify-fix/scripts/run_repro.py
```

I ran it on D-2 from my own session, before the fix:

```text
$ python3 plugins/nightjar-qa/skills/verify-fix/scripts/run_repro.py bugs/D-2-export-newest-first/repro.py
run 1: exit 1  export order: ['2026-03-04', '2026-03-03', '2026-03-02']
run 2: exit 1  export order: ['2026-03-04', '2026-03-03', '2026-03-02']
run 3: exit 1  export order: ['2026-03-04', '2026-03-03', '2026-03-02']
still broken
```

And after the fix:

```text
run 1: exit 0  export order: ['2026-03-01', '2026-03-02', '2026-03-03']
run 2: exit 0  export order: ['2026-03-01', '2026-03-02', '2026-03-03']
run 3: exit 0  export order: ['2026-03-01', '2026-03-02', '2026-03-03']
fixed
```

If the repro script is missing or can't start, it says `not clear`. Without that, a script that never ran could look like a bug that's still there.

In `verify-fix`, I replaced the first sentence of step 2 with this:

```markdown
2. For each one, run its repro 3 times with
   `python3 ${CLAUDE_SKILL_DIR}/scripts/run_repro.py bugs/<bundle>/repro.py`. It
   prints each exit code. Copy the codes from its output into the ledger.
```

The exit codes are now part of the normal output, so the agent doesn't need a separate command to see them. I tested the script, but I haven't recorded a session with the new step. Claude Code may ask you before it runs the script for the first time.

This changes the plugin, so give it a new version number before you share it.

## Recap

- **The developer's tests passed. Why did they miss both bugs?** They used one night, so there was no order to get wrong, and they never looked at the times in the file.
- **Why did you keep the write token out of the agent's session?** Then the agent can't file a ticket or a comment, whichever command it tries. You read the draft first and file it yourself.
- **Everything passed in the last browser check. What did you still have to read?** The list of what wasn't checked.
