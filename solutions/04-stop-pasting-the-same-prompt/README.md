# Solutions: Stop pasting the same prompt

## Easy: see the rules file at work

Here's the answer I got, in one turn with no tool calls:

```text
The project CLAUDE.md has these rules on datetimes:

- Always timezone-aware. Never create a naive datetime. Use `zoneinfo`.
- Store instants in UTC. Keep the IANA zone alongside, and compute local times from that zone.
- Never read the real clock in logic. Take `now` as a parameter. The app injects `clock`.

Under "Things agents get wrong," it also lists these datetime pitfalls:

- Midnight crossing. 23:30 and 00:30 are 2 hours apart, not 23. Use `minutes_since_noon`.
...
```

Your wording will differ. Check the answer against `CLAUDE.md` itself. In my run, every rule matched the file except the "2 hours", which the agent added on its own. The right gap is one hour, and `CLAUDE.md` doesn't state it.

When I asked the same question in a copy of NightJar that I hadn't trusted, the answer began:

```text
My instructions don't say anything about how to handle datetimes in this project.
No CLAUDE.md or similar project file was loaded into my context, ...
```

You'll get an answer like this if you didn't say yes when Claude Code asked whether you trust the folder.

## Medium: sort your own prompt

Here's the NightJar prompt from the lesson, sorted. R stands for "your request", S for "skill" and F for "rules file".

```text
R  Write test cases for story S-116 (docs/stories/S-116.md) for me to review before development starts.
S  - Write them as a document, not code: save them to docs/test-cases/S-116.md.
S  - Work only from the story and the documents it links to. Don't read src/ or tests/: ...
S  - Use one table per acceptance criterion, with the columns ID (TC-116-1, TC-116-2, ...), ...
S  - Cover both sides of every number in the story, dates and times around midnight, ...
S  - Every expected result must come from the story. If the story doesn't say, don't guess: ...
S  - Finish your reply with how many cases you wrote per acceptance criterion and the open questions.
```

No line got an F. A line such as "never read `src/`" only makes sense for test design. When the agent fixes a bug, it has to read `src/`, so that line can't go in a file that every session reads. If your own prompt has a line like "our dates are always in UTC" or "run `make test` to check your work", that one belongs in the rules file, because every task needs it.

## Hard: watch a skill load, then start it by name

In my recording of the first request, these were the agent's first three steps:

```text
1  Skill  write-test-cases        Launching skill: write-test-cases
2  Read   docs/stories/S-117.md
3  Glob   docs/**/*
```

With `/write-test-cases S-116`, the skill starts straight away, because you named it. In both sessions, the files should begin with the test data the cases reuse, followed by one table per acceptance criterion and the open questions at the end. That shape comes from the skill's steps.

If the first session didn't load the skill, check that you're on `lesson/first-skill` with `git branch --show-current`, and that `.claude/skills/write-test-cases/SKILL.md` exists.
