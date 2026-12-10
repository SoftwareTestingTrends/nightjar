# Test cases for S-117: Export the diary as CSV

Source: [S-117](../stories/S-117.md), [BR-07](../requirements/BR-07.md), [claims policy](../claims.md).
Status: draft for review with Product. Cases marked **(OQ n)** depend on open question n.

## Test data

**User:** Sam, whose current time zone is `America/Toronto` unless a case says otherwise.
**Daylight saving in 2026:** Toronto springs forward Sun 8 Mar (02:00 to 03:00) and falls back Sun 1 Nov (02:00 to 01:00). London springs forward Sun 29 Mar and falls back Sun 25 Oct.

| Name | Night of | Zone | Bedtime (local) | Wake (local) | Notes |
|---|---|---|---|---|---|
| N-plain | Sat 28 Feb 2026 | America/Toronto | 23:10 | Sun 1 Mar 07:05 | (empty) |
| N-after-midnight | Sat 28 Feb 2026 | America/Toronto | Sun 1 Mar 00:25 | Sun 1 Mar 07:40 | `late film` |
| N-spring-TO | Sat 7 Mar 2026 | America/Toronto | 23:30 | Sun 8 Mar 07:30 | `clocks go forward` |
| N-fall-TO | Sat 31 Oct 2026 | America/Toronto | 23:30 | Sun 1 Nov 07:30 | `clocks go back` |
| N-spring-LON | Sat 28 Mar 2026 | Europe/London | 23:30 | Sun 29 Mar 07:30 | `Lisbon trip` |
| N-fall-LON | Sat 24 Oct 2026 | Europe/London | 23:30 | Sun 25 Oct 07:30 | (empty) |
| N-Sydney | Wed 10 Jun 2026 | Australia/Sydney | 19:00 | Thu 11 Jun 03:00 | (empty) |
| N-Honolulu | Tue 9 Jun 2026 | Pacific/Honolulu | 23:30 | Wed 10 Jun 07:00 | (empty) |

**"Now" values** (the local dates are what matter):

| Name | Instant | Toronto | London |
|---|---|---|---|
| NOW-1 | 2026-12-08 02:00Z | Mon 7 Dec 21:00 | Tue 8 Dec 02:00 |
| NOW-2 | 2026-01-01 04:30Z | Wed 31 Dec 2025 23:30 | Thu 1 Jan 04:30 |
| NOW-3 | 2026-03-08 06:30Z | Sun 8 Mar 01:30 | Sun 8 Mar 06:30 |

Expected offsets: N-spring-TO is `-05:00` at bedtime and `-04:00` at wake. N-fall-TO is `-04:00` then `-05:00`. N-spring-LON is `+00:00` then `+01:00`. N-fall-LON is `+01:00` then `+00:00`. N-Sydney is `+10:00`, N-Honolulu is `-10:00`.

---

## AC1: Export CSV button and file name

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-1 | Button and download on the home page | 1. Diary holds N-plain and N-after-midnight. 2. Now = NOW-1. 3. Open the home page. 4. Click "Export CSV". | The button is on the home page. The browser downloads one file named `nightjar-diary-2026-12-07.csv`. |
| TC-117-2 | File name uses the user's local date, not UTC (evening in Toronto, next day in UTC) | 1. Zone = Toronto. 2. Now = NOW-1. 3. Export. | File name is `nightjar-diary-2026-12-07.csv`, not `-12-08`. |
| TC-117-3 | Year boundary | 1. Zone = Toronto. 2. Now = NOW-2. 3. Export. | File name is `nightjar-diary-2025-12-31.csv`. |
| TC-117-4 | Same instant, different current zone | 1. Change the user's current zone to Europe/London. 2. Now = NOW-1. 3. Export. 4. Repeat with NOW-3 in Toronto and in London. | NOW-1 in London: `nightjar-diary-2026-12-08.csv`. NOW-3 gives `2026-03-08` in both zones. |
| TC-117-5 | Button label passes the claims check | 1. Run `claims.check_text` on the label "Export CSV". | No violations. The story adds no other user-facing copy. |

## AC2: Header row and columns

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-6 | Header is the first line and exact | 1. Diary holds N-plain. 2. Export. 3. Read line 1. | Line 1 is exactly `bedtime,wake_time,timezone,notes`: four columns, this order, lower case, no spaces. **(OQ 2)** for any byte-order mark. |
| TC-117-7 | One data row per night, same column count | 1. Diary holds N-plain, N-after-midnight, N-spring-TO. 2. Export. 3. Parse with a CSV parser. | 4 records (1 header, 3 nights). Every record has 4 fields. No blank or extra lines. |
| TC-117-8 | `timezone` column holds the night's own zone | 1. Diary holds N-spring-LON and N-Sydney. 2. Current zone is Toronto. 3. Export. | Rows show `Europe/London` and `Australia/Sydney`, not `America/Toronto`. **(OQ 1)** for the value format. |

## AC3: ISO 8601 times with the night's own offset

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-9 | Story example | 1. Diary holds N-after-midnight. 2. Export. | `bedtime` = `2026-03-01T00:25:00-05:00`. `wake_time` = `2026-03-01T07:40:00-05:00`. |
| TC-117-10 | Night spans Toronto spring-forward | 1. Diary holds N-spring-TO. 2. Export. | `bedtime` = `2026-03-07T23:30:00-05:00`. `wake_time` = `2026-03-08T07:30:00-04:00`. Offsets differ within one row. |
| TC-117-11 | Night spans Toronto fall-back | 1. Diary holds N-fall-TO. 2. Export. | `bedtime` = `2026-10-31T23:30:00-04:00`. `wake_time` = `2026-11-01T07:30:00-05:00`. |
| TC-117-12 | London on both sides of the change | 1. Diary holds N-spring-LON and N-fall-LON. 2. Export. | Spring: `2026-03-28T23:30:00+00:00` and `2026-03-29T07:30:00+01:00`. Fall: `2026-10-24T23:30:00+01:00` and `2026-10-25T07:30:00+00:00`. |
| TC-117-13 | Night logged in another zone, user now elsewhere | 1. Diary holds N-Sydney and N-Honolulu. 2. Current zone is Toronto. 3. Export. | Sydney: `2026-06-10T19:00:00+10:00` and `2026-06-11T03:00:00+10:00`. Honolulu: `2026-06-09T23:30:00-10:00` and `2026-06-10T07:00:00-10:00`. Nothing is converted to Toronto's offset. |

## AC4: Order, oldest "night of" first

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-14 | Entered out of order | 1. Log N-spring-TO, then N-plain, then N-fall-TO. 2. Export. | Rows run N-plain (28 Feb), N-spring-TO (7 Mar), N-fall-TO (31 Oct). |
| TC-117-15 | After-midnight bedtime belongs to the previous date | 1. Log N-after-midnight first, then N-plain and N-spring-TO. 2. Export. | Both 28 Feb nights come before N-spring-TO. Order of the two 28 Feb rows is **(OQ 3)**. |
| TC-117-16 | "Night of" order differs from UTC order | 1. Log N-Sydney (night of 10 Jun, bed 09:00Z 10 Jun) and N-Honolulu (night of 9 Jun, bed 09:30Z 10 Jun). 2. Export. | N-Honolulu first (9 Jun), then N-Sydney (10 Jun), even though Sydney's bedtime is earlier in UTC. **(OQ 3)** |
| TC-117-17 | Single night | 1. Diary holds only N-plain. 2. Export. | Header plus one row. |

## AC5: Notes exactly as entered

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-18 | Special characters, one night per value | 1. Log nights with these notes: `tea, then bed` / `she said "sleep well"` / `"` (a single quote mark) / `""` / two lines `line one` and `line two` (LF) / `Café, 夜更かし, 😴` / `  padded  ` (leading and trailing spaces) / `a;b` and a tab / a note containing the word `insomnia`. 2. Export. 3. Parse with an RFC 4180 CSV parser. | Each note parses back to the identical string. Fields with commas, quotes or line breaks are wrapped in double quotes and inner quotes are doubled. File is valid UTF-8. The word `insomnia` is not blocked, changed or flagged (notes are user data, not NightJar copy). |
| TC-117-19 | Empty note | 1. Log N-plain with an empty note. 2. Export. | Row ends with an empty `notes` field and parses as an empty string. |
| TC-117-20 | Note typed with a CRLF line break | 1. Log a note `a`, CRLF, `b`. 2. Export. | **(OQ 4)** Proposed: the CRLF is kept as entered and the field is quoted. |
| TC-117-21 | Note that looks like a spreadsheet formula | 1. Log notes `=1+1`, `+44 20 7946 0000`, `-5 degrees`, `@home`. 2. Export. | **(OQ 5)** Proposed: exported exactly as entered per AC5, with no apostrophe or other prefix added. |

## AC6: Round trip

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-22 | Round trip of the full fixture | 1. Diary holds all 8 fixture nights. 2. Export. 3. Create an empty diary. 4. Import the file. | The new diary holds the same 8 nights: same instants, zone per night, "night of" dates and notes. |
| TC-117-23 | Round trip of the awkward notes | 1. Export the diary from TC-117-18. 2. Import into an empty diary. | Every note is identical to the original. |
| TC-117-24 | Export, import, export again | 1. Do TC-117-22. 2. Export the new diary. | Second file is identical to the first (file name date aside). DST nights keep their local times (N-spring-TO still 23:30 and 07:30). |

## Edge: empty diary

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-25 | Brand-new diary | 1. New user, no nights. 2. Click "Export CSV". | A file `nightjar-diary-<today>.csv` downloads containing only `bedtime,wake_time,timezone,notes`. No error. |
| TC-117-26 | Diary emptied after use | 1. Add N-plain, delete it. 2. Export. | Same as TC-117-25. |

## Non-functional: 1,000 nights in under 2 seconds

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-117-27 | Exactly 1,000 nights | 1. Load 1,000 nights over about 3 years in Toronto and London, each with a 100-character note. 2. Click "Export CSV". 3. Time from request to last byte. Repeat 5 times. | Every run is under 2 seconds. File has 1,001 records. **(OQ 6)** |
| TC-117-28 | Above the stated size | 1. Load 1,500 nights. 2. Export. | File is complete with 1,501 records. Time is recorded to show the margin (the story sets no limit here). |

---

## Open questions

| # | Question | Cases affected | Proposed answer | Who decides |
|---|---|---|---|---|
| 1 | What goes in the `timezone` column, and does it match what the import reads? The story says only "same columns as the import". | TC-117-6, 8, 22 | IANA name, e.g. `America/Toronto`. | Product |
| 2 | Should the file start with a UTF-8 byte-order mark so Excel shows non-English notes correctly? | TC-117-6, 18 | No BOM: plain UTF-8, header first. | Product |
| 3 | Which row comes first when two nights share a "night of" date? Is "night of" the local date in the night's own zone? | TC-117-15, 16 | Local date in the night's own zone; ties broken by earlier bedtime instant. | Product |
| 4 | What line ending separates rows, and are CRLF breaks inside notes kept? | TC-117-20 | Rows end `\r\n` (RFC 4180). Note content kept exactly. | Product |
| 5 | Notes starting with `=`, `+`, `-` or `@` can run as formulas in a spreadsheet. AC5 says "exactly as entered". Is that final? | TC-117-21 | Keep AC5: export exactly as entered. | Product |
| 6 | Which machine and data does the 2-second limit apply to? | TC-117-27 | A standard CI runner with the data in TC-117-27. | Product |
| 7 | Where does "the user's current time zone" come from (account setting or browser)? | TC-117-2 to 4 | The zone saved on the user's account. | Product |
