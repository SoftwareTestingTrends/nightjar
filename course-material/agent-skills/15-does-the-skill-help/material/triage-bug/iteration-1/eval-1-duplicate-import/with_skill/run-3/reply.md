It's a real bug. Importing the same CSV twice stores every night twice: 21 nights after the first import, 42 after the second. This reproduced in 3 of 3 runs against a throwaway database, and the repro script exited 1 in 3 of 3 runs.

**Cause:** `Diary.add_nights` in `src/nightjar/diary.py` inserts every row. The `nights` table has no uniqueness constraint, and `import_csv` in `web.py` never checks for nights already stored. The banner says "imported 21" both times.

**Impact:** duplicate nights distort the usual-bedtime calculation, which takes the median of the last 14 nights and needs at least 7. A diary with only 7 real nights can pass that minimum, which feeds the nudge.

**Spec gap:** no requirement or story says what a re-import should do, so "skip nights already stored" is my inference. It's worth confirming that with the product owner.

**Files, in `bugs/`:**
- `D-1-reimport-duplicates/repro.py` exits 1 while a second import adds nights and 0 once it doesn't.
- `D-1-reimport-duplicates/report.md` follows the format in `docs/bug-bundles.md`.
- `ledger.md` has one row: D-1, `confirmed`, tracker `not filed`.

I used `bugs/D-1-reimport-duplicates/` instead of `bugs/<short-name>/` because `docs/bug-bundles.md` requires the `D-<n>-` prefix.

I couldn't check the tracker for an existing report because it isn't running (`make tracker` starts it). Filing changes something the team sees, so I haven't done it. To file it, run:

`/file-bug bugs/D-1-reimport-duplicates`