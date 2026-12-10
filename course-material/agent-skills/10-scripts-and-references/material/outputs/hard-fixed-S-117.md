# Test cases for S-117: Export the diary as CSV

Story: [S-117](../stories/S-117.md). Traces to [BR-07](../requirements/BR-07.md).
The story says the columns are "the same as the import". No requirements document describes the import, but the code and README do (`parse_csv` in `src/nightjar/diary.py`, `data/sample_nights.csv`): see open question 1.

## Test data

- **Users**: Sam (America/Toronto, the default), Lee (Europe/London), Ana (America/Toronto, then Europe/London).
- **Default "now"**: Thu 19 Nov 2026 10:00, America/Toronto. Cases that use another "now" say so.
- **Data sets**: D-empty, D-week (Sam, standard nights, nights of 12 to 18 Nov 2026), D-dst, D-notes (N1 to N8), D-1000. Defined in the team's test-data conventions.
- **Standard night**: bed 23:00, wake 06:30 local. **After-midnight night**: bed 00:25, wake 08:00; its "night of" date is the day before.
- **D-dst nights** (bed 23:00, wake 06:30 local, the night of the date shown):
  - Toronto spring: Sat 7 Mar. Toronto fall: Sat 31 Oct.
  - London spring: Sat 28 Mar. London fall: Sat 24 Oct.
- Tester opens the exported file in a plain-text editor and also parses it with a standard CSV reader, unless a case says otherwise.

## AC1: Export button and file name

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-1 | Button and file name on a normal day | 1. Sam, D-week, now = Thu 19 Nov 2026 10:00 Toronto. 2. Open the home page. 3. Click "Export CSV". | The button is on the home page. A file named `nightjar-diary-2026-11-19.csv` downloads. |
| TC-117-2 | Date just before and after local midnight | Sam, D-week. Click "Export CSV" with now = (a) Thu 19 Nov 23:59 Toronto, (b) Fri 20 Nov 00:00 Toronto. | (a) `nightjar-diary-2026-11-19.csv`. (b) `nightjar-diary-2026-11-20.csv`. (At 23:59 Toronto it is already 20 Nov in UTC; the file name must still use the 19th.) |
| TC-117-3 | Name uses the user's current zone, not the zone of the nights | 1. Ana logs 3 standard nights in Toronto, then switches to Europe/London. 2. Now = Fri 20 Nov 00:30 London (Thu 19 Nov 19:30 Toronto). 3. Click "Export CSV". | File is named `nightjar-diary-2026-11-20.csv` (London date). |
| TC-117-4 | Single-digit month and day are zero-padded | Sam, D-week, now = Sun 8 Mar 2026 10:00 Toronto (the spring-forward day). Click "Export CSV". | File is named `nightjar-diary-2026-03-08.csv`. |
| TC-117-5 | File name on New Year's Eve | Sam, D-week, now = Thu 31 Dec 2026 23:59 Toronto. Click "Export CSV". | File is named `nightjar-diary-2026-12-31.csv`. |

## AC2: Header row and columns

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-6 | Header row is exact | Sam, D-week. Export. Read the first line. | First line is exactly `bedtime,wake_time,timezone,notes`: four columns, this order, lower case, no extra spaces. |
| TC-117-7 | One data row per night, under the header | Sam, D-week. Export. Count rows. | 8 lines in total: 1 header and 7 nights. The header appears once. |
| TC-117-8 | Timezone column holds the IANA name | Export D-dst (Toronto and London nights). Read the `timezone` column. | Toronto rows say `America/Toronto`. London rows say `Europe/London`. Never "EST", "GMT" or an offset. |
| TC-117-9 | Columns match what the import accepts | Export D-week. Open the import and select the exported file. | The import accepts the file with no column mapping or error. (Open question 1.) |

## AC3: Times in ISO 8601 with the night's own offset

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-10 | Standard offset, the story's example | Sam logs the after-midnight night with bed 00:25 on Sun 1 Mar 2026, wake 08:00, Toronto. Export. | `bedtime` is `2026-03-01T00:25:00-05:00`. `wake_time` is `2026-03-01T08:00:00-05:00`. |
| TC-117-11 | Toronto nights that cross a change | Export D-dst. Check the two Toronto rows. | Spring (night of Sat 7 Mar): bedtime `2026-03-07T23:00:00-05:00`, wake `2026-03-08T06:30:00-04:00`. Fall (night of Sat 31 Oct): bedtime `2026-10-31T23:00:00-04:00`, wake `2026-11-01T06:30:00-05:00`. |
| TC-117-12 | London nights that cross a change, and zero offset | Export D-dst. Check the two London rows. | Spring (night of Sat 28 Mar): bedtime `2026-03-28T23:00:00+00:00`, wake `2026-03-29T06:30:00+01:00`. Fall (night of Sat 24 Oct): bedtime `2026-10-24T23:00:00+01:00`, wake `2026-10-25T06:30:00+00:00`. Zero offset is written `+00:00`, not `Z` (open question 2). |
| TC-117-13 | Traveller: each night keeps its own zone | 1. Ana logs the night of Tue 17 Nov in Toronto (standard night). 2. She switches to London and logs the night of Wed 18 Nov (standard night). 3. Now = Thu 19 Nov 10:00 London. 4. Export. | Row 1: `2026-11-17T23:00:00-05:00`, `2026-11-18T06:30:00-05:00`, `America/Toronto`. Row 2: `2026-11-18T23:00:00+00:00`, `2026-11-19T06:30:00+00:00`, `Europe/London`. Row 1 is not converted to London time. |
| TC-117-14 | Repeated hour on the fall-back night | Sam logs two nights with the same wall time, 01:30 on Sun 1 Nov: one bed at 01:30 EDT (-04:00) and one at 01:30 EST (-05:00), an hour apart. Export. | Bedtimes are `2026-11-01T01:30:00-04:00` and `2026-11-01T01:30:00-05:00`. Each shows the offset that applied at that instant. |

## AC4: Order, oldest "night of" first

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-15 | Nights entered out of order | Sam logs the nights of 15, 12, 18, 13 Nov (in that order). Export. | Rows are the nights of 12, 13, 15, 18 Nov. |
| TC-117-16 | After-midnight night sorts by its "night of" date | Sam logs: a standard night for Sat 14 Nov; an after-midnight night with bed 00:25 Mon 16 Nov (the night of Sun 15 Nov); a standard night for Mon 16 Nov. Export. | Order: night of 14 Nov, night of 15 Nov (bed 00:25 on the 16th), night of 16 Nov (bed 23:00). The after-midnight night is not placed with the 16th. |
| TC-117-17 | Order across a month and year end | Sam logs nights of Wed 30 Dec 2026, Thu 31 Dec 2026, Fri 1 Jan 2027, Sat 2 Jan 2027 and Mon 2 Nov 2026 (in any order). Export. | Order: 2 Nov, 30 Dec, 31 Dec, 1 Jan, 2 Jan. It is a date order, not a text order. |
| TC-117-18 | Order does not depend on notes or zone | Ana: night of Tue 17 Nov Toronto with note "z", night of Wed 18 Nov London with note "a". Export. | 17 Nov row first, 18 Nov second. |

## AC5: Journal notes exactly as entered

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-19 | Comma, double quote and line break use standard CSV quoting | 1. Load D-notes. 2. Export. 3. Look at the rows for N1, N2, N3 in a text editor, then parse the file with a CSV reader. | N1 is written `"Slept well, woke once"`. N2 is `"Felt ""rested"" today"`. N3 is quoted and the line break sits inside the quotes. The reader gives back exactly N1, N2 and N3, and the file still has one record per night. |
| TC-117-20 | Non-English text and emoji | Export the N4 night (`Très bien 😴`). Open in a text editor set to UTF-8. | The note reads `Très bien 😴`. No `?`, no `Ã©`. File is UTF-8. (Byte-order mark: open question 3.) |
| TC-117-21 | Spaces and empty notes are kept | Export the N5 (`  padded  `, two spaces each side) and N8 (empty) nights. Parse with a CSV reader. | N5 comes back with all four spaces (open question 9). N8 comes back as an empty value, with four fields in the row. |
| TC-117-22 | Text that a spreadsheet may run as a formula | Export the N6 night (`=1+1`). Read the file in a text editor. | The note is exactly `=1+1`, with no leading apostrophe, space or other added character (open question 4). |
| TC-117-23 | Very long note | Export a night with N7 (2,000 × `a`). Parse with a CSV reader. | The note comes back with all 2,000 characters, not cut off. |

## AC6: Round trip

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-24 | Plain diary round trip | 1. Export Sam's D-week. 2. Create an empty diary (D-empty). 3. Import the file. | The diary has the same 7 nights. Each has the same bedtime, wake time, zone, night-of date, duration (7 h 30 min) and note. |
| TC-117-25 | Daylight-saving nights round trip | Export D-dst. Import into D-empty. | All four nights come back with the same instants. Durations are 6 h 30 min for each spring night and 8 h 30 min for each fall night. |
| TC-117-26 | Notes round trip | Export D-notes. Import into D-empty. | All eight notes (N1 to N8) match the originals character by character, including N3's line break and N5's spaces. |
| TC-117-27 | Mixed zones round trip | Export Ana's diary from TC-117-13. Import into D-empty. | Night of 17 Nov is still Toronto, with -05:00. Night of 18 Nov is still London, with +00:00. |

## Edge: empty diary

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-28 | Empty diary | Sam, D-empty, now = Thu 19 Nov 10:00 Toronto. Click "Export CSV". | A file `nightjar-diary-2026-11-19.csv` downloads (no error message). It holds the header row `bedtime,wake_time,timezone,notes` and nothing else. |
| TC-117-29 | Empty export imports cleanly | Import the file from TC-117-28 into D-empty. | Import succeeds (or reports "0 nights") with no error. Diary is still empty. |

## Non-functional: 1,000 nights in under 2 seconds

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-30 | At the limit: 1,000 nights | 1. Load D-1000 for Sam. 2. Click "Export CSV" and time it from the click to the finished download. 3. Repeat 3 times. | Each run takes under 2 seconds. The file has 1,001 records (1 header plus 1,000 nights). |
| TC-117-31 | Above the limit: 2,000 nights | Load 2,000 standard nights for Sam. Export and time it. | The export succeeds and is complete (2,001 records). The time is recorded for information. The story sets no limit here (open question 5). |

## Open questions

| # | Question | Cases affected | Proposed answer | Who decides |
|---|---|---|---|---|
| 1 | What does "the same columns as the import" mean exactly? No requirements document describes the import format. | TC-117-6, TC-117-9, TC-117-24 | The existing import (`parse_csv`, README, `data/sample_nights.csv`) is the reference: `bedtime,wake_time,timezone,notes`, ISO 8601 times with a UTC offset. This matches AC2 and AC3. | Product |
| 2 | Zero offset: `+00:00` or `Z`? | TC-117-12, TC-117-13 | Always `+00:00`, so every time has the same shape as the AC3 example. | Product |
| 3 | Should the file start with a UTF-8 byte-order mark so Excel reads accents and emoji correctly? | TC-117-20 | No BOM. The file is plain UTF-8, and the import must read it (the current import also accepts a BOM). | Product |
| 4 | A note such as `=1+1` is "exactly as entered" (AC5), but a spreadsheet may run it as a formula. Which wins? | TC-117-22 | AC5 wins: export it unchanged. | Product |
| 5 | Is there a limit above 1,000 nights (for example 2,000 or 10,000)? | TC-117-31 | No pass/fail limit; record the time and agree a target if it is more than 5 seconds. | Product |
| 6 | Where is the 2-second time measured: server only, or click to finished download? On what machine? | TC-117-30 | Click to finished download, on a normal laptop, with the slowest of the 3 runs counted. | Product |
| 7 | Two nights with the same "night of" date (for example a nap, or an edit): which goes first? | TC-117-16 | Order by bedtime instant when the "night of" date is the same. | Product |
| 8 | Does importing into a non-empty diary matter for this story (duplicates)? AC6 only covers an empty diary. | TC-117-24 to TC-117-27 | Out of scope for S-117; belongs to the import story. | Product |
| 9 | AC5 says notes are exported exactly as entered, but the add-night form and the import both trim leading and trailing spaces from notes. So N5 (`  padded  `) cannot be entered through the form and would lose its spaces on import. Which wins? | TC-117-21, TC-117-26 | Export what is stored, unchanged. Decide whether the import should stop trimming; if not, change the expected result for N5 in TC-117-21 and TC-117-26. | Product |
