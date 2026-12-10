# Solutions: Capstone: a testing toolkit for NightJar

## Easy: see the bugs in the code

On commit 636f7d3:

```text
$ make test
======================= 69 passed, 1 deselected in 2.14s =======================
$ uv run pytest tests/test_export.py -q
...                                                                      [100%]
3 passed in 1.72s
```

The two lines in `export_csv`:

```python
for night in self.nights():
    ...
    night.bedtime.isoformat(),
    night.wake_time.isoformat(),
```

- **The order (D-2).** `nights()` says "All nights, newest first." in its docstring and selects `ORDER BY bedtime_utc DESC`. The diary page wants that order, and AC4 wants the opposite.
- **The offsets (D-1).** `nights()` rebuilds each time from the UTC text in the database, so `isoformat()` writes `+00:00`. AC3 wants the offset of the night's own zone, which needs `astimezone()` with that zone first.

Each of the three export tests logs one night at most, and none of them reads the times in the file. With one night there's no order to get wrong, and with no check on the times the `+00:00` goes unnoticed. That's why the tests passed.

## Medium: run the first three sessions

My recordings of these three sessions are [`material/runs/s1-test-cases.jsonl`](../../course-material/agent-skills/19-capstone/material/runs/s1-test-cases.jsonl) to `s3-triage.jsonl`.

- **Session 1** loaded `nightjar-qa:write-test-cases` as its first step and wrote 27 cases and 9 open questions. The checker's last line was `13 passed, 0 failed`. It took 9 turns and 86 seconds.
- **Session 2** loaded `nightjar-qa:browser-check`, loaded the 21 sample nights and clicked "Export CSV". Steps 1 to 3 passed, and steps 4 (offsets) and 5 (order) failed. It saved three screenshots in `evidence/s117-export/`, opened two of them, and ended with "Next step: run `/nightjar-qa:triage-bug` on steps 4 and 5."
- **Session 3** loaded `nightjar-qa:triage-bug` and wrote two bundles:
  - `bugs/D-1-export-utc-offset/`, whose repro prints `bedtime exported as 2026-03-01T05:25:00+00:00, expected 2026-03-01T00:25:00-05:00` and exits 1.
  - `bugs/D-2-export-newest-first/`, whose repro prints `export order: ['2026-03-04', '2026-03-03', '2026-03-02']` and exits 1.

  It ended with `/nightjar-qa:file-bug bugs/D-1-export-utc-offset` and `/nightjar-qa:file-bug bugs/D-2-export-newest-first`.

Your bundle names and the dates in your repro scripts will differ. Check that each repro exits 1 and that its printed line names the bug.

## Hard: give the helper a clock

My change is in [`material/hard/hard-now.diff`](../../course-material/agent-skills/19-capstone/material/hard/hard-now.diff), with the changed files beside it. The helper writes a small app factory into its temporary folder and starts that factory in place of NightJar's own, so the app's clock always returns the fixed time:

```python
FIXED_CLOCK_APP = """from datetime import datetime

from nightjar.web import create_app

NOW = datetime.fromisoformat({now!r})


def app():
    return create_app(clock=lambda: NOW)
"""
```

The helper refuses a time without a UTC offset, because NightJar never uses a time without one:

```text
$ python3 .../with_app.py --now 2026-11-19T23:59 -- true
with_app.py: error: --now needs a UTC offset, such as 2026-11-19T23:59-05:00
```

Before any agent ran, I checked the change with `curl` by looking at the export's file name:

```text
--now 2026-11-19T23:59-05:00   ->  filename="nightjar-diary-2026-11-19.csv"
--now 2026-11-20T00:00-05:00   ->  filename="nightjar-diary-2026-11-20.csv"
(no --now)                     ->  filename="nightjar-diary-2026-12-07.csv"
```

Here's the sentence I added to step 3 of `SKILL.md`: "For a case that depends on today's date or the time, add `--now` with that case's time and its UTC offset, and start the app once per value."

My run is [`material/runs/s8-hard-now.jsonl`](../../course-material/agent-skills/19-capstone/material/runs/s8-hard-now.jsonl). I used the test cases from my session 1, which are also the ones on `lesson/capstone`, where AC1 is TC-117-1 to TC-117-4.

The agent loaded `browser-check`, wrote two small CSV files for the data the cases name, and started the app five times, once for each clock time:

| Case | `--now` | File name | Result |
|---|---|---|---|
| TC-117-1 | 2026-11-19T10:00-05:00 | `nightjar-diary-2026-11-19.csv` | PASS |
| TC-117-2, before midnight | 2026-11-19T23:59-05:00 | `nightjar-diary-2026-11-19.csv` | PASS |
| TC-117-2, at midnight | 2026-11-20T00:00-05:00 | `nightjar-diary-2026-11-20.csv` | PASS |
| TC-117-3, after a zone change | 2026-11-20T03:30+00:00 | `nightjar-diary-2026-11-20.csv` | PASS |
| TC-117-4, a January date and an old night | 2027-01-05T10:00-05:00 | `nightjar-diary-2027-01-05.csv`, 8 rows | PASS |

For TC-117-3, it changed the user's zone to Europe/London through the page's settings form, and said so under "Not checked", because the case describes logging nights in two zones. Session 2 ran none of TC-117-2 to TC-117-4. This run ran all four.

The transcript shows two more things:

- **It opened 2 of its 10 screenshots.** Step 4 of the skill says to open each one, and the agent's report admits it didn't: "I did not open the other screenshots, or any of the after-click ones." The results come from the file names the script printed, so they hold. But it's the same slip you saw in "A skill that drives the browser", and a short rule in words didn't stop it.
- **One command was turned down.** Its first try ran all four cases in one loop, and Claude Code couldn't check the loop's variable, so the agent ran each case as its own command. The retry added a turn and nothing else.

This change is the first one on the "Which skill needs work next" list. The order cases still need the second one, building the reference data sets.
