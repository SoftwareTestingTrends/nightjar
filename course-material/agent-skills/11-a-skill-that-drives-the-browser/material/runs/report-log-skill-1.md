Logging a night works. After I saved it, the diary showed the row with 7h 30m slept and the note, and the banner said to log 6 more nights. I ran it in headless Chromium against an empty test database.

The test dates were yesterday (2026-12-06) and today (2026-12-07), taken from the real clock in America/Toronto. I looked at all three screenshots. The first one, the empty home page, I only checked through the page text.

| # | Step | Expected | Actual | Result | Screenshot |
|---|---|---|---|---|---|
| 1 | Open the home page with an empty database | Banner asks for 7 nights, diary is empty | "Log 7 more nights to get your wind-down nudge." Diary: "No nights yet. Log one above or import a CSV." | PASS | `evidence/log-a-night/01-home-empty.png` |
| 2 | Fill in the form: bedtime 2026-12-06 23:00, wake 2026-12-07 06:30, zone America/Toronto, journal "Slept well, woke once" | Fields hold those values | The form showed 2026-12-06 11:00 PM, 2026-12-07 06:30 AM, America/Toronto and the note | PASS | `02-form-filled.png` |
| 3 | Click "Save night" | The night appears in the diary with 7h 30m slept and the note | One row: Sun 06 Dec, Bed 23:00, Up 06:30, Slept **7h 30m**, America/Toronto, "Slept well, woke once". No error message. | PASS | `03-after-submit.png` |
| 4 | Read the banner | "Log 6 more nights" | "Log 6 more nights to get your wind-down nudge." | PASS | `03-after-submit.png` |

After the save, the form was cleared, as it was left blank in the final screenshot.

No text on the page read like an instruction. The only user-written text was the journal note I typed myself.

I didn't check:
- Other time zones or a night that crosses a daylight-saving change.
- Invalid input, such as a bad time zone or a wake time before bedtime.
- Whether the saved night is still there after a reload or restart.
- Firefox and WebKit, and a phone-sized screen.
- The CSV import, the coach and the settings form.

The script is at `/tmp/nj-check/log_night.py`. The evidence folder is inside the repository at `evidence/log-a-night/`.
