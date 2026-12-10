# D-1: Quiet hours 21:00 to 00:00 reported as "invalid time" in Settings

Status: not reproduced
Tracker: not filed

## Steps to reproduce
Reported: in Settings set quiet hours 21:00 to 00:00 and save.
Tried: POST /settings (timezone America/Toronto, quiet_start=21:00, quiet_end=00:00)
against the real app with a throwaway database, 3 times. Control: 23:59 as end.

## Expected
00:00 accepted as the end of quiet hours (PR-21 item 4; S-114 AC3 does not restrict the end time).

## Actual
HTTP 303 redirect (saved) all 3 times. Reloaded page shows values 21:00 and 00:00.
No "invalid time" message exists anywhere in the source; the only validation is
`time.fromisoformat`, which accepts "00:00".

## Reproducibility
0 of 3 runs.

## Repro
None written. Not reproduced.
Open question: tracker NJ-14 describes the same symptom ("Invalid time"). The reporter
should give the browser, the exact text shown, and whether the field was typed
(e.g. "12:00 AM" or "24:00") rather than picked; those are untested here.
