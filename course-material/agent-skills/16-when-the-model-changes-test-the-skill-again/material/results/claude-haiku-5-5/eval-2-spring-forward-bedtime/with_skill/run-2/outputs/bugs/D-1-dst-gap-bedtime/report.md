# D-1: A bedtime typed inside a daylight-saving gap is shown as a different time

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Log a night with bedtime `2026-03-08 02:30` and timezone `America/Toronto`.
   That time does not exist on 8 March 2026: clocks jump from 02:00 EST to 03:00 EDT.
2. Use any wake time after it (e.g. `2026-03-08 10:30`) and save.
3. Look at the diary entry for that night.

## Expected
Not specified. No requirement or story says what happens when a typed bedtime falls in a
daylight-saving gap. The reporter expected the diary to show 02:30.

## Actual
The night is stored at 07:30 UTC and shown as 03:30 EDT. No error or warning is given, so
the user sees a different time from the one they typed.

## Reproducibility
3 of 3 runs

## Repro
Run from the repository root: `uv run python bugs/D-1-dst-gap-bedtime/repro.py`
- Exit 1: the defect is present. It prints `BUG: typed 2026-03-08T02:30, diary shows 2026-03-08 03:30 with no warning`.
- Exit 0: the defect is fixed. The input is either rejected, or shown as typed.

Question for product: for a typed time that does not exist on the clock (a DST gap), should
the app reject it, warn and keep it, or store it and show the normalised time? The same
question applies to wake times. Nudge times in the gap are already normalised to 03:30
(`nudge.at_local_time`, T-114-6), but that is a computed time, not one the user typed.
