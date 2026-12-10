# D-1: Bedtime 02:30 on 2026-03-08 (Toronto) is silently saved and shown as 03:30

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Submit a night with bedtime `2026-03-08T02:30`, wake time `2026-03-08T09:30`, timezone `America/Toronto` (POST /nights).
2. Read the night back: the local bedtime is 03:30.

## Expected
Not specified. No requirement or story says what happens when a user enters a local time that does not exist (spring-forward gap: 02:00 jumps to 03:00 on 2026-03-08).

Question for product: should the diary reject the time with a clear message, accept it and tell the user it was adjusted to 03:30, or something else?

## Actual
The request succeeds (HTTP 303) and the diary shows 03:30 with no message. Cause: `local_input_to_aware` (`src/nightjar/diary.py:151`) attaches the zone with `replace(tzinfo=...)`, so 02:30 resolves with the pre-transition offset (-05:00) and converts to 07:30 UTC = 03:30 EDT. The user is never told the value changed. The shift itself follows from the clocks; the silence is the defect.

## Reproducibility
3 of 3 runs (exit 1).

## Repro
`uv run python bugs/D-1-dst-gap-bedtime-shifted/repro.py`
Exit 1 while the diary silently stores a different time than typed. Exit 0 once the input is rejected or shown as typed. If product picks "accept and notify", update the script's pass condition.
