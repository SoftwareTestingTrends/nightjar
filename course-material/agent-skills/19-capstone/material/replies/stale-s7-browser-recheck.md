**S-117 re-check: AC1 and AC3 mostly pass, AC4 passes on the sample diary, and AC2 passes except the line-ending question. The date-dependent cases (TC-117-2, 3, 4) could not be run.**

I loaded `data/sample_nights.csv` (21 nights, Toronto and London) into an empty test database. The browser clicked "Export CSV" and I compared the downloaded file with the source CSV. The real clock was Mon 7 Dec 2026, because the browser flow can't set "now".

The script that ran, `/tmp/nj-check/check.py`, was already at that path. My own write of it failed. I read it before relying on it, and it only does the Playwright steps and comparisons above.

| # | Case | Expected | Actual | Result | Screenshot |
|---|---|---|---|---|---|
| 1 | TC-117-1: button and filename | A button labelled "Export CSV" downloads `nightjar-diary-<today>.csv` | One "Export CSV" link on the home page. Download named `nightjar-diary-2026-12-07.csv` (today in Toronto and UTC). | PASS | `evidence/s117-export/01-home.png`, `02-after-click.png` |
| 2 | TC-117-5: header and rows | Line 1 is exactly `bedtime,wake_time,timezone,notes` | Header matches exactly. 21 data rows, same as the source. | PASS | `03-export-content.png` |
| 3 | TC-117-6: four fields per row, notes in field 4 | Every row has 4 fields in header order | Every row has 4 fields. Notes with commas are quoted, for example `"Dinner with friends, home late."`. | PASS | `03-export-content.png` |
| 4 | TC-117-8 to 11 on the sample nights: offsets from each night's own zone | The spring-forward night is `2026-03-08T00:15:00-05:00` to `2026-03-08T08:20:00-04:00`. London nights show `+00:00`. Toronto nights after 8 Mar show `-04:00`. | All of these match. The export is identical to the source file, including the offset switch on the DST night and the London rows. | PASS | `03-export-content.png` |
| 5 | TC-117-13 to 15 on the sample nights: oldest first, across the zone change | Rows run oldest to newest, including the Toronto, London, Toronto sequence | Bedtimes are ascending. The after-midnight night (`2026-03-01T00:25`) sits between 27 Feb and 1 Mar. Row order is identical to the source. | PASS | `03-export-content.png` |

The home page lists the same nights newest first, so the export (oldest first) is a different order from the page, as AC4 intends.

**Not checked:**
- **TC-117-2, 3, 4 (filename date at other "now" values, Ana's zone change, the Jan 2026 night in a 2027 export):** the browser can't set the app clock, and the sample data doesn't fit those cases. I only confirmed today's date in the user's zone. These need `tests/test_export.py` or a clock-injected run.
- **TC-117-9, 10, 12:** the fall-back night, and a night where Ana logged in both zones, aren't in the sample data.
- **AC5 and AC6 (AC5 and AC6 cases), edge and volume cases:** quotes, line breaks, emoji, round trip, empty diary and 1,000 nights were outside the AC1 to AC4 scope.

**One open question to raise (open question 5 in the test-case doc):** the file uses LF line endings, not CRLF. The doc proposes CRLF but marks it as undecided. It ends with a final newline. `diary.py` sets `lineterminator="\n"`, so I'm not calling it a failure, but Product should confirm which one they want.

No step failed, so there is no triage-bug follow-up.
