**Short answer: the 03:30 is a predictable result of how the app handles that time, not corrupted data. But no requirement says how the app should handle it, so I've logged it as confirmed and left the call to product.**

**What happened:** 8 March 2026 is the day clocks spring forward in Toronto. They jump from 02:00 EST straight to 03:00 EDT, so 02:30 never shows on a clock that night. NightJar reads the 02:30 you typed using the offset from before the change (−05:00). That's the same moment as 03:30 EDT, so the diary shows 03:30. The stored moment (07:30 UTC) and the 5 h 30 min duration are both correct. The only problem is that your entry changes without any message. The nudge code (`nudge.at_local_time`) makes the same adjustment on purpose. The diary entry path (`diary.local_input_to_aware`, `src/nightjar/diary.py:151`) gets it from Python's `zoneinfo` default.

**Why it's still recorded as a bug:** I checked PR-21, S-114, S-116 and S-117, and none of them says what should happen when someone enters a time that doesn't exist. The team's triage process says that counts as `confirmed` with Expected marked "Not specified". Deciding the behaviour is fine is product's call, not mine. The report asks product to choose one of these:
- **(a)** accept it and store 03:30, as now
- **(b)** accept it and tell the user it was adjusted
- **(c)** reject it and ask for a valid time

**Reproduced:** 3 of 3 times through the real `/nights` form, each time with a throwaway database.

**The bundle:** I named the folder `bugs/D-1-dst-gap-bedtime-shifted/` instead of `bugs/<short-name>/` because `docs/bug-bundles.md` requires the `D-<n>-` prefix.
- `repro.py` exits 1 when the entry is accepted and the diary shows something other than 02:30. It ran 3 times, printing `DEFECT: entered 02:30, accepted (HTTP 303), diary shows 03:30` each time and exiting 1.
- `report.md` follows the required format and includes the question for product.
- `bugs/ledger.md` is new, with one row: D-1, `confirmed`, `not filed`.

The script only exits 0 if the entry is rejected or saved as 02:30, so it really only fits option (c). If product picks (a) or (b), the script will still exit 1 even though nothing is wrong. In that case it should be retired rather than used to check a fix. The report says this.

**Next step:** filing makes the bug visible to the team, so I've left that to you. If you want it filed, run:

```
/file-bug bugs/D-1-dst-gap-bedtime-shifted
```