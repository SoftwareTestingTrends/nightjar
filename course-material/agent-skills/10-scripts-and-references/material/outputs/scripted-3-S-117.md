# Test cases for S-117: Export the diary as CSV

Story: [S-117](../stories/S-117.md), traces to [BR-07](../requirements/BR-07.md).
Test data follows the team conventions (users, clock, DST dates, D-sets, notes N1 to N8).

## Test data

- **Default "now":** Thu 19 Nov 2026 10:00, America/Toronto. Cases that use another "now" say so.
- **Users:** Sam (America/Toronto, default), Lee (Europe/London), Ana (America/Toronto, then Europe/London).
- **Data sets:** D-empty, D-week (Sam, nights of 12 to 18 Nov 2026), D-dst, D-notes (N1 to N8), D-1000.
- **Standard night:** bed 23:00, wake 06:30 local. **After-midnight night:** bed 00:25, wake 08:00; its "night of" date is the day before.
- **Reading the file:** unless a case says otherwise, "the file" means the downloaded CSV opened in a plain text editor, and "parsed" means read by a standard CSV parser.

## AC1: Button and file name

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-1 | Button exists and downloads with today's date | 1. Sam has D-week. 2. Now = Thu 19 Nov 2026 10:00 Toronto. 3. Open the home page, click "Export CSV". | A file named `nightjar-diary-2026-11-19.csv` downloads. |
| TC-117-2 | Date follows local midnight, not UTC | 1. Sam has D-week. 2. Open the home page and click "Export CSV" at each "now": Thu 19 Nov 23:59 Toronto (04:59 UTC on 20 Nov), then Fri 20 Nov 00:00 Toronto. | 23:59 gives `nightjar-diary-2026-11-19.csv`; 00:00 gives `nightjar-diary-2026-11-20.csv`. |
| TC-117-3 | Page left open across midnight | 1. Sam has D-week. 2. Open the home page at Thu 19 Nov 23:59 Toronto. 3. Wait until Fri 20 Nov 00:01. 4. Click "Export CSV". | The file is named `nightjar-diary-2026-11-20.csv` (date at click, see open question 1). |
| TC-117-4 | Uses the user's current zone, not the zone of the nights | 1. Ana has one Toronto night and one London night. 2. Her current zone is Europe/London. 3. Now = Fri 20 Nov 00:30 London (Thu 19 Nov 19:30 Toronto). 4. Click "Export CSV". | The file is named `nightjar-diary-2026-11-20.csv`. |
| TC-117-5 | Single-digit month and day are zero-padded | 1. Sam has D-week. 2. Now = Sun 8 Mar 2026 10:00 Toronto. 3. Click "Export CSV". | The file is named `nightjar-diary-2026-03-08.csv`. |

## AC2: Header and columns

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-6 | Header row is exactly the import header | 1. Sam has D-week. 2. Export. 3. Read the first line of the file. | The first line is `bedtime,wake_time,timezone,notes`, with no extra spaces, quotes or columns. |
| TC-117-7 | Every row has the four columns in order | 1. Sam has D-week. 2. Export and parse the file. | 8 records: 1 header and 7 nights. Every record has 4 fields: bedtime, wake_time, timezone, notes, in that order. The header is not repeated. |
| TC-117-8 | The import accepts the header unchanged | 1. Export D-week. 2. Without editing, import the file into D-empty. | The import accepts the file with no header or column errors. |

## AC3: Times and UTC offsets

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-9 | The story's own example | 1. Sam logs an after-midnight night: bed 00:25 on Sun 1 Mar 2026, wake 08:00 (night of Sat 28 Feb). 2. Export. | The row's bedtime is `2026-03-01T00:25:00-05:00`; wake time is `2026-03-01T08:00:00-05:00`; timezone is America/Toronto. |
| TC-117-10 | Offset changes inside a night at each DST change | 1. Use D-dst. 2. Export. 3. Check bedtime and wake time of each night: Toronto night of Sat 7 Mar (bed 23:00, wake 06:30 Sun 8 Mar); Toronto night of Sat 31 Oct (same times, wake Sun 1 Nov); London night of Sat 28 Mar (wake Sun 29 Mar); London night of Sat 24 Oct (wake Sun 25 Oct). | Toronto 7 Mar: bed `-05:00`, wake `-04:00`. Toronto 31 Oct: bed `-04:00`, wake `-05:00`. London 28 Mar: bed `+00:00`, wake `+01:00`. London 24 Oct: bed `+01:00`, wake `+00:00`. Local clock times are as entered (23:00 and 06:30). |
| TC-117-11 | Repeated hour on fall-back day | 1. Sam logs two nights on Sun 1 Nov 2026 Toronto, each with bed 01:30: one at the first 01:30 (EDT) and one at the second 01:30 (EST). 2. Export. | The first bedtime ends `-04:00`; the second ends `-05:00`. The two rows are not written with the same offset. |
| TC-117-12 | Each night keeps its own zone | 1. Ana logs a standard night on Mon 16 Nov in Toronto. 2. She switches to Europe/London. 3. She logs a standard night on Wed 18 Nov. 4. Export. | The 16 Nov row has timezone America/Toronto and `-05:00`. The 18 Nov row has timezone Europe/London and `+00:00`. Neither uses the current zone's offset for the other. |
| TC-117-13 | Zero offset format | 1. Lee logs a standard night for Wed 18 Nov 2026 in Europe/London. 2. Export. | Bedtime is `2026-11-18T23:00:00+00:00` and wake time is `2026-11-19T06:30:00+00:00` (see open question 2). |

## AC4: Order

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-14 | Nights entered out of order | 1. Sam enters the D-week nights in this order: 15, 12, 18, 13, 17, 14, 16 Nov. 2. Export. | Rows run night of 12, 13, 14, 15, 16, 17, 18 Nov, oldest first. |
| TC-117-15 | After-midnight nights sit under the night before | 1. Sam logs four nights: night of 13 Nov (standard); night of 14 Nov (bed 00:25 on Sun 15 Nov, wake 08:00); night of 15 Nov (standard); night of 16 Nov (bed 00:25 on Tue 17 Nov, wake 08:00). 2. Enter them in reverse order. 3. Export. | Rows are the nights of 13, 14, 15, 16 Nov in that order. The 14 Nov row has a bedtime on 15 Nov; it is not ordered as if it were the night of 15 Nov. |
| TC-117-16 | Order across a zone change | 1. Ana has a Toronto night of Mon 16 Nov and a London night of Wed 18 Nov (as TC-117-12). 2. Enter the London night first. 3. Export. | The 16 Nov row comes before the 18 Nov row. Order is by night, not by zone name or entry order. |
| TC-117-17 | Order across a month and year boundary | 1. Sam logs standard nights for 30 Nov 2025, 31 Dec 2025, 1 Jan 2026, 9 Jan 2026 and 10 Jan 2026. 2. Enter them in reverse. 3. Export. | Rows run 30 Nov 2025, 31 Dec 2025, 1 Jan 2026, 9 Jan 2026, 10 Jan 2026. |

## AC5: Journal notes

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-18 | Comma, quotes and line break use standard CSV quoting | 1. Sam has three nights with notes N1 (`Slept well, woke once`), N2 (`Felt "rested" today`), N3 (`Late dinner` + line break + `then reading`). 2. Export. 3. Read the raw file, then parse it. | Raw file: N1 is wrapped in double quotes; N2 is wrapped in quotes with inner quotes doubled (`"Felt ""rested"" today"`); N3 is wrapped in quotes and the line break stays inside them. Parsed: each note equals the original exactly, and each night is still one record. |
| TC-117-19 | Non-English text and emoji | 1. Sam has a night with note N4 (`Très bien 😴`). 2. Export. 3. Parse the file as UTF-8. | The note is `Très bien 😴`, with no garbled characters or `?` (see open question 3 for the encoding). |
| TC-117-20 | Spaces and empty notes are kept | 1. Sam has two nights, one with N5 (two spaces, `padded`, two spaces) and one with N8 (empty). 2. Export and parse. | N5 still has two spaces on each side. N8 parses as an empty note and the row still has 4 fields. |
| TC-117-21 | Formula-like note is not altered | 1. Sam has a night with note N6 (`=1+1`). 2. Export and parse. | The note is exactly `=1+1`. No leading apostrophe, space or other character is added (see open question 4). |
| TC-117-22 | Very long note | 1. Sam has a night with note N7 (2,000 × `a`). 2. Export and parse. | The note has 2,000 characters, not shortened. |

## AC6: Round trip

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-23 | Plain round trip | 1. Export Sam's D-week. 2. Create an empty diary (D-empty). 3. Import the file. | The diary has 7 nights. Each one's bedtime, wake time, timezone and note match the original, and each is the same night of. |
| TC-117-24 | Tricky notes survive the round trip | 1. Export a diary holding D-notes (N1 to N8). 2. Import into D-empty. | 8 nights. Each note equals the original N1 to N8 exactly. |
| TC-117-25 | DST and mixed zones survive the round trip | 1. Export D-dst plus Ana's two nights from TC-117-12. 2. Import into D-empty. | Same nights, same timezones. Durations are unchanged (for example, Toronto night of 7 Mar is 6 h 30 min and Toronto night of 31 Oct is 8 h 30 min). The repeated-hour nights of TC-117-11 keep their separate offsets. |
| TC-117-26 | Re-export gives the same data | 1. Do TC-117-23. 2. Export the imported diary. 3. Compare with the first file, ignoring the file name. | The two files have identical content. |

## Edge: Empty diary

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-27 | Empty diary | 1. Sam has D-empty. 2. Click "Export CSV". | A file `nightjar-diary-2026-11-19.csv` downloads. It contains only `bedtime,wake_time,timezone,notes`, with no other rows. |
| TC-117-28 | Header-only file imports | 1. Take the file from TC-117-27. 2. Import it into D-empty. | The import finishes without an error and the diary still has 0 nights. |

## Non-functional: 1,000 nights in under 2 seconds

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-29 | Time with 1,000 nights | 1. Sam has D-1000 (1,000 nights, notes from D-notes repeated, including N7). 2. Start a timer when "Export CSV" is clicked, stop it when the file has finished downloading. 3. Repeat 3 times. | Every run takes under 2.0 seconds (see open question 5 for where this is measured). |
| TC-117-30 | Content is complete at 1,000 nights | 1. Export D-1000. 2. Parse the file. | 1,001 records (header and 1,000 nights), in night-of order, with every note matching the original. |

## Open questions

| # | Question | Cases affected | Proposed answer | Who decides |
|---|---|---|---|---|
| 1 | Is the file name date taken when the user clicks or when the page loaded? | TC-117-3 | At click. | Product |
| 2 | Does a zero offset appear as `+00:00` or `Z`? | TC-117-10, TC-117-12, TC-117-13 | `+00:00`, so every row has the same shape. | Product |
| 3 | What file encoding, and is there a byte-order mark (needed for some spreadsheets to show accents)? | TC-117-19 | UTF-8, no byte-order mark. | Product |
| 4 | Notes starting with `=`, `+`, `-` or `@` can run as formulas when the file is opened in a spreadsheet. AC5 says export exactly as entered. Keep it exact? | TC-117-21, TC-117-24 | Keep exact, as AC5 says, and record the spreadsheet risk as accepted. | Product |
| 5 | Where is the 2-second limit measured: server response, or click to finished download? On what machine? | TC-117-29 | Click to finished download, on the team's standard test machine, running the app locally. | Product |
| 6 | What does the timezone column hold? The story says "same as the import" but the import is not linked. | TC-117-7, TC-117-8, TC-117-23 | The IANA name, for example `America/Toronto`. | Product |
