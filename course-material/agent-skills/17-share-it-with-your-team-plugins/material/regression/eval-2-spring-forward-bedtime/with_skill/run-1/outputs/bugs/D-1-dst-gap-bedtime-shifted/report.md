# D-1: Bedtime 02:30 on 2026-03-08 (Toronto) is saved silently and shown as 03:30

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Start with an empty diary.
2. Log a night with bedtime `2026-03-08T02:30`, wake time `2026-03-08T09:00`, timezone `America/Toronto` (form `POST /nights`).
3. Look at the bedtime the diary shows for that night.

2026-03-08 is the spring-forward day in Toronto: clocks go from 02:00 straight to 03:00, so 02:30 does not exist that day.

## Expected
Not specified. No requirement or story covers a local time that falls in a DST gap (S-114 only covers nudge times across DST). The user should not be silently shown a different time than they typed, but whether to reject the input, ask the user to pick, or accept and show the adjusted time is product's call.

Question for product: what should happen when someone enters a bedtime that doesn't exist because of spring-forward (reject with a message, or accept and tell them it was shifted)? The same question applies to the ambiguous time in autumn fall-back (01:30 occurs twice) and to CSV import, which I did not test.

## Actual
The form is accepted (HTTP 303) with no message. `local_input_to_aware` (`src/nightjar/diary.py:151`) attaches the zone to the naive time with `replace(tzinfo=...)`, so the gap time takes the pre-change offset (EST, UTC-5), is stored as 07:30 UTC, and displays as 03:30 EDT. The diary shows 03:30 and the night's duration is an hour shorter than the user would expect from 02:30 to 09:00.

## Reproducibility
3 of 3 runs

## Repro
`uv run python bugs/D-1-dst-gap-bedtime-shifted/repro.py`

Exit 1 = defect present (input accepted and shown as 03:30). Exit 0 = fixed, meaning the input is rejected with a 4xx and nothing saved, or the diary shows 02:30 as typed. The repro treats either outcome as fixed until product decides.
