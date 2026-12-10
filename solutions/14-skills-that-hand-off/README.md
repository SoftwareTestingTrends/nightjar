# Solutions: Skills that hand off

## Easy: find the contract in every skill

| Skill | The line that points to the contract |
|---|---|
| `triage-bug` | "The bundle and ledger formats are in `docs/bug-bundles.md`: read it first and follow it exactly." |
| `verify-fix` | "The ledger in `bugs/ledger.md` and the bundles it points to are the record. The formats are in `docs/bug-bundles.md`." |
| `file-bug` | Step 7: "record the key: the `Tracker:` line in its `report.md` and the Tracker column of `bugs/ledger.md` (see `docs/bug-bundles.md`)." |
| `test-nightjar` | None. It only picks a skill, so it never reads or writes a bundle. |

`browser-check` points to it too. Its step 6 sends a failed step to `triage-bug`, "which confirms the defect and writes a bug bundle (`docs/bug-bundles.md`)".

None of these skills repeats the format. If the team adds a column to the ledger, only `docs/bug-bundles.md` changes.

## Medium: run the first and third sessions

My first session is the one in the lesson. In 19 turns and 37 seconds, `triage-bug` wrote:

- `bugs/D-1-csv-reimport-duplicates/repro.py`, 21 lines, which printed `2-night CSV imported twice -> 4 nights stored (expected 2)` and exited 1 in 3 of 3 runs
- `bugs/D-1-csv-reimport-duplicates/report.md`, with the sections in the contract's order
- `bugs/ledger.md`, with one row: `D-1 | Importing the same CSV twice stores every night twice | confirmed | not filed | 2026-12-07, repro exit 1 (3 of 3)`

Its reply ended with "To file it, run `/file-bug bugs/D-1-csv-reimport-duplicates`."

To ask "Is D-1 fixed yet?" without filing the bug first, I copied the D-1 bundle and ledger from that session into two fresh copies and asked in each. Both runs loaded `verify-fix` first, ran the repro three times with exit 1, and changed the status in the ledger and in `report.md` from `confirmed` to `still broken`. Neither wrote a draft comment: "D-1 has no tracker key, so I didn't write a verification comment for a ticket. Filing it is up to you (`/file-bug`)."

The runs are in [`material/medium/`](../../course-material/agent-skills/14-skills-that-hand-off/material/medium/).

## Hard: give the router a row

Without a row, both of my runs of "Is NightJar OK? Check whatever makes sense." loaded `test-nightjar` and then ran `make test`, `make lint`, `make e2e` and `make evals` themselves. Everything passed.

For my team, "OK" means first rechecking the bugs the team already knows about. So I added one row, sending the request to `verify-fix`:

```diff
 | How to get a bug into the tracker | tell them to run `/file-bug` (you can't start it) |
+| Whether NightJar is OK in general, with nothing specific in mind | verify-fix, for every open row in the ledger |
```

To give `verify-fix` something to check, I put the D-1 bundle and ledger from session 1 into each copy, without the fix. Then I asked the same question in two fresh sessions. Both followed the same steps:

1. The agent loaded `test-nightjar`.
2. It said: "'Is NightJar OK?' is a general question with nothing specific named, so the routing table sends it to verify-fix, which rechecks every open row in the defect ledger."
3. It loaded `verify-fix`, reran D-1's repro three times, and got exit 1 each time.
4. It answered: "No, NightJar isn't fully OK. The one open bug in the ledger is still there."

They didn't agree on the ledger, though:

| Run | Status in the ledger afterwards | Last checked |
|---|---|---|
| 1 | `confirmed` | `2026-12-07, repro exit 1 (3 of 3), still broken` |
| 2 | `still broken` | `2026-12-07, repro exit 1 (3 of 3)` |

Run 1 said "The status stays `confirmed`, so I'll only update the "Last checked" cell", and put the words "still broken" into the wrong column. Step 3 of `verify-fix` says that exit 1 three times is `still broken`, and the contract lists that status. The two direct runs in the medium exercise got it right. So the slip came either from having the router in front or from chance, and two runs can't tell you which. The checker in "Scripts and references" showed the same thing. An agent follows a rule written in words only most of the time. A short script that checks the ledger against the contract would catch a row like run 1's.

Both runs also said what they hadn't done: "I didn't run `make test`, `make lint`, `make e2e` or `make evals`." Skipping those checks is the cost of my row. It was a choice, and now it's written down in the router's table, where the team can see it and change it.

Then, with my row in place, I checked that requests that name their job still skip the router:

| Request | First skill |
|---|---|
| "Write test cases for story S-117." | `write-test-cases` |
| "Something seems off with CSV import in NightJar. I think importing the same file twice does something weird. Can you look into it?" | `triage-bug` |

Neither went through `test-nightjar`. With the ledger already in the copy, `triage-bug` read the ledger and the existing D-1 bundle before doing anything else, which is what its step 4 asks for.

Your row may send the request somewhere else, such as the test suite. Whichever you choose, the result should name your row and start the skill you picked.

The runs are in [`material/hard/`](../../course-material/agent-skills/14-skills-that-hand-off/material/hard/): `run-okrow-1.jsonl` and `run-okrow-2.jsonl`, `run-direct-row.jsonl` and `run-triage-row.jsonl`. The changed router is [`material/hard/test-nightjar.SKILL.md`](../../course-material/agent-skills/14-skills-that-hand-off/material/hard/test-nightjar.SKILL.md).
