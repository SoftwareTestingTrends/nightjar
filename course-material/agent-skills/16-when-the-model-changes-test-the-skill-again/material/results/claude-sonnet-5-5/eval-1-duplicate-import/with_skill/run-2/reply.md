It's confirmed: importing the same CSV twice stores every night twice. I ran the repro three times and it exited 1 each time.

**What happens:** I imported a 2-night CSV twice through `/import` into a throwaway database, and it held 4 nights. `Diary.add_nights` in `src/nightjar/diary.py:70` inserts every row unconditionally, and the `nights` table has no uniqueness rule. The second import also reports `imported=2`, so the user gets no sign that anything was duplicated.

**What it affects:** duplicates also skew the usual bedtime, which is the median of recent nights. That changes the nudge time.

**Expected behaviour is not specified.** No requirement or story says what a re-import should do (skip, replace, or warn), and nothing defines what counts as "the same night". So I recorded Expected as "Not specified" and added a question for product. Choosing the behaviour is product's call, not mine.

**Files** (`bugs/` is gitignored):
- `bugs/D-1-duplicate-csv-import/repro.py` exits 1 while the second import adds rows and 0 once the count stays at 2.
- `bugs/D-1-duplicate-csv-import/report.md`
- `bugs/ledger.md`, which I created with row D-1: status `confirmed`, tracker `not filed`.

**Next step:** filing changes something the team sees, so I haven't done it. To file it, run:

`/file-bug bugs/D-1-duplicate-csv-import`

I didn't run `make test` or `make lint`, since I changed no source or tests.