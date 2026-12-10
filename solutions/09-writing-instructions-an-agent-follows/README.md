# Solutions: Writing instructions an agent follows

## Easy: turn a capital into a reason

This is version A's rule:

```text
- ALWAYS merge cases that differ only in their data into ONE case.
```

And here's the same rule in version B:

```text
- When two cases differ only in their data, make them one case and list the data values in it. The reader learns nothing new from the second row.
```

Your rule will use other words. Check that it says what to do in plain words and gives a reason that names the reader or a consequence for them. "The reader learns nothing new from the second row" works because the agent can apply it to a case the rule never mentioned. It can also tell when two cases only look alike, because one of them teaches the reader something new.

## Medium: run version B and count

These are my three runs of version B on S-117:

| Run | Cases | Cases per criterion (AC1 to AC6, Edge, Non-functional) | Open questions, all with a proposed answer |
|---|---|---|---|
| 1 | 36 | 5, 4, 8, 4, 5, 5, 3, 2 | 10 |
| 2 | 28 | 5, 3, 5, 4, 4, 3, 2, 2 | 7 |
| 3 | 31 | 5, 3, 6, 4, 5, 4, 2, 2 | 10 |

Every run covered all nine conditions on my reference list and asked two of the three open questions. The question about spaces around a note was never asked, because no run read the import code.

## Hard: remove a line and see what changes

I made two runs, each in a fresh session on a copy of version B with one line removed:

- **Without "Give every open question a proposed answer…"** ([`material/versions/B-without-proposal-line.md`](../../course-material/agent-skills/09-writing-instructions-an-agent-follows/material/versions/B-without-proposal-line.md)). The document had 32 cases and 8 open questions, and all 8 still had a proposed answer. The output template in step 7, with its "Proposed answer" column and the example row, was enough on its own. One criterion got 7 cases, which the checker from "Scripts and references" would fail.
- **Without step 1's sentence about a missing story** ([`material/versions/B-without-missing-story-step.md`](../../course-material/agent-skills/09-writing-instructions-an-agent-follows/material/versions/B-without-missing-story-step.md)). For S-999, the agent looked for the file, listed the three stories that exist, asked which one I meant, and wrote nothing, the same as with the sentence.

So in my runs, neither line changed the result that day. The proposed answers come from the template, and the model handles a missing story by itself. I'd still keep both, because they're short and they say what the skill expects in words a teammate can read. Your runs may differ. Whatever you keep, write the reason next to it in the skill, as version B does.
