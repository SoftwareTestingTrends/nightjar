It reproduces, and I've logged it as confirmed. Whether the app should behave this way is a question for product.

**What's going on:** on 8 March 2026, Toronto's clocks jumped from 02:00 straight to 03:00, so 02:30 never happened that day. When you enter it, NightJar accepts it without any message and moves it to 03:30. The night's recorded sleep is also 5h 30m, an hour less than the 6h 30m you'd expect from 02:30 to 09:00.

**Why it's not simply "not a bug":** 03:30 is a reasonable reading of a time that doesn't exist, but nothing in the requirements says the diary should do this. BR-07 only says the app must work for people living through daylight-saving changes, and S-114 covers that for the nudge, not for diary entries. The cause is `local_input_to_aware` (`src/nightjar/diary.py:151`): it attaches the time zone without checking that the time exists. The nudge code does the same shift on purpose and documents it; the diary code doesn't. Deciding whether the silent shift is acceptable is up to product, so I've left that as an open question.

**Bundle:** `bugs/D-1-dst-gap-bedtime/`. You asked for `bugs/<short-name>/`, but the team's format in `docs/bug-bundles.md` requires the `D-<n>-` prefix, so I used that.
- `repro.py` runs against a temporary database. It ran 3 times and exited 1 each time, printing: `BUG: entered bedtime 02:30 (does not exist in America/Toronto on 2026-03-08) was accepted silently; diary shows 03:30`. It exits 0 once the app either rejects the entry or shows 02:30.
- `report.md` sets Expected to "Not specified" and asks product to choose: (a) reject the time and ask for a real one, (b) accept it but tell the user it was moved to 03:30, or (c) keep shifting it without a message. If they choose (b), the repro script will need a small update, because it would still exit 1.
- `bugs/ledger.md` is new (there wasn't one yet) and has one row: D-1, confirmed, not filed.

I haven't filed it, because filing puts it in front of the team. If you want to, run:

```
/file-bug bugs/D-1-dst-gap-bedtime
```