All four cases for AC1 pass. I opened the two home-page screenshots for TC-117-1 and TC-117-3 and they match the output below. I did not open the other screenshots, or any of the after-click ones.

## Flow

The page doesn't offer a sign-in or a user switch, so I set up each case with a CSV and the clock instead. I started a fresh app with an empty throwaway database for each case, loaded the CSV, fixed the clock with `--now`, opened the home page, clicked "Export CSV" and read the downloaded file name.

| # | Case | Setup | Expected | Actual (from the page and download) | Result | Screenshots |
|---|---|---|---|---|---|---|
| 1 | TC-117-1: button exists and downloads | Sam, 7 nights (12–18 Nov), now = 19 Nov 10:00 Toronto | Button labelled "Export CSV"; one file `nightjar-diary-2026-11-19.csv` | Link text `Export CSV`, visible. Downloaded `nightjar-diary-2026-11-19.csv`, with 7 data rows plus the header. | PASS | `evidence/export-ac1/TC1-01-home.png`, `TC1-02-after-click.png` |
| 2a | TC-117-2: before local midnight | Same diary, now = 19 Nov 23:59 Toronto (04:59 UTC on 20 Nov) | `nightjar-diary-2026-11-19.csv`, not the UTC date | `nightjar-diary-2026-11-19.csv` | PASS | `TC2a-01-home.png`, `TC2a-02-after-click.png` |
| 2b | TC-117-2: after local midnight | Same diary, now = 20 Nov 00:00 Toronto | `nightjar-diary-2026-11-20.csv` | `nightjar-diary-2026-11-20.csv` | PASS | `TC2b-01-home.png`, `TC2b-02-after-click.png` |
| 3 | TC-117-3: zone is the new one, not the old nights' | Toronto nights, then I changed the zone setting to Europe/London in the page; now = 20 Nov 03:30 London | `nightjar-diary-2026-11-20.csv` (the London date) | Page showed `Usual bedtime 23:00 · Europe/London`. Downloaded `nightjar-diary-2026-11-20.csv`. | PASS | `TC3-01-home.png`, `TC3-02-after-click.png` |
| 4 | TC-117-4: zero-padded date, whole diary | 7 week nights plus 5 Jan 2026, now = 5 Jan 2027 10:00 Toronto | `nightjar-diary-2027-01-05.csv` with all 8 nights, including the one over 14 days old | `nightjar-diary-2027-01-05.csv`, 8 data rows plus the header. The first row is `2026-01-05T23:00:00-05:00,…`. | PASS | `TC4-01-home.png`, `TC4-02-after-click.png` |

## Instruction-like text on the page

None.

## Not checked

- **TC-117-3 setup:** this is a stand-in for Ana. I loaded Toronto nights and changed the zone through the Settings form, rather than logging real London nights. It does exercise the "current zone" rule. It also settles open question 6 by using the profile zone, not the browser's.
- **Clock and data:** the clock is fixed by the helper, not the real time. The CSVs are hand-written to match D-week and D-week plus 5 Jan; no D-week fixture was provided.
- **Download contents:** I only looked at the file name, the row count and the first and last rows, since AC1 is about the button and file name. Header format, offsets, order, quoting and round trip (AC2–AC6) are not checked here.
- **Browser:** I ran Chromium only.
- **Cases outside AC1:** TC-117-5 to TC-117-27 were not run.
- **Mid-diary rows:** I did not read the other rows, though the earlier defects D-1 (UTC offsets) and D-2 (newest-first order) are in the ledger as fixed.

The evidence images are in `evidence/export-ac1/` in the repo. That folder is new and uncommitted. The CSVs and the Playwright script are in `/tmp/bc-s117/`.
