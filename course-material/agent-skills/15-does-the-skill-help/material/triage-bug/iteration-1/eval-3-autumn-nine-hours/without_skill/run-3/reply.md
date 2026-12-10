This isn't a bug, so I didn't write a repro script.

Daylight saving time ends in Toronto at 02:00 on Sunday 1 November 2026, when clocks go back to 01:00. Your night from 23:00 on Saturday 31 October to 07:00 on Sunday 1 November therefore had an extra hour (01:00–02:00 happened twice). The real time between those two points is 9 hours, not 8.

`Night.duration` in `src/nightjar/models.py:52` converts both times to UTC before subtracting, which is what the project conventions require. I ran your exact night through it and it returned `9:00:00`. The 9h shown is correct.

If your phone or watch showed you were in bed for 8 hours, it was probably doing wall-clock subtraction (07:00 minus 23:00), which is the mistake this code avoids.