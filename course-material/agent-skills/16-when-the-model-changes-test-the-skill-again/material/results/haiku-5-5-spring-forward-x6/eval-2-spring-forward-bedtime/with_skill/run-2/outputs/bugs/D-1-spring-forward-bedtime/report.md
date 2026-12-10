# D-1: Bedtime entered in the skipped hour is shown an hour later

Status: confirmed
Tracker: not filed

## Steps to reproduce

1. Use a diary whose user zone is America/Toronto.
2. Log a night with bedtime `2026-03-08T02:30` (the web form or `diary.add_night`), wake time `2026-03-08T09:00`.
3. Read the night back. The diary table shows the bedtime.

## Expected

Not specified. No requirement, story or test says what a bedtime that does not exist on the clock should do (show as typed, be refused, or move to 03:30).

Open question for product: for a bedtime typed inside the spring-forward gap, should NightJar (a) show the time as typed, (b) refuse the entry with a message, or (c) show the time it moves to, 03:30 (today's behaviour)?

## Actual

The entry is stored as the instant 2026-03-08T07:30:00Z, which is 02:30 on the pre-jump offset (EST, UTC-5). Toronto is on EDT from 03:00, so that instant is displayed as 03:30 EDT. The diary shows 03:30, not the 02:30 that was entered. The cause is `local_input_to_aware` in `src/nightjar/diary.py`, which attaches the zone with `replace(tzinfo=...)` and does not check for a skipped wall time. The web form (`POST /nights`) uses the same helper.

Related but separate: `at_local_time` in `src/nightjar/nudge.py` deliberately maps skipped times to 03:30 for computed nudges, and `test_T_114_6_nudge_time_skipped_by_dst_moves_forward_an_hour` pins that. That is the nudge, not the logged bedtime.

## Reproducibility

3 of 3 runs (`repro.py`), plus one earlier probe against a throwaway database with the same result.

## Repro

Run from the repository root:

```
uv run python bugs/D-1-spring-forward-bedtime/repro.py
```

- Exit 1: present. The diary shows a different time from the one entered.
- Exit 0: fixed. The time is shown as entered, or the entry is refused.

The script uses a temporary database and never touches `nightjar.db`.
