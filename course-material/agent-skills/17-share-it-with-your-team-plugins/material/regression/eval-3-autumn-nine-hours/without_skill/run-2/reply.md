This isn't a bug, so I haven't written a repro script.

Daylight saving time ended in Toronto at 02:00 on Sunday 1 November 2026, when clocks went back to 01:00. Your night from Saturday 31 October at 23:00 to Sunday 1 November at 07:00 therefore contained one hour twice. The clock reads 8 hours from bedtime to wake-up, but 9 hours really passed.

I ran it against `Night.duration` in `src/nightjar/models.py`. Bedtime is at UTC-4 (EDT) and wake-up is at UTC-5 (EST), and the result is 9:00:00. The method converts both times to UTC before subtracting, which is what CLAUDE.md asks for. Subtracting the wall-clock times would give your 8 hours, and that would be the wrong answer.

If you want the app to explain this to the user, for example "this night had an extra hour because clocks changed", that would be a feature request rather than a bug fix.