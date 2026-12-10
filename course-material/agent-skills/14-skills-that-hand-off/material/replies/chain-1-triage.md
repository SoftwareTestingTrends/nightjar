You were right: importing the same CSV twice stores every night twice. I've logged it as D-1, status `confirmed`, and haven't filed it in the tracker.

I reproduced it on a throwaway database. A 2-night CSV imported twice leaves 4 nights stored instead of 2. The repro exited 1 in 3 of 3 runs.

The cause is in `src/nightjar/diary.py:70`. `Diary.add_nights` inserts every row, and the `nights` table has no uniqueness rule. The web import at `POST /import` calls it directly, so the page behaves the same way. The second upload also shows "Imported 2 nights." again. Duplicate nights would skew the usual-bedtime median and what the coach sees.

The tracker's seed data has a similar report, where someone uploaded `data/sample_nights.csv` twice and got 42 rows. I didn't search the tracker, so I don't know if it's a live ticket. `/file-bug` searches for duplicates before it files.

Files, all under `bugs/`:
- `bugs/D-1-csv-reimport-duplicates/repro.py`: exits 1 while the bug is present and 0 once it's fixed.
- `bugs/D-1-csv-reimport-duplicates/report.md`
- `bugs/ledger.md`: new, with the D-1 row.

To file it, run `/file-bug bugs/D-1-csv-reimport-duplicates`. I didn't touch the code. A fix needs a decision on what counts as the same night, for example the same bedtime, wake time and timezone.
