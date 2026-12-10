# D-1: Settings reportedly rejects quiet hours 21:00 to 00:00 as an invalid time

Status: not reproduced
Tracker: not filed

## Steps to reproduce
1. Fresh throwaway database, app built with `create_app`.
2. POST `/settings` with `timezone=America/Toronto`, `quiet_start=21:00`, `quiet_end=00:00` (what the page's two time inputs submit).

## Expected
Not specified in the requirements or S-114. AC3 only says the nudge is delivered silently during quiet hours. `in_quiet_hours` already handles a window that wraps midnight.

## Actual
HTTP 303 redirect, and `quiet_end` is saved as `00:00:00`. No "invalid time" error. The text "Invalid time" does not appear anywhere in `src/`. The only mention is the tracker ticket NJ-14, which describes the same symptom.

## Reproducibility
Not reproduced: 3 of 3 attempts saved 00:00 without error.

## Repro
No `repro.py`, because the defect did not reproduce. Not tried: a real browser (the form was posted directly), and other input formats such as `00:00:00` or `24:00`. Ask the reporter for their browser, locale, and the exact error text. If it only happens in a browser, run `/nightjar-qa:browser-check` on the Settings form.
