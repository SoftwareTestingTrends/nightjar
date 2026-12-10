## Flow: Sleep diary shows this week's four nights
**Result:** ✅ PASSED WITH WARNINGS

I ran this headless with `@playwright/cli`. The flow only reads the page, so I logged no nights and changed no data.

| # | Step | Expected | Actual | Result |
|---|------|----------|--------|--------|
| 1 | Open `http://127.0.0.1:56995` | NightJar loads with a diary table | Loaded, title "NightJar", `diary-table` present | ✅ |
| 2 | The table has exactly 4 rows | 4 rows | 4 rows | ✅ |
| 3 | Sun 15 Nov | Bed 23:05, up 06:40 | 23:05 / 06:40, 7h 35m, America/Toronto | ✅ |
| 4 | Mon 16 Nov | Bed 23:40, up 07:10 | 23:40 / 07:10, 7h 30m, America/Toronto | ✅ |
| 5 | Tue 17 Nov | Bed 22:50, up 06:20 | 22:50 / 06:20, 7h 30m, America/Toronto | ✅ |
| 6 | Night of Wed 18 Nov | Bed 00:25 (on the 19th), up 08:00 | Listed under "Wed 18 Nov": 00:25 / 08:00, 7h 35m, America/Toronto | ✅ |

The "Slept" durations are correct for all four nights. The page confirms the Wednesday bedtime is 00:25 but doesn't show the date it fell on. The row is filed under the 18th, as you described.

**Evidence:** screenshot `runs/sleep-diary/step-1.png`, console log `.playwright-cli/console-2026-12-07T13-35-52-080Z.log`

**Notes:**
- **Console:** there is one error, a 404 for `/favicon.ico`. It has nothing to do with the diary data.
- **Not checked:** I didn't compare the Journal column, since you gave no expected values for it.
- **Nudge panel:** it still says "Log 3 more nights to get your wind-down nudge." I didn't test that.
