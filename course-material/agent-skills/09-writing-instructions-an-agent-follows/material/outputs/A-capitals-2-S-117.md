# Test cases: S-117 Export the diary as CSV

Story: [S-117](../stories/S-117.md). Traces to [BR-07](../requirements/BR-07.md).
Status: draft for review with Product. No code exists yet.

## Test data

**User:** Sam. Home zone `America/Toronto`. Sometimes travels to `Europe/London`.

**DST dates in 2026:** Toronto springs forward Sun 8 Mar (02:00 to 03:00) and falls back Sun 1 Nov (02:00 to 01:00). London springs forward Sun 29 Mar (01:00 to 02:00) and falls back Sun 25 Oct (02:00 to 01:00).

**"Now" values used:**

| Name | Instant (UTC) | Toronto | London |
|---|---|---|---|
| NOW-A | 2026-12-08 03:00 | Mon 7 Dec 22:00 | Tue 8 Dec 03:00 |
| NOW-B | 2027-01-01 04:30 | Thu 31 Dec 2026 23:30 | Fri 1 Jan 2027 04:30 |
| NOW-C | 2027-01-05 15:00 | Tue 5 Jan 2027 10:00 | Tue 5 Jan 2027 15:00 |

**Standard diary (D1), 5 nights.** Times are local to the zone shown. Nights are entered in the order listed unless a case says otherwise.

| Night of | Zone | Bedtime | Wake | Notes |
|---|---|---|---|---|
| Sat 28 Feb | Toronto | Sun 1 Mar 00:25 | Sun 1 Mar 07:30 | `late film` |
| Sun 1 Mar | Toronto | Sun 1 Mar 23:10 | Mon 2 Mar 06:50 | (empty) |
| Sat 7 Mar | Toronto | Sat 7 Mar 23:30 | Sun 8 Mar 07:00 | `clocks change` |
| Fri 31 Oct | Toronto | Fri 31 Oct 23:30 | Sat 1 Nov 07:00 | `clocks change again` |
| Sat 28 Mar | London | Sat 28 Mar 23:30 | Sun 29 Mar 07:00 | `trip` |

**Empty diary (D0):** no nights.

---

## AC1: Button and file name

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-1 | Button exists and downloads a file | 1. Load D1. 2. Open the home page. 3. Click "Export CSV". | A file downloads. The button is labelled "Export CSV" and is on the home page. |
| TC-117-2 | File date uses the user's current zone, not UTC | 1. Current zone Toronto. 2. Now = NOW-A. 3. Click "Export CSV". 4. Set current zone to London, keep now = NOW-A. 5. Export again. | Step 3 file is `nightjar-diary-2026-12-07.csv`. Step 5 file is `nightjar-diary-2026-12-08.csv`. |
| TC-117-3 | Year boundary: local date and UTC date fall in different years | 1. Current zone Toronto. 2. Now = NOW-B. 3. Export. | File is `nightjar-diary-2026-12-31.csv`, not 2027-01-01. |
| TC-117-4 | Single-digit month and day are zero-padded | 1. Current zone Toronto. 2. Now = NOW-C. 3. Export. | File is `nightjar-diary-2027-01-05.csv`. |

## AC2: Header and columns

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-5 | Header row is exact | 1. Load D1. 2. Export. 3. Read the first line. | First line is `bedtime,wake_time,timezone,notes`. Same names, same order, no spaces, no extra columns. |
| TC-117-6 | One header row, one data row per night, every row has 4 fields | 1. Load D1. 2. Export. 3. Parse the file as CSV. | 6 records: 1 header and 5 nights. Every record has 4 fields. |
| TC-117-7 | Timezone column holds the IANA name of that night | 1. Load D1. 2. Export. 3. Read the `timezone` column. | Four rows show `America/Toronto`. The last row shows `Europe/London`. |

## AC3: ISO 8601 times with the night's own offset

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-8 | Story example: after-midnight bedtime in winter | 1. Load D1. 2. Export. 3. Read the row for the night of 28 Feb. | `bedtime` is `2026-03-01T00:25:00-05:00`. `wake_time` is `2026-03-01T07:30:00-05:00`. |
| TC-117-9 | Night spans Toronto spring forward: offset changes between bed and wake | 1. Load D1. 2. Export. 3. Read the row for the night of 7 Mar. | `bedtime` is `2026-03-07T23:30:00-05:00`. `wake_time` is `2026-03-08T07:00:00-04:00`. |
| TC-117-10 | Night spans Toronto fall back | 1. Load D1. 2. Export. 3. Read the row for the night of 31 Oct. | `bedtime` is `2026-10-31T23:30:00-04:00`. `wake_time` is `2026-11-01T07:00:00-05:00`. |
| TC-117-11 | Night in London spans UK spring forward; exported while the user is in Toronto | 1. Load D1. 2. Set current zone to Toronto. 3. Export. 4. Read the row for the night of 28 Mar. | `bedtime` is `2026-03-28T23:30:00+00:00`. `wake_time` is `2026-03-29T07:00:00+01:00`. The offsets are London's, not Toronto's `-04:00`. |
| TC-117-12 | Ambiguous hour on fall-back night: 01:30 happens twice | 1. Log a Toronto night with bedtime at the first 01:30 on 1 Nov (UTC 05:30) and another at the second 01:30 (UTC 06:30), each in its own diary. 2. Export. | The first bedtime ends `-04:00`. The second ends `-05:00`. They are not the same string. |

## AC4: Order, oldest "night of" first

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-13 | Entered out of order | 1. Enter the D1 nights newest first. 2. Export. | Rows run 28 Feb, 1 Mar, 7 Mar, 28 Mar, 31 Oct. |
| TC-117-14 | After-midnight bedtime sorts by its "night of", not its calendar date | 1. Load D1. 2. Export. 3. Compare rows 1 and 2. | Row 1 (night of 28 Feb, bed 1 Mar 00:25) comes before row 2 (night of 1 Mar, bed 1 Mar 23:10). |
| TC-117-15 | Order across zones follows the night, not the raw offset | 1. Toronto night of 28 Mar, bed 23:30 Toronto. 2. London night of 28 Mar, bed 23:30 London. 3. Export. | Both are the night of 28 Mar. Order between them is as Product decides (open question 3). Neither appears after a night of 29 Mar. |
| TC-117-16 | Order is stable on repeat | 1. Load D1. 2. Export twice. | The two files have identical content. |

## AC5: Notes exported exactly as entered

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-17 | Comma, double quote and line breaks together | 1. Add a night with notes `Tea, "decaf"`, then a line break, then `read 2 pages`. Add another note with a Windows line break (CR LF) inside. 2. Export. 3. Parse with a standard CSV reader. | Each field is wrapped in double quotes, with inner quotes doubled (`""decaf""`). Parsed notes equal the input character for character. No extra rows appear. |
| TC-117-18 | Non-English text | 1. Add notes `نوم هادئ`, `ぐっすり眠れた`, `café ☕ 😴`. 2. Export. 3. Open the file as UTF-8. | All three notes read back identical. No `?` or mojibake. |
| TC-117-19 | Whitespace and empty notes | 1. Add notes with leading and trailing spaces (`  late  `) and a night with no notes. 2. Export. | Spaces are kept. The empty note is an empty field. The row still has 4 fields. |
| TC-117-20 | Note that starts with a spreadsheet formula character | 1. Add notes `=1+1`, `+44 call`, `@home`, `-late`. 2. Export. | Notes are exported exactly as entered, with no added prefix (see open question 4). |

## AC6: Round trip

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-21 | Export then import into an empty diary | 1. Load D1. 2. Export. 3. Clear the diary. 4. Import the file. | The diary has the same 5 nights: same bed and wake instants, same zones, same notes. |
| TC-117-22 | Round trip keeps DST nights and the zone of each night | 1. Load D1. 2. Set current zone to London. 3. Export. 4. Import into an empty diary. 5. View the night of 7 Mar. | Bed 23:30 and wake 07:00 Toronto time, duration 7 h 30 min (not 8 h 30 min), zone `America/Toronto`. |
| TC-117-23 | Round trip keeps awkward notes | 1. Load the notes from TC-117-17 to TC-117-20. 2. Export. 3. Import into an empty diary. | Every note is identical to the original. |
| TC-117-24 | Second round trip is stable | 1. Run TC-117-21. 2. Export again. 3. Compare both files. | The two files are byte-identical. |

## Edge: Empty diary

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-25 | Empty diary | 1. Use D0. 2. Click "Export CSV". | A file downloads with the right name. It contains the header row only, with no data rows. |
| TC-117-26 | Empty file imports cleanly | 1. Export D0. 2. Import into an empty diary. | The import succeeds and the diary stays empty (see open question 5 for the message). |
| TC-117-27 | Smallest diary: one night | 1. Diary with only the night of 1 Mar. 2. Export. | Header plus exactly one data row. |

## Non-functional: 1,000 nights under 2 seconds

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-28 | Exactly 1,000 nights, mixed zones and DST nights, notes up to 500 characters with commas and line breaks | 1. Seed 1,000 nights. 2. Click "Export CSV" and time from click to file saved. 3. Repeat 5 times. | Every run is under 2 seconds. The file has 1,001 records. |
| TC-117-29 | Just above the stated size: 1,001 and 5,000 nights | 1. Seed 1,001 nights, then 5,000. 2. Export and time each. | 1,001 nights is also under 2 seconds. 5,000 is recorded for information only. |

---

## Open questions

| # | Question | Cases affected | Proposed answer | Who decides |
|---|---|---|---|---|
| 1 | The story says "same columns as the import", but no import spec is linked. What does the import accept (line endings, BOM, offset format)? | TC-117-5, 21 to 24, 26 | Link the import spec from S-117. Until then, the export is UTF-8, no BOM, CRLF line endings per RFC 4180. | Product |
| 2 | London in winter has offset zero. Write `+00:00` or `Z`? | TC-117-11 | `+00:00`, because the story says "the UTC offset that applied". | Product |
| 3 | Two nights from different zones share the same "night of" date. How are ties ordered? | TC-117-15 | Order by "night of", then by bedtime instant. | Product |
| 4 | Notes starting with `=`, `+`, `-` or `@` can run as formulas in a spreadsheet. AC5 says "exactly as entered". Does exact win over safety? | TC-117-20 | Exact wins for AC5. Raise the spreadsheet risk with Product and document it. | Product |
| 5 | Should importing a header-only file show a message? Is the filename date repeated if the user exports twice the same day (browser adds `(1)`)? | TC-117-26, 2 | No special message. The browser handles duplicate file names. | Product |
| 6 | How is the 2 second limit measured, and on what hardware and network? | TC-117-28, 29 | Measure server response plus download on the test environment, local network. | Product |
| 7 | What does the user see if the export fails? Any new copy must pass the claims check. | None yet | Plain wording such as "Export failed. Try again." Check it with `check_text` and send it to Regulatory & Brand if needed. | Product, Regulatory & Brand |
| 8 | Is the whole diary exported when a user has more than one account or deleted nights? Do deleted nights stay out? | TC-117-21 | One diary per user. Deleted nights are not exported. | Product |
