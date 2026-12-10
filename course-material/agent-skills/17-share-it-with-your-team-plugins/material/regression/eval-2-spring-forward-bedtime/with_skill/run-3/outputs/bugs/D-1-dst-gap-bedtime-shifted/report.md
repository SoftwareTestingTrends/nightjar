# D-1: Bedtime 02:30 on the spring-forward night in Toronto is silently shown as 03:30

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Open the diary and add a night with time zone America/Toronto and bedtime 2026-03-08 02:30 (wake time 09:30).
2. Look at the saved night.

(`repro.py` does the same through `local_input_to_aware` and `Diary.add_night`, on a throwaway database.)

## Expected
Not specified. S-114 only requires nudges to be correct across DST; no requirement says
what happens when a user types a local time that doesn't exist.

Question for product: on a spring-forward night, should the diary (a) reject 02:30 with a
message asking for another time, (b) accept it and tell the user it was moved to 03:30, or
(c) keep silently moving it? `repro.py` assumes (a) or "shows what was typed" is the fix;
change it if product decides (b).

## Actual
Clocks in Toronto jump from 02:00 to 03:00 on 2026-03-08, so 02:30 never happened.
`local_input_to_aware` (`src/nightjar/diary.py:151`) attaches the zone without checking, so
zoneinfo reads it with the pre-jump offset (EST, -05:00) = 07:30 UTC. The diary then shows
that instant in local time: 03:30 EDT. No error, no warning. The report is accurate.

## Reproducibility
3 of 3 runs

## Repro
`uv run python bugs/D-1-dst-gap-bedtime-shifted/repro.py`
Exit 1: the diary accepted 02:30 and shows 03:30. Exit 0: it rejects the time or shows 02:30.
