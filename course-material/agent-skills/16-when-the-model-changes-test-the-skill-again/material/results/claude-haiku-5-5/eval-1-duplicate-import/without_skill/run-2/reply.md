It's a real bug. Importing the same CSV twice stores every night twice: the diary has 4 nights after importing a 2-night file twice.

**Cause:** `Diary.add_nights` in `src/nightjar/diary.py` calls `add_night` for each row, and `add_night` always runs a plain `INSERT`. Nothing checks whether a night with the same bedtime, wake time and zone already exists. The `/import` route in `src/nightjar/web.py` calls straight into this.

**Repro:** `bugs/csv-reimport-duplicates/repro.py` imports a two-night CSV into a fresh temporary database, imports it again, and counts the nights. It exits 1 while the bug is present (current result: `BUG: ... the diary has 4 nights`, exit 1) and exits 0 once re-importing leaves the diary at 2 nights.

**Caveat:** No requirement in `docs/` says import must be idempotent, so this rests on the obvious intent rather than a written spec. Duplicate nights would also skew the usual-bedtime median and the nudge, so I'd treat it as a bug.

I didn't touch the app code, and I didn't add a `bugs/ledger.md` row or a `D-n` bundle, since you asked only for the script. The fix is open: a dedupe key on the stored night, or an existing-night check in `add_nights`. Say if you want me to make it.