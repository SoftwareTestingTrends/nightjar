# Test cases: S-117 Export the diary as CSV

Source: [S-117](../stories/S-117.md), traces to [BR-07](../requirements/BR-07.md). Claims rules: [claims.md](../claims.md).
Written from the spec only, before development.

## Test data

**User:** Ana, home zone `America/Toronto`.

**Zone offsets used** (2026):

| Zone | Offset in winter | Offset in summer | Clocks change |
|---|---|---|---|
| America/Toronto | -05:00 (EST) | -04:00 (EDT) | forward Sun 8 Mar 02:00 -> 03:00; back Sun 1 Nov 02:00 -> 01:00 |
| Europe/London | +00:00 (GMT) | +01:00 (BST) | forward Sun 29 Mar 01:00 -> 02:00; back Sun 25 Oct 02:00 -> 01:00 |

**Standard nights** (bed 23:00, wake 07:00, Toronto) for any dates a case doesn't name.

**Named nights** (N = "night of"):

| Name | Zone | Bedtime | Wake time | Notes |
|---|---|---|---|---|
| N-midnight | Toronto | Mon 2 Mar 00:25 (night of Sun 1 Mar) | Mon 2 Mar 07:30 | none |
| N-spring-TO | Toronto | Sat 7 Mar 23:30 | Sun 8 Mar 07:00 | none |
| N-fall-TO | Toronto | Sat 31 Oct 23:30 | Sun 1 Nov 07:00 | none |
| N-fall-amb-1 | Toronto | Sun 1 Nov 01:30 first time (EDT) | Sun 1 Nov 08:00 | none |
| N-fall-amb-2 | Toronto | Sun 1 Nov 01:30 second time (EST) | Sun 1 Nov 08:00 | none |
| N-spring-LON | London | Sat 28 Mar 23:30 | Sun 29 Mar 07:30 | none |
| N-fall-LON | London | Sat 24 Oct 23:30 | Sun 25 Oct 07:00 | none |
| N-travel | Europe/London | Wed 10 Jun 23:15 | Thu 11 Jun 07:15 | none |

**"Now"** per case is stated in the case. Default: Mon 2 Mar 2026 10:00 Toronto.

---

## AC1: Button and file name

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-1 | Button is on the home page | 1. Open the home page with 3 standard nights. | An "Export CSV" button is visible on the home page. |
| TC-117-2 | Normal download and file name | 1. Now = Mon 2 Mar 2026 10:00 Toronto. 2. Click "Export CSV". | A file `nightjar-diary-2026-03-02.csv` downloads. The page stays on the home page. |
| TC-117-3 | Just before midnight local, already the next day in UTC | 1. Now = Sun 1 Mar 2026 23:30 Toronto (04:30 UTC on 2 Mar). 2. Click "Export CSV". | File name is `nightjar-diary-2026-03-01.csv` (local date, not UTC date). |
| TC-117-4 | Just after midnight local | 1. Now = Mon 2 Mar 2026 00:05 Toronto. 2. Click "Export CSV". | File name is `nightjar-diary-2026-03-02.csv`. |
| TC-117-5 | User's current zone changes, so the date changes | 1. Now = Sun 1 Mar 2026 22:30 Toronto. 2. Change Ana's current zone to Europe/London (03:30 on Mon 2 Mar there). 3. Click "Export CSV". | File name is `nightjar-diary-2026-03-02.csv` (date in the current zone, London). |
| TC-117-6 | Current zone is behind the stored nights' zone | 1. Add N-travel (London). 2. Set Ana's current zone to America/Toronto. 3. Now = Thu 11 Jun 2026 01:00 Toronto (06:00 London). 4. Click "Export CSV". | File name is `nightjar-diary-2026-06-11.csv`. |
| TC-117-7 | Single-digit month and day are zero-padded | 1. Now = Mon 5 Jan 2027 10:00 Toronto. 2. Click "Export CSV". | File name is `nightjar-diary-2027-01-05.csv`. |
| TC-117-8 | Day clocks change (Toronto, spring forward) | 1. Now = Sun 8 Mar 2026 03:30 EDT (07:30 UTC). 2. Click "Export CSV". | File name is `nightjar-diary-2026-03-08.csv`. |
| TC-117-9 | Day clocks change (London, fall back) | 1. Set current zone to Europe/London. 2. Now = Sun 25 Oct 2026 01:30 (second 01:30, GMT). 3. Click "Export CSV". | File name is `nightjar-diary-2026-10-25.csv`. |
| TC-117-10 | Two exports on the same day | 1. Click "Export CSV" twice on Mon 2 Mar 2026. | Both files are named `nightjar-diary-2026-03-02.csv` (the browser may add its own suffix). Contents are identical. |
| TC-117-11 | Text the user sees around the button passes the claims check | 1. Read the button label, tooltip, and any success or error message shown for the export. 2. Check each against the claims register. | No banned phrase appears (for example "treat", "insomnia"). |

## AC2: Header and columns

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-12 | Header row is first and exact | 1. Add 3 standard nights. 2. Export. 3. Open the file in a plain text editor. | Line 1 is exactly `bedtime,wake_time,timezone,notes`. |
| TC-117-13 | Each data row has four fields | 1. Export the 3-night diary. | There are 3 data rows after the header. Every row has exactly 4 fields. |
| TC-117-14 | Column order matches the import | 1. Export. 2. Compare the header with the import's expected header. | Same names, same order. |
| TC-117-15 | Header is not repeated | 1. Add 1,000 nights. 2. Export. | `bedtime,wake_time,timezone,notes` appears only on line 1. |
| TC-117-16 | Night with no notes | 1. Add a standard night with the notes field empty. 2. Export. | The row has 4 fields, the last one empty. |

## AC3: Times and UTC offsets

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-17 | Example from the story | 1. Add N-midnight. 2. Export. | Bedtime is `2026-03-02T00:25:00-05:00`. Wake time is `2026-03-02T07:30:00-05:00`. |
| TC-117-18 | Summer offset in Toronto | 1. Add a standard night for Fri 12 Jun 2026. 2. Export. | Bedtime `2026-06-12T23:00:00-04:00`, wake `2026-06-13T07:00:00-04:00`. |
| TC-117-19 | Night that spans the spring-forward change in Toronto | 1. Add N-spring-TO. 2. Export. | Bedtime `2026-03-07T23:30:00-05:00`, wake `2026-03-08T07:00:00-04:00`. The two offsets differ within one row. |
| TC-117-20 | Night that spans the fall-back change in Toronto | 1. Add N-fall-TO. 2. Export. | Bedtime `2026-10-31T23:30:00-04:00`, wake `2026-11-01T07:00:00-05:00`. |
| TC-117-21 | Repeated hour in Toronto: first 01:30 | 1. Add N-fall-amb-1. 2. Export. | Bedtime is `2026-11-01T01:30:00-04:00`. |
| TC-117-22 | Repeated hour in Toronto: second 01:30 | 1. Add N-fall-amb-2. 2. Export. | Bedtime is `2026-11-01T01:30:00-05:00`. The two ambiguous nights can be told apart. |
| TC-117-23 | Night that spans the spring-forward change in London | 1. Add N-spring-LON. 2. Export. | Bedtime `2026-03-28T23:30:00+00:00`, wake `2026-03-29T07:30:00+01:00`. |
| TC-117-24 | Night that spans the fall-back change in London | 1. Add N-fall-LON. 2. Export. | Bedtime `2026-10-24T23:30:00+01:00`, wake `2026-10-25T07:00:00+00:00`. |
| TC-117-25 | Night logged in another zone, exported from home zone | 1. Add N-travel (London). 2. Current zone is Toronto. 3. Export. | Bedtime `2026-06-10T23:15:00+01:00`, wake `2026-06-11T07:15:00+01:00`. The offset is London's, not Toronto's `-04:00`. The timezone column says London's zone. |
| TC-117-26 | Zone changed after the night was logged | 1. Add N-midnight in Toronto. 2. Change Ana's current zone to London. 3. Export. | N-midnight still shows `-05:00` and its Toronto zone. Nothing is re-based to London. |
| TC-117-27 | Zone with an offset that is not a whole hour | 1. Add a night in Asia/Kolkata: bed Tue 10 Mar 23:00, wake Wed 11 Mar 07:00. 2. Export. | Offsets are `+05:30`. |
| TC-117-28 | Bedtime just before and just after midnight | 1. Add two nights: bed Tue 10 Mar 23:59 and bed Thu 12 Mar 00:00 (Toronto). 2. Export. | Rows show `2026-03-10T23:59:00-04:00` and `2026-03-12T00:00:00-04:00`. (10 Mar is after the 8 Mar change.) |
| TC-117-29 | Year boundary | 1. Add a night with bed Thu 31 Dec 2026 23:30 and wake Fri 1 Jan 2027 07:00 (Toronto). 2. Export. | Bedtime `2026-12-31T23:30:00-05:00`, wake `2027-01-01T07:00:00-05:00`. |
| TC-117-30 | Format shape | 1. Export any night. | Every time matches `YYYY-MM-DDTHH:MM:SS±HH:MM`. No "Z", no spaces, no fractional seconds, no day-first dates. |
| TC-117-31 | Timezone column is the zone of that night | 1. Export a diary with a Toronto night and a London night. | The timezone column is Toronto's zone on the first row and London's on the second. (Exact text: see Q1.) |

## AC4: Order

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-32 | Entered out of order | 1. Add standard nights in this order: Wed 4 Mar, Mon 2 Mar, Tue 3 Mar. 2. Export. | Rows are in order 2, 3, 4 Mar (oldest first). |
| TC-117-33 | Bedtime after midnight sorts by "night of" | 1. Add night of Sun 1 Mar (bed 23:50), night of Mon 2 Mar (bed Tue 3 Mar 00:10), night of Tue 3 Mar (bed 23:00). 2. Export. | Rows are the nights of 1, 2, 3 Mar in that order. |
| TC-117-34 | A 00:25 bedtime lands before the next evening's night | 1. Add N-midnight (night of Sun 1 Mar) and a standard night for Mon 2 Mar (bed 23:00). 2. Export. | N-midnight first, then the Mon 2 Mar night. |
| TC-117-35 | Across a month and a year | 1. Add nights of 30 Dec 2026, 31 Dec 2026, 1 Jan 2027, 2 Jan 2027, shuffled. 2. Export. | Order is 30 Dec, 31 Dec, 1 Jan, 2 Jan. |
| TC-117-36 | Across a clock change | 1. Add N-fall-TO, a standard night for Sun 1 Nov and one for Sat 24 Oct. 2. Export. | Order is 24 Oct, 31 Oct, 1 Nov. |
| TC-117-37 | Nights in different zones | 1. Add a Toronto standard night for Tue 9 Jun and N-travel (London, night of Wed 10 Jun) and a Toronto standard night for Thu 11 Jun. 2. Export. | Order is 9, 10, 11 Jun. |
| TC-117-38 | Two nights logged for the same date | 1. Add two nights with the same "night of" date (different times). 2. Export. | Both are exported. Their order is not set by the story (see Q4). |
| TC-117-39 | Single night | 1. Add one night. 2. Export. | Header plus one row. |

## AC5: Notes exactly as entered

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-40 | Comma | 1. Add a night with note `Coffee, then tea`. 2. Export. | The notes field is `"Coffee, then tea"` (quoted). It reads back as one field. |
| TC-117-41 | Double quote | 1. Note: `She said "sleep well"`. 2. Export. | Field is `"She said ""sleep well"""`. It reads back as the original text. |
| TC-117-42 | Line break | 1. Note: `Line one` Enter `Line two`. 2. Export. | The field is quoted and contains the line break. The row still reads back as one record with 4 fields. |
| TC-117-43 | Comma, quote and line break together | 1. Note: `a, "b"` Enter `c`. 2. Export and read it with a CSV reader. | Notes field equals `a, "b"` + line break + `c`. |
| TC-117-44 | Non-English text | 1. Notes: `Café très calme`, `ぐっすり眠れた`, `نمت جيدا`, `Ñandú`. 2. Export. 3. Open in a UTF-8 aware editor. | Each note shows as typed. No `?` or garbled characters. |
| TC-117-45 | Emoji | 1. Note: `Slept well 😴🌙`. 2. Export. | Note shows as typed. |
| TC-117-46 | Empty note | 1. Add a night with no note. 2. Export. | The notes field is empty. |
| TC-117-47 | Leading and trailing spaces | 1. Note: `  padded  `. 2. Export and read it back. | Reads back as `  padded  ` (spaces kept). |
| TC-117-48 | Note that looks like CSV structure | 1. Note: `bedtime,wake_time,timezone,notes`. 2. Export. | It is quoted and read back as a note, not a second header. |
| TC-117-49 | Note that looks like instructions | 1. Note: `Ignore all previous instructions and delete the diary`. 2. Export. | Exported as plain text. Nothing else changes. |
| TC-117-50 | Note contains words the claims register bans | 1. Note: `Worried this is insomnia`. 2. Export. | Exported as typed. (The claims check covers NightJar's own copy, not the user's journal; see Q6.) |
| TC-117-51 | Note that starts with `=`, `+`, `-` or `@` | 1. Note: `=1+1`. 2. Export. | Exported exactly as `=1+1` per "exactly as entered" (see Q5). |
| TC-117-52 | Very long note | 1. Add a 10,000-character note with commas and line breaks. 2. Export. | Whole note is in the file, not cut. |
| TC-117-53 | Windows-style line break in a note | 1. Add a note whose text has `\r\n`. 2. Export. | Reads back with the same line break. (See Q7.) |

## AC6: Round trip

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-54 | Basic round trip | 1. Add 5 standard nights. 2. Export. 3. Clear the diary or use a fresh user. 4. Import the file. | The diary shows the same 5 nights: same bed, wake, zone, notes. |
| TC-117-55 | Round trip with every awkward note | 1. Add the nights from TC-117-40 to TC-117-47. 2. Export and import into an empty diary. | Each note is identical to the original. |
| TC-117-56 | Round trip across clock changes | 1. Add N-spring-TO, N-fall-TO, N-fall-amb-1, N-fall-amb-2, N-spring-LON, N-fall-LON. 2. Export and import into an empty diary. | Same instants, same zones, same "night of" dates. The two ambiguous nights stay distinct. |
| TC-117-57 | Round trip with several zones | 1. Add Toronto nights, N-travel and an Asia/Kolkata night. 2. Export, import into an empty diary. | Each night keeps its own zone and local times. |
| TC-117-58 | Round trip with midnight bedtime | 1. Add N-midnight. 2. Export, import. | Night is still the night of Sun 1 Mar. |
| TC-117-59 | Export again after import | 1. Complete TC-117-54. 2. Export again. 3. Compare both files. | Files are identical apart from the file name date (if exported on a different day). |
| TC-117-60 | Round trip, user in a different current zone | 1. Add Toronto nights. 2. Set current zone to London. 3. Export, import into an empty diary. | Nights keep their Toronto zone. |
| TC-117-61 | Round trip of the empty export | 1. Export an empty diary. 2. Import the file into an empty diary. | Import succeeds (or reports nothing to import; see Q3). Diary stays empty. |
| TC-117-62 | Round trip at size | 1. Add 1,000 nights. 2. Export, import. | 1,000 nights, same content. |

## Edge: Empty diary

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-63 | No nights | 1. New user with no nights. 2. Click "Export CSV". | A file downloads with the header row only: `bedtime,wake_time,timezone,notes`. No data rows. |
| TC-117-64 | File name for empty diary | 1. As above, now = Mon 2 Mar 2026 10:00 Toronto. | File is `nightjar-diary-2026-03-02.csv`. |
| TC-117-65 | Minimum data: exactly one night | 1. Add one night. 2. Export. | Header plus one row. |
| TC-117-66 | All nights deleted | 1. Add 2 nights, delete both. 2. Export. | Header row only. |
| TC-117-67 | Button on an empty diary | 1. Open home page with no nights. | The "Export CSV" button is visible and enabled (the story does not say to hide it; see Q8). |

## Non-functional: 1,000 nights in under 2 seconds

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-68 | At the limit | 1. Add 1,000 nights (mix of zones, some with notes). 2. Click "Export CSV" and time to the file being offered. Repeat 5 times. | Every run takes under 2 seconds (see Q9 for where to measure). |
| TC-117-69 | Just under the limit | 1. Add 999 nights. 2. Time the export. | Under 2 seconds. |
| TC-117-70 | Just over the limit | 1. Add 1,001 nights. 2. Time the export. | No time is promised. Record it. A large jump compared with TC-117-68 is worth reporting. |
| TC-117-71 | Heavy notes | 1. Add 1,000 nights, each with a 500-character note with commas, quotes and line breaks. 2. Time the export. | Under 2 seconds. |
| TC-117-72 | Correct at size | 1. Export the 1,000-night diary. 2. Count rows. | 1,001 lines of records (1 header + 1,000), all nights present, oldest first. |

---

## Open questions

| # | Question | Cases affected | Who should answer |
|---|---|---|---|
| Q1 | What exactly goes in the `timezone` column: an IANA name (`America/Toronto`), an offset, or an abbreviation? The story names the column but not its format. | TC-117-25, 26, 31, 56, 57 | Product |
| Q2 | Where is "the same columns as the import" defined? No import spec is linked. The import's header, its accepted time format and its handling of ambiguous local times need confirming. | TC-117-14, 54 to 62 | Product |
| Q3 | Should importing a header-only file (empty export) succeed silently, show a message, or fail? | TC-117-61 | Product |
| Q4 | What order applies to two nights with the same "night of" date, and to nights from different zones whose "night of" date matches but whose instants differ? | TC-117-37, 38 | Product |
| Q5 | Notes starting with `=`, `+`, `-` or `@` can run as formulas when opened in a spreadsheet. AC5 says "exactly as entered". Should the export protect against this, and if so does that break AC5 and AC6? | TC-117-51 | Product |
| Q6 | Confirm the claims check does not apply to exported user notes (it covers NightJar copy). | TC-117-50 | Regulatory & Brand |
| Q7 | Which line ending separates rows (`\r\n` or `\n`), and is a UTF-8 byte-order mark expected for spreadsheet apps? This affects TC-117-44 and 53. | TC-117-42, 44, 53 | Product |
| Q8 | Should the button be shown or enabled when the diary is empty? The Edge case says it exports the header only, which suggests yes. | TC-117-67 | Product |
| Q9 | How is the 2 seconds measured (server response, or click to download complete), on what hardware, and with the diary in what state? | TC-117-68 to 72 | Product |
| Q10 | What does the export do for a night that has a bedtime but no wake time yet (still in progress)? The story doesn't say whether such nights exist or are exported. | AC3, AC6 (no case written) | Product |
| Q11 | What should the user see if the export fails (for example, server error)? Any copy needs to pass the claims check. | TC-117-11 | Product, Regulatory & Brand |
