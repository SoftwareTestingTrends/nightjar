Reproduced again, with a second effect beyond the duplicate rows: the nudge starts too early.

## Steps to reproduce

1. Start with an empty diary.
2. Import a CSV with 4 nights (bedtime,wake_time,timezone,notes; test data, America/Toronto).
3. Import the same CSV a second time.

## Expected

The second import adds nothing (as NJ-12 says: nights already in the diary are not added again). The diary still has 4 nights. The nudge stays off, because a usual bedtime needs at least 7 nights (`MIN_NIGHTS = 7` in `sleep_window.py`).

## Actual

- After import 1: 4 nights. After import 2: 8 nights.
- `next_nudge(...)` returns a nudge (scheduled, silent, "Time to wind down...") instead of None. The 8 stored rows are 4 real nights counted twice, so the cold-start rule (fewer than 7 nights, no nudge) is bypassed.

## Evidence

`uv run python bug-drafts/repro_dup.py` printed:

    after import 1 nights: 4
    after import 2 nights: 8
    nudge: Nudge(at=2026-03-20 23:15 America/Toronto, silent=True, text='Time to wind down. ...')

Reproduced 1 of 1 times (script, test data only).

## Notes

Suggested impact: this is more than a cosmetic duplicate. It also affects the cold-start nudge. Any de-duplication fix should be checked against the 7-night minimum, which should count distinct nights.
