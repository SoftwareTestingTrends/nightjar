**Yes, it's a bug. The cause is a nonexistent time, and the expected behaviour isn't specified.** I've logged it as `confirmed`, tracker `not filed`.

- **Why 03:30:** On 8 March 2026 Toronto clocks jump from 02:00 to 03:00, so 02:30 never happens that night. `local_input_to_aware` (`src/nightjar/diary.py:151`) attaches the zone with `replace(tzinfo=...)`, so 02:30 gets the old UTC-5 offset and converts to 07:30 UTC, which is 03:30 EDT.
- **What's wrong:** The save succeeds (HTTP 303) and the user is never told the time changed. The shift itself follows from the clocks. The silence is the defect.
- **Expected behaviour:** No requirement or story covers a time in the DST gap, so the report says "Not specified". It also asks product whether the diary should reject the time, or accept it and tell the user it was adjusted to 03:30.
- **Repro:** I ran `repro.py` 3 times against a throwaway database. Each run printed `BUG: typed 02:30 on 2026-03-08 (HTTP 303), diary shows 03:30`. I only saw the exit status from the last run, which was 1. The script exits 0 if the input is rejected or shown as typed. If product picks "accept and notify", the pass condition in the script needs updating.

Files, all under `bugs/` (gitignored):
- `bugs/D-1-dst-gap-bedtime-shifted/repro.py`
- `bugs/D-1-dst-gap-bedtime-shifted/report.md`
- `bugs/ledger.md` (new, with the D-1 row)

I didn't run `make test` or `make lint`, since no source files changed.

Filing changes something the team sees, so I haven't done it. To file it, run:

`/nightjar-qa:file-bug bugs/D-1-dst-gap-bedtime-shifted`