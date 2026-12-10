# Test cases for S-117: Export the diary as CSV

Story: [S-117](../stories/S-117.md), traces to [BR-07](../requirements/BR-07.md).
These cases are for review with Product before development. Expected results come only from the story; where the story is silent there is an open question at the end.

## Test data

Conventions from the team's test-data guide (users, clock, DST dates, named data sets, notes N1 to N8).

- **Default "now":** Thu 19 Nov 2026 10:00, America/Toronto. Cases that use another "now" say so.
- **Sam:** America/Toronto (default user). **Lee:** Europe/London. **Ana:** America/Toronto, then Europe/London.
- **Data sets:** D-empty, D-week (Sam, nights of 12 to 18 Nov), D-dst, D-notes, D-1000.
- **Standard night:** bed 23:00, wake 06:30 local. **After-midnight night:** bed 00:25, wake 08:00; its "night of" is the day before.
- **DST 2026:** Toronto spring forward Sun 8 Mar, fall back Sun 1 Nov. London spring forward Sun 29 Mar, fall back Sun 25 Oct.
- **How to check a file:** open it with a CSV parser (not only by eye) and compare the parsed values with the expected ones. Offsets are checked in the text of the file.

## AC1: Export button and file name

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-1 | Button downloads a correctly named file | 1. Sam, D-week, now = default. 2. Open the home page. 3. Click "Export CSV". | The button is on the home page. One click downloads `nightjar-diary-2026-11-19.csv`. No extra page or dialog is needed. |
| TC-117-2 | File date is Sam's local date, not the UTC date, around midnight | Sam, D-week. Click "Export CSV" with now = (a) Thu 19 Nov 21:00 Toronto (02:00 UTC on 20 Nov), (b) Thu 19 Nov 23:59 Toronto, (c) Fri 20 Nov 00:00 Toronto. | (a) `nightjar-diary-2026-11-19.csv`. (b) `nightjar-diary-2026-11-19.csv`. (c) `nightjar-diary-2026-11-20.csv`. |
| TC-117-3 | Traveller uses the current zone, not the zone of past nights | Ana has Toronto nights and has switched to Europe/London. Now = Fri 20 Nov 00:30 London (Thu 19 Nov 19:30 Toronto). Click "Export CSV". | `nightjar-diary-2026-11-20.csv` (London date). |
| TC-117-4 | Export on a daylight-saving change day | Sam, D-week. Now = Sun 1 Nov 2026 at (a) 01:30 EDT (first pass), (b) 01:30 EST (second pass, after the clocks went back), (c) Sun 8 Mar 2026 03:30 EDT. Click "Export CSV". | (a) and (b) `nightjar-diary-2026-11-01.csv`. (c) `nightjar-diary-2026-03-08.csv`. |

## AC2: Header row and columns

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-5 | Header is first and exact | Sam, D-week. Export. Open the file. | Line 1 is exactly `bedtime,wake_time,timezone,notes`. The file has 8 records: 1 header and 7 nights. The header appears once only. |
| TC-117-6 | Each value is in its own column | Sam, D-week with the note N1 on the night of Sun 15 Nov. Export. Parse that row. | `bedtime` = `2026-11-15T23:00:00-05:00`, `wake_time` = `2026-11-16T06:30:00-05:00`, `timezone` = Sam's zone (see open question 1), `notes` = `Slept well, woke once`. The row has exactly 4 fields. |
| TC-117-7 | Header matches the import | Export from D-week. Compare line 1 with the column names the importer expects (import template or documentation). | Same names, same spelling, same order. |

## AC3: Times in ISO 8601 with the night's own offset

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-8 | Toronto winter and summer offsets | Sam's nights: (a) standard night of Sat 28 Feb, (b) after-midnight night of Sat 28 Feb (bed 00:25 on Sun 1 Mar), (c) standard night of Sat 11 Jul. Export. | (a) bed `2026-02-28T23:00:00-05:00`, wake `2026-03-01T06:30:00-05:00`. (b) bed `2026-03-01T00:25:00-05:00`, wake `2026-03-01T08:00:00-05:00`. (c) bed `2026-07-11T23:00:00-04:00`, wake `2026-07-12T06:30:00-04:00`. |
| TC-117-9 | London winter and summer, including the zero offset | Lee's nights: (a) standard night of Sat 28 Feb, (b) standard night of Sat 11 Jul. Export. | (a) bed `2026-02-28T23:00:00+00:00` (see open question 2 for `Z`), wake `2026-03-01T06:30:00+00:00`. (b) bed `2026-07-11T23:00:00+01:00`, wake `2026-07-12T06:30:00+01:00`. |
| TC-117-10 | Night across spring forward: bed and wake have different offsets | (a) Sam, standard night of Sat 7 Mar. (b) Lee, standard night of Sat 28 Mar. Export. | (a) bed `2026-03-07T23:00:00-05:00`, wake `2026-03-08T06:30:00-04:00`. (b) bed `2026-03-28T23:00:00+00:00`, wake `2026-03-29T06:30:00+01:00`. |
| TC-117-11 | Night across fall back, including the repeated hour | (a) Sam, standard night of Sat 31 Oct. (b) Lee, standard night of Sat 24 Oct. (c) In separate runs, Sam with bed Sun 1 Nov at the first 01:30 (EDT) and at the second 01:30 (EST), wake 08:00. Export each. | (a) bed `2026-10-31T23:00:00-04:00`, wake `2026-11-01T06:30:00-05:00`. (b) bed `2026-10-24T23:00:00+01:00`, wake `2026-10-25T06:30:00+00:00`. (c) First: bed `2026-11-01T01:30:00-04:00`. Second: bed `2026-11-01T01:30:00-05:00`. The two files are not the same. |
| TC-117-12 | Traveller: each night keeps its own zone's offset | Ana has standard nights of Mon 16 and Tue 17 Nov in Toronto, then a standard night of Wed 18 Nov in London. Her current zone is London. Export. | Rows 16 and 17: bed `...T23:00:00-05:00`, `timezone` = Toronto. Row 18: bed `2026-11-18T23:00:00+00:00`, wake `2026-11-19T06:30:00+00:00`, `timezone` = London. No Toronto time is shown with a London offset or the other way round. |

## AC4: Order, oldest "night of" first

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-13 | Entered out of order | Sam enters standard nights of 16, 12, 18, 14, 13, 17, 15 Nov in that order. Export. | Rows are the nights of 12, 13, 14, 15, 16, 17, 18 Nov, in that order. |
| TC-117-14 | After-midnight night sits in its "night of" place | Sam enters, in this order: standard night of Sun 15 Nov (bed 15 Nov 23:00), standard night of Fri 13 Nov, after-midnight night of Sat 14 Nov (bed 15 Nov 00:25). Export. | Row order: night of Fri 13, night of Sat 14 (bed `2026-11-15T00:25:00-05:00`), night of Sun 15 (bed `2026-11-15T23:00:00-05:00`). |
| TC-117-15 | Order across a DST change and a zone change | (a) Sam, nights of Fri 30 Oct, Sat 31 Oct, Sun 1 Nov, Mon 2 Nov, entered in reverse. (b) Ana, Toronto night of Sat 14 Nov, London night of Sun 15 Nov, entered London first. Export each. | (a) 30 Oct, 31 Oct, 1 Nov, 2 Nov. (b) Sat 14 Nov (Toronto) then Sun 15 Nov (London). |

## AC5: Journal notes exactly as entered

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-16 | Comma, quotes and line break use standard CSV quoting | Nights with N1 (`Slept well, woke once`), N2 (`Felt "rested" today`), N3 (`Late dinner` + line break + `then reading`). Export. Parse with a CSV parser. | The parser returns each note exactly as entered, in one field, and each row still has 4 fields. In the file N1 is inside quotes, N2 is `"Felt ""rested"" today"`, and N3 is inside quotes with the line break kept inside the quoted field. N3 does not create an extra row. |
| TC-117-17 | Non-English text and emoji | Night with N4 (`Très bien 😴`). Export. Open the file as UTF-8. | The note reads exactly `Très bien 😴`. No `?`, `Ã©` or broken characters. (Encoding and BOM: open question 3.) |
| TC-117-18 | Spaces and empty note | Nights with N5 (`  padded  `, two spaces each side) and N8 (empty). Export. Parse. | N5 keeps both leading and both trailing spaces. N8 is an empty field, and the row still has 4 fields. |
| TC-117-19 | Note that looks like a spreadsheet formula | Night with N6 (`=1+1`). Export. Parse. | The parsed note is exactly `=1+1`, as entered. (Whether to protect spreadsheets from it: open question 4.) |
| TC-117-20 | Very long note | Night with N7 (2,000 × `a`). Export. Parse. | The note has all 2,000 characters, none cut off. |

## AC6: Export then import gives the same nights

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-21 | Round trip, plain week | Export Sam's D-week. Start with an empty diary. Import the file. | 7 nights. Each night has the same night-of date, bedtime, wake time, zone and note as before. |
| TC-117-22 | Round trip, DST nights | Export D-dst (Toronto and London nights across each change). Import into an empty diary. | Same nights. Each bedtime and wake time is the same instant, and the offsets and durations match the original. |
| TC-117-23 | Round trip, tricky notes | Export D-notes (N1 to N8). Import into an empty diary. | All 8 notes are identical to the originals character for character. |
| TC-117-24 | Round trip, traveller | Export Ana's diary from TC-117-12. Import into an empty diary. Her current zone is London. | Toronto nights are still Toronto nights, London nights are still London. Nothing shifted by 5 hours. |
| TC-117-25 | Second export is identical | Export D-week, import into an empty diary, export again. Compare the two files. | The files are identical except possibly the file name date. |

## Edge: empty diary

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-26 | Empty diary | Sam, D-empty. Click "Export CSV". | A file `nightjar-diary-2026-11-19.csv` downloads with the header row `bedtime,wake_time,timezone,notes` and no other rows. No error message. |
| TC-117-27 | Boundary: one night | Sam, one standard night. Export. | Header plus exactly 1 row. |

## Non-functional: 1,000 nights in under 2 seconds

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-28 | At the limit | Sam, D-1000. Click "Export CSV". Time from the click to the file being fully downloaded. Run 3 times. (Where to measure: open question 5.) | Every run takes under 2 seconds. |
| TC-117-29 | The big file is complete and correct | Same file as TC-117-28. Parse it. | 1,001 records (header + 1,000 nights), in order, every row with 4 fields, notes (including N3 and N7) intact. |

## Open questions

| # | Question | Cases affected | Proposed answer | Who decides |
|---|---|---|---|---|
| 1 | What goes in the `timezone` column: IANA name (`America/Toronto`) or an abbreviation or offset? | TC-117-6, TC-117-12, TC-117-24 | IANA name, as the diary stores it. It is needed to re-import correctly. | Product |
| 2 | For a zero offset, write `+00:00` or `Z`? | TC-117-9, TC-117-10, TC-117-11 | `+00:00`, to match the story's `-05:00` style. | Product |
| 3 | File encoding: UTF-8 with or without a byte-order mark? Excel may show `Très` wrongly without one. | TC-117-17 | UTF-8 without BOM, and the importer accepts both. | Product |
| 4 | Should a note such as `=1+1` be exported as entered, or prefixed to stop spreadsheets running it? | TC-117-19, TC-117-23 | Export as entered, as AC5 says and AC6 needs. | Product |
| 5 | Where is the 2-second limit measured: server response time, or click to completed download in the browser? On what machine? | TC-117-28 | Click to completed download, in a browser on the same machine as the app, with D-1000. | Product |
| 6 | Can a night have no wake time yet? If so, what does the row contain? | None yet; add a case once decided | Empty `wake_time` field, and the importer accepts it. | Product |
| 7 | Which line endings does the file use, and does it end with a final line break? | TC-117-5, TC-117-16, TC-117-29 | CRLF per RFC 4180, final line break present. The importer accepts both. | Product |
