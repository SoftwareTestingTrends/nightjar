# Test cases: S-117 Export the diary as CSV

Story: [S-117](../stories/S-117.md). Traces to [BR-07](../requirements/BR-07.md).
These cases are for review with Product before development. Expected results come from the
story; anything the story doesn't say is in "Open questions".

## Test data

**User:** Sam, home time zone `America/Toronto` (current zone unless a case says otherwise).

**Reusable nights** (bedtime / wake time are local to the night's own zone):

| Name | Night of | Zone | Bedtime | Wake time | Notes |
|---|---|---|---|---|---|
| N-EST | Sat 28 Feb 2026 | America/Toronto | Sun 1 Mar 00:25 (-05:00) | Sun 1 Mar 07:30 (-05:00) | `Slept well` |
| N-SPRING | Sat 7 Mar 2026 | America/Toronto | Sat 7 Mar 23:30 (-05:00) | Sun 8 Mar 07:30 (-04:00) | (empty) |
| N-FALL | Sat 31 Oct 2026 | America/Toronto | Sat 31 Oct 23:30 (-04:00) | Sun 1 Nov 07:00 (-05:00) | (empty) |
| N-REPEAT | Sat 31 Oct 2026 | America/Toronto | Sun 1 Nov 01:30, second pass (-05:00) | Sun 1 Nov 08:00 (-05:00) | (empty) |
| N-LON-SPRING | Sat 28 Mar 2026 | Europe/London | Sat 28 Mar 23:30 (+00:00) | Sun 29 Mar 07:00 (+01:00) | (empty) |
| N-LON-FALL | Sat 24 Oct 2026 | Europe/London | Sat 24 Oct 23:30 (+01:00) | Sun 25 Oct 07:00 (+00:00) | (empty) |
| N-TRAVEL | Wed 10 Jun 2026 | Europe/London | Wed 10 Jun 23:00 (+01:00) | Thu 11 Jun 06:45 (+01:00) | (empty) |

Offsets in brackets are the correct ISO 8601 offsets for that instant. N-REPEAT is the
01:30 that happens twice on 1 Nov 2026 (clocks go back at 02:00 EDT). The first 01:30 is -04:00,
the second is -05:00.

**"Now" values used:**

- NOW-A: Mon 7 Dec 2026 23:30 Toronto (= Tue 8 Dec 04:30 UTC).
- NOW-B: Tue 8 Dec 2026 00:10 Toronto (= 05:10 UTC).
- NOW-C: Mon 5 Jan 2026 12:00 Toronto.

**Notes strings** used in AC5 are listed in that table.

## AC1: Export button and file name

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-1 | Button exists and downloads a correctly named file | 1. Log N-EST. 2. Now = NOW-A. 3. Open the home page. 4. Click "Export CSV". | A file is downloaded named `nightjar-diary-2026-12-07.csv`. |
| TC-117-2 | Date comes from the user's local zone, not UTC (evening) | 1. Log N-EST. 2. Now = NOW-A, current zone Toronto (UTC date is already 8 Dec). 3. Export. | File name uses `2026-12-07`, not `2026-12-08`. |
| TC-117-3 | Date follows a change of current zone | 1. Log N-EST. 2. Now = NOW-A. 3. Change current zone to Europe/London (local time is Tue 8 Dec 04:30). 4. Export. | File name is `nightjar-diary-2026-12-08.csv`. Night times in the file are not changed by the zone switch (see TC-117-12). |
| TC-117-4 | Month and day are zero-padded, and just after local midnight | 1. Log N-EST. 2. Now = NOW-C. 3. Export. 4. Repeat with now = NOW-B. | NOW-C: `nightjar-diary-2026-01-05.csv`. NOW-B: `nightjar-diary-2026-12-08.csv`. |

## AC2: Header row and columns

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-5 | Header is exact and first | 1. Log N-EST and N-SPRING. 2. Export. 3. Open the file in a text editor. | Line 1 is exactly `bedtime,wake_time,timezone,notes`. Column order, spelling and case match. No extra columns, no blank line before it. |
| TC-117-6 | Header matches the importer's columns | 1. Download the import template or read the import's column list. 2. Export a one-night diary. 3. Compare. | Names and order are identical to the import's. |

## AC3: ISO 8601 times with the night's own offset

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-7 | Story example: bedtime after midnight in winter | 1. Log N-EST. 2. Export. | Row has bedtime `2026-03-01T00:25:00-05:00` and wake time `2026-03-01T07:30:00-05:00`. |
| TC-117-8 | Spring-forward night in Toronto (offset changes between bedtime and wake time) | 1. Log N-SPRING. 2. Export. | Bedtime `2026-03-07T23:30:00-05:00`, wake time `2026-03-08T07:30:00-04:00`. |
| TC-117-9 | Fall-back night in Toronto | 1. Log N-FALL. 2. Export. | Bedtime `2026-10-31T23:30:00-04:00`, wake time `2026-11-01T07:00:00-05:00`. |
| TC-117-10 | Repeated hour: 01:30 happens twice | 1. Log N-REPEAT. 2. Export. | Bedtime is `2026-11-01T01:30:00-05:00` (the second 01:30), not `-04:00`. |
| TC-117-11 | Europe/London DST changes | 1. Log N-LON-SPRING and N-LON-FALL. 2. Export. | Spring: bedtime `...T23:30:00+00:00`, wake `2026-03-29T07:00:00+01:00`. Fall: bedtime `2026-10-24T23:30:00+01:00`, wake `2026-10-25T07:00:00+00:00`. |
| TC-117-12 | Night in another zone, user now elsewhere | 1. Log N-TRAVEL while the diary's current zone is Europe/London. 2. Change current zone to America/Toronto. 3. Export. | Row shows `2026-06-10T23:00:00+01:00` and `2026-06-11T06:45:00+01:00`, not the Toronto equivalent (`-04:00`). |

## AC4: "Night of" order, oldest first

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-13 | Entered out of order | 1. Log N-FALL, then N-EST, then N-SPRING (in that order). 2. Export. | Rows appear N-EST, N-SPRING, N-FALL. |
| TC-117-14 | After-midnight bedtime sorts by the night it belongs to | 1. Log N-SPRING (night of Sat 7 Mar, bed Sat 7 Mar 23:30). 2. Log a night of Fri 6 Mar with bedtime Sat 7 Mar 00:15 (-05:00) and wake 07:30. 3. Export. | The Fri 6 Mar night (bedtime `2026-03-07T00:15:00-05:00`) is listed before N-SPRING (bedtime `2026-03-07T23:30:00-05:00`). Nothing in the file is reordered by clock time alone. |
| TC-117-15 | Nights in different zones order by night-of date, not raw UTC clock of local time | 1. Log N-TRAVEL (night of 10 Jun, London) and a Toronto night of Thu 11 Jun, bed 23:00 -04:00. 2. Log a Toronto night of Tue 9 Jun, bed 23:00 -04:00. 3. Export. | Order: 9 Jun, 10 Jun, 11 Jun. |
| TC-117-16 | Two nights on consecutive days across DST change | 1. Log N-FALL and a Toronto night of Sun 1 Nov, bed Sun 1 Nov 23:00 (-05:00). 2. Export. | N-FALL comes first, then the Sun 1 Nov night. |

## AC5: Notes exported exactly, with standard CSV quoting

Notes strings for this table:

- NOTE-1: `Tired, but fine`
- NOTE-2: `He said "go to bed" early`
- NOTE-3: two lines: `Woke at 3` then a line break then `back asleep by 4`
- NOTE-4: `Café ☕, 睡眠 良い, نوم جيد, 😴`
- NOTE-5: `  leading and trailing spaces  `

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-17 | Commas and quotes | 1. Log two nights with NOTE-1 and NOTE-2. 2. Export. 3. Open in a text editor, then in a spreadsheet app. | Text file: NOTE-1 is wrapped in double quotes; NOTE-2 is wrapped in double quotes with each inner quote doubled (`"He said ""go to bed"" early"`). The spreadsheet shows the original text, in a single cell, with the columns unshifted. |
| TC-117-18 | Line break inside a note | 1. Log a night with NOTE-3. 2. Export. 3. Open in a spreadsheet app. | The note is a quoted field that contains the line break. The spreadsheet shows one row with a two-line cell. The next night starts on a new row. |
| TC-117-19 | Non-English text and emoji | 1. Log a night with NOTE-4. 2. Export. 3. Open in a text editor and a spreadsheet app. | Characters are identical to those entered (no `?` or garbled characters). |
| TC-117-20 | Empty note and whitespace-only edges | 1. Log N-EST with NOTE-5. 2. Log N-SPRING with an empty note. 3. Export. | NOTE-5 is exported with its spaces intact. The empty note gives an empty fourth field, and the row still has 4 columns. |
| TC-117-21 | A note that sounds like a health claim is not altered | 1. Log a night with the note `I think I have insomnia`. 2. Export. | Note is exported unchanged. The claims check applies to NightJar's own copy, not to the user's notes. |

## AC6: Round trip

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-22 | Normal round trip | 1. Log N-EST with NOTE-2 and N-SPRING. 2. Export. 3. Start a new empty diary. 4. Import the file. | Both nights are present with the same bedtime, wake time, zone and note. Night count is 2. |
| TC-117-23 | DST nights and the repeated hour survive | 1. Log N-SPRING, N-FALL, N-REPEAT, N-LON-SPRING, N-LON-FALL. 2. Export. 3. Import into an empty diary. | The same five nights. The instants (in UTC) are identical, including N-REPEAT's second 01:30. The night-of date for each is unchanged. |
| TC-117-24 | Zone is kept for a night recorded away from home | 1. Log N-TRAVEL. 2. Export. 3. Change current zone to America/Toronto. 4. Import into an empty diary. | The night keeps zone Europe/London and shows 23:00 local, not 18:00 Toronto. |
| TC-117-25 | Awkward notes survive | 1. Log nights with NOTE-1 to NOTE-5. 2. Export, import into an empty diary. | Each note matches what was entered, character for character, including the line break and spaces. Night order is unchanged. |

## Edge: empty diary

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-26 | No nights | 1. Use a new diary with zero nights. 2. Now = NOW-A. 3. Click "Export CSV". | A file `nightjar-diary-2026-12-07.csv` downloads. Its only content is `bedtime,wake_time,timezone,notes`. |
| TC-117-27 | Empty export imports cleanly | 1. Export the empty diary. 2. Import it into another empty diary. | No error. The diary still has 0 nights. |

## Non-functional: speed

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-28 | Boundary: 1,000 nights | 1. Load 1,000 nights across both zones, a mix of DST nights, with notes that contain commas, quotes and line breaks. 2. Click "Export CSV" and time from click until the file is saved. Repeat 5 times. | Every run takes under 2 seconds. The file has 1,001 lines of records (1 header + 1,000 rows). |
| TC-117-29 | Just over the boundary | 1. Repeat TC-117-28 with 1,001 and 5,000 nights. | Record the times. 1,001 should be under 2 seconds. 5,000 is informational (see question 9). |

## Open questions

| # | Question | Cases affected | Proposed answer | Who decides |
|---|---|---|---|---|
| 1 | Which value goes in the `timezone` column: IANA name (`America/Toronto`) or an offset? The story only says "same as the import". | TC-117-6, 12, 22-24 | IANA name, because the offset is already in the time columns and the zone is needed for local-time maths. | Product |
| 2 | On a night where the offset changes between bedtime and wake time (DST), does each timestamp carry its own offset, or does the wake time reuse the bedtime offset? | TC-117-8, 9, 11, 23 | Each timestamp carries the offset in force at that instant. | Product |
| 3 | Sort tie-break: two nights with the same night-of date (e.g. a nap or an edited duplicate)? And are nights from different zones ordered by night-of date or by instant? | TC-117-14, 15 | Order by night-of date, then by bedtime instant in UTC. | Product |
| 4 | Is the night-of rule "a bedtime before noon belongs to the previous date" (as used elsewhere in NightJar)? The story doesn't define it. | TC-117-14 | Yes, a bedtime before 12:00 local belongs to the previous date. | Product |
| 5 | File encoding and line endings: UTF-8 with or without BOM? CRLF or LF between records? Spreadsheet apps differ on BOM for non-English text. | TC-117-18, 19, 25 | UTF-8 with no BOM, CRLF record separators (RFC 4180). Line breaks inside notes kept as entered. | Product |
| 6 | Notes that begin with `=`, `+`, `-` or `@` can run as formulas in spreadsheets. AC5 says "exactly as entered". Do we prefix such cells? | New case needed once decided; TC-117-20 | Export exactly as entered (AC5 and AC6 win), and have Security confirm that is acceptable. Document the risk. | Product with Security |
| 7 | Can a night have no wake time (still asleep or not logged)? What goes in the column? | AC3 cases; TC-117-22 | Empty field, and the importer must accept it. If nights always have both, say so in the story. | Product |
| 8 | What does the page show if the export fails or the browser blocks the download? The story is silent, and any copy must pass the claims check (`docs/claims.md`). | None yet | Plain error text such as "We couldn't export your diary. Try again." with no health wording. Add it to the register if it is nudge-like copy. | Product; Regulatory & Brand for copy |
| 9 | Speed target: on what data and hardware, and does it include the browser save? Is there a limit above 1,000 nights? | TC-117-28, 29 | Measured on the demo build on a standard laptop, from click to download start. No upper limit, but report timing for 5,000. | Product |
| 10 | Is the button visible and enabled on an empty diary? The Edge line implies yes. | TC-117-26 | Yes, always enabled. | Product |
