# D-1: Bedtime typed in the skipped spring-forward hour is saved an hour later, silently

Status: confirmed
Tracker: not filed

## Steps to reproduce

1. Start with an empty diary.
2. In the add-night form, set zone America/Toronto, bedtime 2026-03-08 02:30, wake time 2026-03-08 09:00. Submit.
3. Look at the diary row.

02:30 on Sun 8 March 2026 does not exist in America/Toronto: clocks jump 02:00 EST to 03:00 EDT.

## Expected

Not specified. No requirement or story says what a logged bedtime in a skipped local hour should show.

Reporter expects: 02:30 as typed.

Open question for product: should the form (a) keep the time as typed by rejecting it with a message, (b) save 03:30 and say so, or (c) save 03:30 without comment (current behaviour)? Note that `nudge.py` (`at_local_time`) deliberately maps skipped times forward (02:30 becomes 03:30), so (c) may be intended for logged nights too. That is a product decision, not one this bundle makes.

## Actual

The form returns 303 with no error. The night is stored as `2026-03-08T07:30:00+00:00`, which is 02:30 EST. The diary shows 03:30 EDT (`local_input_to_aware` uses `replace(tzinfo=...)` with fold=0, so the skipped time resolves to the pre-transition offset).

## Reproducibility

3 of 3 runs (`repro.py`), and 3 of 3 runs of an earlier probe through the same POST path.

## Repro

Command, from the repository root:

    uv run python bugs/D-1-spring-gap-bedtime/repro.py

Exit 1 while the defect is present: the time is saved silently and shown as 03:30 (current output: `BUG PRESENT: typed 02:30 on 2026-03-08 in America/Toronto, saved with no error, diary shows 03:30`).

Exit 0 once the time is shown as typed, or rejected with an error. The check is product-neutral: it fails only on a silent change, so it doesn't pick between (a) and (b) above. If product chooses (c), the repro will keep exiting 1 and should be retired or changed to match the decision.
