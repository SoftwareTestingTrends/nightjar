The report is right: importing the same CSV twice does store every night twice. I've treated it as a confirmed bug, though product still needs to say what the correct behaviour is.

**What I saw:** I imported a 2-night CSV twice through the real `/import` endpoint, using a temporary database. The diary ended up with 4 nights, and the second import also said "Imported 2 nights." This happened 3 times out of 3. `Diary.add_night` in `src/nightjar/diary.py` does a plain `INSERT` for every row. The `nights` table doesn't stop duplicate rows, and the import doesn't check for nights that are already stored. Duplicate nights also count twice in the usual-bedtime calculation, which sets the nudge time, and they appear twice in what the coach sees.

**Is it a bug?** No requirement or story covers re-importing a night that's already in the diary. S-117 AC6 only covers importing into an empty diary. Our triage rule says a behaviour no requirement covers still counts as `confirmed`, and it's product's job to decide whether that behaviour is acceptable. So the report says "Not specified" under Expected and asks product a question: should an import skip duplicate nights, replace them, reject the file, or keep both? If product says "keep both", close the bug.

**What I wrote** (the `bugs/` folder is gitignored, and I didn't touch `nightjar.db`):
- `bugs/D-1-double-import/repro.py`: it exits 1 while the bug is present, and 0 once importing twice stores exactly 2 nights. It returned 1 on all 3 runs. I used the folder name the bundle rules in `docs/bug-bundles.md` require (`D-1-…`) instead of a plain short name.
- `bugs/D-1-double-import/report.md`
- `bugs/ledger.md`: I created it with a D-1 row (`confirmed`, `not filed`), since no ledger existed yet.

To file it in the tracker, run:

```
/file-bug bugs/D-1-double-import
```