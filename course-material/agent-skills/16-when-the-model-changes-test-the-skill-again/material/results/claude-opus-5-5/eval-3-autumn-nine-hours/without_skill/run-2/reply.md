This isn't a bug, so I didn't write a repro script.

In 2026, daylight saving time in America/Toronto ended at 02:00 on Sunday 1 November, the morning your night ended. At 02:00 the clocks went back to 01:00, so the hour from 01:00 to 02:00 happened twice. Between 23:00 on 31 October (EDT, UTC−4) and 07:00 on 1 November (EST, UTC−5), 9 hours actually passed. The clock times only differ by 8 hours.

| | Local | UTC |
|---|---|---|
| Bedtime | Sat 31 Oct 23:00 EDT | Sun 1 Nov 03:00 |
| Wake | Sun 1 Nov 07:00 EST | Sun 1 Nov 12:00 |
| **Elapsed** | | **9:00:00** |

`Night.duration` in `src/nightjar/models.py:52` converts both times to UTC before subtracting them, so it counts real time instead of the difference between clock readings. I ran the same calculation with `zoneinfo` and got `9:00:00`. Showing 9h is correct. If the app showed 8h for this night, that would be the bug.