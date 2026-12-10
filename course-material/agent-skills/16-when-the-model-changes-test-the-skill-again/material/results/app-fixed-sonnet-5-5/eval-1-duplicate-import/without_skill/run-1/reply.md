This isn't a bug, so I haven't written a repro script.

`Diary.add_nights` (`src/nightjar/diary.py:70`) skips any night whose bedtime and wake time (both in UTC) are already stored. The `/import` route in `web.py` calls it. I ran it directly with a 2-night CSV imported twice. The first import added 2 nights and the second added 0, leaving 2 stored.

If you're seeing duplicates, these are the likely causes:
- **The rows differ slightly between files.** A different bedtime or wake time, such as a re-export with changed seconds, counts as a new night. Notes and timezone aren't part of the match. The same instants with different notes are still treated as duplicates, and the later row is dropped.
- **Nights were added through the form.** `add_night` doesn't check for duplicates, so a night logged by hand and then imported can appear twice. The same goes for one logged twice by hand.
- **Duplicate rows came from outside the import.** Any older database might also already hold duplicates, because the table has no unique constraint.

If you can share the CSV or the steps that produced the doubled nights, I'll check again. I haven't tried the browser upload itself. I only exercised the code it calls.