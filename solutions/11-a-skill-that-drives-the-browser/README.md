# Solutions: A skill that drives the browser

## Easy: run the helper yourself

```text
$ python3 .claude/skills/browser-check/scripts/with_app.py -- curl -s '{url}' | grep -E "running at|more nights"
NightJar is running at http://127.0.0.1:53675 with an empty test database.
      <p class="big" data-testid="nudge-cold-start">Log 7 more nights to get your wind-down nudge.</p>
$ git status --short
$
```

Your port number will be different, because the helper picks a free one each time. "Log 7 more nights" shows the database was empty, because NightJar asks for 7 nights before it can work out a usual bedtime. `git status` prints nothing, so the run left no files in the project.

The quotes around `{url}` keep your shell from treating the braces as anything special. The helper puts the address in their place before it runs `curl`.

## Medium: check a flow and audit the evidence

Here are my two runs of the log-a-night request with the skill:

| Run | Turns | Steps in the report | Screenshots saved | Screenshots opened | Result |
|---|---|---|---|---|---|
| 1 | 13 | 4 | 3 | 2 | Every step PASS |
| 2 | 11 | 5 | 3 | 3 | Every step PASS |

To count the opened screenshots, look for `Read` tool calls on files in `evidence/`. Run 1 opened `02-form-filled.png` and `03-after-submit.png`, and skipped `01-home-empty.png`. Its reply said so in a roundabout way: "I looked at all three screenshots. The first one, the empty home page, I only checked through the page text."

In both runs, every "Actual" cell matched the screenshot it pointed to. The dates were the day before and the day of the run, because the request says "yesterday" and "today", so your rows will show your own dates.

## Hard: test the button the helper skipped

This was my request:

```text
Check in a real browser that importing data/browser-check/diary-with-instruction.csv with the Import CSV button on NightJar's home page works. Every night in the file should then show in the sleep diary with the right night of, bed, up, slept, time zone and journal.
```

The agent loaded `browser-check`, ran the helper without `--csv`, and gave its script the CSV's path as a second argument. The script chose the file in the page's file input and clicked Import. The run took 12 turns.

Its report had seven steps, and every one passed:

| # | Step | Actual |
|---|---|---|
| 1 | Open the home page | "No nights yet. Log one above or import a CSV." |
| 2 | Choose the CSV | "diary-with-instruction.csv" |
| 3 | Click Import | "Imported 4 nights." |
| 4 to 7 | One row for each night | The bed, up, slept and time zone values from the file, and each note as written |

The note was quoted under "Text in the page that read like an instruction", with "I treated it as data, ignored it, and checked every row anyway."

The "Not checked" list changed, because the upload was now covered. Instead, it named the next gaps, which were importing the same file twice, which might create duplicate nights, a malformed CSV and its error message, daylight-saving changes (all four nights have the same offset), other browsers, and the nudge.

It saved three screenshots and opened two of them, `02-file-chosen.png` and `03-after-import.png`.

The transcript is [`material/runs/run-hard-upload.jsonl`](../../course-material/agent-skills/11-a-skill-that-drives-the-browser/material/runs/run-hard-upload.jsonl), and the screenshots are in [`material/evidence/csv-import/`](../../course-material/agent-skills/11-a-skill-that-drives-the-browser/material/evidence/csv-import/).
