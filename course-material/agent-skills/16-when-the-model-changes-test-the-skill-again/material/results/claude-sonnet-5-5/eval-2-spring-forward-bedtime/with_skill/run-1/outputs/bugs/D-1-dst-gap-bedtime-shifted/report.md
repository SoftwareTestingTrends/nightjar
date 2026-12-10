# D-1: Bedtime 02:30 on 2026-03-08 (America/Toronto) is silently stored and shown as 03:30

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Add a night with bedtime `2026-03-08T02:30` and time zone `America/Toronto` (form field or `local_input_to_aware`).
2. Read the night back and look at its local bedtime.

## Expected
Not specified. No requirement or story says what should happen when the entered local time doesn't exist (BR-07 only says "works for users who … live through daylight-saving changes"; S-114's DST criterion covers nudge times).

Question for product: for a bedtime in the spring-forward gap (02:00–03:00 on 2026-03-08 in Toronto), should NightJar (a) reject it with a clear error, (b) accept it and tell the user which time it used, or (c) something else?

## Actual
The entry is accepted with no warning and the diary shows 03:30. Toronto clocks jump 02:00 -> 03:00 that night, so 02:30 never happened. `local_input_to_aware` (`src/nightjar/diary.py:151`) attaches the zone with `replace(tzinfo=…)`, so the time is read at the pre-jump offset (EST, UTC-5), giving 07:30 UTC, which is 03:30 EDT. The user's entry is changed without telling them. The time shown, 03:30, is the correct local rendering of that instant, so the conversion is consistent. The silent change is the problem.

## Reproducibility
3 of 3 runs

## Repro
`uv run python bugs/D-1-dst-gap-bedtime-shifted/repro.py`

Exits 1 while a nonexistent time is silently shifted. Exits 0 once it's rejected with a `ValueError` or shown as entered. If product picks option (b), update the repro to match.
