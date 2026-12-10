# Solutions: The description decides when it runs

## Easy: write four requests

Here are four of mine, from the held-out sets:

| Request | Should load the skill? | Why |
|---|---|---|
| negative cases for the CSV export story? | Yes | Planning what to test for a story, in a tester's own words |
| draft a checklist of what to verify for S-116 | Yes | The same job, asked for as a checklist |
| write unit tests for check_text in src/nightjar/claims.py | No | It asks for test code, which the skill says it isn't for |
| turn docs/test-cases/S-116.md into pytest tests | No | It starts from test cases that already exist and asks for automated tests |

Both near-misses share words with the skill, such as "tests", "test cases" and "S-116", so they're worth running. A request about the weather shares nothing, so it can't show you a description that's too broad.

## Medium: run the training set

Here's my run of version 3 on the training set:

```text
T5   FAIL 0.00  first: ['Read', 'Read', 'Read']  list the edge cases we need to check for docs/stories/S-116.md
...
should trigger: 9/10 pass · should not: 10/10 pass
```

Every other should-trigger request loaded the skill as its first move in all three runs, and every near-miss stayed out. The full output is in [`material/results/v3-train.txt`](../../course-material/agent-skills/08-the-description-decides-when-it-runs/material/results/v3-train.txt).

T5 names the story's file, so the agent's first move was to read that file, and the first-move rule counts that as a fail.

## Hard: follow one miss

I let T5 run on twice with version 3:

- **Run 1** read the story and answered in the chat with a list of edge cases, in 2 turns. It worked from the story only and flagged a real question: "from seven days ago up to and including last night" could mean 7 nights or 8.
- **Run 2** read the story, then loaded `write-test-cases` at step 2, and wrote `docs/test-cases/S-116.md` with 55 test cases.

So the same request gets a document one time and a list in the chat the next. For "list the edge cases", a list in the chat is a reasonable answer, so I'd change the label of T5 rather than the description. If your team wants every one of these requests to end in a reviewed document, change the description instead, and run the whole set again.
