The export works for everything I could check in the browser with the sample diary. But the real clock was in use and the sample is already in order, so most of AC1 and AC4 weren't really tested.

I ran it through `with_app.py` with `data/sample_nights.csv` loaded (21 nights, empty throwaway database). Both screenshots are in `evidence/S-117-export/`.

| # | Step | Expected | Actual | Result | Screenshot |
|---|---|---|---|---|---|
| 1 | Open home page | "Export CSV" button visible (TC-117-1) | One link, text `Export CSV`, under Import CSV | PASS | `01-home.png` |
| 2 | Click it | One download named `nightjar-diary-<today in Toronto>.csv` (TC-117-1) | `nightjar-diary-2026-12-07.csv`, which matches today in Toronto | PASS | `02-after-click.png` |
| 3 | Read line 1 | Exactly `bedtime,wake_time,timezone,notes` (TC-117-5) | `bedtime,wake_time,timezone,notes` | PASS | n/a (file check) |
| 4 | Count rows and fields | All nights, 4 fields per row (TC-117-5, 6) | 21 data rows, every row has 4 fields, notes in field 4 | PASS | n/a |
| 5 | Offsets per night's own zone | Each row has its own zone's offset (TC-117-8, 11, 12) | Toronto rows `-05:00`, then `-04:00` after 8 Mar. London rows (12–14 Mar) `+00:00` with `Europe/London`. Toronto rows after the trip are back to `-04:00`. | PASS | n/a |
| 6 | Night across spring forward | Offset changes mid-night (like TC-117-9) | `2026-03-08T00:15:00-05:00` → `2026-03-08T08:20:00-04:00` | PASS | n/a |
| 7 | Order, oldest first | Rows ascending by night (TC-117-13, 14, 15) | Ascending, including the after-midnight 1 Mar 00:25 night and the Toronto→London→Toronto sequence | PASS | n/a |
| 8 | Compare with input | Same content as the loaded file | Export is identical to `sample_nights.csv`, with empty and quoted notes preserved | PASS | n/a |

**Instruction-like text on the page:** none. All the journal notes read as ordinary diary entries.

**What I didn't check**
- **Date cases:** TC-117-2, 3 and 4 need a controlled "now" (23:59 versus 00:00 Toronto, Ana's London zone, a January date). The helper runs the app on the real clock, which was 7 Dec 2026, so I only checked the filename against the real Toronto date. Those cases need a test with an injected `clock`.
- **Sort order:** the sample is already in order, so this only shows the export doesn't scramble it. TC-117-13, 14 and 15 need nights logged newest-first.
- **Partial matches:** TC-117-8, 9, 10 and 11 use different dates from the sample, so I only checked the same behaviour on the sample's dates.
- **Not run:** TC-117-7 (an empty note on its own), TC-117-4's "older than 14 days", and AC5 onward.
- **Line endings:** the file uses LF, not CRLF. Open question 5 in the test cases proposes CRLF and nobody has answered it, so I didn't mark it a failure.

No step failed, so I'm not suggesting triage-bug. If you want the date and ordering cases covered, I can write them as API tests with an injected clock.
