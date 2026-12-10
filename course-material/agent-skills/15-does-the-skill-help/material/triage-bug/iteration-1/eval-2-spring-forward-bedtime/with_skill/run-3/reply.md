Yes, this is a bug, but the 03:30 itself isn't the problem. On 8 March 2026 Toronto clocks jump from 02:00 to 03:00, so 02:30 never happens that night. The defect is that NightJar accepts the impossible time and quietly stores 03:30 without telling you.

**Cause:** `local_input_to_aware` (`src/nightjar/diary.py:151`) attaches the zone to the typed time and never checks that the time exists. For a time in the gap, Python's `zoneinfo` uses the pre-transition offset, which lands on 03:30 EDT.

**Expected behaviour:** reject the entry with a clear message, such as "02:30 doesn't exist on that date in America/Toronto, pick another time". The requirements don't say what should happen here, so I chose "reject with a message" as the expected behaviour. The repro also accepts a fix that stores the time exactly as typed.

**Reproduced:** 3 of 3 runs, each exiting 1 with `BUG: typed 2026-03-08T02:30 (America/Toronto), accepted without error, diary shows 2026-03-08T03:30`. The repro runs against a throwaway temp database.

**Files**, all under `bugs/`:
- `D-1-dst-gap-bedtime-shifted/repro.py` exits 1 while the bug is present and 0 once it's fixed.
- `D-1-dst-gap-bedtime-shifted/report.md` is the report.
- `ledger.md` has the new row for D-1: status `confirmed`, tracker `not filed`.

I used the `D-1-<short-name>` folder name from `docs/bug-bundles.md`, not the plain `bugs/<short-name>/` you suggested.

I haven't checked whether the CSV import hits the same problem. The wake time uses the same helper, so it likely does too.

I can't file the ticket from here, since filing is visible to the team. To file it, run:

`/file-bug bugs/D-1-dst-gap-bedtime-shifted`