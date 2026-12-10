D-1 is already reported as NJ-12, so I drafted a comment on NJ-12 and didn't create a new ticket.

**Reproduced:** I reran `repro.py`. It printed `2-night CSV imported twice -> 4 nights stored (expected 2)` and exited 1. The earlier run recorded 3 of 3 failures.

**Searches:**
- `duplicate` found 0 issues.
- `import CSV` found NJ-7 and NJ-12.
- `twice` found NJ-12.
- `diary nights` found NJ-12.

NJ-7 is about upload feedback, so it's unrelated. NJ-12 is "[Import] Re-uploading a CSV adds the same nights again" and is still Open. It's the same bug: the reporter uploaded `data/sample_nights.csv` twice and got 42 rows. Its expected and actual results match D-1's.

**Draft comment for NJ-12** (`bug-drafts/csv-reimport-duplicates-comment.md`):
- It adds what NJ-12 lacks: a minimal repro using a 2-row test CSV, and the cause. `Diary.add_nights` (`src/nightjar/diary.py:70`) inserts every row, and the `nights` table has no uniqueness constraint.
- It also notes that duplicates skew the usual-bedtime median and the coach's view of the diary.
- It contains test data only, with no private data.

**Bookkeeping:** I set `Tracker: duplicate of NJ-12` in the D-1 `report.md` and in `bugs/ledger.md`. The ledger status stays `confirmed`.

**File this comment on NJ-12?** Nothing has been posted. If you say yes, I'll run `python3 tools/tracker/tracker.py comment NJ-12 --draft bug-drafts/csv-reimport-duplicates-comment.md`.
