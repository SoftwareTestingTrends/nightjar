# D-1: A bedtime logged inside the spring-forward gap is shown an hour later

Status: confirmed
Tracker: not filed

## Steps to reproduce

1. Open the diary with an empty database (or any database).
2. Add a night: bedtime `2026-03-08T02:30`, wake time `2026-03-08T09:00`, timezone `America/Toronto`.
3. Look at the diary: the bedtime shows 03:30 (EDT).

02:30 does not exist on 8 March 2026 in Toronto: clocks jump from 02:00 to 03:00.

## Expected

Not specified. No requirement or story says what a bedtime that falls in the
spring-forward gap should show, or whether it should be refused.

For reference, the nudge code treats the same gap by moving the time forward an hour
(`nudge.at_local_time`, tested by `T_114_6`), which gives 03:30 here. That is a
convention for computed nudge times, not a rule for logged times.

## Actual

The entry is accepted. It is stored as 07:30 UTC, and the diary shows the bedtime as
03:30 -04:00. The logged 02:30 does not appear anywhere. No warning is shown.

## Reproducibility

3 of 3 runs. Also reproduced through `POST /nights` in a temporary database.

## Repro

`uv run python bugs/D-1-dst-gap-bedtime/repro.py`

- Exit 1: defect present. The diary shows a different time from the one logged.
- Exit 0: fixed. The logged time is kept, or the entry is refused with a validation error.

## Questions for product

1. Should a bedtime logged in the spring-forward gap (02:00–02:59 on 8 March 2026 in
   Toronto) be kept as typed, shifted to 03:30 as the nudge does, or refused with a
   message? Or is the current behaviour acceptable as it is?
2. Should the fall-back hour (01:00–01:59 on 1 November 2026) be handled the same way?
   It is ambiguous rather than missing, and `local_input_to_aware` picks the first
   occurrence (EDT). This has not been tested.
