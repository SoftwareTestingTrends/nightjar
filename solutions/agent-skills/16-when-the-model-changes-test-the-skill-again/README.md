# Solutions: When the model changes, test the skill again

## Easy: the longest average time

It was **Opus 5.5 with the skill**, at 47.1 seconds. The table in the lesson rounds it to 47.

The runs without the skill were faster on every model. They didn't have to write a report or a ledger row, and they never confirmed report 2. So a faster run isn't always a better one.

## Medium: Haiku without the skill

Give `run.sh` a new folder as its last value:

```bash
for n in 1 2 3; do MODEL=claude-haiku-5-5 bash skill-tests/triage-bug/run.sh 2 without_skill $n ../haiku-baseline; done
python3 skill-tests/triage-bug/summary.py ../haiku-baseline
```

In my three runs, Haiku passed **0 of 3**. Each answer explained correctly that 02:30 doesn't exist that night, and then said that it isn't a bug. This is how one of them starts:

```text
It isn't a bug under the current spec, so I haven't written a repro script.
```

Sonnet and Opus also got 0 of 3 without the skill, so a different model didn't close the gap.

## Hard: stop the blocked commands

The two blocked runs put a setting such as `NIGHTJAR_DB=...` in front of `python3`. The list of allowed commands has `python3` on it, and a command that starts with something else doesn't match.

Tell the skill how to choose the database inside the script. I added this to the end of step 1 in `triage-bug`:

````markdown
   Open the throwaway database inside your script, and don't put a setting such as
   `NIGHTJAR_DB=...` in front of the command, because that needs an approval:

   ```python
   import tempfile
   from pathlib import Path

   from nightjar.diary import Diary

   diary = Diary(Path(tempfile.mkdtemp()) / "test.db")
   ```
````

I ran those lines in NightJar. They open an empty diary and leave nothing behind in the project.

Commit the change, and run report 2 six times in a new folder:

```bash
for n in 1 2 3 4 5 6; do MODEL=claude-haiku-5-5 bash skill-tests/triage-bug/run.sh 2 with_skill $n ../haiku-db; done
python3 skill-tests/triage-bug/summary.py ../haiku-db
```

I haven't recorded these runs. Before the change, 4 of my 6 passed and 2 were blocked. Don't only compare the scores. Read the start of each `reply.md`, and count how many say that something blocked the commands. That's the number this change should bring down.

## Recap

- **You didn't change the skill, but its score dropped. What do you check first?** What else changed: the model, the version of Claude Code, the app or the eval. `run.json` has the first three.
- **Why did you read the answers of the two failed runs?** The score only said that they failed. The answers showed that my setup had blocked them, so the runs said nothing about the model.
- **What has to change in the eval when a developer fixes a bug?** The label of that report. The bug is gone, so "not a bug" is now the right answer.
