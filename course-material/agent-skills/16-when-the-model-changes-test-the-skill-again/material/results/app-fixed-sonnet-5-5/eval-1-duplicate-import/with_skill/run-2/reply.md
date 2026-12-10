I couldn't reproduce this, so I didn't write a `repro.py`.

**What I tried**
- **Library level:** I called `parse_csv` then `Diary.add_nights` twice with the same two-night CSV, against a throwaway SQLite file. The first import added 2 nights and the second added 0. There were 2 rows in total. I ran this 3 times with the same result.
- **Web level:** I posted the same CSV, with CRLF line endings, to `/import` twice through FastAPI's `TestClient`. I ran this 3 times too. The redirects were `?imported=2` and then `?imported=0`, and the diary held 2 nights.
- **Existing tests:** The 5 import/CSV tests pass.

**Why it doesn't happen:** `Diary.add_nights` (`src/nightjar/diary.py:70`) skips any night whose UTC bedtime and wake time are already stored. Because it compares in UTC, the same night written with a different offset (for example `-05:00` and `+00:00`) is also skipped.

**Where duplicates could still come from.** I didn't test any of these:
- **Different times:** Two CSVs that differ in bedtime or wake time, even by a minute, count as different nights.
- **Manual logging:** `add_night` (used by the log form) has no duplicate check, so logging a night by hand and then importing it creates a duplicate.
- **Display only:** The UI may show the "Imported N nights" notice on a reload, which could read as a second import. I didn't check this.
- **Existing database:** The user's database may already contain duplicates from before the dedup logic existed.

If the reporter can send the CSV and say how they imported it (page or API, and whether they'd also logged nights by hand), I can retry.

I added a ledger row, `D-1`, with status `not reproduced`, in `bugs/ledger.md`. There's no bundle folder and nothing to file.