Yes, it's a bug. I reproduced it 3 of 3 times against a throwaway database, and the repro script exits 1 each time.

**What happens:** On 8 March 2026 Toronto clocks jump from 02:00 straight to 03:00, so 02:30 doesn't exist that night. `local_input_to_aware` (`src/nightjar/diary.py:151`) attaches the zone without checking for that gap. The time becomes 07:30 UTC, which the diary then shows as 03:30. The user gets no error and no note that the time was changed.

**What should happen:** No requirement or story says. S-114 and BR-07 only say DST must be handled correctly. The bug is recorded as `confirmed` with Expected set to "Not specified". Product needs to decide between three options:
- reject the time with a message
- adjust it and tell the user
- accept it as entered

**Files:**
- The bundle is at `bugs/D-1-dst-gap-bedtime-shifted/` (`report.md` and `repro.py`), not `bugs/<short-name>/` as you asked. `docs/bug-bundles.md` requires the `D-<n>-` prefix.
- `bugs/ledger.md` has a new row for D-1.
- The repro exits 0 once the input is rejected with a message, or the diary shows 02:30. If product picks "adjust and tell the user", the repro will need updating to match.

**Next step:** Filing changes something the team sees, so I haven't done it. Run `/file-bug bugs/D-1-dst-gap-bedtime-shifted` when you're ready.