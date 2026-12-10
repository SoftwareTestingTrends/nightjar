I reproduced D-1 and drafted a ticket, but I haven't filed it.

**Reproduction:** I reran `repro.py` and it exited 1 with `bedtime exported as 2026-03-01T05:25:00+00:00, expected 2026-03-01T00:25:00-05:00`. The bundle's report records 3 of 3 runs.

**Duplicate search:** I searched for export, UTC offset, CSV timezone, CSV, offset, UTC, S-117, diary and time. Nothing matches this bug.
- **NJ-11 (Done):** a different bug. It was the sleep duration being an hour off across the autumn clock change, and it's fixed. I listed it as related.
- **NJ-7 and NJ-12:** both are about CSV import, not export.

**Draft:** `bug-drafts/export-utc-offset.md`. The summary is `[Export] CSV export writes times with +00:00 instead of the night's own UTC offset`. Expected quotes S-117 AC3. It also includes the likely cause from the bundle (`src/nightjar/diary.py:75`) and uses only test data.

**File this?** If you say yes, I'll run `tracker.py create --draft bug-drafts/export-utc-offset.md`. Then I'll record the new key in the `Tracker:` line of `report.md` and in `bugs/ledger.md`.
