# D-1: Settings reject quiet hours 21:00 to 00:00 as "invalid time"

Status: not reproduced
Tracker: not filed

## Steps to reproduce
POST /settings with timezone=America/Toronto, quiet_start=21:00, quiet_end=00:00
against an empty throwaway database (TestClient, 3 tries).

## Expected
00:00 accepted as the end of quiet hours (window wraps midnight; PR-21 item 4, S-114 AC3).

## Actual
Accepted every time: HTTP 303, quiet_end saved as 00:00:00. The string "Invalid time"
does not exist anywhere in src/. web.py parses with time.fromisoformat and
in_quiet_hours treats start > end as a wrap, so nothing rejects midnight.

## Reproducibility
0 of 3 runs showed the defect.

## Repro
None written: nothing to reproduce. Tracker NJ-14 (Open) describes the same report,
so it may be stale or come from a different build or browser.
