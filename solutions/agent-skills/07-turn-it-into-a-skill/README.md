# Solutions: Turn it into a skill

## Easy: run the skill on S-116

I haven't recorded the finished skill on S-116, but I have scored the longer request that you made it from. Use these numbers as a guide:

| | My result |
|---|---|
| What it wrote | One document, `docs/test-cases/S-116.md`, with 66 test cases |
| Conditions covered | 11.5 of 12 |
| Open questions | All four of mine were asked |

Your result should be close, because the steps in the skill came from that request. If you find Python code in the document, check that the skill loaded. My list is in [`S-116-reference.md`](../../../course-material/agent-skills/06-get-it-working-in-a-session-first/material/S-116-reference.md).

## Medium: a story of your own

My story is [`S-120.md`](../../../course-material/agent-skills/07-turn-it-into-a-skill/material/S-120.md). It says that each night has a **Delete** button, that a confirmation asks "Delete this night?", and that the diary, the usual bedtime and the nudge no longer count the night afterwards.

I left out two things on purpose. The story doesn't say what happens to the weekly summary and the CSV export, or whether you can undo a deletion.

The skill wrote 41 test cases and 11 open questions, and it found both gaps:

- "Does 'the diary' in AC3 include the weekly summary (S-116) and the CSV export (S-117)? Both would otherwise still count a deleted night."
- "Is a deletion reversible (undo, trash, restore)? Does it also delete the night's journal notes, and are the notes still available to the coach?"

If your run put an answer to your missing detail in an expected result, find out where the answer came from. Then look at the step that should have stopped it.

41 test cases is a lot for three acceptance criteria. You'll make the document shorter in "Writing instructions an agent follows".

## Hard: delete step 6

I haven't recorded this one. Step 6 tells the agent not to guess, so you may expect more guesses and fewer open questions. Check these things before you decide:

1. **Count the open questions** in both documents. Step 7 still asks for a list of them, so they may not go away.
2. **Look for my three questions about S-117.** What happens to a note that a spreadsheet reads as a formula? Which encoding does the file use? Do spaces around a note survive an export and an import?
3. **Check five expected results** against the story.

My first S-117 run, with step 6 in place, asked about the formulas and the encoding and missed the spaces. So one missing question doesn't prove that the step matters. Repeat the run before you decide.

## Recap

- **What did you have to take out of the prompt?** The story number, wherever it was. `<story-id>` replaces it in the file name.
- **The validator passes. What else do you need to check, and why?** Run the skill and score the document. The validator checks the format of the file, and it can't tell whether the instructions are any good.
- **Why did you test it in a fresh session, on S-117?** An old session still remembers your prompt. A new story shows whether the skill works for more than the one you wrote it for.
