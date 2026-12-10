# D-1: A bedtime typed as 02:30 on spring-forward day is saved and shown as 03:30

Status: confirmed
Tracker: not filed

## Steps to reproduce

1. Use a diary with the default zone America/Toronto.
2. Log a night with bedtime 2026-03-08 02:30 and wake time 2026-03-08 08:00.
3. Read the night back in the diary.

## Expected

Not specified. No requirement or story says what happens to a local time that does not exist (02:00 to 02:59 on 8 March 2026 in America/Toronto). Possible behaviours include keeping 02:30, refusing the entry with an error, or asking the user to pick a time. See the question for product below.

## Actual

The entry is stored as 07:30 UTC, which is 02:30 EST (UTC-5). The clock then reads 03:30 EDT, and the diary shows a bedtime of 03:30. The wake time and duration are not affected by the typed value: the night shows as 4:30 long.

Reproduced in a throwaway database with `Diary.add_night` and `Diary.nights()`. The cause is `local_input_to_aware()` in `src/nightjar/diary.py`, which calls `datetime.replace(tzinfo=...)` with the default `fold=0`. For a time in the gap, that picks the pre-transition offset. The nudge code normalises DST gaps on purpose (`at_local_time` in `src/nightjar/nudge.py`), but the logging path does not say whether it should.

## Reproducibility

3 of 3 runs.

## Repro

Command, from the repository root:

    uv run python bugs/D-1-dst-gap-bedtime/repro.py

Exit codes:
- 1: defect present (typed 02:30, shown 03:30).
- 0: defect fixed. The entry is kept as 02:30, or it is refused with an error.

Question for product: when a logged bedtime falls in the spring-forward gap, should NightJar keep the typed 02:30, refuse the entry, or ask the user to correct it? Until this is decided, the repro's "fixed" criterion is provisional, so update `repro.py` once product answers.
