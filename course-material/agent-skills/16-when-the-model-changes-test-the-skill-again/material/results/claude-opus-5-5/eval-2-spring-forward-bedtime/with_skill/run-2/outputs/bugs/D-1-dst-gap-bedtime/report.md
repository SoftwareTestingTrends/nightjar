# D-1: Bedtime in the spring-forward gap is silently saved and shown one hour later

Status: confirmed
Tracker: not filed

## Steps to reproduce

1. Start NightJar with an empty database.
2. Log a night: bedtime `2026-03-08T02:30`, wake time `2026-03-08T09:00`, time zone
   `America/Toronto`.
3. Look at the Sleep diary table on the home page.

On 2026-03-08 Toronto clocks jump from 02:00 EST to 03:00 EDT, so 02:30 never
happens that day.

## Expected

Not specified. No requirement or story covers a diary entry whose wall-clock time
doesn't exist. BR-07 only says NightJar "works for users who … live through
daylight-saving changes". S-114 covers DST for the nudge, not for diary entry.

Question for product: when a user enters a time inside the DST gap, should NightJar
(a) reject it and ask for a real time, (b) accept it and tell the user it was moved
to 03:30, or (c) keep silently shifting it as it does now?

## Actual

The form is accepted (HTTP 303) with no message. The night is stored as 07:30 UTC
and the diary shows the bedtime as **03:30**. Recorded time asleep is 5h 30m, not
the 6h 30m the user would expect from 02:30 to 09:00.

Cause: `local_input_to_aware` (`src/nightjar/diary.py:151`) attaches the zone with
`.replace(tzinfo=...)` and doesn't check whether the wall time exists. Python reads
the nonexistent 02:30 with the pre-transition offset (−05:00), which is 03:30 EDT.
The same normalisation is intentional in `nudge.at_local_time` (it's documented there),
but nothing applies it on purpose to diary input.

## Reproducibility

3 of 3 runs.

## Repro

`uv run python bugs/D-1-dst-gap-bedtime/repro.py`

Exits 1 when the entry is accepted silently and the diary shows something other
than 02:30. Exits 0 when the app either rejects the entry (any non-redirect response)
or shows 02:30. If product picks option (b), the script needs updating to also accept
"shown 03:30 with a notice".
