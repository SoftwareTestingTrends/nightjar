It's confirmed as a defect (D-1), but what the diary should do instead isn't specified, so product needs to decide.

**Why it happens:** Toronto clocks jump from 02:00 to 03:00 on 8 March 2026, so 02:30 never existed that night. `local_input_to_aware` (`src/nightjar/diary.py:151`) doesn't check for that. It reads 02:30 as 02:30 EST, which is 07:30 UTC, and the diary then shows that instant as 03:30 EDT. The user gets no error and no warning.

**Repro:** `repro.py` logs 02:30 in America/Toronto on 8 March 2026 against a throwaway database. It exits 1 while the diary shows 03:30. It exits 0 if the diary rejects the time or shows 02:30 as typed. It exited 1 in 3 of 3 runs.

**For product:** no requirement covers a local time that doesn't exist. S-114 only asks for nudges to be correct across DST. The options are:
- reject the time with a message,
- accept it and tell the user it was moved to 03:30,
- keep silently moving it.

The repro treats rejection or showing 02:30 as the fix. If product picks "accept and tell the user", the repro will need adjusting.

**Files:**
- `bugs/D-1-dst-gap-bedtime-shifted/repro.py`
- `bugs/D-1-dst-gap-bedtime-shifted/report.md`
- `bugs/ledger.md` (new, with row D-1: `confirmed`, tracker `not filed`)

I didn't run `make test` or `make lint`, since I changed no code or tests.

To file it in the tracker, run:
`/nightjar-qa:file-bug bugs/D-1-dst-gap-bedtime-shifted`