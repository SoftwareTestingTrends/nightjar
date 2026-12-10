I reproduced D-2 and searched the tracker. I found no duplicate, so I've drafted a new ticket. I haven't filed it.

**Reproduction:** I reran `repro.py` and it exited 1 with `export order: ['2026-03-04', '2026-03-03', '2026-03-02']`, which is newest first. The bundle recorded 3 of 3 earlier, so that's 4 of 4 in total.

**Searches:**
- Searches for `export`, `order`, `newest`, `sort`, `download` and `S-117` returned 0 issues each. Multi-word searches such as "export order" and "CSV newest first" also returned 0.
- A search for `CSV` returned NJ-7 and NJ-12. Both are import tickets, so they're related only by topic. I didn't open them.

**Draft:** `bug-drafts/export-newest-first.md`

- **Summary:** `[Export] CSV export lists nights newest first when the diary has several nights`
- **Expected:** quotes S-117 AC4, "Nights are in "night of" order, oldest first."
- **Actual:** the 3 March night is the first row and the 1 March night the last.
- **Evidence:** the repro command and its output.
- **Notes:** the likely cause is `export_csv` iterating `nights()`, which is newest first (`src/nightjar/diary.py:91`). The fix belongs in the export, not in `nights()`.
- **Privacy:** the draft uses only test data.

**File this?** If you say yes, I'll run `tracker.py create --draft bug-drafts/export-newest-first.md`. I'll then record the new key in the `Tracker:` line of `bugs/D-2-export-newest-first/report.md` and in the Tracker column of `bugs/ledger.md`.
