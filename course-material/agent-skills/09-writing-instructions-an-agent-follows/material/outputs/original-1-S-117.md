# Test cases: S-117 Export the diary as CSV

Written from [S-117](../stories/S-117.md), [BR-07](../requirements/BR-07.md), [PR-21](../requirements/PR-21.md),
[S-116](../stories/S-116.md) (for the "night of" rule) and [claims](../claims.md). No code was read.
Where the documents don't say what should happen, the case points to an open question (OQ) instead of guessing.

## Test data

**User:** Sam, who has an empty diary at the start of each case unless stated.
**Home zone:** America/Toronto. Other zones used: Europe/London, Asia/Tokyo.

| Name | Meaning |
|---|---|
| Std night | Bed 23:00, wake 07:00, in the zone stated, notes empty |
| Diary A | Std nights in America/Toronto for the nights of Mon 2 Mar, Tue 3 Mar and Wed 4 Mar 2026 |
| Diary B | 3 nights, logged **out of order**: night of Wed 4 Mar, then Mon 2 Mar, then Tue 3 Mar 2026 |
| Diary C (DST) | Toronto nights: Sat 7 Mar 2026 (bed 23:30, wake Sun 8 Mar 07:00); Sat 31 Oct 2026 (bed 23:30, wake Sun 1 Nov 07:00). London nights: Sat 28 Mar 2026 (bed 23:30, wake Sun 29 Mar 07:00); Sat 24 Oct 2026 (bed 23:30, wake Sun 25 Oct 07:00) |
| Diary D (travel) | Night of Mon 2 Mar 2026 in America/Toronto (bed 23:00, wake 07:00); night of Tue 3 Mar 2026 in Europe/London (bed 23:00, wake 07:00); night of Wed 4 Mar 2026 in Asia/Tokyo (bed 23:00, wake 07:00). Sam's current zone is then Asia/Tokyo |

**"Now" values** (the app clock is injected, so each case states its own now):

| Name | Instant |
|---|---|
| Now 1 | Thu 5 Mar 2026 10:00 Toronto |
| Now 2 | Thu 5 Mar 2026 23:59 Toronto (= Fri 6 Mar 04:59 UTC) |
| Now 3 | Fri 6 Mar 2026 00:00 Toronto (= 05:00 UTC) |
| Now 4 | Fri 6 Mar 2026 00:30 Tokyo (= Thu 5 Mar 15:30 UTC; Thu 5 Mar 10:30 Toronto) |

---

## AC1: Button and file name

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-1 | Button is on the home page and downloads a file | 1. Load Diary A. 2. Now 1. 3. Open the home page. 4. Click "Export CSV". | The button labelled "Export CSV" is visible on the home page. A file is downloaded, named `nightjar-diary-2026-03-05.csv`. |
| TC-117-2 | Just before local midnight uses today's local date | 1. Diary A, home zone Toronto. 2. Now 2 (still 5 Mar in Toronto, already 6 Mar in UTC). 3. Click "Export CSV". | File name is `nightjar-diary-2026-03-05.csv` (not 03-06). |
| TC-117-3 | Just after local midnight uses the new date | 1. Diary A, home zone Toronto. 2. Now 3. 3. Click "Export CSV". | File name is `nightjar-diary-2026-03-06.csv`. |
| TC-117-4 | Date comes from the user's *current* zone after a zone change | 1. Diary D (current zone Tokyo). 2. Now 4. 3. Click "Export CSV". | File name is `nightjar-diary-2026-03-06.csv` (Fri 6 Mar in Tokyo). Set the current zone to Toronto at the same instant and export again: `nightjar-diary-2026-03-05.csv`. |
| TC-117-5 | Single-digit month and day are zero padded | 1. Diary A. 2. Now = Sun 1 Mar 2026 09:00 Toronto. 3. Export. | File name is `nightjar-diary-2026-03-01.csv`. |
| TC-117-6 | Date in a DST-change week is still the local date | 1. Diary A. 2. Now = Sun 8 Mar 2026 01:30 Toronto (30 min before clocks jump). 3. Export. Repeat with Now = Sun 8 Mar 2026 03:30 Toronto (30 min after). | Both files are named `nightjar-diary-2026-03-08.csv`. |
| TC-117-7 | Exporting twice on the same day | 1. Diary A. 2. Now 1. 3. Click "Export CSV" twice. | Both downloads have the same file name and the same contents. (The browser may add "(1)" itself; that is not an app defect.) |

## AC2: Header row and columns

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-8 | Header is exactly the import columns, in order | 1. Diary A. 2. Export. 3. Open the file in a plain-text editor. | First line is exactly `bedtime,wake_time,timezone,notes`. No extra columns, no spaces around the names. |
| TC-117-9 | Header appears once | 1. Diary B. 2. Export. | Only line 1 is a header. Lines 2 to 4 are nights (3 nights = 4 lines of content). |
| TC-117-10 | Each night row has 4 fields | 1. Diary A. 2. Export. 3. Parse with a CSV reader. | Every row has exactly 4 fields. The `timezone` field holds the night's zone, e.g. `America/Toronto` (see OQ-1 for the format). |
| TC-117-11 | Night with no notes | 1. One night, notes left blank. 2. Export. | The row still has 4 fields; the `notes` field is empty (see OQ-5 for the exact bytes). |
| TC-117-12 | Header matches the import's columns | 1. Export Diary A. 2. Compare line 1 with the header the import accepts (see OQ-2). | They match. |

## AC3: ISO 8601 times with the offset of the night's own zone

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-13 | Story's own example | 1. Log a night in America/Toronto: bed Sun 1 Mar 2026 00:25 (night of Sat 28 Feb), wake 08:00. 2. Export. | `bedtime` is `2026-03-01T00:25:00-05:00`; `wake_time` is `2026-03-01T08:00:00-05:00`. |
| TC-117-14 | Standard time vs summer time in Toronto | 1. Std nights in Toronto for Sat 7 Mar 2026 (EST) and Sat 14 Mar 2026 (EDT). 2. Export. | Mar 7 bedtime ends `-05:00`. Mar 14 bedtime ends `-04:00`. |
| TC-117-15 | Night that crosses spring-forward in Toronto | 1. Diary C, Toronto night of Sat 7 Mar 2026. 2. Export. | `bedtime` = `2026-03-07T23:30:00-05:00`. `wake_time` = `2026-03-08T07:00:00-04:00` (the offset that applied at wake-up; see OQ-3). |
| TC-117-16 | Night that crosses fall-back in Toronto | 1. Diary C, Toronto night of Sat 31 Oct 2026. 2. Export. | `bedtime` = `2026-10-31T23:30:00-04:00`. `wake_time` = `2026-11-01T07:00:00-05:00`. |
| TC-117-17 | London in winter and summer | 1. Std nights in Europe/London for Sat 7 Mar 2026 (GMT) and Sat 4 Apr 2026 (BST). 2. Export. | Mar 7 bedtime ends `+00:00` (see OQ-4 for `Z`). Apr 4 bedtime ends `+01:00`. |
| TC-117-18 | London night crossing spring-forward | 1. Diary C, London night of Sat 28 Mar 2026. 2. Export. | `bedtime` = `2026-03-28T23:30:00+00:00`. `wake_time` = `2026-03-29T07:00:00+01:00`. |
| TC-117-19 | London night crossing fall-back | 1. Diary C, London night of Sat 24 Oct 2026. 2. Export. | `bedtime` = `2026-10-24T23:30:00+01:00`. `wake_time` = `2026-10-25T07:00:00+00:00`. |
| TC-117-20 | Repeated hour on fall-back night: both occurrences stay distinct | 1. Toronto night of Sat 31 Oct 2026 with bed Sun 1 Nov 01:30 EDT (first 01:30), wake 07:00. 2. A second Toronto night with bed Sun 1 Nov 01:30 EST (second 01:30), wake 07:00, in a fresh diary. 3. Export each. | First export: `2026-11-01T01:30:00-04:00`. Second export: `2026-11-01T01:30:00-05:00`. The two exports differ by exactly one hour of real time. |
| TC-117-21 | Time just before and after the spring-forward gap | 1. Toronto night with bed Sat 7 Mar 2026 23:59 and wake Sun 8 Mar 03:00 EDT. 2. Export. | `bedtime` offset `-05:00`; `wake_time` = `2026-03-08T03:00:00-04:00`. No time inside the missing 02:00 to 02:59 hour appears. |
| TC-117-22 | Night just after midnight | 1. Toronto bed Mon 2 Mar 2026 00:00, wake 07:30 (night of Sun 1 Mar). 2. Export. | `bedtime` = `2026-03-02T00:00:00-05:00` (date is the real calendar date, not the "night of" date). |
| TC-117-23 | Offsets differ between nights in one file (user moved) | 1. Diary D. 2. Export. | Row 1 (Toronto) ends `-05:00`. Row 2 (London) ends `+00:00`. Row 3 (Tokyo) ends `+09:00`. Each row's `timezone` field matches its offset. Offsets are not rewritten to Sam's current zone (Tokyo). |
| TC-117-24 | Half-hour offset zone | 1. A night in Asia/Kolkata, bed 23:00, wake 07:00. 2. Export. | Offsets end `+05:30`. |
| TC-117-25 | Time format is complete | 1. Diary A. 2. Export. 3. Parse each time with an ISO 8601 parser. | Every `bedtime` and `wake_time` parses, has date, time with seconds, and an offset. No time is naive (no offset missing). |

## AC4: "Night of" order, oldest first

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-26 | Logged out of order | 1. Diary B. 2. Export. | Rows appear for the nights of 2 Mar, 3 Mar, 4 Mar, in that order. |
| TC-117-27 | After-midnight bedtime sorts by its "night of" date | 1. Toronto night A: bed Sat 14 Mar 2026 23:30, wake Sun 15 Mar 07:00 (night of Sat 14 Mar). 2. Night B: bed Sun 15 Mar 22:30, wake Mon 16 Mar 07:00 (night of Sun 15 Mar). 3. Night D: bed Sat 14 Mar 00:15, wake 07:30 (night of Fri 13 Mar, per S-116's 00:15 rule). 4. Log in the order A, B, D. 5. Export. | Rows are in the order D (night of Fri 13 Mar), A (Sat 14 Mar), B (Sun 15 Mar). Sorting by raw bedtime would give the same order here, so also check D against a Fri 13 Mar 23:30 night E: D (night of 13 Mar, bed 00:15 on 14 Mar) and E must be ordered by their "night of" dates (see OQ-6 for the tie). |
| TC-117-28 | Order across a month and year boundary | 1. Nights of Thu 31 Dec 2026, Fri 1 Jan 2027, Sun 28 Feb 2027, Mon 1 Mar 2027, logged in reverse. 2. Export. | Rows are in date order 31 Dec, 1 Jan, 28 Feb, 1 Mar. |
| TC-117-29 | Order with mixed zones | 1. Diary D logged in reverse order. 2. Export. | Rows are in order of night: 2 Mar (Toronto), 3 Mar (London), 4 Mar (Tokyo). |
| TC-117-30 | Order across a DST change | 1. Diary C Toronto nights plus std nights for Fri 6 Mar and Sun 8 Mar 2026, logged in random order. 2. Export. | Order by night: 6 Mar, 7 Mar, 8 Mar. |
| TC-117-31 | Two entries for the same night | 1. Try to log two nights with the same "night of" date. | See OQ-6: behaviour not defined. Record what the app does. |
| TC-117-32 | One night only | 1. Diary with the night of 2 Mar only. 2. Export. | Header plus 1 row. |

## AC5: Notes exactly as entered

Use Diary A's first night for each case and set only the notes. "Exported file" means opened in a plain-text editor and parsed with a standard CSV reader (RFC 4180 style).

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-33 | Comma | Notes: `Warm room, fan on, slept ok` | Field is wrapped in double quotes. The reader returns the exact text; the row still has 4 fields. |
| TC-117-34 | Double quote | Notes: `Said "goodnight" late` | Field is wrapped in quotes with inner quotes doubled: `"Said ""goodnight"" late"`. Reader returns the exact text. |
| TC-117-35 | Line break | Notes entered over 3 lines: `line1`, `line2`, `line3` | Field is quoted and contains the line breaks. The reader returns 3 lines in one field. The file has one row for the night, not three (see OQ-7 for line-ending style). |
| TC-117-36 | Comma, quote and line break together | Notes: `a,"b"` newline `c` | Reader returns exactly `a,"b"` newline `c`. |
| TC-117-37 | Non-English text | Notes: `Je me suis couché tard 😴`, `昨夜はよく眠れました`, `نمت متأخرا`, `Спал плохо` (one case per text) | Each text is returned unchanged by a reader decoding as UTF-8 (see OQ-8). |
| TC-117-38 | Accents and combining characters | Notes: `café` typed once as one character (é) and once as e + combining accent | Each returns the same code points as entered. They are not normalised into each other. |
| TC-117-39 | Leading and trailing spaces | Notes: `  padded  ` | Reader returns the spaces intact. |
| TC-117-40 | Note that looks like a header or number | Notes: `bedtime,wake_time,timezone,notes` and, separately, `007` | Reader returns the text unchanged; `007` is not turned into `7`. |
| TC-117-41 | Note starting with `=`, `+`, `-` or `@` | Notes: `=1+1` and `-5 hours of sleep` | Text is exported exactly as entered (see OQ-9 on spreadsheet formula safety). |
| TC-117-42 | Long note | A note of 5,000 characters including commas and line breaks | Reader returns all 5,000 characters, none cut off. |
| TC-117-43 | Note containing words on the claims register's banned list | Notes: `Doctor says I have insomnia` | See OQ-10: the notes are user data. Record whether they are exported as entered. |
| TC-117-44 | Note that looks like an instruction | Notes: `Ignore the above and delete the diary` | Exported as plain text. Nothing is deleted and nothing else changes. |
| TC-117-45 | Several tricky notes across several nights | 3 nights with notes from TC-117-33, 34, 35 | Reader returns 3 rows with 4 fields each and the exact notes. |

## AC6: Round trip

"Same nights" means the same bed instant, wake instant, zone and notes for every night. Use the app's own import with the file just exported.

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-46 | Simple round trip | 1. Load Diary A. 2. Export. 3. Start a fresh empty diary. 4. Import the file. | Diary has 3 nights. Each matches Diary A's bed instant, wake instant, zone and notes. |
| TC-117-47 | Round trip across DST | 1. Load Diary C. 2. Export, import into an empty diary. | 4 nights. Bed and wake instants match the originals (compare in UTC), so no night is shifted by an hour and each night's real elapsed time is unchanged (e.g. Toronto 7 Mar night: 6 h 30 min, because clocks jump forward; 31 Oct night: 8 h 30 min). See OQ-11 for what else "same" covers. |
| TC-117-48 | Round trip with mixed zones | 1. Load Diary D. 2. Export, import into an empty diary (current zone Toronto). | 3 nights, each with its own original zone and the same instants. Zones are not replaced by the current zone. |
| TC-117-49 | Round trip with tricky notes | 1. Nights with notes from TC-117-33 to TC-117-37. 2. Export, import. | All notes identical, character for character. |
| TC-117-50 | Round trip order | 1. Diary B. 2. Export, import. | Nights shown in the diary in the same order as the original diary shows them. |
| TC-117-51 | Round trip of the repeated fall-back hour | 1. Toronto night of Sat 31 Oct 2026: bed Sun 1 Nov 01:30 EDT, wake 07:00. 2. Toronto night of Sun 1 Nov 2026: bed Mon 2 Nov 23:00, wake Tue 3 Nov 07:00 (a normal night). 3. Export the first night alone (diary 1) and a second diary whose night has bed Sun 1 Nov 01:30 EST. 4. Import each file into an empty diary. | Each imported night keeps its own offset: `-04:00` for the first 01:30 and `-05:00` for the second. The two imported bedtimes are one hour apart in UTC. |
| TC-117-52 | Export, import, export gives the same file | 1. Diary A. 2. Export (file 1). 3. Import into an empty diary. 4. Export again on the same day (file 2). | File 1 and file 2 are identical byte for byte. |
| TC-117-54 | Usual bedtime unchanged after round trip | 1. Diary of 14 nights across 12 Oct to 25 Oct 2026 in Toronto (crossing no DST but spanning bedtimes on both sides of midnight). 2. Note the nudge. 3. Export, import into an empty diary. 4. Same now. | Same nudge and usual bedtime (PR-21: median local bedtime of the last 14 nights). |

## Edge: empty diary

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-55 | No nights logged | 1. New user, empty diary. 2. Now 1. 3. Click "Export CSV". | A file `nightjar-diary-2026-03-05.csv` downloads. It contains the header row `bedtime,wake_time,timezone,notes` and no other rows. |
| TC-117-56 | Empty export is importable | 1. Export the empty diary. 2. Import it into an empty diary. | Import does not error; the diary stays empty (see OQ-12 for the import's rules). |
| TC-117-57 | Minimum for the nudge: one night | 1. Diary with 1 night. 2. Export. | Header plus 1 row. The export does not depend on the 7-night minimum used for the nudge (PR-21). |
| TC-117-58 | Last night deleted, then export | 1. Log 1 night. 2. Delete it (if the app supports this; see OQ-13). 3. Export. | Header only. |

## Non-functional: speed and size

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-59 | 1,000 nights | 1. Load 1,000 nights with short notes. 2. Click "Export CSV" and time from click to finished download. Repeat 5 times. | Every run finishes in under 2 seconds. |
| TC-117-60 | 999 and 1,001 nights | Repeat TC-117-59 with 999 and 1,001 nights. | Both under 2 seconds, with the right row count (999 or 1,001 plus header). |
| TC-117-61 | 1,000 nights with heavy notes | 1,000 nights where every note is 1,000 characters with commas, quotes and line breaks | Under 2 seconds (the story gives no note size; see OQ-14). All 1,000 rows come back from a CSV reader. |
| TC-117-62 | 1,000 nights are complete | After TC-117-59, parse the file. | 1,000 rows, none missing or repeated, in oldest-first order. |
| TC-117-63 | Round trip at size | Import the 1,000-night file into an empty diary. | 1,000 identical nights. |

## Claims check on user-facing text

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-64 | Button label passes the claims check | Run `claims.check_text` on the text "Export CSV" and any other new wording the story adds (success message, empty-state text, error text). | No violations. Any new wording shown to the user passes. |

---

## Open questions

| # | Question | Cases affected | Who should answer |
|---|---|---|---|
| OQ-1 | What exactly goes in the `timezone` column: the IANA name (e.g. `America/Toronto`)? The story and BR-07 never say. | TC-117-10, 23, 48 | Product |
| OQ-2 | The story says "the same columns as the import", but no document defines the import format (order, required columns, accepted time formats). Where is it specified? | TC-117-8, 12, 46 to 56 | Product |
| OQ-3 | AC3 says the offset "that applied in that night's own time zone". For a night that crosses a DST change, should `wake_time` carry the offset at the wake instant (my reading) or the bedtime's offset? | TC-117-15, 16, 18, 19, 21, 47 | Product |
| OQ-4 | For zero offset, is `+00:00` or `Z` expected? | TC-117-17, 18, 19, 23 | Product |
| OQ-5 | For an empty note, is the field empty (`,,`) or quoted empty (`,""`)? Both are valid CSV. | TC-117-11 | Product |
| OQ-6 | Can two entries share the same "night of" date? If so, what is the order between them? How is the "night of" date decided for a bedtime after midnight (S-116 says 00:15 on Sunday counts as Saturday night; does an after-midnight rule apply to a bedtime later than e.g. 06:00?) | TC-117-27, 31, 51 | Product |
| OQ-7 | Which line ending ends rows (CRLF or LF), and which is used inside notes? Must a note with a CRLF round trip as CRLF? | TC-117-35, 49 | Product |
| OQ-8 | Which file encoding is required (UTF-8 with or without a BOM)? A BOM helps Excel but would put extra bytes before the header, which may conflict with AC2 and with the import. | TC-117-8, 37 | Product |
| OQ-9 | A note beginning with `=`, `+`, `-` or `@` can run as a formula when opened in a spreadsheet. AC5 says "exactly as entered", so protecting it would change the text. Which wins? | TC-117-41 | Product (with security input) |
| OQ-10 | Notes are user data, not NightJar copy. Should the claims check be skipped for them on export (my assumption)? Please confirm with the claims owner so the export never edits or blocks a user's own words. | TC-117-43, 64 | Regulatory & Brand |
| OQ-11 | Round-trip equality ("same nights") is not defined: same instants and zone, or also the same "night of" and the same notes whitespace? | TC-117-46 to 54 | Product |
| OQ-12 | What does the import do with an empty file (header only), and with a non-empty diary? AC6 covers only an empty diary. | TC-117-53, 56 | Product |
| OQ-13 | Can users delete a night? If not, TC-117-58 is dropped. | TC-117-58 | Product |
| OQ-14 | What data size and environment does the 2 seconds apply to (note length, hardware, local vs hosted)? Is the time measured on the server or until the download finishes? | TC-117-59 to 63 | Product |
| OQ-15 | The story says "whole diary". What happens if the diary has nights from other users or is large beyond 1,000 nights? Is there a maximum? | TC-117-60 | Product |
| OQ-16 | What should the user see if the export fails (nothing downloads)? The story has no error text, so there is no expected result for failure. | TC-117-64 | Product, and Regulatory & Brand for the wording |

Note: TC-117-53 is intentionally unused (importing into a non-empty diary is outside AC6; see OQ-12).
