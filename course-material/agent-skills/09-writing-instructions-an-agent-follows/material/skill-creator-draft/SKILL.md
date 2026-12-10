---
name: story-test-cases
description: Write test cases for a NightJar user story as a plain-language review document that a tester walks through with Product before development starts. Use whenever the user asks for test cases, a test design, a test plan, "what should we test", or acceptance-criteria review for a story (S-116, S-117, or any docs/stories/S-*.md), especially for stories marked "Ready for development" or "test cases first". Produces a Markdown document in docs/test-cases/, not pytest code. Do not use to write automated tests, and don't wait for the user to say "document"; if they want test cases for a story that has no code yet, this is the skill.
---

# Story test cases for review

The output is a **review document**. A tester and a Product owner will read it together
before any code exists, to agree on what "done" means. Its job is to expose misreadings
of the story while they are still cheap to fix. It is not a test suite: write no pytest,
no Playwright, no fixtures, and do not touch `tests/`.

Keep that audience in mind throughout. Product reads in business language and cannot
review a case that says "assert `summary.avg == timedelta(...)`". They can review
"Priya logs 3 nights of 7 h, 7 h 30 min and 8 h; the page shows 7 h 30 min".

## Workflow

1. **Read the sources.** The story in `docs/stories/`, the requirement it traces to
   (`docs/requirements/`), `docs/claims.md` if the story shows any wording to users, and
   `docs/traceability.md` for id conventions. Read S-114 and its tests listing if you
   need a model of how finished stories are covered. Skim `CLAUDE.md` "Things agents get
   wrong": those are the places this codebase has historically broken, so each deserves a
   case.
2. **List the ambiguities first.** Before writing any case, reread every acceptance
   criterion hunting for wording that two sensible people would implement differently
   (boundaries, "up to and including", rounding, which time zone, what counts as logged,
   what the screen shows in the empty state). These go in *Questions for Product*. A
   case cannot have an expected result when the story does not decide one; do not
   quietly pick an answer. Mark such cases "Blocked by Q1" and state which
   outcome you would expect, so Product can answer yes or no.
3. **Write the cases** using the structure below.
4. **Check coverage** and fill the coverage table. Every AC and the edge/non-functional
   lines need at least one case, and every case traces to one.
5. **Save** to `docs/test-cases/S-XXX-test-cases.md` (create the directory if needed).
   Do not edit `docs/traceability.md`: there are no tests yet, so it would point at
   nothing. Mention in your reply that it needs updating when tests are written.
6. **Report briefly**: file path, number of cases, and the open questions, since those
   are what the user needs to act on.

## Document structure

Use this layout.

```markdown
# Test cases: S-XXX <story title>

| Field | Value |
|---|---|
| Story | link to the story file |
| Status | Draft for review with Product |
| Prepared | date |
| Reviewers | Tester, Product owner (name from the story if given) |

## How to read this document
Two lines: cases are written before development; "Expected" is what the user sees;
numbers were worked out by hand and the working is shown.

## Questions for Product
Q1..Qn. Each: the story wording quoted, the two readings, which one the cases assume,
and which cases change if the answer differs.

## Coverage
| Story line | Cases | Notes |
One row per AC, edge, and non-functional line. Flag any with no case.

## Cases
### TC-XXX-1 · <short title in user terms>
- **Covers:** AC1  (proposed test id T-XXX-1, matching the repo convention)
- **Priority:** High / Medium / Low
- **Given:** concrete starting state: user's time zone, today's date, nights logged
- **When:** what the user does or views
- **Then:** exactly what the page shows, with the working for any computed number
- **Why this case:** one line on the risk it guards against

## Sign-off
Checkbox lines for Tester and Product, with a date and notes column.
```

Group cases by AC. Within an AC, order: the plain happy path, boundaries, then the
unhappy and odd inputs.

## Writing good cases

**Use concrete data.** Real dates, clock times, zone names and durations: "Toronto, today
is Tuesday 10 March 2026, nights logged: ...". Vague data ("a few nights") hides the
boundary bugs the review exists to catch. A small table of nights (night-of date,
bed time, wake time, zone, duration) is clearer than prose; use one when a case has
more than three nights.

**Show the working for every computed expectation.** Write the median or mean out:
"Bedtimes 23:30, 00:30, 23:50 → measured from noon: 11 h 30, 12 h 30, 11 h 50 →
median 11 h 50 → 23:50". The reviewer can then check the arithmetic and disagree
with a figure rather than rubber-stamp it. Double-check your arithmetic; a wrong
expected value that Product approves becomes a wrong test. Prefer values where
rounding behaviour is visible (e.g. one case landing exactly on a rounding boundary).

**Write the expected result as the user sees it.** Use the exact on-screen wording the
story gives, and for screen copy that must pass the claims check, quote only phrases
the story or `claims/register.yaml` already contains. Never invent new user-facing
wording in a case; if copy is missing, that is a question for Product. Do not propose
editing the claims register.

**Cover what this codebase tends to get wrong.** Where the story touches them, include
cases for:
- bedtimes either side of midnight (23:30 vs 00:30; a 00:15 bedtime belongs to the
  *previous* "night of" date)
- a user who changed time zone, with nights logged in different zones
- daylight-saving nights in both America/Toronto and Europe/London, spring forward
  and fall back, where real elapsed time differs from the clock difference
- the cold-start and empty states (too few nights, none at all)
- the exact threshold (N-1, N, N+1 nights) and the exact window edges (the oldest
  night just inside and just outside)
- quiet hours/Do Not Disturb if anything is delivered to the user

Only include these where the story is actually affected; a CSV export needs the
time-zone and midnight cases but probably not quiet hours. Padding the document with
irrelevant cases wastes the review.

**Be a tester, not a transcriber.** A case per AC restating its wording adds nothing.
Add the negative and boundary cases the AC implies but doesn't state: duplicate
nights, nights in the future, a night with no wake time, a diary with 100 nights.
If the story is silent on such an input, put it under *Questions for Product*.

**Keep it reviewable.** Aim for roughly 12–25 cases for a typical story. If a review
meeting would run past an hour, cut low-value cases rather than shrinking detail.
Plain language, short sentences, no jargon such as "fixture", "assert" or "mock".
Write "the page" or "the diary", not function names. Leave implementation (module
and function names) out entirely: the document must stay valid if the design changes.

## Things not to do

- Don't write or modify automated tests, and don't run `make test`/`make e2e`: there is
  nothing to run yet. 
- Don't change the story, requirements, claims register or traceability file. Raise
  disagreements as questions.
- Don't mark the document approved. Status stays "Draft for review" until humans sign.
- Don't resolve an ambiguity by guessing and then presenting the case as settled.
