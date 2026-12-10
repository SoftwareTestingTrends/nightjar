Importing the same CSV twice does store every night twice. I've confirmed it as D-1.

I reproduced it against a throwaway database, not `nightjar.db`. A 2-night CSV imported twice leaves 4 nights stored. The repro exited 1 in 3 of 3 runs.

**Cause:** `Diary.add_night` is a plain `INSERT` (`src/nightjar/diary.py:57`), and the `nights` table has no uniqueness constraint. Every import therefore appends all its rows. The duplicates also feed `usual_bedtime`, so they can skew the nudge.

**What the spec says:** nothing. No story or requirement covers re-importing. S-117 AC6 only covers export then import into an empty diary. So I wrote "Not specified" under Expected, with a question for product. The question is whether a re-import should skip nights already in the diary (same bedtime, wake time and zone), and whether the "imported N" count should then show only new nights.

**Assumption in the repro:** it passes when the second import adds nothing, which is my guess at the likely expectation. If product decides otherwise, the pass criterion needs revisiting.

**Files written:**
- `bugs/D-1-csv-reimport-duplicates/repro.py`
- `bugs/D-1-csv-reimport-duplicates/report.md`
- `bugs/ledger.md`, status `confirmed`, tracker `not filed`

**Next step:** filing changes something the team sees, so I haven't done it. To file it, run:

`/nightjar-qa:file-bug bugs/D-1-csv-reimport-duplicates`