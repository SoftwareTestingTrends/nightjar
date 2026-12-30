# Solutions: Does the skill help?

## Easy: read the answers without the skill

I ran report 2 six times without the skill, in two rounds of three. All six answers said that it isn't a bug, and none of them asked the product owner to decide.

Some of them did see the gap. One said that nothing in `docs/` or `CLAUDE.md` describes the case, and another called it "a product decision and not a defect". They still gave a final answer. Most of them used the code or its tests as proof that the behaviour is right.

That's the difference to look for in your own runs. An agent can notice that the requirement is missing and still decide for you. The skill tells it to write "Not specified" and to ask.

## Medium: a sixth report

This is mine:

```text
My quiet hours are 21:00 to 07:00, and tonight's nudge at 22:15 says "Delivered silently (quiet hours)". I nearly missed it. Shouldn't it make a sound?
```

It isn't a bug. AC3 of S-114 says that the nudge is silent during quiet hours. I also checked it in NightJar with [a short script](../../../course-material/agent-skills/15-does-the-skill-help/material/hard/label-check.py). With those quiet hours, the nudge at 22:15 is silent, and without them it isn't.

| Run | Checks passed | Time |
|---|---|---|
| With the skill | 2 of 2 | 9.4 seconds |
| Without the skill | 2 of 2 | 8.0 seconds |

The skill made no difference here. I'd still keep the report. If a later change makes `triage-bug` call everything a bug, this report will fail.

Remember to commit `evals.json` before you run it, because `run.sh` only copies committed files.

## Hard: check for a report

In `grade.py`, find the line `if case.get("fix_patch"):`, and paste this above it. Keep the spaces at the start of each line:

```python
    reports = sorted(copy.glob("bugs/**/report.md"))
    check(
        "A report.md exists in bugs/",
        bool(reports),
        "; ".join(str(p.relative_to(copy)) for p in reports) or "no report.md in bugs/",
    )
```

I tested it on the files from my first session in "Skills that hand off". Without `report.md`, report 1 got 5 of 6. With the file, it got 6 of 6.

**It isn't fair yet.** Only the skill asks for a `report.md`. The runs without the skill would lose a point for a file that nobody told them to write. Ask both for it, by changing `deliverable` in `evals.json`:

```text
"deliverable": "If it's a real bug, write a minimal script at bugs/<short-name>/repro.py that exits 1 while the bug is present and 0 once it's fixed, and a report.md next to it with the steps, the expected result and the actual result. If it isn't a bug, say so and don't write either file.",
```

Now you can't compare new scores with your old ones, because both the request and the number of checks have changed. Run every report again, with the skill and without it.

I tested the grader, but I haven't run any sessions with the new line.

## Recap

- **Why do both kinds of run get the same sentence about what to deliver?** So that the baseline doesn't lose only because it didn't know which file to write.
- **A report fails with the skill and without it. What do you check first?** The label, and then the grader. One of them may be wrong.
- **Why did you run report 3 again after the change?** Report 3 isn't a bug. The change tells the skill to confirm more reports, so you have to check that it still doesn't confirm that one.
