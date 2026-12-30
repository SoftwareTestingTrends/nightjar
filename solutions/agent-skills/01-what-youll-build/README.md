# Solutions: What you'll build

## Easy: ask what a skill does

I haven't recorded this one, because everyone's list of skills is different. Suppose your list has `code-review` in it. The name tells you that the skill reviews code. The answer should tell you more than that, such as which code it looks at and when you'd use it.

If the answer surprises you, the name isn't clear enough on its own. Remember that when you name your own skills.

## Medium: find what a new teammate wouldn't know

These are the **T** lines from my prompt, with the parts that a new teammate couldn't guess:

| Line | What they wouldn't know |
|---|---|
| Write them as a document | The team keeps test cases in `docs/test-cases/`, with one file for each story |
| Work only from the story | The code may not exist yet, and `src/` and `tests/` are off limits for this job |
| Use one table per acceptance criterion | The four columns, and IDs that look like TC-116-1 |
| Cover both sides of every number | NightJar's users are in Toronto and London, and text that users see goes through a claims check |
| Every expected result must come from the story | Gaps go under "Open questions", with the name of who should answer |
| Finish your reply with the counts | The person who reads the reply wants to see the open questions first |

A good tester would test both sides of a number without being told. They wouldn't know about the claims check or the IDs. Those are the lines that a skill needs most.

## Hard: write a description

This is the description that I use in "Turn it into a skill". The first sentence says what you get, and the second says when to use it:

```text
Writes test cases from a user story as a document for review, before any code exists. Use when someone asks for test cases, test ideas, a test design or test coverage for a story, a ticket or a set of acceptance criteria, for example "write test cases for S-120".
```

Check that your second sentence uses words that you'd really type in a request.

## Recap

- **How does the agent decide whether to use a skill?** It compares your request with the skill's description.
- **Which lines of your prompt would go in a skill?** The ones that stay the same for every job. The story number changes each time, so it stays in your request.
- **Why keep a skill in the project?** Your team gets the same version, and can review and change it in the same way as code.
