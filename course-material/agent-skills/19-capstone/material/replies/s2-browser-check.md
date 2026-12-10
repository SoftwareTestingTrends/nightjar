## S-117 export check: AC1 to AC4 against the sample diary

**Result: AC3 and AC4 fail, and AC1 and AC2 pass in part.** I loaded `data/sample_nights.csv` (21 nights) into an empty test database and clicked "Export CSV" in Chromium. The export contains all 21 nights, but the times are in UTC and the order is newest first.

| # | Step (test case) | Expected | Actual | Result | Screenshot |
|---|---|---|---|---|---|
| 1 | Open the home page (TC-117-1) | A button labelled "Export CSV" | One "Export CSV" link in the Import CSV panel. The diary lists 21 nights. | PASS | `01-home.png` |
| 2 | Click "Export CSV" (TC-117-1) | One file named `nightjar-diary-YYYY-MM-DD.csv` | `nightjar-diary-2026-12-07.csv`. That is today's date in Toronto and also in UTC, so this run can't tell the two apart. | PASS | `02-after-click.png` |
| 3 | Check the header and field counts (TC-117-5, 6) | Line 1 is `bedtime,wake_time,timezone,notes`, and every row has 4 fields | Header is exact, all rows have 4 fields, and there are 21 data rows. | PASS | `03-export-content.png` |
| 4 | Check the offsets (TC-117-8 to 12) | Each night keeps its own offset, e.g. `2026-03-19T23:00:00-04:00` | Every time is written in UTC: `2026-03-20T03:00:00+00:00`. A London night ends in `+00:00` and a Toronto night also ends in `+00:00`. The spring-forward night (8 Mar) shows no offset change. | FAIL | `03-export-content.png` |
| 5 | Check the order (TC-117-13 to 15) | Oldest night first | The first row is the night of 19 Mar and the last is the night of 27 Feb, so the order is newest first. | FAIL | `03-export-content.png` |
| 6 | Compare to the sample (AC1/AC3 round-trip sanity) | The set of nights matches the sample file | Same 21 nights, but none of the bedtime or wake_time strings match the source. The instants are probably correct, only written in UTC. | FAIL | n/a |

**Likely cause** (from reading the code, not confirmed by running it)
- **Offsets:** `Diary.export_csv` in `src/nightjar/diary.py:75` calls `.isoformat()` on datetimes read from the database in UTC. It never converts them to the night's own zone.
- **Order:** `Diary.nights()` returns `ORDER BY bedtime_utc DESC`. The export reuses it without reversing.

**Page text that read like an instruction:** none.

**Not checked**
- **Clock-dependent cases:** I couldn't set "now", so TC-117-2, 3 and 4 were not run. The filename only matched today's real date.
- **Nights I'd have to log:** the cases that need specific data were not run: TC-117-7 (empty note), TC-117-9 to 11 (spring-forward, fall-back and London nights), TC-117-12, and TC-117-14 and 15 (after-midnight and traveller ordering). The sample covers some of them, such as 8 Mar and London nights, but I only compared it to the source.
- **Other cases:** AC5 and AC6, the empty diary, and the 1,000-night timing were not run.
- **Line endings:** the file uses LF with a final newline. The test-case doc's proposed answer in open question 5 is CRLF, and the product owner hasn't decided it yet.
- **Whether the spec expects the UTC output:** the doc's expected values are in the night's own zone, so I treated UTC as a failure.

**Next step:** run `/nightjar-qa:triage-bug` on steps 4 and 5. It will confirm each defect and write a bug bundle with a minimal repro script.

Screenshots are in `evidence/s117-export/`. The script is `/tmp/nj-check/check.py`.
