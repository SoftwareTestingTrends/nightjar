# Test cases: S-117 Export the diary as CSV

| Field | Value |
|---|---|
| Story | [S-117](../stories/S-117.md) (traces to [BR-07](../requirements/BR-07.md)) |
| Status | Draft for review with Product |
| Prepared | 2026-12-07 |
| Reviewers | Tester, Product owner (Priya N.) |

## How to read this document

These cases are written before development. "Then" is what the user sees, or finds in the downloaded file.
Numbers were worked out by hand and the working is shown, so you can check the arithmetic and disagree with a figure.
Cases marked **Blocked by Qn** cannot be settled until Product answers question n. The expected result shown there is only our assumption.

Clock changes in 2026: Toronto goes forward Sun 8 Mar and back Sun 1 Nov. London goes forward Sun 29 Mar and back Sun 25 Oct.
Toronto is UTC-5 in winter and UTC-4 in summer. London is UTC+0 in winter and UTC+1 in summer.

## Questions for Product

**Q1. Spaces around notes (AC5 vs AC6).**
AC5: "exported exactly as entered". AC6: "importing an exported file ... gives the same nights".
The existing import trims spaces at the start and end of notes. A note typed as `  slept badly ` would be exported with its spaces and come back as `slept badly`.
- Reading A: import is changed to keep spaces, so both ACs hold.
- Reading B: import keeps trimming, so AC6 fails for such notes (or AC5 must say "except outer spaces").
- Assumed: A. Changes TC-117-21 and TC-117-23.

**Q2. File format details (AC2).** The story does not say whether the file starts with a byte-order mark (some spreadsheet apps want one, other apps show a stray character), or which line ending is used.
- Assumed: no mark, standard CSV line endings. The import accepts a file with or without a mark. Changes TC-117-5.

**Q3. Zero offset (AC3).** The example shows `-05:00`. In London in winter the offset is zero.
- Reading A: `+00:00`. Reading B: `Z`.
- Assumed: A, matching the example's shape. Changes TC-117-10 and TC-117-12.

**Q4. Two nights with the same "night of" date (AC4).** "Oldest first" gives no tie rule. This can happen with two zones logged for one evening, or a duplicate entry.
- Assumed: earlier bedtime first. Changes TC-117-15.

**Q5. Notes that look like spreadsheet formulas (AC5).** A note such as `=1+1` or `@home` can run as a formula when the file is opened in a spreadsheet. Making it safe means altering the note, which contradicts "exactly as entered".
- Assumed: export exactly as entered and accept the risk. Changes TC-117-22.

**Q6. Speed target (Non-functional).** "Under 2 seconds": on what machine, and does it include the browser download?
- Assumed: time for the app to produce the file, on a normal development laptop. Changes TC-117-27.

**Q7. Empty diary and the button (Edge).** Is the button shown when there are no nights?
- Assumed: yes, and it works. Changes TC-117-26.

**Q8. Seconds in times (AC3).** The example has `:00` seconds. We assume entries are whole minutes and times are always written with seconds. No case depends on this unless Product disagrees.

## Coverage

| Story line | Cases | Notes |
|---|---|---|
| AC1 button and file name | TC-117-1, 2, 3 | |
| AC2 header and columns | TC-117-4, 5 | TC-117-5 blocked by Q2 |
| AC3 ISO times with the night's own offset | TC-117-6 to 12 | Toronto and London DST covered. TC-117-10 and 12 depend on Q3 |
| AC4 oldest first | TC-117-13, 14, 15 | TC-117-15 blocked by Q4 |
| AC5 notes exactly as entered | TC-117-16 to 22 | TC-117-21 blocked by Q1, TC-117-22 by Q5 |
| AC6 round trip | TC-117-23, 24, 25 | TC-117-23 depends on Q1 |
| Edge: empty diary | TC-117-26 | Q7 |
| Non-functional: 1,000 nights under 2 s | TC-117-27 | Q6 |
| Not in the story: export only reads | TC-117-28 | Added by the tester |

## Cases

### AC1: button and file name

### TC-117-1 · Export button downloads a named file
- **Covers:** AC1 (proposed test id T-117-1)
- **Priority:** High
- **Given:** User zone America/Toronto. Today is Tue 10 Mar 2026, 10:00 local. The diary has 3 nights.
- **When:** She opens the home page and selects "Export CSV".
- **Then:** The browser downloads a file rather than showing it on screen. The file is named `nightjar-diary-2026-03-10.csv`. The page she was on is unchanged.
- **Why this case:** The basic promise of the story.

### TC-117-2 · File name uses the user's date, not the UTC date
- **Covers:** AC1 (T-117-1)
- **Priority:** High
- **Given:** Zone America/Toronto. Now is Tue 10 Mar 2026, 23:30 local (UTC-4, clocks went forward on 8 Mar).
  Working: 23:30 + 4 h = 03:30 on 11 Mar in UTC.
- **When:** She exports.
- **Then:** The file is named `nightjar-diary-2026-03-10.csv`, not 2026-03-11.
- **Why this case:** Late evening is when a bedtime app is used, and the UTC date is already tomorrow.

### TC-117-3 · File name follows the current zone, not the zone of past nights
- **Covers:** AC1 (T-117-1)
- **Priority:** High
- **Given:** All nights were logged in America/Toronto. The user has since moved to Pacific/Auckland (UTC+13 in March). The moment is 12:00 UTC on 10 Mar 2026.
  Working: 12:00 + 13 h = 01:00 on 11 Mar in Auckland. In Toronto it would be 08:00 on 10 Mar.
- **When:** She exports.
- **Then:** The file is named `nightjar-diary-2026-03-11.csv`.
- **Why this case:** AC1 says "current time zone". The zone of past nights must not leak in.

### AC2: header and columns

### TC-117-4 · Header row is exact
- **Covers:** AC2 (T-117-2)
- **Priority:** High
- **Given:** A diary with 2 nights.
- **When:** She exports and opens the file in a plain text editor.
- **Then:** Line 1 is exactly `bedtime,wake_time,timezone,notes`, in that order, with no extra columns (no id, no duration). Lines 2 and 3 are the two nights.
- **Why this case:** The import needs these columns, so a renamed or extra column breaks moving data to another app.

### TC-117-5 · Plain-text details of the file
- **Covers:** AC2 (T-117-2)
- **Priority:** Low
- **Blocked by:** Q2
- **Given:** A diary with 1 night.
- **When:** She opens the file in a plain text editor.
- **Then (assumed):** The first characters are `bedtime`, with no hidden mark before them. Every line ends the same way.
- **Why this case:** Hidden characters show up as junk in some apps.

### AC3: times with the night's own offset

### TC-117-6 · Winter night in Toronto (the story's example)
- **Covers:** AC3 (T-117-3)
- **Priority:** High
- **Given:** Zone America/Toronto. Bed 1 Mar 2026 at 00:25 local, wake 07:55 local, no note.
- **When:** She exports.
- **Then:** The row is `2026-03-01T00:25:00-05:00,2026-03-01T07:55:00-05:00,America/Toronto,`.
  Working: 1 Mar is before the 8 Mar change, so Toronto is UTC-5.
- **Why this case:** Matches the story's own example, with a bedtime just after midnight.

### TC-117-7 · Summer night in the same zone has a different offset
- **Covers:** AC3 (T-117-3)
- **Priority:** Medium
- **Given:** America/Toronto. Bed 15 Jul 2026 at 23:00, wake 16 Jul at 07:00.
- **When:** She exports.
- **Then:** `2026-07-15T23:00:00-04:00,2026-07-16T07:00:00-04:00,America/Toronto,`.
- **Why this case:** Guards against one fixed offset for the whole diary.

### TC-117-8 · Toronto night when clocks go forward
- **Covers:** AC3 (T-117-3)
- **Priority:** High
- **Given:** America/Toronto. Bed Sat 7 Mar 2026 at 23:00, wake Sun 8 Mar at 07:00 (clock times).
- **When:** She exports.
- **Then:** `2026-03-07T23:00:00-05:00,2026-03-08T07:00:00-04:00,America/Toronto,`. The offset changes within the row.
  Working: 23:00 EST = 04:00 UTC. 07:00 EDT = 11:00 UTC. Elapsed 7 h, though the clocks show 8 h.
- **Why this case:** Wake time falls after the change, so it needs a different offset from bedtime.

### TC-117-9 · Toronto night when clocks go back
- **Covers:** AC3 (T-117-3)
- **Priority:** High
- **Given:** America/Toronto. Bed Sat 31 Oct 2026 at 23:00, wake Sun 1 Nov at 07:00 (clock times).
- **When:** She exports.
- **Then:** `2026-10-31T23:00:00-04:00,2026-11-01T07:00:00-05:00,America/Toronto,`.
  Working: 23:00 EDT = 03:00 UTC on 1 Nov. 07:00 EST = 12:00 UTC. Elapsed 9 h, clocks show 8 h.
- **Why this case:** Mirror of the previous case.

### TC-117-10 · London nights across both changes
- **Covers:** AC3 (T-117-3)
- **Priority:** High
- **Blocked by:** Q3 (offset text only)
- **Given:** Two nights in Europe/London.

| Night | Bed | Wake |
|---|---|---|
| Sat 28 Mar 2026 | 23:30 | Sun 29 Mar 07:30 |
| Sat 24 Oct 2026 | 23:30 | Sun 25 Oct 07:30 |

- **When:** She exports.
- **Then:**
  - `2026-03-28T23:30:00+00:00,2026-03-29T07:30:00+01:00,Europe/London,` (23:30 UTC to 06:30 UTC = 7 h).
  - `2026-10-24T23:30:00+01:00,2026-10-25T07:30:00+00:00,Europe/London,` (22:30 UTC to 07:30 UTC = 9 h).
- **Why this case:** London changes at a different hour from Toronto, and the story names both cities.

### TC-117-11 · Bedtime in the repeated hour on the clock-back night
- **Covers:** AC3 (T-117-3)
- **Priority:** Medium
- **Given:** America/Toronto. On 1 Nov 2026 the hour from 01:00 to 02:00 happens twice. Two nights, both with bedtime 01:30 on 1 Nov (night of 31 Oct) and wake 07:00 on 1 Nov. The first was logged at the first 01:30 (UTC-4), the second at the second 01:30 (UTC-5).
- **When:** She exports.
- **Then:**
  - First: `2026-11-01T01:30:00-04:00,2026-11-01T07:00:00-05:00,...` (05:30 UTC to 12:00 UTC = 6 h 30).
  - Second: `2026-11-01T01:30:00-05:00,2026-11-01T07:00:00-05:00,...` (06:30 UTC to 12:00 UTC = 5 h 30).
  The two bedtimes must differ in offset.
- **Why this case:** The same clock text appears twice and only the offset tells them apart.

### TC-117-12 · Zero offset in London winter
- **Covers:** AC3 (T-117-3)
- **Priority:** Low
- **Blocked by:** Q3
- **Given:** Europe/London. Bed 10 Jan 2026 at 23:00, wake 11 Jan at 07:00.
- **When:** She exports.
- **Then (assumed):** `2026-01-10T23:00:00+00:00,2026-01-11T07:00:00+00:00,Europe/London,`.
- **Why this case:** Product must pick `+00:00` or `Z`.

### AC4: order

### TC-117-13 · Nights entered out of order come out oldest first
- **Covers:** AC4 (T-117-4)
- **Priority:** High
- **Given:** Toronto. Added in this order: night of 5 Mar (bed 23:00), night of 3 Mar (bed 22:30), night of 4 Mar (bed 23:45).
- **When:** She exports.
- **Then:** Rows appear for the night of 3 Mar, then 4 Mar, then 5 Mar.
- **Why this case:** Entry order is not night order. The page may show newest first, but the file must not.

### TC-117-14 · A bedtime after midnight sits with the right night
- **Covers:** AC4 (T-117-4)
- **Priority:** High
- **Given:** Toronto, winter. Three nights, added in this order:
  - Tue 3 Mar, bed 23:00 (night of 3 Mar)
  - Tue 3 Mar, bed 00:15 (night of 2 Mar)
  - Sun 1 Mar, bed 23:30 (night of 1 Mar)
- **When:** She exports.
- **Then:** Order is bed 1 Mar 23:30, then bed 3 Mar 00:15, then bed 3 Mar 23:00.
  Working: 00:15 on 3 Mar belongs to the evening of 2 Mar, so it sits between the other two. Sorting by time of day alone (00:15 first) would be wrong.
- **Why this case:** Guards the 23:30 versus 00:30 mistake.

### TC-117-15 · Two nights with the same night-of date
- **Covers:** AC4 (T-117-4)
- **Priority:** Medium
- **Blocked by:** Q4
- **Given:** Two entries for the evening of 5 Mar 2026: Pacific/Auckland bed 23:00 on 5 Mar (= 10:00 UTC on 5 Mar) and America/Toronto bed 23:00 on 5 Mar (= 04:00 UTC on 6 Mar).
- **When:** She exports.
- **Then (assumed):** Auckland row first (earlier moment), Toronto row second.
- **Why this case:** The story has no tie rule, and a travelling user can create this.

### AC5: notes

### TC-117-16 · Note with a comma
- **Covers:** AC5 (T-117-5)
- **Priority:** Medium
- **Given:** One night with note `Read for a while, then slept.`
- **When:** She exports.
- **Then:** The note is the last field, in quotes: `"Read for a while, then slept."`. A spreadsheet shows it in one cell.
- **Why this case:** Commas are the most common way to break a CSV.

### TC-117-17 · Quote marks in a note
- **Covers:** AC5 (T-117-5)
- **Priority:** High
- **Given:** Note: `He said "wait", then left`.
- **When:** She exports.
- **Then:** The field is `"He said ""wait"", then left"` (each quote doubled, whole field in quotes). A spreadsheet shows `He said "wait", then left`.
- **Why this case:** Standard CSV quoting.

### TC-117-18 · Line break in a note
- **Covers:** AC5 (T-117-5)
- **Priority:** High
- **Given:** A note typed over two lines: `Too warm`, new line, `Opened the window`. The diary has 3 nights, one with this note.
- **When:** She exports.
- **Then:** The note is in quotes and keeps both lines. The file holds 4 records (header and 3 nights), even though a text editor shows 5 lines.
- **Why this case:** A line break inside a field is what splits rows in naive exports.

### TC-117-19 · Non-English text and symbols
- **Covers:** AC5 (T-117-5)
- **Priority:** High
- **Given:** Notes: `ぐっすり眠れた`, `très bien – déjà vu`, `Bonne nuit 🌙`.
- **When:** She exports and opens the file as UTF-8 text.
- **Then:** All three notes appear unchanged, with no question marks or garbled characters.
- **Why this case:** The story names non-English text explicitly.

### TC-117-20 · Night with no note
- **Covers:** AC5 (T-117-5)
- **Priority:** Medium
- **Given:** One night with an empty note.
- **When:** She exports.
- **Then:** The row ends with a comma and nothing after it (four fields, last one empty). The words `None` or `null` do not appear.
- **Why this case:** Empty must stay empty.

### TC-117-21 · Spaces at the start or end of a note
- **Covers:** AC5 (T-117-5)
- **Priority:** Medium
- **Blocked by:** Q1
- **Given:** Note typed as two spaces, `slept badly`, one space.
- **When:** She exports.
- **Then (assumed):** The note field keeps all three spaces.
- **Why this case:** "Exactly as entered" is strict.

### TC-117-22 · Note that looks like a formula
- **Covers:** AC5 (T-117-5)
- **Priority:** Medium
- **Blocked by:** Q5
- **Given:** Notes: `=1+1`, `@home`, `-3 hours`.
- **When:** She exports.
- **Then (assumed):** Each note appears unchanged in the file.
- **Why this case:** Product must choose between exactness and spreadsheet safety.

### AC6: round trip

### TC-117-23 · Export, then import into an empty diary
- **Covers:** AC6 (T-117-6)
- **Priority:** High
- **Blocked by:** Q1 (only for notes with outer spaces)
- **Given:** Diary A, with the user's current zone set to Toronto:

| # | Zone | Bed | Wake | Note | Length |
|---|---|---|---|---|---|
| 1 | America/Toronto | 7 Mar 23:00 (-05:00) | 8 Mar 07:00 (-04:00) | `Slept through the clock change` | 7 h |
| 2 | Europe/London | 24 Oct 23:30 (+01:00) | 25 Oct 07:30 (+00:00) | `He said "ok", then left` | 9 h |
| 3 | Asia/Kolkata | 15 Mar 23:45 (+05:30) | 16 Mar 06:15 (+05:30) | (empty) | 6 h 30 |

- **When:** She exports, starts a new empty diary, and imports the file.
- **Then:** The new diary shows 3 nights with the same bed and wake moments, zones, notes, "night of" dates (7 Mar, 24 Oct, 15 Mar) and lengths as diary A.
  Working for #3: 23:45 to 06:15 is 6 h 30.
- **Why this case:** The core of "keep my own copy". It covers DST and a half-hour zone together.

### TC-117-24 · Second export matches the first
- **Covers:** AC6 (T-117-6)
- **Priority:** Medium
- **Given:** The new diary from TC-117-23 after the import.
- **When:** She exports it on the same day as the first export.
- **Then:** The new file has exactly the same contents as the first.
- **Why this case:** A cheap check that nothing shifts or drifts on a round trip.

### TC-117-25 · Round trip of tricky notes
- **Covers:** AC6, AC5 (T-117-6)
- **Priority:** High
- **Given:** A diary with the notes from TC-117-17, 18 and 19.
- **When:** Export, then import into an empty diary.
- **Then:** Each note comes back character for character, including the line break, and the doubled quotes are single again.
- **Why this case:** Export and import must agree on quoting.

### Edge: empty diary

### TC-117-26 · Empty diary
- **Covers:** Edge (T-117-7)
- **Priority:** High
- **Blocked by:** Q7 (button visibility)
- **Given:** A diary with no nights.
- **When:** She selects "Export CSV".
- **Then:** A file `nightjar-diary-<today>.csv` downloads and contains only `bedtime,wake_time,timezone,notes`. Importing it into another empty diary adds 0 nights.
- **Why this case:** The output must still be a valid file with its header.

### Non-functional

### TC-117-27 · 1,000 nights
- **Covers:** Non-functional (T-117-8)
- **Priority:** Medium
- **Blocked by:** Q6
- **Given:** 1,000 nights across Toronto and London, spread over about 3 years so DST changes are included. Some have notes with commas and line breaks.
- **When:** She exports.
- **Then:** The file arrives in under 2 seconds. It has 1 header and 1,000 records, oldest first. The first and last records match the oldest and newest nights entered.
- **Why this case:** Checks speed, and that large files are not cut off.

### TC-117-28 · Export leaves the diary alone
- **Covers:** Not in the story (T-117-9)
- **Priority:** Low
- **Given:** A diary with 3 nights, a user zone and quiet hours set.
- **When:** She exports twice.
- **Then:** Nights, settings and the next wind-down nudge shown on the page are unchanged.
- **Why this case:** Export should only read.

## Sign-off

| Role | Name | Approved | Date | Notes |
|---|---|---|---|---|
| Tester | | [ ] | | |
| Product owner | | [ ] | | |
