I confirmed the bug. Importing the same CSV twice inserts every row again. A 3-night file leaves 6 nights in the diary, and the notice says "Imported 3 nights" both times.

The cause is in `src/nightjar/diary.py:57-73`. `add_night` is a plain `INSERT`, and the `nights` table has no uniqueness constraint, so nothing catches repeats.

It also affects the nudge. Duplicate rows count towards `usual_bedtime`'s 7-night minimum. A user with only 4 real nights who imports the file twice would get a usual bedtime and a nudge.

- **Expected behaviour:** No requirement or story says what a re-import should do (skip, replace or warn). I wrote "Not specified" and added a question for product. That call is theirs, not mine.
- **Repro:** `repro.py` uses a throwaway temp database and exits 1 on all 3 runs.
- **Bundle:** It's in `bugs/D-1-csv-reimport-duplicates/` with `report.md` and `repro.py`, plus a new row in `bugs/ledger.md` (status `confirmed`, tracker `not filed`).
- **Tracker:** I couldn't check for an existing ticket. The tracker search returned `401 missing or unknown token`, so `NJ_TRACKER_TOKEN` looks missing or wrong in this shell. I didn't try to work around it.

Filing changes something the team sees, so I haven't done it. When you're ready, run:

`/nightjar-qa:file-bug bugs/D-1-csv-reimport-duplicates`

I haven't changed any code.
