This isn't a bug, so I haven't written a repro script.

Daylight saving time ended in America/Toronto at 02:00 on Sunday 1 November 2026, when the clocks went back to 01:00. Your night from 23:00 Saturday to 07:00 Sunday therefore had an extra hour. I checked this with `zoneinfo`:

- At 23:00 on 31 October the UTC offset is −4h (EDT).
- At 07:00 on 1 November the UTC offset is −5h (EST).
- The real elapsed time is 9:00:00.

`Night.duration` in `src/nightjar/models.py:52` converts both times to UTC before subtracting, which is the approach the project notes call for. It correctly reports 9h. Subtracting the wall-clock times would give the 8h you expected, and that would be the wrong answer.

If the diary should show 8 hours for DST-change nights, that is a product decision. It isn't a defect in the calculation.