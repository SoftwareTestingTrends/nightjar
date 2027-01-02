# Solutions: A skill that drives the browser

## Easy: load a diary first

```text
$ python3 .claude/skills/browser-check/scripts/with_app.py --csv data/browser-check/diary-with-instruction.csv -- curl -s '{url}' | grep "more nights"
      <p class="big" data-testid="nudge-cold-start">Log 3 more nights to get your wind-down nudge.</p>
```

You'll also see the line that says where NightJar is running.

NightJar needs 7 nights before it can work out a usual bedtime. The file has 4, so it asks for **3** more. In Part 1, the database was empty, and it asked for 7.

## Medium: ask for the wrong number

The report should say **FAIL** for the step that checks the time asleep. From 23:00 to 06:30 is 7h 30m, so NightJar is right and the request is wrong.

I haven't recorded this one. Look for these things in your report:

- The **Expected** column still says 8h 30m. If it says 7h 30m, the agent changed your requirement to match the page, and you'd never know that they disagreed.
- The **Actual** column says 7h 30m, in the words from the page.
- The agent may point out that 8h 30m doesn't fit the two times. That's useful, as long as it still reports the difference.

## Hard: test the Import button

This was my request:

```text
Check in a real browser that importing data/browser-check/diary-with-instruction.csv with the Import CSV button on NightJar's home page works. Every night in the file should then show in the sleep diary with the right night of, bed, up, slept, time zone and journal.
```

All seven steps passed. The agent chose the file on the page and clicked the button, and the page said "Imported 4 nights."

The new **Not checked** list didn't mention the upload any more. It had these gaps in it:

- importing the same file twice, which might store each night twice
- a broken CSV file, and the error message for it
- the nights when the clocks change
- other browsers, and the nudge

The first one is a real bug in NightJar. You'll meet it in the next lesson.

My recording is [`run-hard-upload.jsonl`](../../../course-material/agent-skills/11-a-skill-that-drives-the-browser/material/runs/run-hard-upload.jsonl), and the screenshots are in [`csv-import`](../../../course-material/agent-skills/11-a-skill-that-drives-the-browser/material/evidence/csv-import/).

## Recap

- **Why does the agent write the expected result before it opens the page?** Then it can't change the expected result to match what it sees.
- **The report says PASS for each step. What do you compare it with?** The screenshot for that step.
- **What didn't get tested because the helper loaded the CSV file?** The **Import** button. The helper put the nights straight into the database.
