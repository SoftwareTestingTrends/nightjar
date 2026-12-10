# Test cases for S-117: Export the diary as CSV

Story: [S-117](../stories/S-117.md). Traces to [BR-07](../requirements/BR-07.md).
Status: draft for review with Product. Cases marked **(Q#)** depend on an open question at the end.

## Test data

**User:** Sam, whose current time zone is `America/Toronto` unless a case says otherwise.

**Standard diary (D1)**, nights shown by "night of" date:

| Night of | Bedtime (local) | Wake (local) | Zone | Notes |
|---|---|---|---|---|
| Fri 27 Feb 2026 | 23:10 | Sat 28 Feb 07:05 | America/Toronto | `Read a book` |
| Sat 28 Feb 2026 | Sun 1 Mar 00:25 | Sun 1 Mar 08:00 | America/Toronto | `Late night` |
| Sun 1 Mar 2026 | 22:50 | Mon 2 Mar 06:55 | America/Toronto | (empty) |

**DST nights (D2)**:

| Night of | Bedtime | Wake | Zone | Expected offsets |
|---|---|---|---|---|
| Sat 7 Mar 2026 (Toronto spring forward, Sun 8 Mar 02:00) | 23:00 | Sun 8 Mar 07:00 | America/Toronto | bed `-05:00`, wake `-04:00` |
| Sat 31 Oct 2026 (Toronto fall back, Sun 1 Nov 02:00) | 23:30 | Sun 1 Nov 07:00 | America/Toronto | bed `-04:00`, wake `-05:00` |
| Sat 28 Mar 2026 (London spring forward, Sun 29 Mar 01:00) | 23:30 | Sun 29 Mar 07:30 | Europe/London | bed `+00:00`, wake `+01:00` |
| Sat 24 Oct 2026 (London fall back, Sun 25 Oct 02:00) | 23:30 | Sun 25 Oct 07:30 | Europe/London | bed `+01:00`, wake `+00:00` |

**"Now" values** used by AC1 cases are stated in each case.

## AC1: Export button and file name

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-1 | Button is present and downloads | 1. Load D1. 2. Open the home page. 3. Click "Export CSV". | A button labelled "Export CSV" is on the home page. Clicking it downloads one file named `nightjar-diary-<date>.csv`. |
| TC-117-2 | File name uses the date in the user's current zone, not UTC | Zone Toronto. Now = Sun 1 Mar 2026 23:30 Toronto (= Mon 2 Mar 04:30 UTC). Click "Export CSV". | File is `nightjar-diary-2026-03-01.csv`. |
| TC-117-3 | Date boundaries: year end, midnight, leap day (one case, three data points) | Toronto. Export at each "now": (a) Thu 31 Dec 2026 23:59; (b) Fri 1 Jan 2027 00:00; (c) Tue 29 Feb 2028 12:00. | File names: (a) `nightjar-diary-2026-12-31.csv`; (b) `nightjar-diary-2027-01-01.csv`; (c) `nightjar-diary-2028-02-29.csv`. Month and day are zero-padded. |
| TC-117-4 | User travelled: the *current* zone decides the date | D1 plus a London night. User now set to Europe/London. Now = Mon 2 Mar 2026 00:10 London (= Sun 1 Mar 19:10 Toronto). | File is `nightjar-diary-2026-03-02.csv`. Repeat after switching the user back to Toronto at the same instant: `nightjar-diary-2026-03-01.csv`. |
| TC-117-5 | Button label and any text around it pass the claims check | Read the button label and any text shown on export (for example an empty-diary message, if there is one). Run each through `claims.check_text`. | No violations. No medical wording. |

## AC2: Header row and columns

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-6 | Header is exact | Load D1. Export. Read the first line. | Line 1 is exactly `bedtime,wake_time,timezone,notes`: four columns, this order, lower case, no spaces, no BOM before `bedtime` **(Q4)**. |
| TC-117-7 | One header, then one row per night | Export D1. | 4 records in total (1 header and 3 nights). The header appears only once. Every row has 4 fields. |
| TC-117-8 | Columns match the import | Open the import screen or its format description. Compare its column names and order to the header. | Identical **(Q1: no import spec is linked)**. |

## AC3: ISO 8601 times with the offset of that night's zone

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-9 | Story example: a bedtime just after midnight | Export D1. Find the night of Sat 28 Feb. | `bedtime` is `2026-03-01T00:25:00-05:00`. `wake_time` is `2026-03-01T08:00:00-05:00`. `timezone` is `America/Toronto` **(Q2)**. |
| TC-117-10 | Offset changes within a night: Toronto DST | Export D2, the two Toronto nights. | Night of 7 Mar: `2026-03-07T23:00:00-05:00` and `2026-03-08T07:00:00-04:00`. Night of 31 Oct: `2026-10-31T23:30:00-04:00` and `2026-11-01T07:00:00-05:00`. |
| TC-117-11 | Offset changes within a night: London DST | Export D2, the two London nights. | Night of 28 Mar: `2026-03-28T23:30:00+00:00` and `2026-03-29T07:30:00+01:00`. Night of 24 Oct: `2026-10-24T23:30:00+01:00` and `2026-10-25T07:30:00+00:00`. London winter time is `+00:00`, not `Z` or blank **(Q3)**. |
| TC-117-12 | The night's zone wins over the user's current zone | A night logged in Europe/London on Wed 4 Mar 2026, bed 23:00, wake 07:00. User's current zone is America/Toronto. Export. | `2026-03-04T23:00:00+00:00` and `2026-03-05T07:00:00+00:00`, zone `Europe/London`. Not `-05:00`. |
| TC-117-13 | Half-hour and 45-minute offsets (one case, data listed) | Nights on Sun 1 Mar 2026, bed 23:00 local, in: Asia/Kolkata, Asia/Kathmandu, Pacific/Auckland. | Bedtimes end in `+05:30`, `+05:45`, `+13:00`. Offset has the form `±HH:MM` with a colon. |
| TC-117-14 | Ambiguous local time in the repeated hour | Toronto, Sun 1 Nov 2026. Two nights whose waking instants are 01:30 EDT (05:30 UTC) and 01:30 EST (06:30 UTC). Export. | The first exports as `2026-11-01T01:30:00-04:00`, the second as `2026-11-01T01:30:00-05:00`. The instants differ by one hour. |

## AC4: "Night of" order, oldest first

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-15 | Entered out of order | Enter D1 in this order: night of 1 Mar, night of 27 Feb, night of 28 Feb. Export. | Rows are night of 27 Feb, 28 Feb, 1 Mar. |
| TC-117-16 | After-midnight bedtime sorts by its night, not its calendar date | Two nights: night of Sat 28 Feb (bed Sun 1 Mar 00:25) and night of Sun 1 Mar (bed Sun 1 Mar 22:50). Export. | 28 Feb row first (its bedtime date is 1 Mar, the same as the next night's). The 22:50 night is second. |
| TC-117-17 | Order across a zone change | Night A: night of Tue 10 Mar 2026, Toronto, bed 23:00 (= Wed 11 Mar 03:00 UTC). Night B: night of Wed 11 Mar 2026, Pacific/Auckland, bed 14:00 (a day sleeper; = Wed 11 Mar 01:00 UTC, so B's instant is *earlier* than A's). Night C: night of Thu 12 Mar, Toronto, bed 23:00. Export. | Order A, B, C by "night of" date, even though B's UTC instant is before A's **(Q5)**. |
| TC-117-18 | Order across year end and a DST change | Nights of Wed 31 Dec 2025, Thu 1 Jan 2026, and the two Toronto nights in D2. Export. | Strictly oldest first: 31 Dec, 1 Jan, 7 Mar, 31 Oct. Nothing out of order around the clock change. |

## AC5: Notes exported exactly as entered

Note values for TC-117-19 to TC-117-23 are entered on the night of Sat 28 Feb 2026 (otherwise D1).

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-19 | Commas and double quotes | Notes: `Tired, wired, "wide awake"`. Export, then parse the file with a standard CSV reader. | Raw field is `"Tired, wired, ""wide awake"""`. The parsed value equals the input exactly. |
| TC-117-20 | Line breaks | Notes: `Line one` LF `Line two` and, separately, `A` CRLF `B`. Export and parse. | Each note stays in one record (the file has the same number of records as nights). Parsed value equals the input, and the line-break style is kept **(Q6)**. |
| TC-117-21 | Non-English text and symbols (one case, data listed) | Notes: `ぐっすり眠れた`, `نمت جيدا`, `Café, naïve, Zoë`, `😴 8h`. Export and read as UTF-8. | Characters appear intact in the file and parse to the input. No `?` or mojibake **(Q4: UTF-8, BOM or not)**. |
| TC-117-22 | Whitespace and empty notes | Notes: `  padded  `, then an empty note, then a note that is only `""`. | Leading and trailing spaces are kept. An empty note is an empty field (`...,America/Toronto,`). A note of two quote characters round-trips as two quote characters. |
| TC-117-23 | Notes that look like spreadsheet formulas | Notes: `=1+1`, `+44 20 7946 0000`, `-5 hours`, `@home`. Export. | Exported exactly as entered, with no added `'` or space **(Q7: AC5 says "exactly", but Excel may run a leading `=`)**. |

## AC6: Round trip into an empty diary

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-24 | Basic round trip | 1. Export D1. 2. Use a second empty diary (or clear the first). 3. Import the file. 4. Compare. | 3 nights, same bedtime, wake time, zone and notes. No errors or warnings. |
| TC-117-25 | Round trip keeps DST nights and zones | As TC-117-24 with D2 plus a Europe/London night while the user's current zone is Toronto. | Same instants (check in UTC) and the same zone per night. Local times shown for each night are unchanged, including the 7 Mar and 31 Oct nights. |
| TC-117-26 | Round trip keeps awkward notes | As TC-117-24 with the notes from TC-117-19 to TC-117-23 (all five). | Every note is identical, character for character. |
| TC-117-27 | Export, import, export again | Round-trip D1 and export again. Compare the two files. | The two files are byte-identical apart from the date in the file name. |

## Edge: empty diary

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-28 | Zero nights | New user, no nights. Click "Export CSV". | A file is still downloaded, named as in AC1. It contains the header `bedtime,wake_time,timezone,notes` and nothing else **(Q8: trailing newline)**. No error. |
| TC-117-29 | Minimum data: one night | Diary with only the night of Fri 27 Feb. Export. | Header plus exactly one row. Importing it into an empty diary gives the one night. Importing the header-only file from TC-117-28 gives an empty diary without an error **(Q1)**. |

## Non-functional: 1,000 nights in under 2 seconds

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-30 | At the limit and just under | Create 999 and 1,000 nights across mixed zones (Toronto, London) with a typical 100-character note each. For each size, time the click to the end of the download, five runs **(Q9: environment)**. | Every run completes in under 2 seconds, and the file has 1,000 or 1,001 records including the header. |
| TC-117-31 | Above the limit (information only) | 1,001 and 5,000 nights, same data. | The file is complete and correct. Record the time. The story sets no limit here, so a slower time is a note, not a failure. |

## Open questions

| # | Question | Cases affected | Proposed answer | Who decides |
|---|---|---|---|---|
| 1 | The story says "same columns as the import", but no import spec is linked (format, rules, header-only files). Where is it defined? | TC-117-8, 24 to 27, 29 | Add the import format to the story or a linked doc. Until then, the export header is the reference, and an import of a header-only file gives an empty diary. | Product |
| 2 | What goes in the `timezone` column? | TC-117-9, 12, 25 | IANA name, for example `America/Toronto`. | Product |
| 3 | London winter offset: `+00:00` or `Z`? | TC-117-11 | `+00:00`, so every time has an explicit offset like the story's example. | Product |
| 4 | File encoding: UTF-8 with or without a byte-order mark? | TC-117-6, 21 | UTF-8 without BOM. | Product |
| 5 | Order when two nights are in different zones and the "night of" order disagrees with the UTC order? | TC-117-17 | Sort by "night of" local date, as AC4 states, then by bedtime instant. | Product |
| 6 | Are line breaks inside notes kept as entered (LF stays LF, CRLF stays CRLF)? Which line ending ends each row? | TC-117-20 | Notes kept byte-for-byte. Rows end with CRLF per RFC 4180. | Product |
| 7 | Should a note starting with `=`, `+`, `-` or `@` be exported as entered, given spreadsheet formula risk? | TC-117-23 | Export exactly as entered (AC5). Record the risk in the help text, with no change to the data. | Product |
| 8 | Does the last row end with a line break? What about the header-only file? | TC-117-28 | Yes, every record including the header ends with a line break. | Product |
| 9 | What hardware, build and database are used for the 2-second measure? | TC-117-30, 31 | A typical developer laptop, release-mode app, local SQLite, median of five runs. | Product |
| 10 | What happens for a night with no wake time yet (still asleep), if the diary allows it? | Not covered | Export the row with an empty `wake_time`. Add a case once Product confirms. | Product |
