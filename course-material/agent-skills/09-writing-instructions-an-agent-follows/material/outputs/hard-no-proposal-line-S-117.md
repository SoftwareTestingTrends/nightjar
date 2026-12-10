# Test cases: S-117 Export the diary as CSV

Story: [S-117](../stories/S-117.md). Traces to [BR-07](../requirements/BR-07.md).
Status: draft for review with Product. Written from the story and linked documents only.

## Test data

**User:** Sam, home zone `America/Toronto`.

**Diary A (standard):**

| Night of | Bedtime (local) | Wake (local) | Zone | Notes |
|---|---|---|---|---|
| Sat 28 Feb 2026 | Sun 1 Mar 00:25 | 07:30 | America/Toronto | `Read, then lights out` |
| Sun 1 Mar 2026 | Sun 1 Mar 23:10 | Mon 2 Mar 06:50 | America/Toronto | (empty) |
| Mon 2 Mar 2026 | Mon 2 Mar 22:45 | Tue 3 Mar 06:40 | America/Toronto | `Quiet night` |

**Diary B (awkward notes):** one night with each note below.

| Note | Value |
|---|---|
| N1 | `Tea, then bed` (comma) |
| N2 | `She said "sleep well"` (double quotes) |
| N3 | line 1, line break, line 2 (a two-line note) |
| N4 | `Café 😴 日本語 مرحبا` (accents, emoji, CJK, right-to-left) |
| N5 | `=1+1` and `@home` (starts with a spreadsheet formula character) |
| N6 | `  padded  ` (leading and trailing spaces) |
| N7 | a 5,000-character note |

**DST dates in 2026:** Toronto starts DST Sun 8 Mar (02:00 to 03:00) and ends Sun 1 Nov (02:00 to 01:00). London starts DST Sun 29 Mar (01:00 to 02:00) and ends Sun 25 Oct (02:00 to 01:00).

**"Now"** is stated in each case. The clock is injected, so tests do not depend on the real date.

---

## AC1: Export button and file name

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-1 | Button exists and downloads with the right name | 1. Load Diary A. 2. Now = Tue 3 Mar 2026 10:00 Toronto. 3. Open the home page and click "Export CSV". | A file `nightjar-diary-2026-03-03.csv` downloads. |
| TC-117-2 | Date is the user's local date, not UTC (evening, UTC is already tomorrow) | 1. Sam in Toronto. 2. Now = Tue 3 Mar 2026 23:30 Toronto (= 4 Mar 04:30 UTC). 3. Click Export. | File name is `nightjar-diary-2026-03-03.csv`. |
| TC-117-3 | Date is the user's local date (just after midnight, UTC is still yesterday) | 1. Sam in Toronto. 2. Now = Wed 4 Mar 2026 00:05 Toronto (= 05:05 UTC). 3. Click Export. | File name is `nightjar-diary-2026-03-04.csv`. |
| TC-117-4 | "Current" zone is used after Sam changes zone | 1. Switch Sam's current zone to Europe/London. 2. Now = Tue 3 Mar 2026 20:00 UTC (still 3 Mar in Toronto and London). Repeat with now = Tue 3 Mar 2026 23:30 Toronto = Wed 4 Mar 04:30 London. 3. Click Export each time. | First file: `...-2026-03-03.csv`. Second file: `...-2026-03-04.csv` (London date). |
| TC-117-5 | Single-digit month and day are zero-padded | 1. Now = Sun 1 Mar 2026 12:00 Toronto. 2. Export. | File name is `nightjar-diary-2026-03-01.csv`, not `2026-3-1`. |

## AC2: Header row and columns

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-6 | Header is exact | 1. Export Diary A. 2. Open the file in a plain-text editor. | Line 1 is exactly `bedtime,wake_time,timezone,notes`. Same names, same order, lowercase, no spaces. |
| TC-117-7 | One data row per night, four fields each | 1. Export Diary A. | 1 header + 3 data rows. Each row has 4 fields, including the night with empty notes (it ends in a trailing comma or an empty quoted field). |
| TC-117-8 | Header matches the import's columns | 1. Compare the exported header with the header the import accepts. | They are identical. (The import's spec is not in the story: see open question 1.) |

## AC3: ISO 8601 times with the night's own offset

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-9 | Standard time, Toronto, after midnight | 1. Export Diary A. | Row 1: bedtime `2026-03-01T00:25:00-05:00`, timezone `America/Toronto`. |
| TC-117-10 | Offset follows the night's zone, not Sam's current zone | 1. Add a night logged in Europe/London, 10 Mar 2026 23:00 to 11 Mar 07:00. 2. Switch Sam's current zone to America/Toronto. 3. Export. | London row uses `+00:00`. Toronto rows use `-05:00` or `-04:00` as that date requires. No row is shifted to the current zone. |
| TC-117-11 | Toronto spring-forward (8 Mar) | 1. Log a night: bed Sat 7 Mar 23:30, wake Sun 8 Mar 07:30 (Toronto). 2. Export. | Bedtime `2026-03-07T23:30:00-05:00`. Wake `2026-03-08T07:30:00-04:00`. The two offsets differ. |
| TC-117-12 | Toronto fall-back (1 Nov) | 1. Log a night: bed Sat 31 Oct 23:30, wake Sun 1 Nov 07:30 (Toronto). 2. Export. | Bedtime `2026-10-31T23:30:00-04:00`. Wake `2026-11-01T07:30:00-05:00`. |
| TC-117-13 | London clock changes (29 Mar and 25 Oct) | 1. Log nights bed 28 Mar 23:30 / wake 29 Mar 07:30, and bed 24 Oct 23:30 / wake 25 Oct 07:30 (London). 2. Export. | 28 Mar to 29 Mar: `+00:00` then `+01:00`. 24 Oct to 25 Oct: `+01:00` then `+00:00`. |
| TC-117-14 | Repeated hour on fall-back night (Toronto, 1 Nov 01:30 happens twice) | 1. Log bedtime at the second 01:30 (`-05:00`), wake 07:30. 2. Export. | Bedtime is `2026-11-01T01:30:00-05:00`, not `-04:00`. The stored instant is not moved by an hour. |
| TC-117-15 | Format details | 1. Export Diary A. | Every time has the `T` separator, seconds (`:00`), and a numeric offset. No `Z`, no zone names, no fractional seconds, no spaces. |

## AC4: Order, oldest "night of" first

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-16 | Entered out of order | 1. Add Diary A nights in the order 2 Mar, 28 Feb, 1 Mar. 2. Export. | Rows appear as night of 28 Feb, 1 Mar, 2 Mar. |
| TC-117-17 | After-midnight bedtime sorts by "night of", not by calendar date | 1. Night X: bed Sun 1 Mar 00:25 (night of Sat 28 Feb). 2. Night Y: bed Sat 28 Feb 23:50 (night of Sat 28 Feb is taken, so use Fri 27 Feb: bed Fri 27 Feb 23:50). 3. Night Z: bed Sun 1 Mar 23:10 (night of Sun 1 Mar). 4. Export. | Order is Y (27 Feb), X (28 Feb), Z (1 Mar). X is not placed as if it were "1 Mar", which would put it after Z's date neighbours incorrectly. |
| TC-117-18 | Order across a zone change | 1. Night P: Toronto, night of Sat 14 Mar, bed 23:00 (= 15 Mar 03:00 UTC). 2. Night Q: London, night of Sun 15 Mar, bed 23:00 (= 15 Mar 23:00 UTC). 3. Export. | P before Q. (Order within the same "night of" date across zones is open question 2.) |
| TC-117-19 | Order across year boundary and DST night | 1. Nights: 31 Dec 2025, 1 Jan 2026, 7 Mar 2026 and 8 Mar 2026 (Toronto). 2. Export. | Rows in that order. |

## AC5: Notes exactly as entered, standard CSV quoting

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-20 | Commas and quotes (N1, N2) | 1. Export Diary B (N1, N2). 2. Look at the raw text. | N1 appears as `"Tea, then bed"`. N2 appears as `"She said ""sleep well"""`. Rows still have 4 fields. |
| TC-117-21 | Line break (N3) | 1. Export. 2. Open in a CSV-aware reader (and a plain-text editor). | The note is in one quoted field with the line break inside it. The reader shows one row for the night, with the two lines intact. |
| TC-117-22 | Non-English text (N4) | 1. Export. 2. Open the file as UTF-8. | Accents, emoji, CJK and right-to-left text are identical to what was entered. No `?` or garbled characters. |
| TC-117-23 | Spaces, empty and long notes (N6, N7, empty) | 1. Export. | `  padded  ` keeps its spaces. A 5,000-character note is complete, not cut off. An empty note is an empty field, not the text `None`. |
| TC-117-24 | Formula-like text (N5) | 1. Export. 2. Open in a spreadsheet. | The file text is exactly `=1+1` and `@home` (as entered). Whether it needs protection against spreadsheet formulas is open question 3. |

## AC6: Round trip

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-25 | Diary A round trip | 1. Export Diary A. 2. Create a fresh user with an empty diary. 3. Import the file. 4. Compare the nights. | Same 3 nights: same bedtime and wake instants, same zones, same notes, same "night of" dates. |
| TC-117-26 | Diary B round trip | 1. Export Diary B. 2. Import into an empty diary. | Every note equals the original, byte for byte (commas, quotes, line break, non-English, leading and trailing spaces). |
| TC-117-27 | DST and zone round trip | 1. Diary with the nights from TC-117-11 to TC-117-14 and a London night. 2. Export, then import into an empty diary. | Same instants and zones. Duration of each night is unchanged (for example 8 h on the spring-forward night is 7 h, in both diaries). The usual bedtime (median of the last 14 nights, min 7) is the same before and after. |
| TC-117-28 | Second export is identical | 1. Export, import, and export again. 2. Compare the two files. | Files are identical except possibly the file name date. |

## Edge: empty diary

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-29 | No nights | 1. New user, no nights. 2. Click Export CSV. | A file is downloaded with the correct name, containing only `bedtime,wake_time,timezone,notes` and a line ending. No error message. |
| TC-117-30 | Minimum data: one night | 1. One night, empty note. 2. Export. | Header plus one row. |

## Non-functional: speed

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-31 | 1,000 nights | 1. Load 1,000 nights (mixed zones, notes of about 200 characters, some with commas and line breaks). 2. Time from the click to the end of the download. Repeat 5 times. | Every run under 2 seconds. |
| TC-117-32 | 999 / 1,000 / 1,001 nights | 1. Export diaries of each size. | All three succeed. All 1,000 or more nights are in the file (nothing is capped), and timing stays close to TC-117-31. |

---

## Open questions

| # | Question | Cases affected | Proposed answer | Who decides |
|---|---|---|---|---|
| 1 | The story says "same columns as the import" but no document defines the import (format, encoding, line endings, BOM, whether a blank `notes` is allowed). | TC-117-8, 22, 25 to 28 | Document the import format in the story or BR-07. Use UTF-8, no BOM, header required. | Product |
| 2 | For two nights with the same "night of" date in different zones (or a nap and a night), what is the tie-break? | TC-117-18 | Sort by "night of", then by bedtime instant. | Product |
| 3 | Should notes that start with `=`, `+`, `-` or `@` be protected from spreadsheet formulas? AC5 says "exactly as entered", which conflicts with adding a leading `'`. | TC-117-24 | Keep exact (AC5 wins) and accept the risk, or add a protected export option later. | Product |
| 4 | Line endings: `\r\n` (RFC 4180) or `\n`? | TC-117-6, 21, 29 | `\r\n`, as in RFC 4180. | Product |
| 5 | What should the export do for the repeated hour on 1 Nov, and for a bedtime in a skipped hour (8 Mar 02:30 Toronto)? The story only covers the offset that applied. | TC-117-11, 14 | Export the offset of the stored instant. A skipped-hour time can't be stored, so no case. | Product |
| 6 | Is a "night of" date exported anywhere? The columns have none, so it is derived on import. Is the rule (a bedtime before noon belongs to the previous date) the same on import? | TC-117-17, 25 | Derive it on import using the existing rule. | Product |
| 7 | Should the button label "Export CSV" and any success or error text go through the claims check? They make no health claim. | TC-117-1, 29 | Run the claims check on all new copy. Regulatory & Brand to confirm no register change is needed. | Regulatory & Brand |
| 8 | The story does not say what the user sees if the export fails (database error). | none yet | Show a short error and keep the page working. Add a case once the copy is agreed. | Product |
