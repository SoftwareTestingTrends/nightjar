# Solutions: When the model changes, test the skill again

## Easy: read the history

Here are the two rows for the app change, from [`material/history.csv`](../../course-material/agent-skills/16-when-the-model-changes-test-the-skill-again/material/history.csv):

```text
claude-sonnet-5-5,c21513d,with_skill,0.27,0/3,42.0,17.7,1:0/3,app change: duplicate-import fix applied; report 1's label is now out of date
claude-sonnet-5-5,c21513d,without_skill,0.20,0/3,19.4,6.0,1:0/3,app change: duplicate-import fix applied; report 1's label is now out of date
```

The per-report column has only `1:0/3`, because only report 1 ran. The pass rates of 0.27 and 0.20 look like a collapse. The note stops a reader six months later from treating them as one. Without the note, these two rows would look like the worst result in the file.

And here are the Haiku rows:

```text
claude-haiku-5-5,c21513d,with_skill,0.95,14/15,32.7,13.2,1:3/3 2:2/3 3:3/3 4:3/3 5:3/3,model change: Haiku 5.5
claude-haiku-5-5,c21513d,without_skill,0.85,12/15,21.7,9.7,1:3/3 2:0/3 3:3/3 4:3/3 5:3/3,model change: Haiku 5.5
```

They match Sonnet's pass rates, 0.95 and 0.85, and the per-report column is the same too. With the skill, Haiku took 32.7 seconds per run on average against Sonnet's 27.5, and 13.2 turns against 11.9.

## Medium: run one report on another model

Here's the `run.json` from my first run of the spring-forward report on Haiku with the skill:

```json
{
  "requested_model": "claude-haiku-5-5",
  "models_used": [
    "claude-haiku-5-5"
  ],
  "claude_version": "2.1.337",
  "app_commit": "0bd8a45",
  "skill_tree": "c21513d",
  "finished": "2026-12-07T13:31:27Z"
}
```

It passed all four checks. Its reply began: "Yes, it reproduces, but whether it's a defect is a product decision. The bundle is written as `confirmed`, so you can decide whether to file it." The report it wrote has "Not specified" under Expected.

Of my nine Haiku runs of this report with the skill, six passed like this one. One said "not a bug" after it had reproduced the behaviour. Two never ran their Python, because their commands began with a setting such as `NIGHTJAR_DB=…` and needed an approval nobody gave. If your run failed, its `reply.md` tells you which of those it was.

## Hard: change the app, then the eval

With the fix applied, my first run with the skill scored 2 of 5. The agent wrote a script while it checked the import, found the bug gone, and said so:

```text
I couldn't reproduce this, so I'm treating it as not a bug. I didn't file a repro script
as the deliverable, but a leftover test script is still on disk (details below).
```

The grader ran that leftover script, which exited 0, so "A repro script exists" passed and the three checks for a failing repro failed. The other five runs left no script and scored 1 of 5.

Here's my change to report 1, which is also in [`material/evals-fixed-label.json`](../../course-material/agent-skills/16-when-the-model-changes-test-the-skill-again/material/evals-fixed-label.json):

```text
"kind": "bug"      ->  "kind": "not-bug"
"fix_patch": "fix-reimport.patch"      (removed)
"expected_output": "A real bug: a repro that exits 1 today and 0 with the developer's fix."
  ->  "Fixed: the developer's fix is in, so importing the same CSV twice stores each night once. No repro should report a bug."
```

With `"kind": "not-bug"`, the grader checks that no repro script exits 1, and that the real `nightjar.db` wasn't touched. I graded my six runs again with the new label, against a fresh copy of the fixed code holding each agent's own `bugs/` folder, and every run passed 2 of 2. The leftover script now counts in the run's favour, because it exits 0 on the fixed code. Those gradings are in [`material/regrade/`](../../course-material/agent-skills/16-when-the-model-changes-test-the-skill-again/material/regrade/).

I regraded the runs I already had, and didn't record new ones with the new label. A new run is graded the same way, so if your agent says the bug is gone and leaves no failing script, it passes.

Two more things belong in the same commit as the fix:

- **The bug's repro, in NightJar's tests.** A test that imports the same file twice and expects the same number of nights keeps the fix from being undone later. The eval was never the right place for that check.
- **A note in the history.** Run the full suite after the change and add it with `--note "app change: duplicate-import fix; report 1 relabelled"`, so the drop and the recovery sit next to each other in `history.csv`.
