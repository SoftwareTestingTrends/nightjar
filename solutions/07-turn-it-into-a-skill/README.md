# Solutions: Turn it into a skill

## Easy: find the skill

Here's each line of the guided prompt, with the step that replaced it:

| Guided prompt | `SKILL.md` |
|---|---|
| "for me to review before development starts" | The opening line: "test cases are a document a tester reviews with Product before development starts" |
| "Write them as a document, not code: save them to docs/test-cases/S-116.md" | Step 2, with `<story-id>` in place of S-116, and the line "They are not automated tests" |
| "Work only from the story and the documents it links to. Don't read src/ or tests/" | Step 1 |
| "one table per acceptance criterion … ID, Condition, Steps and Expected result … concrete data" | Step 4, and the example row at the end |
| "Cover both sides of every number … midnight … daylight saving … the claims check" | Step 5 |
| "If the story doesn't say, don't guess: put it under Open questions … with who should answer it" | Steps 6 and 7 |
| "Finish your reply with how many cases you wrote per acceptance criterion and the open questions" | Step 8 |

Step 3, the test data at the top of the file, is new in the skill.

Here's the validator's output:

```text
$ claude plugin validate .claude/skills
Validating components in: /Users/you/nightjar/.claude/skills

✔ Validation passed
```

## Medium: run it on S-117 and score it

Here's my run, scored against my reference list:

| | My run |
|---|---|
| First step | `Skill write-test-cases` |
| Read `src/` or `tests/`? | No. It read the story, BR-07, PR-21, `docs/claims.md` and S-116 |
| What it wrote | `docs/test-cases/S-117.md`: 77 test cases and 15 open questions |
| Conditions covered | 9 of 9 |
| My three open questions | 2 asked (formulas in notes, as OQ8; the encoding, as OQ14), 1 missed (spaces around a note after a round trip) |

The missed question shows up as a case instead. TC-117-48 expects a note's spaces to be kept on export, which is what the story says. Only someone who knows that the import trims notes would ask whether the round trip keeps them.

## Hard: a story of your own

My story, [`material/S-120.md`](../../course-material/agent-skills/07-turn-it-into-a-skill/material/S-120.md), has three acceptance criteria about deleting a night. Each night has a "Delete" button, a confirmation asks "Delete this night?", and afterwards the diary, the usual bedtime and the nudge no longer count it. I left out what happens to the weekly summary and the CSV export, and whether a deletion can be undone.

From the same short request, the skill wrote 41 test cases and 11 open questions in 12 turns. It found both gaps I'd left:

- OQ-2: "Does 'the diary' in AC3 include the weekly summary (S-116) and the CSV export (S-117)? Both would otherwise still count a deleted night."
- OQ-7: "Is a deletion reversible (undo, trash, restore)? Does it also delete the night's journal notes, and are the notes still available to the coach?"

It also asked about the median of an even number of nights, the same gap as in S-116, and chose test data where the answer doesn't matter.

As with S-117, 41 cases for three acceptance criteria is a lot. If your run asked about what you left out, the skill did its job on a story nobody had seen. If it answered the question in an expected result instead, write down where the answer came from. That's the line to fix in the skill.
