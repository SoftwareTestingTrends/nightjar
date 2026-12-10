Importing the same CSV twice duplicates every night in the diary. I confirmed it with a repro script that exits 1 while the problem is present. I ran the script once on its own and saw exit 1. I ran it twice more but only checked the output line, because the exit codes were masked by a pipe.

- **What happens:** a 2-night file imported twice leaves 4 nights in the diary. The page says "Imported 2 nights." both times.
- **Cause:** `Diary.add_night` in `src/nightjar/diary.py` is a plain INSERT, and the `nights` table has no uniqueness constraint. Nothing checks for rows that already exist.
- **Side effect:** duplicate nights also feed the usual-bedtime median, so they can skew the nudge.
- **Expected behaviour is not specified.** No requirement or story says what a repeat import should do. I wrote "Not specified" under Expected and left a question for product. They need to decide whether to skip rows that match an existing night (same bedtime, wake time and zone) or keep adding them.

The bundle is in `bugs/D-1-csv-reimport-duplicates/` (`report.md` and `repro.py`), with a new row in `bugs/ledger.md`. The tracker status is "not filed".

To file it, run `/file-bug bugs/D-1-csv-reimport-duplicates`. I can't start that step myself.
