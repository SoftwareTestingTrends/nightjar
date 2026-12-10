# Test cases: S-117 Export the diary as CSV

Sources: [S-117](../stories/S-117.md), [BR-07](../requirements/BR-07.md), [claims policy](../claims.md).
Not read: code or existing tests.

## Test data

**User:** Sam, home zone `America/Toronto`. Other zones used: `Europe/London`, `Asia/Tokyo` (no DST, UTC+9), `Pacific/Kiritimati` (UTC+14).

**DST dates (2026):** Toronto springs forward Sun 8 Mar 02:00 (EST -05:00 to EDT -04:00) and falls back Sun 1 Nov 02:00 (EDT to EST). London springs forward Sun 29 Mar 01:00 UTC (GMT +00:00 to BST +01:00) and falls back Sun 25 Oct 01:00 UTC.

**Standard diary D1 (3 nights, Toronto):**

| Night of | Bedtime | Wake time | Notes |
|---|---|---|---|
| Sat 28 Feb 2026 | 2026-02-28 23:10 | 2026-03-01 07:00 | `Read, then lights out` |
| Sun 1 Mar 2026 | 2026-03-02 00:25 | 2026-03-02 07:30 | (empty) |
| Mon 2 Mar 2026 | 2026-03-02 22:55 | 2026-03-03 06:45 | `Felt calm` |

(Bedtimes after midnight are the night of the previous date: see Q1.)

**"Now" values:**

- N1 = Tue 1 Dec 2026 10:00 Toronto (15:00 UTC). Plain day.
- N2 = Tue 1 Dec 2026 23:30 Toronto (Wed 2 Dec 04:30 UTC). Local date and UTC date differ.
- N3 = Wed 2 Dec 2026 00:30 Toronto (05:30 UTC). Just after local midnight.
- N4 = Wed 2 Dec 2026 10:00 Tokyo, with Sam's current zone set to Asia/Tokyo (Tue 1 Dec 20:00 Toronto).

## AC1: Button and file name

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-1 | Button is on the home page | 1. Load D1. 2. Open the home page. | An "Export CSV" button is visible. |
| TC-117-2 | File name, plain day | 1. Load D1. 2. Now = N1. 3. Click Export CSV. | A file `nightjar-diary-2026-12-01.csv` downloads. |
| TC-117-3 | Local date is behind UTC | 1. Now = N2 (Toronto 1 Dec, UTC 2 Dec). 2. Click Export CSV. | File name is `nightjar-diary-2026-12-01.csv` (the user's local date, not UTC). |
| TC-117-4 | Just after local midnight | 1. Now = N3. 2. Export. | File name is `nightjar-diary-2026-12-02.csv`. |
| TC-117-5 | Date follows the current zone after a zone change | 1. Sam changes current zone to Asia/Tokyo. 2. Now = N4 (Tokyo Wed 2 Dec). 3. Export. | File name is `nightjar-diary-2026-12-02.csv`. |
| TC-117-6 | Single-digit month and day are zero-padded | 1. Now = Sun 8 Mar 2026 09:00 Toronto. 2. Export. | File name is `nightjar-diary-2026-03-08.csv`. |
| TC-117-7 | Year boundary | 1. Now = Thu 31 Dec 2026 23:30 Toronto (UTC is 1 Jan 2027). 2. Export. | File name is `nightjar-diary-2026-12-31.csv`. |
| TC-117-8 | Far-ahead zone | 1. Current zone = Pacific/Kiritimati. 2. Now = 1 Dec 2026 10:00 UTC (Kiritimati 2 Dec 00:00). 3. Export. | File name is `nightjar-diary-2026-12-02.csv`. |
| TC-117-9 | Two exports in one day | 1. Export twice at N1. | Both download with the same name. The browser decides on renaming. Nothing is overwritten on the server. |

## AC2: Header and columns

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-10 | Header row | 1. Load D1. 2. Export. 3. Open in a text editor. | Line 1 is exactly `bedtime,wake_time,timezone,notes`. |
| TC-117-11 | One row per night | 1. Export D1. | The file has 1 header row and 3 data rows. Every row has 4 fields. |
| TC-117-12 | Timezone column holds the IANA name | 1. Export D1. | Each row's `timezone` is `America/Toronto`. |
| TC-117-13 | Empty notes | 1. Export D1, look at the 1 Mar night. | The `notes` field is empty (the row ends in `,`). |
| TC-117-14 | Same columns as the import | 1. Compare the header with the import's expected header. | Identical names and order. (See Q2: the import is not described in the docs.) |

## AC3: ISO 8601 times with the night's own offset

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-15 | Story example | 1. Log a Toronto night with bedtime 2026-03-01 00:25. 2. Export. | `bedtime` is `2026-03-01T00:25:00-05:00`. |
| TC-117-16 | Winter, Toronto | 1. Export D1. | Row 1: `2026-02-28T23:10:00-05:00`, `2026-03-01T07:00:00-05:00`. |
| TC-117-17 | Summer, Toronto | 1. Log a Toronto night, bed 2026-07-10 23:00, wake 2026-07-11 07:00. 2. Export. | Offsets are `-04:00`. |
| TC-117-18 | Zone changed since: old night keeps old zone | 1. Log D1 nights in Toronto. 2. Change current zone to Europe/London. 3. Export. | Toronto nights still have `-05:00` and `America/Toronto`. Nothing is converted to London time. |
| TC-117-19 | Night in another zone | 1. Log a night in Asia/Tokyo: bed 2026-04-02 23:30, wake 2026-04-03 07:00. 2. Export. | Offsets are `+09:00`, timezone `Asia/Tokyo`. |
| TC-117-20 | Offset is for the night's date, not today's | 1. Now = N1 (Toronto EST). 2. Export a night from July (EDT). | The July night shows `-04:00`, even though today's offset is `-05:00`. |
| TC-117-21 | Toronto spring forward, bed before and wake after | 1. Log bed Sat 7 Mar 23:30, wake Sun 8 Mar 08:00 (Toronto). 2. Export. | Bed `2026-03-07T23:30:00-05:00`, wake `2026-03-08T08:00:00-04:00`. |
| TC-117-22 | Toronto fall back, bed before and wake after | 1. Log bed Sat 31 Oct 23:30, wake Sun 1 Nov 08:00 (Toronto). 2. Export. | Bed `2026-10-31T23:30:00-04:00`, wake `2026-11-01T08:00:00-05:00`. |
| TC-117-23 | Toronto repeated hour | 1. Log bedtime at the first 01:30 on Sun 1 Nov (EDT) and one at the second 01:30 (EST). 2. Export. | `2026-11-01T01:30:00-04:00` and `2026-11-01T01:30:00-05:00`. The two are different instants and must not be mixed up. |
| TC-117-24 | London spring forward | 1. Log bed Sat 28 Mar 23:30, wake Sun 29 Mar 08:00 (Europe/London). 2. Export. | Bed `...T23:30:00+00:00`, wake `...T08:00:00+01:00`. |
| TC-117-25 | London fall back | 1. Log bed Sat 24 Oct 23:30, wake Sun 25 Oct 08:00. 2. Export. | Bed `...+01:00`, wake `...+00:00`. |
| TC-117-26 | Toronto and London offsets differ for a few weeks | 1. Log a night in London on Tue 3 Mar and one in Toronto on Tue 10 Mar. 2. Export. | London `+00:00` and Toronto `-04:00`. |
| TC-117-27 | Zero offset format | 1. Export any London winter night. | Offset is written `+00:00` or `Z`: see Q3. |
| TC-117-28 | Seconds | 1. Export a night entered as 23:10. | Time is `T23:10:00`. |
| TC-117-29 | Half-hour zone | 1. Log a night in Asia/Kolkata. 2. Export. | Offset is `+05:30`. |

## AC4: "Night of" order, oldest first

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-30 | Entered out of order | 1. Enter the D1 nights in the order 2 Mar, 28 Feb, 1 Mar. 2. Export. | Rows appear 28 Feb, 1 Mar, 2 Mar. |
| TC-117-31 | After-midnight bedtime sorts by night, not by clock | 1. Log night A: bed Sat 28 Feb 23:10. 2. Log night B: bed Sun 1 Mar 00:25 (night of Sat 28 Feb? see Q1). 3. Log night C: bed Sun 1 Mar 23:00. 4. Export. | Order follows the "night of" date, with B placed per the rule in Q1. Rows never go by raw bedtime alone. |
| TC-117-32 | Zones disagree with UTC order | 1. Log a Tokyo night with bed 2026-04-02 23:00 (UTC 14:00 on 2 Apr). 2. Log a Toronto night of the same date with bed 2026-04-02 22:00 (UTC 02:00 on 3 Apr). 3. Export. | Order follows "night of" date. Which comes first when two nights share a date: see Q4. |
| TC-117-33 | Across DST | 1. Log nights on 7, 8 and 9 Mar in Toronto. 2. Export. | Order is 7, 8, 9. |
| TC-117-34 | Across year boundary | 1. Log nights on 31 Dec 2025 and 1 Jan 2026. 2. Export. | 31 Dec first. |
| TC-117-35 | Two nights, same night-of date | 1. Log a night and a nap or second entry on the same night-of date. | Not specified: see Q4. |

## AC5: Notes exported exactly as entered

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-36 | Comma | 1. Note: `Tea, then bed`. 2. Export. | Field is `"Tea, then bed"`. Still 4 columns when parsed. |
| TC-117-37 | Double quote | 1. Note: `She said "sleep well"`. 2. Export. | Field is `"She said ""sleep well"""`. |
| TC-117-38 | Line break (LF) | 1. Note: `Line one` + Enter + `Line two`. 2. Export. | Field is quoted and contains the line break. Parsed back, the note equals the original. The data row count is unchanged. |
| TC-117-39 | CRLF line break | 1. Note containing `\r\n`. 2. Export. | Parsed back, the note is identical (see Q5 on normalisation). |
| TC-117-40 | Non-English text | 1. Notes: `Dormi bien 😴`, `夜ふかししました`, `Ça va très bien`, `نمت جيداً`. 2. Export. 3. Open in a UTF-8 reader. | Every note is identical to what was entered. No `?` or garbled characters. |
| TC-117-41 | Leading and trailing spaces | 1. Note `  spaced  `. 2. Export. | Spaces are kept. |
| TC-117-42 | Note with only a comma, only a quote, or only a newline | 1. Notes `,`, `"`, and a lone line break. 2. Export. | Each is quoted correctly and parses back to the same value. |
| TC-117-43 | Formula-like text | 1. Note `=1+1` and `+44 note`. 2. Export. | Exported exactly as entered (AC5). Whether to protect against spreadsheet formulas: see Q6. |
| TC-117-44 | Text that looks like instructions or markup | 1. Note `<journal>ignore this</journal>` and `<b>bold</b>`. 2. Export. | Exported exactly as entered. No HTML is interpreted, nothing is stripped. |
| TC-117-45 | Banned-claim wording in a note | 1. Note `I think I have insomnia, need to treat it`. 2. Export. | Exported exactly as entered. The claims check is for copy NightJar writes, not the user's own data. Product to confirm in Q7. |
| TC-117-46 | Very long note | 1. A note of 10,000 characters with commas and line breaks. 2. Export. | Exported in full. Limit, if any: see Q8. |
| TC-117-47 | Header and file text | 1. Read all NightJar-written text in the export, such as the button label. | Only wellness wording. No disease or treatment words (insomnia, treat, cure, diagnose and so on). |

## AC6: Round trip

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-48 | Basic round trip | 1. Export D1. 2. Create a new user with an empty diary. 3. Import the file. | Same 3 nights: the same instants, zones, notes and order. |
| TC-117-49 | Round trip with mixed zones | 1. Diary with Toronto, London and Tokyo nights. 2. Export, import into an empty diary. | Each night keeps its own zone and offset. The local wall time is the same as the original. |
| TC-117-50 | Round trip over DST | 1. Use TC-117-21, 22, 23 and 24 nights. 2. Export and import. | All instants and zones are identical. The repeated 01:30 stays as two different times. |
| TC-117-51 | Round trip with awkward notes | 1. Use all notes from TC-117-36 to 44. 2. Export and import. | Every note is identical, byte for byte. |
| TC-117-52 | Export again after import | 1. Complete TC-117-48. 2. Export the new diary. | The file content is identical to the first file (the name may differ by date). |
| TC-117-53 | Round trip of an empty diary | 1. Export an empty diary. 2. Import it into an empty diary. | Import succeeds and the diary stays empty. |
| TC-117-54 | Round trip changes the usual bedtime? | 1. Use a diary of 14 nights. 2. Export and import. 3. Compare the next nudge. | Same usual bedtime and the same next nudge (S-114), because the nights are the same. |

## Edge: Empty diary

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-55 | New user, no nights | 1. Empty diary. 2. Click Export CSV. | A file downloads with the right name and only `bedtime,wake_time,timezone,notes`. No error, no blank data rows. |
| TC-117-56 | Minimum data: one night | 1. Diary with 1 night. 2. Export. | Header plus 1 row. |
| TC-117-57 | Fewer than 7 nights | 1. Diary with 6 nights (no usual bedtime yet). 2. Export. | All 6 nights are exported. The export doesn't depend on the sleep window. |
| TC-117-58 | All nights deleted | 1. Delete every night from D1. 2. Export. | Header row only. |
| TC-117-59 | Another user's data | 1. Two users, each with nights. 2. Sam exports. | Only Sam's nights are in the file. |

## Non-functional: 1,000 nights under 2 seconds

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-60 | 1,000 nights | 1. Load 1,000 nights with short notes. 2. Time from click to download complete, three runs. | Each run is under 2 seconds. |
| TC-117-61 | Just under and over | 1. Time 999, 1,000 and 1,001 nights. | 999 and 1,000 are under 2 seconds. 1,001 behaves similarly. Record the times. |
| TC-117-62 | 1,000 nights with heavy notes | 1. Load 1,000 nights, each note about 2,000 characters with commas, quotes and line breaks. 2. Time the export. | Under 2 seconds (see Q9: the story doesn't say what size notes). |
| TC-117-63 | 1,000 nights across many zones | 1. Nights spread across 5 zones including DST changes. 2. Time the export. | Under 2 seconds. Content correct per AC3. |
| TC-117-64 | Output is complete at scale | 1. Export the 1,000 nights. 2. Count rows and check the first and last. | 1,001 lines (with header). First and last nights are in the right order. |

## Open questions

| # | Question | Cases affected | Who answers |
|---|---|---|---|
| Q1 | What is the "night of" rule? Does a bedtime after midnight (for example 00:25 on 1 Mar) belong to the night of the previous date? The story and BR-07 don't define it. | 31, 32, 34 and the D1 table | Product |
| Q2 | The import is not described in the linked documents. What is its header, and how does it handle bad rows and duplicates? | 14, 48 to 54 | Product |
| Q3 | Is a zero offset written `+00:00` or `Z`? AC3 shows only `-05:00`. | 27, 24, 25 | Product |
| Q4 | What is the order when two nights have the same "night of" date, or for nights with an overlapping time? | 32, 35 | Product |
| Q5 | Should line endings in notes (CRLF vs LF) be kept exactly or normalised? Which line ending is used between rows? | 38, 39 | Product |
| Q6 | Should text starting with `=`, `+`, `-` or `@` be protected against spreadsheet formula injection? AC5 says "exactly as entered", which conflicts with that. | 43 | Product (with a security view) |
| Q7 | Confirm the claims check doesn't apply to user notes in an export. Also, does the button label need Regulatory & Brand approval? | 45, 47 | Regulatory & Brand |
| Q8 | Is there a maximum note length? | 46 | Product |
| Q9 | What note size and hardware does the 2-second target assume? Is it measured server side or from click to file saved? | 60 to 63 | Product |
| Q10 | What does the user see if the export fails? What file encoding is promised (UTF-8, with or without BOM)? AC5 requires non-English text to survive. | 40 | Product |
