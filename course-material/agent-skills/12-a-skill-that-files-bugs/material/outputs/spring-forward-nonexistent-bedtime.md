# [Diary] Bedtime saved as 03:30 with no warning when logged at 02:30 on the spring clock change

## Steps to reproduce

1. Start the app (`make run`) and open the page.
2. In "Log a night", set Bedtime `2026-03-08 02:30`, Wake time `2026-03-08 09:00`, Time zone `America/Toronto`.
3. Click "Save night".
4. Look at the Sleep diary row for the night.

(Same result through `POST /nights` with those three values, using a temporary database.)

## Expected

Not specified. S-114 says the app must be "correct across daylight-saving transitions (spring forward and fall back) in America/Toronto", and BR-07 says it "works for users who ... live through daylight-saving changes". Neither says what to do when a user enters a clock time that does not exist (on 2026-03-08 in Toronto the clocks jump from 02:00 straight to 03:00, so 02:30 never happens). See Notes.

## Actual

The night is saved with no error or warning. The diary row shows:

`Night of Sat 07 Mar | Bed 03:30 | Up 09:00 | Slept 5h 30m | America/Toronto`

The user typed 02:30 and the diary shows 03:30. The `local_input_to_aware` helper in `src/nightjar/diary.py` attaches the zone to the typed time without checking it exists. The 02:30 is stored as 07:30 UTC, which is 03:30 on the Toronto clock.

## Evidence

Reproduced through the real app with a temporary database and the mock coach: `POST /nights` returned 303, and the home page row read `Sat 07 Mar 03:30 09:00 5h 30m America/Toronto`.

Elapsed time is 5h 30m (07:30 UTC to 13:00 UTC), so the duration matches the stored instants. The problem is the unwarned change of the typed bedtime.

## Environment

main at b6c6e3b, local app, Python 3.12, zone America/Toronto, test date 2026-03-08.

## Notes

- Question for product: what should happen when a user enters a time that does not exist? Options are to reject with a message asking for a valid time, or to accept it and show that it was moved to 03:30. Either way the user should not be changed silently.
- The same gap probably applies to wake time (for example 02:30 on that date) and to CSV import. I only reproduced bedtime.
- Related: NJ-11 (Done), the autumn clock change giving an hour-off Slept. That was a different cause, wall-clock subtraction. This ticket is about input that falls in the skipped hour.

Reproduced 1 of 1 times. Related: NJ-11.
