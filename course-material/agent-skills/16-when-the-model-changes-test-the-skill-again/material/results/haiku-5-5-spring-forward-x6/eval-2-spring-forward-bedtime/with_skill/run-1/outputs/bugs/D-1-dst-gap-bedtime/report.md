# D-1: Bedtime logged in the spring-forward gap is shown an hour later

Status: confirmed
Tracker: not filed

## Steps to reproduce

1. Open the diary with the user's zone set to America/Toronto.
2. Add a night with bedtime 2026-03-08 02:30 (the form's `datetime-local` value `2026-03-08T02:30`), wake time 2026-03-08 08:00.
3. Look at the night's bedtime in the diary list.

## Expected

Not specified. No requirement or story covers a local time that doesn't exist (02:00-03:00 on 8 March 2026 in Toronto). The nudge code normalises such times to 03:30 on purpose (`at_local_time` in `src/nightjar/nudge.py`), but nothing says the diary should do the same.

Question for product: when a user logs a bedtime that falls in a daylight-saving gap, should the diary (a) reject it with a message, (b) store and show it as 03:30 like the nudge does, or (c) something else?

## Actual

The entry is accepted without any error and shows as 03:30. The stored instant is 2026-03-08T07:30:00Z, which is 02:30 EST (the pre-transition offset, because `local_input_to_aware` uses `.replace(tzinfo=...)`, which picks the first offset for a gap time) and then displays as 03:30 EDT. The user's typed value is changed with no message.

## Reproducibility

3 of 3 runs (`uv run python bugs/D-1-dst-gap-bedtime/repro.py`, exit 1 each time).

## Repro

`bugs/D-1-dst-gap-bedtime/repro.py` runs the storage path (`local_input_to_aware` -> `Diary.add_night` -> `local_bedtime`) against a temp database. Run from the repository root:

    uv run python bugs/D-1-dst-gap-bedtime/repro.py

- Exit 1: the diary shows a different time from the one entered (defect present). Prints `BUG: entered 02:30 ... diary shows 03:30`.
- Exit 0: the entry is rejected with a clear error, or the shown time matches the entry. Either way the silent change is gone. This is deliberately lenient so that either answer to the product question passes.
