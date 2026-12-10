# Solutions: What you'll build

## Easy: check that Claude Code is installed

```text
$ claude --version
2.1.337 (Claude Code)
```

Your version number will probably be different, which is fine. Any number followed by `(Claude Code)` means it's installed.

## Medium: ask the agent which skills it has

Here's part of the answer I got in an empty folder, with Claude Code 2.1.337:

```text
Built-in / Claude Code
update-config, keybindings-help, code-review, simplify, fewer-permission-prompts,
claude-approvals, loop, schedule, claude-api, workflow-authoring, run,
plugin-authoring, init, security-review
```

My list was longer than this, because I have plugins installed and their skills were listed too. Your list will have different names. If your list isn't empty, the exercise worked, even though you haven't written a skill yet.

## Hard: find the prompt you paste most often

Here's a prompt for writing test cases from a NightJar story, marked the way the exercise asks:

```text
J  Write test cases for story S-116 (docs/stories/S-116.md) for me to review before development starts.
T  - Write them as a document, not code: save them to docs/test-cases/S-116.md.
T  - Work only from the story and the documents it links to. Don't read src/ or tests/: the code doesn't exist yet, and test cases must come from the spec, not from code.
T  - Use one table per acceptance criterion, with the columns ID (TC-116-1, TC-116-2, ...), Condition, Steps and Expected result. Give concrete data: dates, times, time zones.
T  - Cover both sides of every number in the story, dates and times around midnight, time zone changes, daylight saving in America/Toronto and Europe/London, no data and the minimum data, and the claims check on any text the user sees.
T  - Every expected result must come from the story. If the story doesn't say, don't guess: put it under "Open questions" at the end, with who should answer it.
T  - Finish your reply with how many cases you wrote per acceptance criterion and the open questions.
```

Only the first line is about this one job. The story number also shows up in two T lines, in the file name and in the case IDs, but a skill would fill those in from whichever story you name. Everything else describes how this team writes test cases, so it belongs in a skill.
