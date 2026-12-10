# D-1: Bedtime in the spring-forward gap (02:30, 8 Mar 2026, Toronto) is saved silently and shown as 03:30

Status: confirmed
Tracker: not filed

## Steps to reproduce

1. Start with an empty diary.
2. Log a night: bedtime `2026-03-08 02:30`, wake `2026-03-08 09:00`, time zone `America/Toronto`.
3. Look at the sleep diary on the home page.

## Expected

Not specified. No requirement or story (BR-07, PR-21, S-114, S-116, S-117) says what
should happen when someone enters a local time that doesn't exist because of a
daylight-saving change.

Background: in America/Toronto, clocks went from 02:00 straight to 03:00 on
8 March 2026, so 02:30 never happened that day. A clock that hadn't changed yet and
showed 02:30 would have meant 07:30 UTC, which is 03:30 EDT. So the instant the app
saves is a reasonable reading, and the 5h 30m duration is correct for it. What's
in question is that the app changes what the user typed without telling them.

Questions for product:
- When a typed bedtime or wake time falls in the spring-forward gap, should NightJar
  (a) reject it with a message, (b) save it as now and tell the user it was shown
  as 03:30, or (c) save it as now without saying anything?
- The same question applies to the fall-back hour (e.g. 01:30 on 1 Nov 2026 happens
  twice). Today the app silently picks the first one, EDT. Not reproduced here; a
  separate check.

## Actual

`POST /nights` returns 303 (accepted) with no message. The night is saved as
07:30 UTC and the diary shows Bed **03:30**, Up 09:00, Slept 5h 30m, night of Sat 07 Mar.

Cause: `local_input_to_aware()` in `src/nightjar/diary.py` attaches the zone with
`replace(tzinfo=...)` and does no check, so a wall time that doesn't exist is accepted
and later shows up as the real time after it.

## Reproducibility

3 of 3 runs (through the web app with a throwaway database), and the repro script
gave exit 1 in 3 of 3 runs.

## Repro

`uv run python bugs/D-1-dst-gap-bedtime-shifted/repro.py`

- Exit 1: the entry was accepted silently and the diary shows a different bedtime from
  the one typed (the defect is still there).
- Exit 0: the app rejected the entry or responded with something other than a silent
  redirect, or the diary shows the typed time.

If product picks option (c), this isn't a defect and the bundle should be closed. If
product picks (b) and the warning is shown after the redirect, the script's "fixed"
check needs changing to look for that message.
