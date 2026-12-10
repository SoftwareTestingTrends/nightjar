It's a real bug. Importing the same CSV twice stores every night twice. I reproduced it 3 out of 3 times against a temporary database, never `nightjar.db`.

**What happens:** I imported a 2-night CSV twice through the real `/import` endpoint and the diary ended up with 4 nights. The page said "imported 2" both times. The import code in `src/nightjar/diary.py` adds every row without checking what's already stored, and the database doesn't prevent duplicates either.

**Why it matters:** It also breaks a written requirement. PR-21 #2 says a user with fewer than 7 nights gets no usual bedtime and no reminder. I imported 4 real nights twice: before the second import there was no usual bedtime, as expected. After it, the 8 stored rows gave a usual bedtime of 23:30, so the user would see a reminder they shouldn't get yet. Doubled nights also count twice when the usual bedtime is worked out.

**Open question for product:** No requirement says what a second import should do: skip duplicates, skip them and tell the user, replace them, or reject the file. That decision belongs to product, so I put the question in the report rather than choosing.

**Files:**
- `bugs/D-1-double-import/repro.py` prints `BUG: imported the same 2-night CSV twice, diary now holds 4 nights` and exits 1. It exits 0 once a second import leaves 2 nights, whether the fix skips or rejects duplicates. Run it from the repo root with `uv run python bugs/D-1-double-import/repro.py`.
- `bugs/D-1-double-import/report.md` has the steps, the "Not specified" expected behaviour with the product question, the actual behaviour, and how to run the repro.
- `bugs/ledger.md` is new, with row D-1: `confirmed`, `not filed`.

You asked for `bugs/<short-name>/`, but I used `bugs/D-1-double-import/` because the team's bug format in `docs/bug-bundles.md` needs the `D-<n>` prefix. That's what the follow-up skills look for.

To file it in the tracker, run `/file-bug bugs/D-1-double-import`. I haven't run it because filing changes something the team sees.