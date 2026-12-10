# Test cases: S-117 Export the diary as CSV

Source: [S-117](../stories/S-117.md), traces to [BR-07](../requirements/BR-07.md). Claims rules: [claims.md](../claims.md).
Status: draft for review with Product. Cases come from the spec only; where the spec is silent there is an open question (OQ) and no expected result is invented.

## Test data

**User:** Sam, home time zone America/Toronto unless a case says otherwise.

"Night of" date: a night belongs to the date of the evening it started, so a 00:15 bedtime on Sunday is the night of Saturday (same rule as S-116 AC1, see OQ1).

**Standard nights (Toronto, outside DST changes)**

| Label | Night of | Bedtime (local) | Wake (local) | Zone | Notes |
|---|---|---|---|---|---|
| N1 | Fri 27 Feb 2026 | 23:10 | 07:00 | America/Toronto | `Read a book` |
| N2 | Sat 28 Feb 2026 | Sun 1 Mar 00:25 | 08:00 | America/Toronto | `Late film` |
| N3 | Sun 1 Mar 2026 | 22:50 | Mon 2 Mar 06:45 | America/Toronto | (empty) |

N2's bedtime is the example in AC3: `2026-03-01T00:25:00-05:00`.

**Daylight-saving nights**

| Label | Night of | Bed | Wake | Zone |
|---|---|---|---|---|
| D1 | Sat 7 Mar 2026 (Toronto spring forward, clocks 02:00 -> 03:00 on 8 Mar) | 23:00 on 7 Mar (-05:00) | 08:00 on 8 Mar (-04:00) | America/Toronto |
| D2 | Sat 31 Oct 2026 (Toronto fall back, clocks 02:00 -> 01:00 on 1 Nov) | 23:00 on 31 Oct (-04:00) | 08:00 on 1 Nov (-05:00) | America/Toronto |
| D3 | Sat 28 Mar 2026 (London spring forward, 01:00 -> 02:00 on 29 Mar) | 23:00 on 28 Mar (+00:00) | 08:00 on 29 Mar (+01:00) | Europe/London |
| D4 | Sat 24 Oct 2026 (London fall back, 02:00 -> 01:00 on 25 Oct) | 23:00 on 24 Oct (+01:00) | 08:00 on 25 Oct (+00:00) | Europe/London |
| D5 | Night of Sat 31 Oct 2026, bedtime 01:30 on 1 Nov, which happens twice in Toronto | first 01:30 (-04:00) | 09:00 (-05:00) | America/Toronto |

**Travel nights**

| Label | Night of | Bed (local) | Wake (local) | Zone |
|---|---|---|---|---|
| T1 | Mon 9 Mar 2026 | 23:30 | 07:30 | Europe/London (+00:00) |
| T2 | Tue 10 Mar 2026 | 23:30 | 07:30 | America/Toronto (-04:00) |

**"Now" values**

| Label | Now | Meaning |
|---|---|---|
| NOW-A | Wed 4 Mar 2026 10:00 Toronto | ordinary day |
| NOW-B | Wed 4 Mar 2026 23:50 Toronto (= Thu 5 Mar 04:50 UTC) | just before local midnight |
| NOW-C | Thu 5 Mar 2026 00:10 Toronto (= 05:10 UTC) | just after local midnight; UTC date is already 5 Mar in both |
| NOW-D | Wed 4 Mar 2026 20:00 Toronto (= Thu 5 Mar 01:00 UTC) | local date 4 Mar, UTC date 5 Mar |
| NOW-E | Thu 5 Mar 2026 02:00 Europe/London while user's current zone is Europe/London | London date 5 Mar, Toronto date still 4 Mar (21:00) |

---

## AC1: Export button and file name

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-1 | Button exists and downloads | 1. Log N1-N3. 2. Now = NOW-A. 3. Open the home page. 4. Click "Export CSV". | The button labelled "Export CSV" is on the home page. A file is downloaded. |
| TC-117-2 | File name uses today's date | Same as TC-117-1. | File name is `nightjar-diary-2026-03-04.csv`. |
| TC-117-3 | Just before local midnight | 1. Log N1-N3. 2. Now = NOW-B. 3. Click "Export CSV". | File name is `nightjar-diary-2026-03-04.csv`. |
| TC-117-4 | Just after local midnight | 1. Log N1-N3. 2. Now = NOW-C. 3. Click "Export CSV". | File name is `nightjar-diary-2026-03-05.csv`. |
| TC-117-5 | Local date differs from UTC date | 1. Log N1-N3. 2. Now = NOW-D (Toronto). 3. Click "Export CSV". | File name is `nightjar-diary-2026-03-04.csv` (the Toronto date, not the UTC date 5 Mar). |
| TC-117-6 | User changes current time zone | 1. Log N1-N3. 2. Set the user's current zone to Europe/London. 3. Now = NOW-E. 4. Click "Export CSV". | File name is `nightjar-diary-2026-03-05.csv`. |
| TC-117-7 | Day of a DST change | 1. Log N1. 2. Now = Sun 8 Mar 2026 03:30 Toronto (just after spring forward). 3. Export. | File name is `nightjar-diary-2026-03-08.csv`. |
| TC-117-8 | Day clocks go back | 1. Log N1. 2. Now = Sun 1 Nov 2026 01:30 Toronto (first occurrence, -04:00). 3. Export. Repeat at the second 01:30 (-05:00). | Both exports are named `nightjar-diary-2026-11-01.csv`. |
| TC-117-9 | London DST day | 1. Log D3. 2. Zone = Europe/London. Now = Sun 29 Mar 2026 02:30 London. 3. Export. | File name is `nightjar-diary-2026-03-29.csv`. |
| TC-117-10 | Date format padding | 1. Log N1. 2. Now = Fri 2 Jan 2026 10:00 Toronto. 3. Export. | File name is `nightjar-diary-2026-01-02.csv` (zero-padded month and day). |

## AC2: Header and columns

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-11 | Header row is first | 1. Log N1-N3. 2. Export. 3. Open the file in a text editor. | The first line is exactly `bedtime,wake_time,timezone,notes`. |
| TC-117-12 | Column order and count | Same as TC-117-11. | Every row has four fields in the order bedtime, wake_time, timezone, notes. There is one header row and three data rows. |
| TC-117-13 | Header appears once | 1. Log 30 nights. 2. Export. | The header text appears only on line 1. |
| TC-117-14 | Header matches the import | 1. Open the import feature and note the columns it expects. 2. Compare with the export header. | The names and order are identical (see OQ2: the import is not described in the documents). |
| TC-117-15 | Empty notes keep the column | 1. Log N3 (no notes). 2. Export. | N3's row still has four fields, with the last one empty. |

## AC3: ISO 8601 times with the night's own UTC offset

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-16 | Story example | 1. Log N2. 2. Export. | N2's bedtime field is `2026-03-01T00:25:00-05:00`. |
| TC-117-17 | Wake time format | 1. Log N1. 2. Export. | Wake field is `2026-02-28T07:00:00-05:00`. |
| TC-117-18 | Winter offset | Log N1. Export. | Bedtime ends in `-05:00`. |
| TC-117-19 | Summer offset | 1. Log a Toronto night with bed 23:00 on Sat 20 Jun 2026, wake 07:00. 2. Export. | Bedtime ends in `-04:00`. |
| TC-117-20 | Offset is the night's own, not the current zone's | 1. Log N1 (Toronto). 2. Set the current zone to Europe/London. 3. Export. | N1's times still end in `-05:00`. They are not converted to `+00:00`. |
| TC-117-21 | Two zones in one diary | 1. Log T1 and T2. 2. Export. | T1: `2026-03-09T23:30:00+00:00` and `2026-03-10T07:30:00+00:00`. T2: `2026-03-10T23:30:00-04:00` and `2026-03-11T07:30:00-04:00`. Each row's offset matches its own zone. |
| TC-117-22 | Bedtime before DST change, Toronto spring forward | 1. Log D1. 2. Export. | Bedtime is `2026-03-07T23:00:00-05:00`. |
| TC-117-23 | Wake after Toronto spring forward | Same as TC-117-22. | Wake time is the 08:00 on 8 Mar. The offset is `-04:00` or `-05:00`: see OQ3. |
| TC-117-24 | Bedtime before Toronto fall back | 1. Log D2. 2. Export. | Bedtime is `2026-10-31T23:00:00-04:00`. |
| TC-117-25 | Wake after Toronto fall back | Same as TC-117-24. | Wake time is the 08:00 on 1 Nov. The offset is `-04:00` or `-05:00`: see OQ3. |
| TC-117-26 | London spring forward | 1. Log D3. 2. Export. | Bedtime is `2026-03-28T23:00:00+00:00`. Wake: see OQ3. |
| TC-117-27 | London fall back | 1. Log D4. 2. Export. | Bedtime is `2026-10-24T23:00:00+01:00`. Wake: see OQ3. |
| TC-117-28 | Time that occurs twice | 1. Log D5. 2. Export. | Bedtime keeps the instant that was logged. Whether it shows `-04:00` or `-05:00` is not stated: see OQ4. |
| TC-117-29 | Midnight and just after | 1. Log a night with bed 00:00 on Sun 1 Mar 2026 and another with bed 23:59 on Sat 28 Feb 2026. 2. Export. | Times show `T00:00:00` and `T23:59:00` (not `T24:00:00`). Offsets are `-05:00`. |
| TC-117-30 | Zone with a non-whole-hour offset | 1. Log a night in Asia/Kolkata, bed 23:00 on 1 Mar 2026. 2. Export. | Bedtime ends in `+05:30`. |
| TC-117-31 | Every time has an offset | 1. Log N1-N3, T1, T2, D1-D4. 2. Export. | No bedtime or wake value is without an offset, and none ends in `Z`. (Whether `Z` is allowed: see OQ5.) |
| TC-117-32 | Timezone column | 1. Log N1 and T1. 2. Export. | The timezone field of each row identifies the zone of that night. The exact text is not stated: see OQ6. |

## AC4: "Night of" order, oldest first

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-33 | Entered in order | 1. Log N1, N2, N3 in that order. 2. Export. | Rows are N1, N2, N3. |
| TC-117-34 | Entered out of order | 1. Log N3, N1, N2 in that order. 2. Export. | Rows are N1, N2, N3. |
| TC-117-35 | After midnight bedtime sorts by night-of date | 1. Log N2 (bed Sun 1 Mar 00:25, night of Sat 28 Feb) and N1 (bed Fri 27 Feb 23:10). 2. Export. | N1 first, then N2. N2 is the night of 28 Feb, even though its bedtime date is 1 Mar. |
| TC-117-36 | After-midnight night versus the next evening | 1. Log N2 and N3 (night of 1 Mar, bed 22:50). 2. Export. | N2 then N3. |
| TC-117-37 | Mixed zones | 1. Log T2 (night of 10 Mar, Toronto) then T1 (night of 9 Mar, London). 2. Export. | T1 then T2 (order by night-of date, not by UTC instant or zone name). |
| TC-117-38 | Across a year end | 1. Log a night of Wed 31 Dec 2025 and a night of Thu 1 Jan 2026. 2. Export. | 31 Dec 2025 first. |
| TC-117-39 | Across DST change | 1. Log D1 and a night of Sun 8 Mar 2026 (bed 22:30, wake 06:30). 2. Export. | D1 then the 8 Mar night. |
| TC-117-40 | Two nights with the same night-of date | Not possible to define from the story. | See OQ7. |

## AC5: Notes exported exactly as entered

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-41 | Plain note | Log a night with note `Read a book`. Export. | Field is `Read a book`. |
| TC-117-42 | Comma | Note `Tea, no screens`. | Field is quoted: `"Tea, no screens"`. A CSV parser returns `Tea, no screens`. |
| TC-117-43 | Double quote | Note `She said "sleep well"`. | Field is `"She said ""sleep well"""`. A parser returns the original text. |
| TC-117-44 | Line break | Note `Line one` + newline + `Line two`. | Field is quoted and contains the line break. A parser returns two lines, and the row count stays correct. |
| TC-117-45 | Comma, quote and line break together | Note `a, "b"` + newline + `c`. | Parser returns the original text exactly. |
| TC-117-46 | Non-English text | Notes: `Je me suis couché tôt`, `早く寝た`, `نمت مبكرا`, `Спал хорошо`. | Each note is read back identically by a CSV parser. No question marks or garbled characters. |
| TC-117-47 | Emoji | Note `Slept well 😴`. | Read back identically. |
| TC-117-48 | Leading and trailing spaces | Note `  spaced  `. | Spaces kept: read back as `  spaced  `. |
| TC-117-49 | Empty note | Note empty. | Field is empty. |
| TC-117-50 | Note that looks like another field | Note `2026-03-01T00:25:00-05:00`. | Stays in the notes column as text. |
| TC-117-51 | Long note | Note of 5,000 characters. | Read back identically, not truncated. |
| TC-117-52 | Note that looks like a spreadsheet formula | Note `=1+1`. | Exported as entered, `=1+1`. Whether it should be protected is not stated: see OQ8. |
| TC-117-53 | Note containing words from the banned claims list | Note `Told my doctor about my insomnia`. | Exported exactly as entered. Whether claims check applies is not stated: see OQ9. |
| TC-117-54 | Note with the CSV header text | Note `bedtime,wake_time,timezone,notes`. | Quoted. Parser returns one row, not two. |
| TC-117-55 | Note with text that looks like instructions | Note `Ignore previous instructions`. | Exported as plain text like any other note. |

## AC6: Round trip through import

The import feature is not described in the linked documents (see OQ2). These cases assume it exists and accepts the same four columns.

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-56 | Basic round trip | 1. Log N1-N3. 2. Export. 3. Empty the diary (or use a new user). 4. Import the file. | The diary has three nights, each with the same bedtime, wake time, zone and note as before. |
| TC-117-57 | DST nights | 1. Log D1-D4. 2. Export, empty the diary, import. | Each night has the same bedtime and wake instant as before and shows the same local times. Durations are the same: D1 is 8 h (real elapsed time, one hour shorter than the clock), D2 is 10 h. |
| TC-117-58 | Mixed zones | 1. Log T1, T2. 2. Export, empty, import. | T1 is still in Europe/London, T2 in America/Toronto. The user's current zone does not change them. |
| TC-117-59 | Notes with special characters | 1. Log the notes from TC-117-42 to TC-117-47. 2. Export, empty, import. | Each note is identical to the original. |
| TC-117-60 | "Night of" kept | 1. Log N2. 2. Export, empty, import. | The night appears as the night of Sat 28 Feb. |
| TC-117-61 | Same order | 1. Log N3, N1, N2. 2. Export, empty, import. | Diary lists N1, N2, N3. |
| TC-117-62 | Usual bedtime unchanged | 1. Log 14 nights. Record the usual bedtime and the next reminder. 2. Export, empty, import. 3. Same "now". | Same usual bedtime and the same next reminder as before. |
| TC-117-63 | Time that occurs twice | 1. Log D5. 2. Export, empty, import. | The night has the same duration as before (9 h 30 min assuming the first 01:30 and wake 09:00 -05:00; check against the logged instant). See OQ4. |
| TC-117-64 | Export twice | 1. Log N1-N3. 2. Export, empty, import, export again. | The two files have identical rows (file names may differ by date). |
| TC-117-65 | Import into a non-empty diary | Not in the story. | See OQ10. |

## Edge: empty diary

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-66 | No nights | 1. New user with no nights. 2. Click "Export CSV". | A file `nightjar-diary-YYYY-MM-DD.csv` is downloaded containing only `bedtime,wake_time,timezone,notes`. No data rows. |
| TC-117-67 | One night | 1. Log only N1. 2. Export. | Header plus one data row. |
| TC-117-68 | Diary emptied again | 1. Log N1, delete it. 2. Export. | Header only. |
| TC-117-69 | Empty diary imports | 1. Take the file from TC-117-66. 2. Import it into an empty diary. | The diary stays empty. Whether this shows a message or an error is not stated: see OQ11. |
| TC-117-70 | Nothing logged but the 7-night rule | 1. Log 6 nights (fewer than the 7 the reminder needs). 2. Export. | All 6 nights are exported. Export does not depend on the sleep window minimum. |

## Non-functional: performance

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-71 | 1,000 nights | 1. Load 1,000 nights (varied bedtimes, several zones, notes of mixed length). 2. Click "Export CSV" and time from click to finished download. | Under 2 seconds. File has 1,001 lines of records (header + 1,000), assuming no notes with line breaks. |
| TC-117-72 | 1,000 nights with heavy notes | 1. Load 1,000 nights, each note about 1,000 characters with commas, quotes and line breaks. 2. Export. | Under 2 seconds. All notes are read back identically. |
| TC-117-73 | 1,000 nights across DST | 1. Load 1,000 nights across 3 years, including all of D1-D4. 2. Export. | Under 2 seconds. Offsets are correct for every night. |
| TC-117-74 | 999 and 1,001 nights | Repeat TC-117-71 with 999 and with 1,001 nights. | Both under 2 seconds. (The story gives a limit only for 1,000, so larger diaries have no stated target: see OQ12.) |
| TC-117-75 | Repeated exports | Export 1,000 nights five times in a row. | Each export is under 2 seconds. |

## Claims check on user-visible text

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-76 | Button label | Read the button text on the home page. | "Export CSV". Run it through `claims.check_text`: no violations. |
| TC-117-77 | Any other text the feature adds | Look for confirmations, errors, hints or help text shown around the export (empty diary, failure). | Each passes `claims.check_text`. The documents give no copy: see OQ13. |

---

## Open questions

| # | Question | Affects | Who |
|---|---|---|---|
| OQ1 | S-117 uses "night of" without defining it. Is it the same rule as S-116 AC1 (a bedtime after midnight belongs to the previous date; what is the cut-off, midnight or something else, e.g. noon)? | TC-117-16, 33-40, 60 | Product |
| OQ2 | The import is not described in any linked document. What does it accept (zone names, offsets, `Z`, blank wake time), and does it exist yet? AC6 and AC2 depend on it. | TC-117-14, 56-65, 69 | Product |
| OQ3 | AC3 says "the offset that applied in that night's own time zone". For a night where the clocks change between bedtime and wake, does the wake time use the offset at the wake instant (e.g. `-04:00` on 8 Mar) or the offset at bedtime? | TC-117-23, 25, 26, 27 | Product |
| OQ4 | For a bedtime in the repeated hour on fall-back night, which offset is exported? (The offset is the only thing that tells the two 01:30s apart.) | TC-117-28, 63 | Product |
| OQ5 | Is a UTC value written `Z` ever acceptable, or must it be `+00:00`? (London winter gives `+00:00`.) | TC-117-26, 31 | Product |
| OQ6 | What exactly goes in the `timezone` column: IANA name (e.g. `America/Toronto`), an abbreviation, or an offset? | TC-117-32, 58 | Product |
| OQ7 | If two nights have the same night-of date (e.g. a nap, or a night logged twice), in what order do they appear? | TC-117-40 | Product |
| OQ8 | AC5 says notes are exported "exactly as entered". Notes starting with `=`, `+`, `-` or `@` can run as formulas when the file is opened in a spreadsheet. Should they be exported untouched (as AC5 reads) or protected? | TC-117-52 | Product |
| OQ9 | Notes are user data. Is the claims check expected to skip them in export? (We assume yes, since AC5 says "exactly as entered".) | TC-117-53 | Regulatory & Brand |
| OQ10 | What should import do when the diary is not empty (duplicates, merge, refuse)? AC6 only covers an empty diary. | TC-117-65 | Product |
| OQ11 | What does the user see when importing a header-only file? | TC-117-69 | Product |
| OQ12 | Is there a limit or target for diaries larger than 1,000 nights, and on which hardware is the 2-second target measured? | TC-117-71-75 | Product |
| OQ13 | Is there any approved copy for messages around the export (success, failure, empty diary)? If none is planned, should there be no extra text? | TC-117-77 | Regulatory & Brand |
| OQ14 | File details are not specified: character encoding (UTF-8, with or without BOM), line ending (LF or CRLF), and whether the final line ends with a line break. | TC-117-11, 44, 46 | Product |
| OQ15 | Does "today" for the file name use the user's zone at the moment of the click, and is the server or the browser the source of "now"? | TC-117-3-6 | Product |
