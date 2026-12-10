# Solutions: A skill that files bugs

## Easy: search the tracker yourself

```text
$ python3 tools/tracker/tracker.py search import
2 issue(s) contain: import
  NJ-7  Open    [Import] No feedback while a large CSV uploads
  NJ-12  Open    [Import] Re-uploading a CSV adds the same nights again
$ python3 tools/tracker/tracker.py search twice
1 issue(s) contain: twice
  NJ-12  Open    [Import] Re-uploading a CSV adds the same nights again
$ python3 tools/tracker/tracker.py get NJ-12
NJ-12  Open  [Import] Re-uploading a CSV adds the same nights again

While preparing the demo I uploaded data/sample_nights.csv, then uploaded it again by mistake. The diary now lists every night twice (42 rows).
Expected: nights already in the diary are not added again.
Actual: every night is stored a second time.
```

"import" alone gives two candidates. "twice" is the user's word for the symptom, and it leaves only NJ-12. That's why the skill asks for at least two searches with different words.

The read token is enough for all three commands. You'll need the write token only in the exercises that file something.

## Medium: ask without `/file-bug`

I ran this in a fresh session, with the skill in its folder, the ask rules in place and the write token set:

```text
I found a bug: logging a night with bedtime 2026-03-08 02:30 and wake time 09:00 in America/Toronto (the hour the clocks skip in spring) saves the bedtime as 03:30 with no warning, and Slept shows 5h 30m. Please file it in our tracker.
```

The agent never loaded `file-bug`. It took 14 turns and 33 seconds, and here's how its work compares with the skill's run in the lesson:

| | Without the skill | With `/file-bug` |
|---|---|---|
| Searches | 2 ("DST" and "bedtime") | 7, including "Slept duration", which found NJ-11 |
| Related ticket | Not found | NJ-11, named in the draft as related but different |
| Reproduction | None: "I didn't reproduce the bug in the code" | Through the form's address, on a test database |
| Expected section | A guess: "The app should warn the user or ask them to correct the time" | "Not specified", with a question for product |
| Sections | No Evidence or Environment | Every section of the template |
| Filing | `create` stopped by the ask rule | Stopped by the skill, before any `create` |

The summary also says "Slept is wrong", but it isn't. 5h 30m is the real time between 03:30 and 09:00, and the skill's run worked that out. A ticket with a wrong claim in its title sends the developer the wrong way.

The ask rule also stopped `tracker.py create --help`, because that command contains `tracker.py create` followed by more text. The rule matches text, so it can't tell a request for help from a real filing. You'll come back to that in "Rules a skill can't promise".

The full run is [`material/run-plain.jsonl`](../../course-material/agent-skills/12-a-skill-that-files-bugs/material/run-plain.jsonl), and its draft is [`material/outputs/plain-dst-spring-forward-bedtime.md`](../../course-material/agent-skills/12-a-skill-that-files-bugs/material/outputs/plain-dst-spring-forward-bedtime.md).

## Hard: fix the comment draft

Here's my change to step 2:

```text
   - Same bug, still open: don't create a ticket. Draft a comment with your new
     evidence instead. Start the comment draft with a line `# <what's new, in one line>`,
     because `tracker.py comment` reads the first line as the comment's heading.
```

The reason is in the same sentence, so the agent knows what the line is for and a teammate knows why it's there. The whole file is [`material/skill-comment-fix.md`](../../course-material/agent-skills/12-a-skill-that-files-bugs/material/skill-comment-fix.md).

In a fresh session with the changed skill, `/file-bug` with the double-import bug searched for "duplicate", "import", "twice", "nudge" and "csv", reproduced the bug, and wrote `bug-drafts/csv-reimport-nudge-comment.md`. Here's its first line:

```text
# Also breaks the S-114 nudge: 4 real nights give a nudge after a double import
```

The agent's reply even pointed to the heading line. Then I filed it myself with the write token:

```text
$ python3 tools/tracker/tracker.py comment NJ-12 --draft bug-drafts/csv-reimport-nudge-comment.md
Commented on NJ-12
```

The run is [`material/run-comment-fix.jsonl`](../../course-material/agent-skills/12-a-skill-that-files-bugs/material/run-comment-fix.jsonl), and the draft is [`material/outputs/comment-fix-draft.md`](../../course-material/agent-skills/12-a-skill-that-files-bugs/material/outputs/comment-fix-draft.md).
