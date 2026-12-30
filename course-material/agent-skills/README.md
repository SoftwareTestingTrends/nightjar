# Course material: Teach the Agent to Test

The recorded runs, scripts and outputs behind the course
[**Teach the Agent to Test: Building Agent Skills for QA**](https://softwaretestingtrends.com/courses).
When a lesson says "this lesson's `material/` folder", it means
`course-material/agent-skills/<lesson>/material/` here. Folder numbers match the lesson
numbers on the site.

The skills themselves are on NightJar's lesson branches (`lesson/first-skill`,
`lesson/skill-descriptions` and so on), and the solutions to each lesson's exercises are in
[`solutions/agent-skills/`](../../solutions/agent-skills/). This folder holds the evidence: what the agent was asked, what it
did, and what came out.

| Folder | Lesson |
|---|---|
| [`03-how-an-agent-session-works`](03-how-an-agent-session-works/material/) | How an agent session works |
| [`04-stop-pasting-the-same-prompt`](04-stop-pasting-the-same-prompt/material/) | Stop pasting the same prompt |
| [`05-anatomy-of-a-skill`](05-anatomy-of-a-skill/material/) | Anatomy of a skill |
| [`06-get-it-working-in-a-session-first`](06-get-it-working-in-a-session-first/material/) | Get it working in a session first |
| [`07-turn-it-into-a-skill`](07-turn-it-into-a-skill/material/) | Turn it into a skill |
| [`08-the-description-decides-when-it-runs`](08-the-description-decides-when-it-runs/material/) | The description decides when it runs |
| [`09-writing-instructions-an-agent-follows`](09-writing-instructions-an-agent-follows/material/) | Writing instructions an agent follows |
| [`10-scripts-and-references`](10-scripts-and-references/material/) | Scripts and references |
| [`11-a-skill-that-drives-the-browser`](11-a-skill-that-drives-the-browser/material/) | A skill that drives the browser |
| [`12-a-skill-that-files-bugs`](12-a-skill-that-files-bugs/material/) | A skill that files bugs |
| [`13-rules-a-skill-cant-promise`](13-rules-a-skill-cant-promise/material/) | Rules a skill can't promise: ask rules, hooks and tokens |
| [`14-skills-that-hand-off`](14-skills-that-hand-off/material/) | Skills that hand off |
| [`15-does-the-skill-help`](15-does-the-skill-help/material/) | Does the skill help? |
| [`16-when-the-model-changes-test-the-skill-again`](16-when-the-model-changes-test-the-skill-again/material/) | When the model changes, test the skill again |
| [`17-share-it-with-your-team-plugins`](17-share-it-with-your-team-plugins/material/) | Share it with your team: plugins |
| [`18-skills-you-didnt-write`](18-skills-you-didnt-write/material/) | Skills you didn't write |
| [`19-capstone`](19-capstone/material/) | Capstone: a testing toolkit for NightJar |

"What you'll build" and "Meet NightJar" have no recorded runs.

## Reading a transcript

Most runs were recorded with `claude -p --output-format stream-json`, so a transcript is a
`.jsonl` file with one event per line: the session's settings first (`"subtype":"init"`), then
each assistant message, each tool call and its result, and a final `"type":"result"` line with
the turn count and duration. Search for `"name":"Skill"` to see when a skill loaded, and for
`"is_error":true` to see blocked or failed commands.

## Commit hashes in the recordings

The runs were recorded on 7 December 2026. On 9 December the lesson branches were rebuilt on
a newer `main`, which gave every commit on them a new hash. A transcript, a `run.json` or a draft
may still name a commit by its old hash. The lessons name the new ones, and each new commit has
the same skill and app files as the old one it replaced.

## What was changed before publishing

- Python environments, the copies' own `.git/` folders and caches were left out, and so were
  the files used to make the videos.
- The recording machine's home folder appears as `/Users/you`, and the folders the recordings
  ran in are shortened to start there.
- Some sessions listed the recording account's claude.ai connectors in their first line. Those
  entries were removed; none of them were used.

Everything else is as it ran.
