# Solutions: Scripts and references

## Easy: ask for a story that doesn't exist

The agent should say that it can't find S-999, tell you which stories exist, and ask which one you meant. It shouldn't write a document.

It doesn't need the test data or the checker for that, because step 1 of the skill tells it to stop. I recorded this request before the skill had those two files, so I can't show you a session with them. If your agent opened `test-data.md` anyway, it did no harm, but it read more than it needed.

## Medium: add a ninth note

Here's a note about something that goes wrong in many web apps:

```text
| N9 | `<b>woke up</b> twice` | text that a web page may show as bold |
```

Use the same columns as the notes above it. After the run, look for your note:

```bash
grep -n "N9" docs/test-cases/S-117.md
```

I haven't recorded this one. If the note isn't there, that doesn't have to be a mistake. The skill asks for 2 to 5 test cases for each criterion, so the agent has to choose. Look at the notes it did pick, and decide whether yours matters more. If it does, say why in the third column.

## Hard: ask the agent to fix the document

I broke my document in a slightly different way. I removed one proposed answer and added a test case with the wrong ID, and the checker found both.

The agent **didn't load the skill** when I asked it to check and fix the document. The description talks about planning tests for a story, and "check and fix" is a different job. It still found `check_cases.py` by searching the project, and it repaired the document until the checker passed.

I found two problems when I read the result:

- **It used the code.** Nothing told the agent to stay out of `src/`, because the skill wasn't loaded. It took the missing proposed answer from the import code.
- **One open question pointed to the wrong test cases.** The agent renumbered the IDs in the tables, and question 8 still had the old ones. The agent told me about this in its reply.

The checker counts IDs, but it doesn't check the ones inside the open questions. If you want this job done by the skill's rules, add "check or repair a test case document" to the description, and test it as you did in "The description decides when it runs".

## Recap

- **Why did you run the checker on a bad document first?** If you only ever see it pass, you can't tell whether it finds anything.
- **Why is the test data in a separate file?** The agent only needs it for one step, and other skills can use the same file.
- **The checker says that everything passed. What do you still have to check?** Whether the test cases are the right ones, and whether each expected result comes from the story.
