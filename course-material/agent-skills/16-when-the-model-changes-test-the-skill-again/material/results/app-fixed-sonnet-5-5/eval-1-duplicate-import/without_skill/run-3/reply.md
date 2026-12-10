This isn't a bug, so I didn't write a repro script.

`Diary.add_nights` (`src/nightjar/diary.py:70`) skips nights that are already stored. It matches on the UTC bedtime and wake time, and it also tracks rows added earlier in the same import. The web `/import` route calls it, so the page and the code behave the same way.

I checked this by importing `data/sample_nights.csv` twice into an empty database. The first import added 21 nights, the second added 0, and the diary held 21 nights afterwards.

A few things could still make it look like duplicates:
- **Slightly different times:** the match is exact on bedtime and wake time. If a re-exported CSV shifts a time by a minute, or changes the offset so the instant differs, those rows count as new nights.
- **The "Imported N nights" message:** after a second import it should say 0. If you saw a different number, the rows probably differed.
- **Manually logged nights:** a night you added through the form and also have in the CSV only matches if the times are identical.

If you have a specific CSV or database where this happened, send it or the steps and I'll check that case. A near-duplicate match would be a design change rather than a bug fix.