# Test cases for S-117: Export the diary as CSV

Sources: [S-117](../stories/S-117.md), [BR-07](../requirements/BR-07.md), [claims policy](../claims.md). Expected results come only from these documents. Gaps are listed under "Open questions".

The export adds no new user-facing copy beyond the "Export CSV" button label, which contains no claims-register terms.

## Test data

**User A** lives in America/Toronto. The current zone is Toronto unless a case says otherwise. **User B** has an empty diary.

| Night | Bedtime (local) | Wake (local) | Zone | Note |
|---|---|---|---|---|
| N1 | 2026-03-01 00:25 | 2026-03-01 07:30 | America/Toronto | `Read a book` |
| N2 | 2026-03-07 23:30 | 2026-03-08 07:00 | America/Toronto | (blank) |
| N3 | 2026-03-08 23:15 | 2026-03-09 06:45 | America/Toronto | `Slept well` |
| N4 | 2026-03-28 23:40 | 2026-03-29 07:10 | Europe/London | `Before clocks change` |
| N5 | 2026-03-29 23:40 | 2026-03-30 07:10 | Europe/London | `After clocks change` |
| N6 | 2026-10-31 23:30 | 2026-11-01 07:30 | America/Toronto | `Night before fall back` |
| N7 | 2026-11-01 23:30 | 2026-11-02 07:30 | America/Toronto | `After fall back` |

DST dates used: Toronto springs forward 8 Mar 2026 (02:00 to 03:00) and falls back 1 Nov 2026 (02:00 to 01:00). London goes to BST 29 Mar 2026 (01:00 to 02:00) and back to GMT 25 Oct 2026.

**Awkward notes (N-notes):** `Tea, then bed`; `She said "goodnight"`; `Line one` + Enter + `Line two`; `Café, 睡眠, نوم, 😴`; `  padded  ` (two spaces each side); `=1+1`; `,`; `"`; a 2,000-character note.

**"Now" values:** NOW-1 = 2026-12-07 10:00 Toronto. NOW-2 = 2026-12-07 21:00 Toronto (= 2026-12-08 02:00 London). NOW-3 = 2026-12-31 23:59 Toronto. NOW-4 = 2027-01-01 00:00 Toronto.

## AC1: Button and file name

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-1 | Button downloads a correctly named file | 1. Log N1. 2. Open the home page at NOW-1. 3. Click "Export CSV". | The home page shows an "Export CSV" button. The file `nightjar-diary-2026-12-07.csv` downloads. |
| TC-117-2 | Date uses the current zone, not UTC or the night's zone | 1. Now = NOW-2, current zone Toronto: export. 2. Same instant, change current zone to Europe/London: export. | Toronto: `nightjar-diary-2026-12-07.csv`. London: `nightjar-diary-2026-12-08.csv`. |
| TC-117-3 | Midnight and year boundary | Export at NOW-3, then at NOW-4. | `nightjar-diary-2026-12-31.csv`, then `nightjar-diary-2027-01-01.csv`. |
| TC-117-4 | Padding and leap day | Export at 2027-03-05 and at 2028-02-29 (Toronto). | `nightjar-diary-2027-03-05.csv` and `nightjar-diary-2028-02-29.csv`. |
| TC-117-5 | DST change days | Export at 2026-03-08 03:30 Toronto and twice on 2026-11-01 (01:30 EDT, 01:30 EST). | Names carry `2026-03-08`, `2026-11-01`, `2026-11-01`. |

## AC2: Header and columns

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-6 | Header exact | Log N1 and N2. Export. Open as plain text. | Line 1 is exactly `bedtime,wake_time,timezone,notes`: lowercase, this order, no spaces, no extra columns. One record per night follows. |
| TC-117-7 | Timezone column is the night's zone | Export N1 and N4. | N1 timezone `America/Toronto`. N4 timezone `Europe/London`. |
| TC-117-8 | Blank note keeps the row | Export N2. | The N2 record still has four fields and an empty notes field. No placeholder such as `None`. |
| TC-117-9 | Opens in a spreadsheet | Open an export of N1 to N7 in a spreadsheet app. | Four columns with the header names, seven data rows. |

## AC3: Times with the night's own UTC offset

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-10 | Story example | Export N1. | bedtime `2026-03-01T00:25:00-05:00`; wake_time `2026-03-01T07:30:00-05:00`. |
| TC-117-11 | Toronto night that crosses spring-forward | Export N2. | bedtime `2026-03-07T23:30:00-05:00`; wake_time `2026-03-08T07:00:00-04:00`. |
| TC-117-12 | Toronto night after spring-forward | Export N3. | bedtime `2026-03-08T23:15:00-04:00`; wake_time `2026-03-09T06:45:00-04:00`. |
| TC-117-13 | Toronto night that crosses fall-back | Export N6 and N7. | N6 bedtime `2026-10-31T23:30:00-04:00`, wake `2026-11-01T07:30:00-05:00`. N7 both `-05:00`. |
| TC-117-14 | Ambiguous local time at fall-back | Log two nights with bedtime 01:30 on 1 Nov 2026 Toronto: one at the first 01:30 (EDT), one at the second (EST). Export. | `01:30:00-04:00` and `01:30:00-05:00`. Not the same offset twice. |
| TC-117-15 | London across GMT to BST | Export N4 and N5. | N4 bedtime `2026-03-28T23:40:00+00:00`, wake `2026-03-29T07:10:00+01:00`. N5 both `+01:00`. |
| TC-117-16 | London across BST to GMT | Log bed 2026-10-24 23:00, wake 2026-10-25 07:00, Europe/London. Export. | bedtime `...T23:00:00+01:00`; wake_time `...T07:00:00+00:00`. |
| TC-117-17 | Current zone differs from the night's zone | Log N1 in Toronto. Switch current zone to Europe/London. Export. | N1 is still `2026-03-01T00:25:00-05:00`, timezone `America/Toronto`. Nothing shifts to London time. |

## AC4: Order

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-18 | Oldest first | Log N7, N1, N4, N3 in that order. Export. | Rows in order N1, N3, N4, N7. |
| TC-117-19 | After-midnight bedtime sorts by "night of" | Log P: bed 2026-03-02 00:10 (night of 1 Mar). Log Q: bed 2026-03-01 22:00 Toronto, logged for the night of 28 Feb. Export. | Q first, then P, ordered by night-of date (see open question 2 for the definition). |
| TC-117-20 | Year boundary | Log nights of 31 Dec 2026 (bed 23:50) and 1 Jan 2027 (bed 23:50). Export. | 31 Dec row first, then 1 Jan. |
| TC-117-21 | Order across zones | Log R: bed 2026-06-01 23:00 Toronto (03:00 UTC 2 Jun). Log S: bed 2026-06-02 00:30 London (23:30 UTC 1 Jun), night of 1 Jun. Export. | Ordered by night-of date, then by the rule in open question 3. Order is not by the offset-bearing text. |

## AC5: Notes exactly as entered

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-22 | Commas and quotes | Notes `Tea, then bed` and `She said "goodnight"`. Export. Read raw text. | Raw: `"Tea, then bed"` and `"She said ""goodnight"""`. A standard CSV reader returns the originals. |
| TC-117-23 | Line break | Note `Line one` + Enter + `Line two`. Export. | The note sits in one quoted field. A CSV reader gives two lines in one field. The night is one record. |
| TC-117-24 | Non-English text | Note `Café, 睡眠, نوم, 😴`. Export, then open it. | All characters intact (encoding: open question 4). |
| TC-117-25 | Whitespace and lone punctuation | Notes `  padded  `, `,` and `"`. Export. | Spaces kept. Raw `","` and `""""`. Each round-trips unchanged. |
| TC-117-26 | Formula-like and long text | Notes `=1+1`, `+44 call`, `@home`, and the 2,000-character note. Export. | Each exported exactly as entered, with nothing added in front (open question 5). Long note not truncated. |

## AC6: Round trip

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-27 | Basic round trip | 1. Log N1 to N7. 2. Export. 3. Import the file into User B's empty diary. 4. Compare. | Same 7 nights: same instants, same zone per night, same notes, same order. No import errors. |
| TC-117-28 | DST nights keep their instants | Round-trip N2, N6 and the two TC-117-14 nights. | Each time is the same UTC instant as before. The two 01:30 nights stay distinct. |
| TC-117-29 | Awkward notes survive | Round-trip every note in the N-notes list. | Each note equals the original character for character. |
| TC-117-30 | Export again after import | Export User B's diary. Compare with the first file. | Identical except the date in the file name. |
| TC-117-31 | Importing while in another zone | Set User B's current zone to Europe/London, then import. | Nights keep their own zones. Nothing is shifted. |

## Edge: Empty diary

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-32 | No nights | User B clicks "Export CSV". | `nightjar-diary-<today>.csv` downloads containing only `bedtime,wake_time,timezone,notes`. No error. |
| TC-117-33 | Minimum data | Log only N1. Export. | Header plus exactly one record. |
| TC-117-34 | Header-only file imports | Import the TC-117-32 file into an empty diary. | Import does not fail and the diary stays empty (open question 7). |

## Non-functional: Performance

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-35 | 1,000 nights | Load 1,000 nights: mixed Toronto and London, DST nights, notes with commas and line breaks. Click "Export CSV". Time click to download offered. Repeat 3 times. | Each run under 2 seconds. File has the header plus 1,000 records. |
| TC-117-36 | Either side of 1,000 | Repeat with 999 and 1,001 nights. | Both under 2 seconds. No row dropped. |

## Open questions

| # | Question | Cases affected | Proposed answer | Who decides |
|---|---|---|---|---|
| 1 | AC2 says "same columns as the import", but no document describes the import or its rules (blank note, header). | TC-117-6, 8, 27 to 34 | Treat AC2 as the definition: header `bedtime,wake_time,timezone,notes`, blank note allowed. Add an import spec to the docs. | Product |
| 2 | What is "night of" for a bedtime after midnight? The story uses the term without defining it. | TC-117-18 to 21 | Bedtimes after midnight and before noon belong to the previous calendar date (as in S-116). | Product |
| 3 | Tie-break when two nights share a night-of date. | TC-117-21 | Earlier bedtime instant first. | Product |
| 4 | Character encoding, and is a byte-order mark added? Excel often needs one to show non-English text. | TC-117-24 | UTF-8 with no BOM, unless Product wants Excel-first behaviour. | Product |
| 5 | Notes starting with `=`, `+`, `-`, `@` can run as formulas in spreadsheets. AC5 says "exactly as entered". | TC-117-26 | Export as entered, per AC5. Product to accept the risk or change AC5. | Product |
| 6 | Are line breaks in notes kept as typed (including CR LF)? What ends each row? | TC-117-23 | Keep note text as typed. Rows end with CR LF (RFC 4180). | Product |
| 7 | Empty diary: download the header-only file, or show a message? What does import do with it? | TC-117-32, 34 | Download the header-only file (the Edge line). Import succeeds with 0 nights. | Product |
| 8 | If midnight passes between page load and click, which date names the file? | TC-117-3 | The date at the moment of the click. | Product |
| 9 | Are nights with no wake time yet exported? | AC2, AC6 | Export with an empty wake_time and let import accept it. | Product |
| 10 | How is "under 2 seconds" measured, and on what device? | TC-117-35, 36 | Click to download offered, on a standard laptop with the local app. | Product |
