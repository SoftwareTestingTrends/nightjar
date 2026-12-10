It's a real bug. Importing the same CSV twice stores every night twice.

**Cause:** `Diary.add_nights` in `src/nightjar/diary.py` adds every row from the CSV without checking whether that night is already in the diary. The `nights` table also has no unique constraint, so the database doesn't stop it either. `POST /import` in `web.py` passes the parsed rows straight through.

**Why it matters beyond a messy diary list:** the usual bedtime is worked out from "the last 14 nights", and the cold-start rule needs at least 7 nights before any nudge appears. Both just count rows. So after a repeat import, the usual bedtime is really based on only 7 different nights. And importing a 4-night file twice gives 8 rows, which would switch the nudge on even though PR-21 says there should be no nudge with fewer than 7 nights. I got that from reading `sleep_window.py`; I didn't run that case.

**Repro:** `bugs/D-1-reimport-duplicates-nights/repro.py`
- It imports a 2-night CSV twice through the real `/import` endpoint into a throwaway database.
- Now: exits 1 and prints `BUG: imported a 2-night CSV twice, diary has 4 nights (expected 2)`. It did this on 3 of 3 runs.
- When fixed: exits 0. To check that, I ran it with a temporary in-memory patch that skips nights already in the diary. It printed `OK: ... diary has 2 nights`. No source files were changed.
- Run it with: `uv run python bugs/D-1-reimport-duplicates-nights/repro.py`

The project's bug format (`docs/bug-bundles.md`) requires the `D-<n>-` prefix on the folder, a `report.md`, and a row in `bugs/ledger.md`, so I added those as well. That lets the `verify-fix` skill recheck it later. I haven't filed it in the tracker (it's marked "not filed"). `bugs/` is gitignored, so nothing is committed.

No requirement says what should count as "the same night". When someone fixes this, they'll need to decide whether it's the same bedtime, wake time and time zone (what my temporary patch checked), or just the same bedtime.