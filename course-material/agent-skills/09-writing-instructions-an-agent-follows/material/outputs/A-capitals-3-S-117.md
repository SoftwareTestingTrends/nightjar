# Test cases for S-117: Export the diary as CSV

Story: [S-117](../stories/S-117.md). Traces to [BR-07](../requirements/BR-07.md) (works for users who travel or live through daylight-saving changes; wellness-only copy per [claims](../claims.md)).

Status: draft for review with Product. Written before development; nothing has been run.

## Test data

**User:** Sam. Home zone `America/Toronto`.

**Daylight saving in 2026:**

| Zone | Clocks change | Offsets |
|---|---|---|
| America/Toronto | Spring forward Sun 8 Mar, 02:00 to 03:00. Fall back Sun 1 Nov, 02:00 to 01:00. | EST `-05:00`, EDT `-04:00` |
| Europe/London | Spring forward Sun 29 Mar, 01:00 to 02:00. Fall back Sun 25 Oct, 02:00 to 01:00. | GMT `+00:00`, BST `+01:00` |

**Standard diary "D5"** (Toronto, all in winter, entered in this order):

| Night of | Bedtime | Wake time | Notes |
|---|---|---|---|
| Thu 26 Feb | 2026-02-26 23:10 | 2026-02-27 07:05 | (empty) |
| Fri 27 Feb | 2026-02-27 23:40 | 2026-02-28 07:30 | `Read, then lights out` |
| Sat 28 Feb | 2026-03-01 00:25 | 2026-03-01 08:00 | `Late film` |
| Sun 1 Mar | 2026-03-01 23:00 | 2026-03-02 06:45 | (empty) |
| Mon 2 Mar | 2026-03-02 22:50 | 2026-03-03 06:50 | (empty) |

**"Now" values** (each case says which one it uses):

| Name | Instant | Sam's current zone |
|---|---|---|
| N1 | Fri 6 Mar 2026, 21:30 | America/Toronto |
| N2 | Sat 7 Mar 2026, 23:30 Toronto (= Sun 8 Mar, 04:30 UTC) | America/Toronto |
| N3 | Sun 8 Mar 2026, 00:30 London (= Sat 7 Mar, 19:30 Toronto) | Europe/London (Sam is travelling) |
| N4 | Thu 31 Dec 2026, 23:59 Toronto (= Fri 1 Jan 2027, 04:59 UTC) | America/Toronto |

## AC1: "Export CSV" button and file name

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-1 | Happy path: button downloads a correctly named file | 1. Load D5. 2. Now = N1. 3. Open the home page. 4. Click "Export CSV". | A file `nightjar-diary-2026-03-06.csv` downloads. The browser saves it as a file; it does not open it as a page. |
| TC-117-2 | Date is the day in the user's zone, not the UTC day (late evening) | 1. Load D5. 2. Now = N2. 3. Click "Export CSV". | File is named `nightjar-diary-2026-03-07.csv`, not `2026-03-08` (the UTC date). |
| TC-117-3 | Date follows the user's *current* zone after travel | 1. Load D5 (Toronto nights). 2. Now = N3, user's current zone set to Europe/London. 3. Click "Export CSV". | File is named `nightjar-diary-2026-03-08.csv` (London date). The same instant in Toronto would give `2026-03-07`. |
| TC-117-4 | Year boundary and zero-padding | 1. Load D5. 2. Now = N4. 3. Click "Export CSV". 4. Repeat with now = Sun 4 Jan 2026, 09:00 Toronto. | First file is `nightjar-diary-2026-12-31.csv`. Second is `nightjar-diary-2026-01-04.csv`. |

## AC2: Header row and columns

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-5 | Header text, order and case | 1. Load D5. 2. Export. 3. Open the file in a plain-text editor. | Line 1 is exactly `bedtime,wake_time,timezone,notes`: four columns, in that order, lower case, no spaces, no quotes. |
| TC-117-6 | Every data row has four fields; header appears once | 1. Load D5. 2. Export. 3. Parse the file with a CSV parser. | 1 header row plus 5 data rows. Each row has 4 fields. The header text is not repeated. |
| TC-117-7 | Header matches what the import expects | 1. Export D5. 2. Compare line 1 with the header the import expects. | Identical. (Needs open question 1: the import format is not written down.) |

## AC3: ISO 8601 times with the offset of the night's own zone

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-8 | Worked example from the story, bedtime after midnight | 1. Load D5. 2. Export. 3. Read the row for the night of Sat 28 Feb. | `bedtime` = `2026-03-01T00:25:00-05:00`, `wake_time` = `2026-03-01T08:00:00-05:00`, `timezone` = `America/Toronto`. |
| TC-117-9 | Spring forward in Toronto: the offset changes *within* one night | 1. Log a Toronto night: bed Sat 7 Mar 23:30, wake Sun 8 Mar 07:00. 2. Export. | `bedtime` = `2026-03-07T23:30:00-05:00`. `wake_time` = `2026-03-08T07:00:00-04:00`. (The night is 6.5 hours, not 7.5.) |
| TC-117-10 | Fall back in Toronto: two bedtimes that both read 01:30 | 1. Log a Toronto night: bed Sun 1 Nov 01:30 EDT (the first 01:30), wake 07:00 EST. 2. Log another: bed 01:30 EST (the second 01:30), wake 07:00 EST. 3. Export. | First bedtime ends `-04:00`, second ends `-05:00`. Both read `T01:30:00`; they are one hour apart and neither is shifted or collapsed. |
| TC-117-11 | London: night across spring forward, and the day after | 1. Log a London night: bed Sun 29 Mar 00:45, wake 07:00. 2. Log a London night with bed Mon 30 Mar 23:30. 3. Export. | Row 1: bed `2026-03-29T00:45:00+00:00`, wake `2026-03-29T07:00:00+01:00`. Row 2: bed ends `+01:00`. No time on 29 Mar reads `T01:xx`. |
| TC-117-12 | A night logged in another zone keeps *its own* offset after the user moves | 1. Log a London night on Tue 3 Mar: bed 23:15, wake 07:00. 2. Log a London summer night: bed Sat 4 Jul 23:15. 3. Set Sam's current zone to Toronto. 4. Export. | March night has `+00:00` offsets, July night `+01:00`; both have `timezone` = `Europe/London`. Neither is converted to a Toronto offset. |

## AC4: "Night of" order, oldest first

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-13 | Sorted oldest first even when entered out of order | 1. Enter D5 in reverse (2 Mar first, 26 Feb last). 2. Export. | Rows run 26 Feb, 27 Feb, 28 Feb, 1 Mar, 2 Mar. |
| TC-117-14 | A bedtime after midnight sits with the *previous* date's night | 1. Load D5. 2. Export. | The row with bed `2026-03-01T00:25:00-05:00` (night of 28 Feb) comes after the 27 Feb row and *before* the row with bed `2026-03-01T23:00:00-05:00` (night of 1 Mar). |
| TC-117-15 | Order across month and year boundaries | 1. Log nights of Sat 31 Jan 2026, Sun 1 Feb 2026, Thu 31 Dec 2026 and Wed 31 Dec 2025, entered in random order. 2. Export. | 31 Dec 2025, 31 Jan, 1 Feb, 31 Dec 2026. Order is by date, not by text. |
| TC-117-16 | Order across zones where "night of" and UTC order disagree | 1. Log a Toronto night of Tue 10 Mar: bed 23:30 EDT (= 03:30 UTC on 11 Mar). 2. Log a Pacific/Auckland day-sleep night of Wed 11 Mar: bed 14:00 NZDT (= 01:00 UTC on 11 Mar). 3. Export. | The 10 Mar row comes first although its UTC instant is later. (Needs open question 3.) |

## AC5: Notes exported exactly as entered

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-17 | Comma and double quote | 1. Log a note `Tea, then "no screens"`. 2. Export. 3. View in a text editor, then parse. | In the text file the field is `"Tea, then ""no screens"""`. The parser returns `Tea, then "no screens"` in one field; the row still has 4 fields. |
| TC-117-18 | Line breaks inside a note | 1. Log a note: `Line one`, `Line two`, a blank line, `Line four`. 2. Export. 3. Parse. | The note is in one quoted field. The parser returns the same 4 lines, including the blank one. One data row for that night, not several. |
| TC-117-19 | Non-English text and emoji | 1. Log notes: `Je me suis couché tard`, `夜更かしした`, `نمت متأخراً`, `😴 Zzz`. 2. Export. 3. Open in a UTF-8 editor. | Text is identical to what was entered, encoded as UTF-8. No `?` or mojibake. (Excel: see open question 4.) |
| TC-117-20 | Whitespace, empty and very long notes | 1. Log notes: `  padded  `; (empty); the two characters `""`; a 5,000-character note. 2. Export. 3. Parse. | Each comes back unchanged: spaces kept, empty stays empty, `""` stays two quote characters, all 5,000 characters present. |
| TC-117-21 | Notes that look like a medical claim or a spreadsheet formula | 1. Log notes `Is this insomnia?` and `=1+1`. 2. Export. | Both are exported unchanged. Export never rewrites or blocks the user's own words. (Needs open question 5 for `=1+1`.) |

## AC6: Round trip: import gives the same nights

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-22 | Standard diary round trip | 1. Load D5. 2. Export. 3. Start with an empty diary. 4. Import the file. 5. Compare. | 5 nights. Each has the same bedtime and wake instants, zone and note as D5, in the same order. |
| TC-117-23 | Round trip with daylight saving and several zones | 1. Load the nights from TC-117-9 to TC-117-12. 2. Export. 3. Import into an empty diary. 4. Compare. | Same instants (in UTC), same IANA zones, same durations (6.5 h for the Toronto spring-forward night). Both 01:30 nights from TC-117-10 are still separate. |
| TC-117-24 | Round trip with the awkward notes | 1. Load the notes from TC-117-17 to TC-117-20. 2. Export. 3. Import into an empty diary. | All notes equal the originals character for character, including line breaks and empty notes. |
| TC-117-25 | Export again after import | 1. Do TC-117-22. 2. Export the imported diary. 3. Compare the two files. | The two files are identical (the file name date may differ). |

## Edge: empty diary

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-26 | Empty diary exports the header only | 1. Use a new user with no nights. 2. Click "Export CSV". | `nightjar-diary-<today>.csv` downloads. It holds `bedtime,wake_time,timezone,notes` and nothing else (no blank data row). No error is shown. |
| TC-117-27 | Minimum data: exactly one night | 1. Log only the night of Fri 27 Feb. 2. Export. 3. Import into an empty diary. | Header plus 1 data row. Import gives that 1 night. |

## Non-functional: 1,000 nights in under 2 seconds

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-28 | At the limit | 1. Load 1,000 nights with a mix of zones, DST nights and multi-line notes. 2. Click "Export CSV" and time from click to completed download. 3. Repeat 5 times. | Each run is under 2 seconds. The file has the header plus 1,000 rows, in order. |
| TC-117-29 | Just above the limit | 1. Load 1,001 nights, then 5,000. 2. Export each. | 1,001 nights: under 2 seconds. 5,000 nights: record the time. Nothing is cut off: every night is in the file. (No target above 1,000; see open question 7.) |

## Open questions

| # | Question | Cases affected | Proposed answer | Who decides |
|---|---|---|---|---|
| 1 | The import format is not written down in the docs. What does it require (quoting, line endings, BOM, accepted offsets, empty notes)? | TC-117-7, TC-117-22 to TC-117-25 | Write a short import spec. Export writes UTF-8, no BOM, `\r\n` line endings (RFC 4180), and import accepts exactly that. | Product |
| 2 | AC1 says "the user's current time zone". Does it come from the browser or from a zone stored on the account? | TC-117-2, TC-117-3 | The zone stored on the user's profile (the one the nudge uses); browser zone as fallback. | Product |
| 3 | AC4 says "night of" order. What if two nights share a "night of" date, or nights are in different zones (TC-117-16)? | TC-117-14, TC-117-16 | Sort by "night of" date in each night's own zone, then by bedtime instant. | Product |
| 4 | Must the file open correctly in Excel (which needs a UTF-8 BOM for non-English text)? | TC-117-19 | No BOM, since import expects plain UTF-8. Note in help text that Excel users should use "Import from text". | Product |
| 5 | Notes starting with `=`, `+`, `-` or `@` can run as formulas in spreadsheets. AC5 says "exactly as entered". Do we guard against that? | TC-117-21 | Keep AC5 as written: no change to note text. Add a short warning near the button. Revisit if security review objects. | Product (with security) |
| 6 | Does "whole diary" include a night in progress (bedtime logged, no wake time)? What goes in `wake_time`? | AC2, AC3, TC-117-22 | Include it with an empty `wake_time`, and make sure import accepts an empty value. | Product |
| 7 | Is there a target above 1,000 nights, and on what machine is the 2 seconds measured? | TC-117-28, TC-117-29 | Measure on the standard CI machine against localhost. No target above 1,000, but nothing may be truncated. | Product |
| 8 | Is "Export CSV" the only new user-facing copy? Any extra help text must follow the claims register. | AC1 | Yes. "Export CSV" has no health wording. Any added text goes through `claims.check_text` and Regulatory & Brand review. | Regulatory & Brand |
