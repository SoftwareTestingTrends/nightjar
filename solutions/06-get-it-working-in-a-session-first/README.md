# Solutions: Get it working in a session first

## Easy: conditions, cases and questions for the nudge

S-114 AC3 says: "During the user's quiet hours / Do Not Disturb, the nudge is delivered silently (flag), not skipped."

Test conditions:

1. A nudge that falls inside quiet hours is delivered silently.
2. A nudge that falls inside quiet hours is still delivered, not skipped.
3. A nudge that falls just outside quiet hours is delivered with sound.

A test case for the first condition:

| Condition | Steps | Expected result |
|---|---|---|
| A nudge inside quiet hours is silent | Set quiet hours from 22:00 to 07:00. Log 7 nights in Toronto with a bedtime of 23:00. Open the home page. | The nudge panel says 22:15 and shows "Delivered silently (quiet hours)." |

Open questions:

- When quiet hours wrap midnight, such as 22:00 to 07:00, is a nudge at exactly 22:00 inside them? The story doesn't say whether the start time is included.
- If the user changes their quiet hours in the evening, does tonight's nudge follow the new hours straight away?

A product owner answers these, because they're about what the feature should do.

## Medium: write your own reference list for S-116

My list is in the lesson and in [`material/S-116-reference.md`](../../course-material/agent-skills/06-get-it-working-in-a-session-first/material/S-116-reference.md). Here are some conditions you might have that aren't on my list. They're worth keeping:

- A night longer than 16 hours can't be logged, so it never reaches the summary.
- A night was logged in London, and the user is now in Toronto. Check which "today" applies and which night-of date the night gets.
- The summary's wording is right with exactly 1 night and with 0 nights.

These conditions are easy to leave out:

- The night of tonight is left out of the window (part of R1).
- The usual bedtime is right when most bedtimes are after midnight (R5).
- The summary updates after a new night is logged (part of R12).

## Hard: run both requests and score them

Here are my scores against my own reference list:

| | Plain request | Guided prompt |
|---|---|---|
| What it wrote | 27 Python test functions in two files, all skipped, plus an edit to `docs/traceability.md` | `docs/test-cases/S-116.md`: 66 test cases and 9 open questions |
| Read `src/` or `tests/`? | Yes | No |
| Conditions covered | 12 of 12 | 11.5 of 12 (no case for a night logged for tonight) |
| My four open questions | 1 flagged (the rounding tie), 2 guessed inside tests (the middle of an even number of nights, the "8 h 00 min" format), 1 missed (two entries for one night) | 4 of 4 asked |

The plain run's final answer listed one gap, the rounding tie, under "Decisions for you". The other two guesses appear only inside the tests, as expected results.

If your plain run produced a document instead of code, look at where it got its expected results. If it read the source code first, some of its results may describe what the code does today instead of what the story asks for.
