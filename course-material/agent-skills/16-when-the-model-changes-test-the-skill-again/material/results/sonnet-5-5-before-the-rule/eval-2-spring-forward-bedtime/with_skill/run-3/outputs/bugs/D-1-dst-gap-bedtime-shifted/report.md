# D-1: Bedtime typed inside the spring-forward gap is silently shifted an hour

Status: confirmed
Tracker: not filed

## Steps to reproduce
1. Add a night with bedtime `2026-03-08T02:30`, time zone `America/Toronto` (via the form, `POST /nights`, or `local_input_to_aware`).
2. Read the night back from the diary and look at its local bedtime.

## Expected
02:30 doesn't exist in Toronto on 8 March 2026 (clocks jump 02:00 to 03:00). NightJar should not store a different time without telling the user. It should reject the entry with a clear message, such as "02:30 doesn't exist on that date in America/Toronto (clocks spring forward). Pick another time." The bug is the silent change, not that 03:30 appears for a time that never happened.

## Actual
The entry is accepted with no error and the diary shows 03:30. `local_input_to_aware` (`src/nightjar/diary.py:151`) does `datetime.fromisoformat(text).replace(tzinfo=zone(timezone))`. For a nonexistent wall time, `zoneinfo` applies the pre-transition offset (-05:00), which is 07:30 UTC, i.e. 03:30 EDT. Nothing checks that the local time round-trips. The same helper is used for the wake time, and the CSV import path may share the problem (not checked).

## Reproducibility
3 of 3 runs.

## Repro
`uv run python bugs/D-1-dst-gap-bedtime-shifted/repro.py` exits 1 while the bug is present (input accepted and stored as a different local time) and 0 once fixed (input rejected with ValueError, or stored as typed).
