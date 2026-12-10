# D-1: Bedtime 02:30 on 2026-03-08 (Toronto) is silently shown as 03:30

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. In the diary form, log a night with bedtime `2026-03-08T02:30`, timezone `America/Toronto`.
2. Look at the diary entry.

## Expected
Not specified. No requirement or story says what to do with a local time that falls in a
daylight-saving gap (S-114 and BR-07 only say DST must be handled correctly).
Question for product: should the app reject 02:30 with a clear message, move it to 03:00/03:30
and tell the user, or accept it as is?

## Actual
On 2026-03-08 clocks in Toronto jump from 02:00 to 03:00, so 02:30 does not exist.
`local_input_to_aware` (`src/nightjar/diary.py:151`) just attaches the zone, which yields
UTC-5 (07:30 UTC). That instant is 03:30 EDT, so the diary shows 03:30. There is no error and no
note telling the user the time was changed.

## Reproducibility
3 of 3 runs.

## Repro
`uv run python bugs/D-1-dst-gap-bedtime-shifted/repro.py`
Exits 1 while the diary shows a different time than entered with no error; exits 0 if the input
is rejected with a message, or the diary shows 02:30. If product picks "adjust and tell the
user", update the repro to match.
