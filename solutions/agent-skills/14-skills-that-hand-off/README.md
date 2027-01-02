# Solutions: Skills that hand off

## Easy: ask for a test of the CSV import

I asked this twice, and both sessions did the same. The agent loaded `test-nightjar`, the router, and then `browser-check`.

I'd also have picked `browser-check`. "Test the CSV import" names a feature that you can see on the page, and it doesn't report a bug. If you'd said that the import looks wrong, `triage-bug` would be the better choice.

My recordings are [`router-route-1.jsonl`](../../../course-material/agent-skills/14-skills-that-hand-off/material/runs/router-route-1.jsonl) and [`router-route-2.jsonl`](../../../course-material/agent-skills/14-skills-that-hand-off/material/runs/router-route-2.jsonl).

## Medium: report the clock bug

You may not get a folder or a row. I gave this version of `triage-bug` a similar report three times for "Does the skill help?", and the answers didn't agree:

| Session | What the agent decided |
|---|---|
| 1 and 2 | It isn't a bug, because 02:30 doesn't exist that night. No folder and no row |
| 3 | It's a bug, because NightJar changes the time without telling you |

This was the row from the third session. That project had no ledger yet, so the bug got the first number:

```text
| D-1 | Bedtime 02:30 on 2026-03-08 (Toronto, nonexistent DST-gap time) silently stored and shown as 03:30 | confirmed | not filed | 2026-12-07, repro exit 1 (3 of 3) |
```

Your ledger already has D-1 for the import bug, so a new row should be **D-2**, with its own folder. If the agent changed the D-1 row, it didn't follow step 4 of `triage-bug`. It should only update a row that describes the same bug.

No story says what NightJar should do at 02:30, so the agent has to guess whether it's a bug. In "Does the skill help?", you'll measure this and change the skill.

## Hard: check the ledger with a script

My script is [`check_ledger.py`](check_ledger.py). It reads the list of statuses from `docs/bug-bundles.md`, so you don't have to change the script when the team adds one. To try it, copy it into the skill:

```bash
mkdir -p .claude/skills/verify-fix/scripts
git show origin/main:solutions/agent-skills/14-skills-that-hand-off/check_ledger.py > .claude/skills/verify-fix/scripts/check_ledger.py
```

First I ran it on a good ledger, and then I changed the status of D-1 to `broken`:

```text
$ python3 .claude/skills/verify-fix/scripts/check_ledger.py
0 problem(s) found
$ python3 .claude/skills/verify-fix/scripts/check_ledger.py
FAIL  D-1: status 'broken' isn't one of: confirmed, not reproduced, filed, fixed, still broken
1 problem(s) found
```

Then I added this to the end of step 4 in `verify-fix`:

```markdown
   Then run `python3 ${CLAUDE_SKILL_DIR}/scripts/check_ledger.py`, and fix every
   FAIL.
```

I tested the script, but I haven't recorded a session with the new step.

The script can't find every mistake. In one of my earlier sessions, the agent wrote "still broken" in the **Last checked** column and left the status as `confirmed`. That's the wrong status, but it's on the list, so this script would pass it. You still have to compare the status with what the repro script printed.

## Recap

- **Why do these skills pass files to each other?** The next session doesn't remember the last one. Files also let a teammate or a different agent continue the work.
- **Why does `triage-bug` give you a command and not start `file-bug`?** Only you can start `file-bug`, because the whole team sees a ticket.
- **The repro script passes after a fix. What do you still have to run?** All the tests, with `make test`. The script only looks at one bug, and the fix may have broken something else.
