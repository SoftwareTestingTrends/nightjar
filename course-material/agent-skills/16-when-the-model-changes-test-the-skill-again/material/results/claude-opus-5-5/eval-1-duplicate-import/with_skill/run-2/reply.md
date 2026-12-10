It's a real bug: importing the same CSV twice stores every night twice. I logged it as **D-1** and the repro script fails 3 times out of 3.

**What happens:** I imported a 2-night CSV through the real `/import` route twice, using a temporary database. The diary ended up with 4 nights, and both imports said "Imported 2 nights." The cause is that `Diary.add_nights` in `src/nightjar/diary.py` adds every row without checking for duplicates, and the `nights` table has no unique constraint to stop them.

**Why it matters:** each duplicate counts twice when the usual bedtime is worked out (the median of the last 14 nights, with at least 7 needed). So duplicates can shift the nudge time, or start nudges before the user has really logged 7 nights.

**What should happen isn't written down.** No requirement or story says what re-importing should do; S-117 AC6 only covers importing into an empty diary. So under Expected the report says "Not specified" and asks product to decide: should a night that's already in the diary be skipped, replace the existing one, or be rejected?

**Files:**
- `bugs/D-1-double-import/repro.py`: run it with `uv run python bugs/D-1-double-import/repro.py`. It exits 1 now (`BUG: imported the same 2-night CSV twice, diary now holds 4 nights`) and will exit 0 once a second import leaves 2 nights.
- `bugs/D-1-double-import/report.md`
- `bugs/ledger.md`: new row with D-1 as `confirmed`, `not filed`.

You asked for `bugs/<short-name>/`, but I added a `D-1-` prefix to the folder name because the team's bug format (`docs/bug-bundles.md`) requires one so other tools can find it.

I didn't run `make test` or `make lint`, because no app code changed.

Filing it puts it in front of the team, so I've left that to you. To file it, run `/file-bug bugs/D-1-double-import`.