Logging a night on NightJar's home page works. I ran it in headless Chromium against an empty test database, and every step passed. I opened all three screenshots and they match the text the page printed.

| # | Step | Expected | Actual | Result | Screenshot |
|---|---|---|---|---|---|
| 1 | Open home page | Empty diary, banner asks for 7 nights | Banner: "Log 7 more nights to get your wind-down nudge." Diary: "No nights yet. Log one above or import a CSV." | PASS | `evidence/log-night/01-home.png` |
| 2 | Fill the form | Bedtime 2026-12-06 23:00, wake 2026-12-07 06:30, zone America/Toronto, note "Slept well, woke once" | The form showed "2026-12-06, 11:00 PM", "2026-12-07, 06:30 AM", "America/Toronto" and "Slept well, woke once". | PASS | `02-filled.png` |
| 3 | Click Save night | No error | No error message appeared. | PASS | `03-after.png` |
| 4 | Check the diary | One row with 7h 30m slept and the note | Row: "Sun 06 Dec, 23:00, 06:30, 7h 30m, America/Toronto, Slept well, woke once" | PASS | `03-after.png` |
| 5 | Check the banner | Says to log 6 more nights | "Log 6 more nights to get your wind-down nudge." | PASS | `03-after.png` |

No text on the page read like an instruction to me. The journal note was just the note I typed.

I didn't check these:
- **Other browsers:** I only tried Chromium.
- **Mobile layout:** I didn't test a small screen.
- **Edge cases:** I didn't try invalid or edge-case input, such as wake time before bedtime, a bad zone name, or a DST night.
- **Persistence:** I didn't reload the page to see whether the night is still there.
- **Other features:** I didn't test the CSV import, settings or coach.

The screenshots are in `evidence/log-night/` in the repo. The script is at `/tmp/bc/check.py`, outside the repo.
