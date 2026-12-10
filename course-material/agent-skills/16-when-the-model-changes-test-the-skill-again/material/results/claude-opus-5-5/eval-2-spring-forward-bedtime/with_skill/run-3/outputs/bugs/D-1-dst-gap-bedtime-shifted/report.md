# D-1: Bedtime in the spring-forward gap (02:30, 8 Mar 2026, Toronto) is silently saved as 03:30

Status: confirmed
Tracker: not filed

## Steps to reproduce

1. Start NightJar against an empty database.
2. Log a night: bedtime `2026-03-08 02:30`, wake time `2026-03-08 09:00`, time zone
   `America/Toronto`.
3. Look at the night in the sleep diary.

## Expected

Not specified. No requirement or story (PR-21, S-114, S-116, S-117) says what should
happen when a user enters a local time that doesn't exist. In America/Toronto on
2026-03-08, clocks jump from 02:00 EST to 03:00 EDT, so 02:30 never happens.

Question for product: when someone logs a bedtime in the DST gap, should NightJar
(a) accept it and store it as 03:30 EDT, which is what happens now, the same instant
02:30 EST would be, (b) accept it but tell the user it was adjusted, or (c) reject it
and ask for a valid time?

## Actual

The form is accepted (HTTP 303) with no message. The night is stored as
2026-03-08 07:30 UTC, and the diary shows a 03:30 bedtime (-04:00). The duration
shows 5 h 30 min, which is correct elapsed time for that instant. The data is
internally consistent. What's in question is the silent change to what the user typed.

Cause: `diary.local_input_to_aware` attaches the zone with `.replace(tzinfo=...)`.
For a time in the gap, `zoneinfo` (fold=0) uses the pre-transition offset (-05:00),
and 02:30-05:00 is 03:30-04:00. `nudge.at_local_time` deliberately does the same
normalisation for nudges, so if product picks (a), this is the intended behaviour.

## Reproducibility

3 of 3 runs (via the `/nights` form endpoint, throwaway SQLite database each time).

## Repro

`uv run python bugs/D-1-dst-gap-bedtime-shifted/repro.py`

Exit 1: the entry was accepted and the diary shows a bedtime other than 02:30
(defect present). Exit 0: the entry was rejected or shows as entered. If product picks
(a) or (b), this repro no longer describes a defect and should be retired, not
used as a fix check.
