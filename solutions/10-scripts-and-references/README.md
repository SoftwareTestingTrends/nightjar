# Solutions: Scripts and references

## Easy: see the checker fail

```text
$ python3 .claude/skills/write-test-cases/scripts/check_cases.py docs/stories/S-117.md docs/stories/S-117.md
FAIL  AC1: 0 case(s) (no section with cases)
FAIL  AC2: 0 case(s) (no section with cases)
FAIL  AC3: 0 case(s) (no section with cases)
FAIL  AC4: 0 case(s) (no section with cases)
FAIL  AC5: 0 case(s) (no section with cases)
FAIL  AC6: 0 case(s) (no section with cases)
FAIL  Edge: 0 case(s) (no section with cases)
FAIL  Non-functional: 0 case(s) (no section with cases)
PASS  case IDs TC-117-1 to -0 in order
PASS  every case has an expected result
PASS  no open questions section (none needed)
PASS  no test code in the document

4 passed, 8 failed
```

The checker found the eight criteria in the story, then looked for a section of cases for each one in the "document", which here is the story itself. The four checks that passed had nothing to check, so a PASS on an empty document tells you very little.

## Medium: watch when each file is used

In each of my three runs:

| Step | What the agent did |
|---|---|
| 1 | Loaded `write-test-cases` |
| 2 | Read `docs/stories/S-117.md` |
| 3 | Read `references/test-data.md` |
| Later | Wrote `docs/test-cases/S-117.md`, after a shell command for it was turned down as too long |
| Next | Ran `check_cases.py`: `13 passed, 0 failed` |

The documents had 30, 29 and 30 cases, with no more than five for any criterion, and all three used Sam, Lee and Ana and the notes N1 to N8.

## Hard: break it, then ask for a fix

I broke one of my documents in the same two ways. I emptied the proposed answer of open question 1, and I added a case, TC-117-31, to the end of the AC1 table. The checker failed on both:

```text
FAIL  case IDs TC-117-1 to -31 in order (found [1, 2, 3, 4, 31, 5, 6, 7, 8, 9, 10, 11]...)
FAIL  all 8 open questions have a proposed answer and an owner (missing in: 1)
11 passed, 2 failed
```

Then I asked, in a fresh session: "Check docs/test-cases/S-117.md and fix it."

The agent **didn't load the skill**. "Check and fix" isn't the job the description describes, so the agent worked without it. It still found `check_cases.py` by searching the repository and used it. It renumbered the new case to TC-117-5 and moved the later IDs up by one, and then the checker passed with `13 passed, 0 failed`.

Because the skill wasn't loaded, nothing told the agent to keep out of the code. It read NightJar's import code, filled in the missing proposed answer from it, and added a new open question. The import trims spaces around a note, so the note with padded spaces can't survive a round trip. My reference list has had that question since "Turn it into a skill", and skill-creator's draft found it the same way.

It also left one mistake, and it said so. After the renumbering, open question 8 still pointed at the old case IDs.

There are two things to take from this run:

- A request the description doesn't cover runs without the skill's rules. If "check and fix" is a job you want done the skill's way, the description has to say so. You saw how to test that in "The description decides when it runs".
- The checker counted the IDs, but nothing checked that the references to them still matched, so read the agent's reply as well as the checker's last line.
