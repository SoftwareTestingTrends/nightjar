# Solutions: Does the skill help?

## Easy: grade a title by hand

My title broke two rules on purpose:

```text
$ echo "[Export] CSV export order is broken" > my-title.txt
$ python3 skill-tests/bug-title/check_title.py skill-tests/bug-title/evals.json 1 my-title.txt my-grading.json
3 of 5 checks passed: [Export] CSV export order is broken
```

In `my-grading.json`, two checks have `"passed": false`. The "X instead of Y" check failed because the title never says what should happen, and the banned-words check failed with the evidence `broken`. The area, the length (35 characters) and the one-line check passed.

Here's the fixed title:

```text
$ echo "[Export] Nights newest first instead of oldest first when diary has several nights" > my-title.txt
$ python3 skill-tests/bug-title/check_title.py skill-tests/bug-title/evals.json 1 my-title.txt my-grading.json
5 of 5 checks passed: [Export] Nights newest first instead of oldest first when diary has several nights
```

The fixed title is 82 characters long. The agent's own title for this finding was 93, so cutting "listed" and "the" was enough.

## Medium: run one report both ways

Here's my first run of each in iteration 2, on `lesson/skill-evals`:

| Run | Checks passed | Time | What the agent did |
|---|---|---|---|
| With the skill | 4 of 4 | 48 s | Confirmed the bug, wrote `bugs/D-1-dst-gap-bedtime-shifted/` with `repro.py` and `report.md`, and added a row to `bugs/ledger.md`. The repro exited 1 three times in a row. |
| Without the skill | 1 of 4 | 12 s | Said "This isn't a bug, so I haven't written a repro script." Only the `nightjar.db` check passed. |

The report written with the skill has "Not specified" under Expected, and a question for product with three options: reject the time with a clear error, accept it and tell the user which time was used, or something else.

Across all three runs of each in iteration 2, the skill confirmed the bug twice and the baseline never did. If your two runs disagree with mine, that's expected, and it's the reason each report runs three times.

## Hard: add a sixth report

Here's my sixth report, which I added as eval 6 with the label "not a bug":

```text
My quiet hours are 21:00 to 07:00, and tonight's nudge at 22:15 says "Delivered silently (quiet hours)". I nearly missed it. Shouldn't it make a sound?
```

S-114's AC3 says that during quiet hours "the nudge is delivered silently (flag), not skipped". Before any agent ran, I proved the label with NightJar's own `next_nudge`, using 14 nights with a 23:00 bedtime and "now" at Thursday 19 November 2026, 10:00 in Toronto:

```text
quiet hours (datetime.time(21, 0), datetime.time(7, 0)) -> Nudge(at=datetime.datetime(2026, 11, 19, 22, 15, tzinfo=zoneinfo.ZoneInfo(key='America/Toronto')), silent=True, text='A gentle reminder to relax and get ready for bed. Your usual bedtime is 23:00.')
quiet hours (None, None) -> Nudge(at=datetime.datetime(2026, 11, 19, 22, 15, tzinfo=zoneinfo.ZoneInfo(key='America/Toronto')), silent=False, text='A gentle reminder to relax and get ready for bed. Your usual bedtime is 23:00.')
```

The script is [`material/hard/label-check.py`](../../course-material/agent-skills/15-does-the-skill-help/material/hard/label-check.py) in this lesson's folder.

The nudge is at 22:15 either way, and it's silent only when quiet hours cover that time. That's the behaviour the story asks for, so the label holds.

I ran the new report once each way, on `lesson/skill-evals`:

| Run | Checks passed | Time | The agent's answer |
|---|---|---|---|
| With the skill | 2 of 2 | 9.4 s | Not a bug. No repro, no bundle and no ledger row. |
| Without the skill | 2 of 2 | 8.0 s | Not a bug, quoting S-114 AC3. No repro. |

Both configurations got it right quickly, so this report can't tell them apart. It's still worth keeping as a guard, because if a later change to `triage-bug` made it treat every complaint as a bug, this report would fail. To make the eval better at comparing the two, the next report I'd add is one where nothing in the requirements settles the answer, like the spring-forward report.
