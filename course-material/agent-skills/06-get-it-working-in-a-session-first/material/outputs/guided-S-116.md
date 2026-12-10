# Test cases for S-116: Weekly sleep summary

Status: **Draft for review, before development.**
Sources used: [S-116](../stories/S-116.md), [BR-07](../requirements/BR-07.md), [PR-21](../requirements/PR-21.md), [S-114](../stories/S-114.md) (the story says "as they are for the nudge"), [claims policy](../claims.md). No code or existing tests were read.

## How to read this document

- **Today** is set by an injected clock ("Now"). Never the real clock.
- **Night of** = the diary's "night of" date. A bedtime after midnight belongs to the previous date (S-116 AC1: 00:15 Sunday is Saturday night).
- A night is written as `night of Tue 1 Dec: bed 23:00, asleep 8 h`. Bedtime is local time in that night's own zone, and "asleep" is real elapsed time from bedtime to wake-up.
- Unless a case says otherwise, the user's current zone is **America/Toronto** (EST, UTC-5 in December) and every night was logged in that zone.
- Calendar for the main fixtures: Mon 30 Nov, Tue 1 Dec, Wed 2 Dec, Thu 3 Dec, Fri 4 Dec, Sat 5 Dec, Sun 6 Dec, Mon 7 Dec 2026.
- Times are written in 24-hour form for readability. The story doesn't fix the display format (see OQ-6).
- Where a case needs a result that depends on an open question, the case is not written. It is listed under Open questions.
- **Message** below means the exact text: `Log at least 3 nights this week to see your summary.`

## AC1: Window of seven nights

Now = Mon 7 Dec 2026 10:00 Toronto unless stated. Window = night-of dates Mon 30 Nov to Sun 6 Dec, both included.

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-116-1 | Full window, one night per date | Log one night for each date 30 Nov to 6 Dec (bed 23:00, asleep 8 h). Open the home page. | Summary counts 7 nights. |
| TC-116-2 | Oldest date is included (7 days ago) | Log: night of Mon 30 Nov (bed 23:00, asleep 9 h), Tue 1 Dec (7 h), Wed 2 Dec (7 h). | The 30 Nov night is in the window: 3 nights, so figures show. Average asleep is 7 h 40 min. |
| TC-116-3 | Date just before the window is excluded | Log: night of Sun 29 Nov (bed 23:00, asleep 12 h), Tue 1 Dec (7 h), Wed 2 Dec (7 h), Thu 3 Dec (7 h). | The 29 Nov night is left out: 3 nights, average asleep 7 h 0 min (it would be 8 h 15 min if 29 Nov were counted). |
| TC-116-4 | Last night is included | Log: night of Fri 4 Dec (7 h), Sat 5 Dec (7 h), Sun 6 Dec (bed 23:00, asleep 9 h). | The 6 Dec night is in the window: 3 nights, average asleep 7 h 40 min. |
| TC-116-5 | Bedtime after midnight counts for the previous date (last night) | Log: night of Fri 4 Dec (bed 23:00, 7 h), Sat 5 Dec (bed 23:00, 7 h), and a bedtime of **00:15 on Mon 7 Dec** (asleep 9 h). | The 00:15 bedtime is the night of Sun 6 Dec, so it is in the window: 3 nights, average asleep 7 h 40 min. |
| TC-116-6 | Bedtime after midnight on the day after the window start belongs to a date outside the window | Log: a bedtime of **00:15 on Mon 30 Nov** (asleep 12 h), then nights of Tue 1 Dec, Wed 2 Dec, Thu 3 Dec (bed 23:00, 7 h each). | The 00:15 bedtime is the night of Sun 29 Nov, so it is excluded: 3 nights, average asleep 7 h 0 min. |
| TC-116-7 | Bedtime of exactly 00:00 | Same as TC-116-6 but the first night is bedtime **00:00 on Mon 30 Nov** (asleep 12 h). | Night of Sun 29 Nov, excluded: 3 nights, average asleep 7 h 0 min. |
| TC-116-8 | Bedtime 23:59 on the first date | Log: night of Mon 30 Nov (bed **23:59**, asleep 9 h), Tue 1 Dec (bed 23:00, 7 h), Wed 2 Dec (7 h). | Night of 30 Nov, included: 3 nights, average asleep 7 h 40 min. |
| TC-116-9 | Bedtime 00:01 just after midnight on the second date | Log: a bedtime of **00:01 on Tue 1 Dec** (asleep 9 h), then nights of Tue 1 Dec and Wed 2 Dec (bed 23:00, 7 h each). | The 00:01 bedtime is the night of Mon 30 Nov, included: 3 nights, average asleep 7 h 40 min. |
| TC-116-10 | "Today" changes at local midnight | Log: nights of Mon 30 Nov (bed 23:00, 9 h), Tue 1 Dec, Wed 2 Dec, Thu 3 Dec (7 h each). (a) Set Now = Mon 7 Dec 23:59 Toronto. (b) Set Now = Tue 8 Dec 00:00 Toronto (05:00 UTC). Open the home page each time. | (a) Window is 30 Nov to 6 Dec: 4 nights, average asleep 7 h 30 min. (b) Window is 1 Dec to 7 Dec: 3 nights, average asleep 7 h 0 min. |
| TC-116-11 | "Today" uses the user's current time zone | Log the same four nights as TC-116-10, all in Toronto. Set the instant to 2026-12-08 03:30 UTC. (a) Current zone America/Toronto (Mon 7 Dec 22:30). (b) Change the current zone to Europe/London (Tue 8 Dec 03:30). Reload the home page. | (a) Window 30 Nov to 6 Dec: 4 nights, average 7 h 30 min. (b) Window 1 Dec to 7 Dec: 3 nights, average 7 h 0 min. Switching back to Toronto gives (a) again. |
| TC-116-12 | Window around the Toronto fall-back (Sun 1 Nov 2026) | Now = Mon 2 Nov 2026 10:00 Toronto. Log nights of Sun 25 Oct (bed 23:00, 12 h), Mon 26 Oct, Tue 27 Oct, Wed 28 Oct (bed 23:00, 7 h each). | Window is 26 Oct to 1 Nov (seven dates, even though 1 Nov has 25 hours). 25 Oct excluded: 3 nights, average asleep 7 h 0 min. |
| TC-116-13 | Window around the London spring-forward (Sun 29 Mar 2026) | Zone Europe/London, Now = Mon 30 Mar 2026 10:00. Log nights of Sun 22 Mar (bed 23:00, 12 h), Thu 26 Mar, Fri 27 Mar, Sun 29 Mar (bed 23:00, 7 h each). | Window is 23 Mar to 29 Mar (seven dates, even though 29 Mar has 23 hours). 22 Mar excluded, 29 Mar included: 3 nights, average asleep 7 h 0 min. |

## AC2: What the summary shows

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-116-14 | All seven nights logged | Now = Mon 7 Dec 10:00. Log 30 Nov to 6 Dec (bed 23:00, asleep 7 h 30 min each). | Shows three items: number of nights logged (7), average time asleep (7 h 30 min), usual bedtime (23:00). |
| TC-116-15 | Some nights missing | Log only Tue 1 Dec, Thu 3 Dec, Fri 4 Dec, Sun 6 Dec (bed 23:00, 7 h 30 min each). | Nights logged = 4. Average asleep 7 h 30 min. Usual bedtime 23:00. |
| TC-116-16 | Minimum number of nights | Log Tue 1 Dec, Wed 2 Dec, Thu 3 Dec (bed 23:00, 7 h 30 min each). | Nights logged = 3. Average asleep and usual bedtime are shown. |
| TC-116-17 | Older nights don't count towards the number | Log 30 Nov to 6 Dec: 4 of them (1, 2, 4, 6 Dec), plus 5 nights in the weeks before 30 Nov (e.g. 20, 21, 22, 24, 26 Nov). | Nights logged = 4, not 9. Average and bedtime use the 4 nights only. |
| TC-116-18 | Figures update when the diary changes | Start with TC-116-16, open the home page, then log Fri 4 Dec (bed 23:00, 8 h 10 min) and reload. | Nights logged = 4. Average asleep is 7 h 40 min (30 h 40 min / 4 = 7 h 40 min). |

## AC3: Average time asleep

Each case logs 3 or more nights in the window (Now = Mon 7 Dec 10:00, nights Tue 1 Dec onwards, bed 23:00) with the durations shown.

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-116-19 | Story's own example | Durations 7 h 00, 7 h 30, 7 h 45 (total 22 h 15, mean 7 h 25). | "7 h 25 min". |
| TC-116-20 | Mean rounds down (7 h 22) | Durations 7 h 00, 7 h 00, 8 h 06 (mean 7 h 22). | "7 h 20 min". |
| TC-116-21 | Mean rounds up, just over the midpoint (7 h 23) | Durations 7 h 00, 7 h 00, 8 h 09 (mean 7 h 23). | "7 h 25 min". |
| TC-116-22 | Mean just under the next multiple of 5 (7 h 27) | Durations 7 h 00, 7 h 00, 8 h 21 (mean 7 h 27). | "7 h 25 min". |
| TC-116-23 | Mean just over the multiple of 5 (7 h 28) | Durations 7 h 00, 7 h 00, 8 h 24 (mean 7 h 28). | "7 h 30 min". |
| TC-116-24 | Mean already a multiple of 5 | Durations 7 h 00, 7 h 20, 7 h 40 (mean 7 h 20). | "7 h 20 min". |
| TC-116-25 | Rounding crosses an hour | Durations 8 h 00, 8 h 00, 7 h 54 (mean 7 h 58). | Rounded value is 8 h and 0 min. How zero minutes is written: see OQ-6. |
| TC-116-26 | Mean, not median | Four nights: 6 h 00, 8 h 00, 8 h 00, 9 h 00 (mean 7 h 45, median 8 h 00). | "7 h 45 min". |
| TC-116-27 | Rounding only at the end | Seven nights: 6 h 30, 7 h 00, 7 h 30, 8 h 00, 8 h 30, 6 h 45, 7 h 15 (total 51 h 30, mean 7 h 21.4 min). | "7 h 20 min". |
| TC-116-28 | Minimum data | Exactly 3 nights: 6 h 00, 7 h 00, 8 h 00. | Mean 7 h 00, shown as hours and minutes (7 h, 0 min; see OQ-6). Nothing is hidden. |

## AC4: Usual bedtime

Now = Mon 7 Dec 10:00 Toronto unless stated. "Bed" is the local bedtime.

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-116-29 | All bedtimes before midnight, odd count | Three nights with bedtimes 22:00, 22:30, 23:00. | Usual bedtime 22:30. |
| TC-116-30 | Bedtimes on both sides of midnight | Three nights: 23:30, 23:45, 00:30. | Usual bedtime 23:45 (23:30 and 00:30 are one hour apart; the 00:30 night is the latest). |
| TC-116-31 | Median falls after midnight | Three nights: 23:50, 00:10, 00:30. | Usual bedtime 00:10. |
| TC-116-32 | All bedtimes after midnight | Three nights: 00:20, 00:40, 01:00. | Usual bedtime 00:40. |
| TC-116-33 | Bedtimes around exactly midnight | Three nights: 23:59, 00:00, 00:01. | Usual bedtime 00:00. |
| TC-116-34 | Median, not mean | Five nights: 22:00, 22:00, 22:00, 22:00, 03:00. | Usual bedtime 22:00. |
| TC-116-35 | Even count where the two middle values agree | Four nights: 22:00, 23:00, 23:00, 23:30. | Usual bedtime 23:00. (Even counts with different middle values: OQ-4.) |
| TC-116-36 | Median does not depend on date order | Seven nights, by night-of date: Mon 30 Nov 23:00, Tue 22:00, Wed 00:30, Thu 23:30, Fri 22:30, Sat 00:00, Sun 23:15. | Usual bedtime 23:15 (sorted: 22:00, 22:30, 23:00, 23:15, 23:30, 00:00, 00:30). |
| TC-116-37 | Each night in its own zone, current zone differs from the night's zone (travelled) | Current zone America/Toronto. Nights of Tue 1, Wed 2, Thu 3 Dec were logged in Europe/London with bedtimes 22:00, 22:30, 23:00 (local). Nights of Fri 4 and Sat 5 Dec were logged in Toronto at 23:00 and 23:30. | Usual bedtime 23:00. (Converting London nights to Toronto time would give 17:00, 17:30, 18:00 and a wrong median of 18:00.) |
| TC-116-38 | Same as above, viewed from the other zone | Nights of Tue 1, Wed 2, Thu 3 Dec were logged in Toronto with bedtimes 22:00, 22:30, 23:00. The user's current zone is now Europe/London. | Usual bedtime 22:30 (not 03:30). |
| TC-116-39 | Zone changes between two nights | Nights logged in London at 23:30 (Mon 30 Nov), then in Toronto at 23:30 (Tue 1 Dec) and 23:30 (Wed 2 Dec). | Usual bedtime 23:30, although the three bedtimes are 5 hours apart in real time. |
| TC-116-40 | Toronto spring-forward (Sun 8 Mar 2026) | Zone Toronto, Now = Mon 9 Mar 2026 10:00. Nights of Thu 5 Mar (bed 23:00 EST), Fri 6 Mar (23:00 EST), Sun 8 Mar (23:00 EDT). Asleep 7 h 30 min each. | Usual bedtime 23:00 (local clock, not shifted by the 1-hour change). |
| TC-116-41 | Toronto fall-back (Sun 1 Nov 2026) | Zone Toronto, Now = Tue 3 Nov 2026 10:00. Nights of Wed 28 Oct (bed 23:00 EDT), Thu 29 Oct (23:00 EDT), Sun 1 Nov (23:00 EST). Asleep 7 h 30 min each. | Usual bedtime 23:00. |
| TC-116-42 | London spring-forward (Sun 29 Mar 2026) | Zone Europe/London, Now = Mon 30 Mar 2026 10:00. Nights of Wed 25 Mar (bed 23:00 GMT), Fri 27 Mar (23:00 GMT), Sun 29 Mar (23:00 BST). Asleep 7 h 30 min each. | Usual bedtime 23:00. |
| TC-116-43 | London fall-back (Sun 25 Oct 2026) | Zone Europe/London, Now = Mon 26 Oct 2026 10:00. Nights of Wed 21 Oct (bed 23:00 BST), Fri 23 Oct (23:00 BST), Sun 25 Oct (23:00 GMT). Asleep 7 h 30 min each. | Usual bedtime 23:00. |
| TC-116-44 | Bedtime inside the repeated hour (Toronto, Sun 1 Nov 2026, 01:30 happens twice) | Now = Tue 3 Nov 10:00. Nights of Wed 28 Oct (bed 23:30), Thu 29 Oct (23:30), Sat 31 Oct (bed 01:30 on 1 Nov, first 01:30, EDT). | Usual bedtime 23:30. The 01:30 night is the night of Sat 31 Oct and sorts after 23:30. |

## AC5: Fewer than 3 nights

The Message is `Log at least 3 nights this week to see your summary.` Now = Mon 7 Dec 10:00 Toronto unless stated.

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-116-45 | No data at all (new user) | New account, empty diary. Open the home page. | The Message is shown, exactly as written. No average, no usual bedtime. |
| TC-116-46 | One night in the window | Log Wed 2 Dec (bed 23:00, 8 h). | The Message. No average, no usual bedtime. |
| TC-116-47 | Two nights in the window (one below the limit) | Log Wed 2 Dec and Fri 4 Dec (bed 23:00, 8 h each). | The Message. No average, no usual bedtime. |
| TC-116-48 | Three nights in the window (the limit) | Log Wed 2 Dec, Fri 4 Dec, Sat 5 Dec (bed 23:00, 8 h each). | The Message is not shown. Figures are shown: average 8 h, usual bedtime 23:00. |
| TC-116-49 | Long history, but only 2 nights in the window | Log 14 nights from 16 Nov to 29 Nov, plus Tue 1 Dec and Thu 3 Dec. | The Message. Older nights don't count towards the 3. |
| TC-116-50 | Third night falls outside the window | Log Sun 29 Nov, Tue 1 Dec, Thu 3 Dec. | The Message (only 2 nights in the window). |
| TC-116-51 | Dropping below 3 when the window moves | Log Mon 30 Nov, Tue 1 Dec, Wed 2 Dec. (a) Now = Mon 7 Dec 23:59. (b) Now = Tue 8 Dec 00:00. | (a) Figures are shown (3 nights). (b) The Message (30 Nov has left the window, 2 nights left). |
| TC-116-52 | Message shown without leftover figures | Start with 3 nights so figures show, then change the current zone so the window loses one night (as TC-116-11). | The Message replaces the figures. No stale number remains on the page. |

## AC6: Claims check on all wording

Run `claims.check_text` on every string the summary can show. Banned terms per the claims policy include insomnia, sleep apnea, treat, cure, diagnose, anxiety disorder, prescribe, clinically proven (case-insensitive, whole words).

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-116-53 | The Message | Run the claims check on `Log at least 3 nights this week to see your summary.` | Zero violations. |
| TC-116-54 | Summary with figures | Use the data of TC-116-14. Collect all visible summary text (heading, labels, values). Run the claims check on it. | Zero violations. |
| TC-116-55 | Summary at minimum data | Use the data of TC-116-16. Collect all visible summary text and run the check. | Zero violations. |
| TC-116-56 | Summary with unusual values | Use bedtimes 00:10 and an average of "7 h 25 min", plus a window with 4 nights logged. Run the check on all visible text. | Zero violations. |
| TC-116-57 | Summary text never states a condition or treatment | Read the full summary on the home page in the no-data, 3-night and 7-night states. | No wording suggests a diagnosis, treatment or cure, or uses a banned term in any form (including capitals, e.g. "Treat"). |

## Non-functional

### Real elapsed time across daylight saving

In each case, all nights are 23:00 bedtime unless stated, and asleep time is real elapsed time (UTC difference). The affected night is an hour shorter or longer than the clock difference.

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-116-58 | Toronto spring-forward night | Zone Toronto, Now = Mon 9 Mar 2026. Nights: Tue 3 Mar (23:00 to 07:00, 8 h), Thu 5 Mar (8 h), Sat 7 Mar (bed 23:00 EST, wake 07:00 EDT on Sun 8 Mar). | The 7 Mar night is 7 h (not 8 h). Average (8 + 8 + 7) / 3 = 7 h 40 min. |
| TC-116-59 | Toronto fall-back night | Zone Toronto, Now = Tue 3 Nov 2026. Nights: Wed 28 Oct (8 h), Thu 29 Oct (8 h), Sat 31 Oct (bed 23:00 EDT, wake 07:00 EST on Sun 1 Nov). | The 31 Oct night is 9 h. Average (8 + 8 + 9) / 3 = 8 h 20 min. |
| TC-116-60 | London spring-forward night | Zone Europe/London, Now = Mon 30 Mar 2026. Nights: Tue 24 Mar (8 h), Thu 26 Mar (8 h), Sat 28 Mar (bed 23:00 GMT, wake 07:00 BST on Sun 29 Mar). | The 28 Mar night is 7 h. Average 7 h 40 min. |
| TC-116-61 | London fall-back night | Zone Europe/London, Now = Mon 26 Oct 2026. Nights: Tue 20 Oct (8 h), Thu 22 Oct (8 h), Sat 24 Oct (bed 23:00 BST, wake 07:00 GMT on Sun 25 Oct). | The 24 Oct night is 9 h. Average 8 h 20 min. |
| TC-116-62 | Toronto, bedtime after the change, gap hour | Zone Toronto, Now = Mon 9 Mar 2026. Nights: Tue 3 Mar (bed 23:30, 8 h), Thu 5 Mar (bed 23:30, 8 h), Sat 7 Mar (bed 01:30 EST on Sun 8 Mar, wake 07:30 EDT). | The 7 Mar night is 5 h (clock difference is 6 h). Average (8 + 8 + 5) / 3 = 7 h 0 min. |
| TC-116-63 | Toronto, first 01:30 in the repeated hour | Zone Toronto, Now = Tue 3 Nov 2026. Nights: Wed 28 Oct (bed 23:30, 8 h), Thu 29 Oct (8 h), Sat 31 Oct (bed 01:30 EDT on 1 Nov, wake 07:30 EST). | The 31 Oct night is 7 h (clock difference is 6 h). Average (8 + 8 + 7) / 3 = 7 h 40 min. |
| TC-116-64 | Toronto, second 01:30 in the repeated hour | Same as TC-116-63, but the 31 Oct bedtime is the **second** 01:30 (EST), wake 07:30 EST. | The 31 Oct night is 6 h. Average (8 + 8 + 6) / 3 = 7 h 20 min. |

### Position on the page

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-116-65 | Summary above the diary (figures shown) | Log 3 or more nights. Open the home page. | The summary appears on the home page, above the sleep diary. |
| TC-116-66 | Summary above the diary (no data) | New user, empty diary. Open the home page. | The Message appears on the home page, above the sleep diary. |

## Open questions

Each one needs an answer before the related cases can be finished. Owners are the story's stated roles.

| ID | Question | Why it matters | Who should answer |
|---|---|---|---|
| OQ-1 | Which bedtimes belong to the previous date? The story only says 00:15 is the previous night. What about 05:30, or 12:30 (daytime sleepers, shift workers, naps)? Where does the diary change the "night of" date? | AC1 and AC4 for bedtimes in the morning and afternoon. | Product (Priya N.) |
| OQ-2 | Two entries with the same "night of" date (for example a nap, or a bedtime logged twice): counted as one night or two? | Number of nights (AC2, AC5), mean and median. | Product |
| OQ-3 | An entry with a bedtime but no wake-up time (still sleeping, or forgotten): is it a "logged night"? Is it in the count, the average, the median? | AC2, AC3, AC5, and "tonight" at the edge of the window. | Product |
| OQ-4 | Median with an even number of nights (4 or 6): average of the two middle bedtimes? For example 23:30, 23:30, 00:30, 00:30 gives 23:30 and 00:30 as middle values: is the answer 00:00, or one of them? | AC4. Only the case where both middle values agree (TC-116-35) is written. | Product, with the engineer who owns the nudge |
| OQ-5 | Rounding ties and precision: if the mean is exactly halfway between two multiples of 5 (for example 7 h 22 min 30 s), round up or down? Are durations kept to the minute or the second? | AC3. | Product |
| OQ-6 | Display formats not fixed by the story: usual bedtime in 24-hour (like the nudge's "22:15") or 12-hour? A mean ending in 0 minutes ("8 h 0 min" or "8 h")? How is the count shown ("4", "4 of 7 nights")? What are the labels and heading? Is a bedtime with odd minutes (22:07) shown as is or rounded? | AC2, AC3, AC4 expected strings. | Product |
| OQ-7 | A night that spans a time zone change (bed in Toronto, wake in London): which zone is "its own" zone for the bedtime and for the night-of date? Is real elapsed time still the duration? | AC1, AC3, AC4 for travellers. | Product and engineering lead |
| OQ-8 | AC5 says "no figures are shown". Does that include the number of nights logged (for example "2 nights")? These cases assume it does. The Message also says "this week", while the window is the last seven nights: is that wording final? | AC5, AC6. | Product |
| OQ-9 | Claims: only the Message is worded in the story. Do the heading, labels and any other summary text need to be added to the claims register (as nudge copy must be)? If the claims check fails at runtime, what does the user see (the coach shows a fallback; the story says nothing about the summary)? May the summary add interpretation ("your routine is consistent")? | AC6. TC-116-54 to TC-116-57 check only for violations. | Regulatory & Brand, and Product |
