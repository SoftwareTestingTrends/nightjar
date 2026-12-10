# Test cases: S-120 Delete a night from the diary

Source: [S-120](../stories/S-120.md). For the rules on "usual bedtime" and the nudge I used
[S-114](../stories/S-114.md), [PR-21](../requirements/PR-21.md), [BR-07](../requirements/BR-07.md)
and [claims policy](../claims.md). S-120 links to none of them itself (see OQ-1). I did not read code or tests.

Where the documents don't say what should happen, the Expected result says "see OQ-n" and the question is at the end.

## Test data

**User:** Sam. Current time zone America/Toronto unless a case says otherwise. No quiet hours unless a case says otherwise.
**Rules used:** usual bedtime = median local bedtime of the last 14 nights, needs at least 7 nights. Nudge = usual bedtime minus 45 min, in the user's current local time.
**Bed / wake pairs** (each night is "night of" the date on which the evening starts; a bed time after midnight belongs to the previous date):

| Bedtime | Wake |
|---|---|
| 20:00 | 04:00 |
| 22:00 | 06:00 |
| 23:00 | 07:00 |
| 23:30 | 07:30 |
| 00:30 (next calendar day) | 08:30 |

Datasets (all times Toronto unless stated). "Mistaken" nights are the ones Sam deletes.

| Set | Nights logged | Now | Before deletion | After deleting the mistaken nights |
|---|---|---|---|---|
| **D1** | 9 nights of Sun 4 – Mon 12 Oct 2026: 4 & 5 Oct = 20:00 (mistaken); 6, 7, 8 Oct = 22:00; 9, 10, 11, 12 Oct = 23:00 | Tue 13 Oct 2026 12:00 | Median (5th of 9) = 22:00. Nudge Tue 13 Oct 21:15 | 7 nights, median (4th of 7) = 23:00. Nudge Tue 13 Oct 22:15 |
| **D2** | 7 nights of Tue 6 – Mon 12 Oct 2026, all 23:00 | Tue 13 Oct 2026 12:00 | Usual bedtime 23:00. Nudge 22:15 | Delete one night: 6 nights, no usual bedtime, no nudge |
| **D3** (midnight) | 9 nights of Sun 8 – Mon 16 Nov 2026: 8 & 9 Nov = 22:00 (mistaken); 10, 11, 12 Nov = 23:30; 13, 14, 15, 16 Nov = 00:30 (bed after midnight, so the night of 13 Nov starts 00:30 Sat 14 Nov) | Tue 17 Nov 2026 12:00 | Median (5th of 9) = 23:30. Nudge Tue 17 Nov 22:45 | 7 nights, median (4th of 7) = 00:30. Nudge Tue 17 Nov 23:45 |
| **D4a** (Toronto, spring forward 8 Mar) | 9 nights of Sat 28 Feb – Sun 8 Mar 2026, same pattern as D1: 28 Feb & 1 Mar = 20:00 (mistaken); 2, 3, 4 Mar = 22:00; 5, 6, 7, 8 Mar = 23:00 | Mon 9 Mar 2026 12:00 (EDT) | Nudge Mon 9 Mar 21:15 EDT | Nudge Mon 9 Mar 22:15 EDT |
| **D4b** (Toronto, fall back 1 Nov) | 9 nights of Sat 24 Oct – Sun 1 Nov 2026, same pattern: 24 & 25 Oct = 20:00 (mistaken); 26, 27, 28 Oct = 22:00; 29, 30, 31 Oct, 1 Nov = 23:00 | Mon 2 Nov 2026 12:00 (EST) | Nudge Mon 2 Nov 21:15 EST | Nudge Mon 2 Nov 22:15 EST |
| **D4c** (London, spring forward 29 Mar) | 9 nights of Sat 21 – Sun 29 Mar 2026, same pattern, zone Europe/London, user's current zone Europe/London | Mon 30 Mar 2026 12:00 (BST) | Nudge Mon 30 Mar 21:15 BST | Nudge Mon 30 Mar 22:15 BST |
| **D4d** (London, fall back 25 Oct) | 9 nights of Sat 17 – Sun 25 Oct 2026, same pattern, zone Europe/London, current zone Europe/London | Mon 26 Oct 2026 12:00 (GMT) | Nudge Mon 26 Oct 21:15 GMT | Nudge Mon 26 Oct 22:15 GMT |
| **D5** (zone change) | 7 nights of Mon 5 – Sun 11 Oct 2026 logged in Europe/London, all 23:00 London time; plus the night of Mon 12 Oct logged in America/Toronto at 20:00 (mistaken). User has since moved: current zone America/Toronto | Tue 13 Oct 2026 12:00 Toronto | 8 nights, median 23:00 (local to each night). Nudge Tue 13 Oct 22:15 Toronto | 7 nights, median 23:00. Nudge Tue 13 Oct 22:15 Toronto |
| **D6** (window edge) | 16 nights of Thu 1 – Fri 16 Oct 2026: 1 & 2 Oct = 20:00; 3–10 Oct = 22:00; 11–16 Oct = 23:00 | Sat 17 Oct 2026 12:00 | Last 14 nights are 3–16 Oct. Median (7th and 8th both 22:00) = 22:00. Nudge Sat 17 Oct 21:15 | See TC-120-27 and TC-120-28 |

---

## AC1: Each night has a "Delete" button

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-120-1 | Every night in the diary has a button | 1. Load D1. 2. Open the diary. | 9 nights are listed and each one has a button labelled "Delete". |
| TC-120-2 | The button belongs to its own night | 1. Load D1. 2. Look at the row for the night of 9 Oct (bed 23:00, wake 07:00). | The "Delete" button is in that row, not in a neighbouring row. |
| TC-120-3 | A night added later gets a button | 1. Load D1. 2. Log a new night of Tue 13 Oct, bed 23:00, wake 07:00. | The new night is listed and has a "Delete" button without reloading the page (or after a reload: see OQ-9 if the behaviour differs). |
| TC-120-4 | Only one night in the diary | 1. Start with an empty diary. 2. Log one night of Mon 12 Oct 23:00 to 07:00. | The single night has a "Delete" button. |
| TC-120-5 | Empty diary | 1. Open the diary with no nights. | No "Delete" button is shown. What the diary shows instead: see OQ-8. |
| TC-120-6 | Night logged in another time zone | 1. Load D5. 2. Open the diary. | The 7 London nights and the Toronto night all have a "Delete" button. |

## AC2: Confirmation "Delete this night?"

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-120-7 | Clicking Delete asks first | 1. Load D1. 2. Click "Delete" on the night of 4 Oct. | A question "Delete this night?" appears with two buttons, "Delete" and "Cancel". The night of 4 Oct is still listed and the usual bedtime and nudge are unchanged (21:15). |
| TC-120-8 | Confirm | 1. Load D1. 2. Click "Delete" on the night of 4 Oct. 3. Click "Delete" in the question. | The night of 4 Oct is removed from the diary. |
| TC-120-9 | Cancel | 1. Load D1. 2. Click "Delete" on the night of 4 Oct. 3. Click "Cancel". | The question closes. The night of 4 Oct is still in the diary, and the usual bedtime (22:00) and nudge (Tue 13 Oct 21:15) are unchanged. |
| TC-120-10 | Cancel, then reload | 1. Do TC-120-9. 2. Reload the page. | 9 nights are listed, including 4 Oct. |
| TC-120-11 | The question is about the night clicked | 1. Load D1. 2. Click "Delete" on the night of 9 Oct, then "Delete" in the question. | Only the night of 9 Oct is removed. 8 nights remain, including 4 and 5 Oct. |
| TC-120-12 | Two different nights, one after the other | 1. Load D1. 2. Click "Delete" on the night of 4 Oct, then "Cancel". 3. Click "Delete" on the night of 5 Oct, then "Delete" in the question. | The night of 5 Oct is removed. The night of 4 Oct remains. |
| TC-120-13 | Question wording is exact | 1. Click "Delete" on any night. | The text is exactly "Delete this night?" and the buttons are exactly "Delete" and "Cancel" (capitalisation as written). |
| TC-120-14 | Dismiss the question without a button (Esc key, click outside) | 1. Click "Delete" on a night. 2. Press Esc. Repeat, clicking outside the question instead. | See OQ-5. |
| TC-120-15 | Double-click on the confirming "Delete" | 1. Load D1. 2. Click "Delete" on 4 Oct. 3. Double-click "Delete" in the question. | The night of 4 Oct is removed once. No other night is removed (9 becomes 8 nights, and not 7). |
| TC-120-16 | The question and all page text pass the claims check | 1. Run `check_text` on "Delete this night?", "Delete" and "Cancel". | No violations. |

## AC3: A deleted night is no longer counted

### Diary

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-120-17 | Deleted night disappears from the diary | 1. Load D1. 2. Delete the night of 4 Oct (confirm). | The diary lists 8 nights; the night of 4 Oct is not among them. |
| TC-120-18 | Deletion is permanent after a reload | 1. Do TC-120-17. 2. Reload the page. | The night of 4 Oct is still not listed. |
| TC-120-19 | A 00:15 bedtime is deleted as the previous date | 1. Log nights of Thu 12 Nov and Fri 13 Nov at 23:00, and a night with bed 00:15 on Sun 15 Nov, wake 07:45. 2. Delete the entry shown as the night of Sat 14 Nov (confirm). 3. Now = Mon 16 Nov 10:00. | The Sat 14 Nov night is removed; the nights of Thu 12 and Fri 13 Nov remain. |
| TC-120-20 | Delete the only night | 1. Log one night. 2. Delete it. | The diary no longer lists it. What the diary shows instead: see OQ-8. |

### Usual bedtime and wind-down nudge

| ID | Condition | Steps | Expected result |
|---|---|---|---|
| TC-120-21 | Usual bedtime and nudge recalculate | 1. Load D1. Note the nudge: 21:15. 2. Delete the nights of 4 and 5 Oct (confirm each). | After the first deletion the diary lists 8 nights. After the second, 7 nights remain, the usual bedtime is 23:00 and the page shows "Your next wind-down nudge: 22:15". |
| TC-120-22 | Recalculation survives a reload | 1. Do TC-120-21. 2. Reload. | The nudge still shows 22:15. |
| TC-120-23 | Deleting a night that doesn't change the median | 1. Load D1. 2. Delete the night of 12 Oct (23:00). | 8 nights remain. The nudge is still 21:15 (the 4th and 5th of 8 are 22:00 and 22:00). If a different result appears, see OQ-4. |
| TC-120-24 | Deleting from exactly 8 nights leaves the nudge on | 1. Log 8 nights of 5 – 12 Oct, all 23:00. Now = Tue 13 Oct 12:00. 2. Delete the night of 5 Oct. | 7 nights remain. Usual bedtime 23:00, nudge Tue 13 Oct 22:15. |
| TC-120-25 | Deleting from exactly 7 nights ends the nudge (cold start) | 1. Load D2. Nudge shows 22:15. 2. Delete the night of 6 Oct. | 6 nights remain. There is no usual bedtime and no nudge. What the page shows instead: see OQ-6. |
| TC-120-26 | The nudge comes back when the night is logged again | 1. Do TC-120-25. 2. Log a night of 6 Oct, bed 23:00, wake 07:00. | 7 nights, nudge 22:15 again. |
| TC-120-27 | Deleting a night inside the last 14 when more than 14 are logged | 1. Load D6. 2. Delete the night of 16 Oct (23:00). | The night is removed from the diary. What the usual bedtime becomes depends on whether the window then takes in the night of 2 Oct (20:00): see OQ-3. |
| TC-120-28 | Deleting a night older than the last 14 | 1. Load D6. 2. Delete the night of 1 Oct (20:00). | The night is removed. The last 14 nights (3–16 Oct) are unchanged, so the usual bedtime is still 22:00 and the nudge Sat 17 Oct 21:15. |
| TC-120-29 | Bedtimes on both sides of midnight | 1. Load D3 (before: nudge 22:45). 2. Delete the nights of 8 and 9 Nov (confirm each). | 7 nights remain, usual bedtime 00:30, and the nudge is Tue 17 Nov 23:45. Not 23:30 − 45 min, and not an average of 23:30 and 00:30 treated as 23 hours apart. |
| TC-120-30 | Deleting a night logged in another time zone | 1. Load D5. 2. Delete the Toronto night of 12 Oct (20:00). | 7 London nights remain, each read in London local time: usual bedtime 23:00. The nudge is Tue 13 Oct 22:15 Toronto time (the user's current zone). |
| TC-120-31 | Deleting a London night after moving to Toronto | 1. Load D5. 2. Delete the London night of 5 Oct. | 7 nights remain (6 London, 1 Toronto). Usual bedtime is the median of each night's local bedtime: 23:00 × 6 and 20:00 × 1, so 23:00. Nudge Tue 13 Oct 22:15 Toronto time. |
| TC-120-32 | Quiet hours: still delivered, silently | 1. Load D1 with quiet hours 21:00–07:00. 2. Delete the nights of 4 and 5 Oct. | The nudge for Tue 13 Oct 22:15 is still scheduled and is flagged silent. It is not skipped. |
| TC-120-33 | Nudge text after a deletion passes the claims check | 1. Do TC-120-21. 2. Run `check_text` on the nudge text. | The nudge text is from the claims register `nudge_copy` and has no violations. |
| TC-120-34 | Toronto, spring forward | 1. Load D4a. Nudge 21:15 EDT. 2. Delete the nights of 28 Feb and 1 Mar. | 7 nights remain (including the night of 7 Mar, bed 23:00 EST, wake 07:00 EDT). Usual bedtime 23:00, nudge Mon 9 Mar 22:15 EDT. |
| TC-120-35 | Toronto, fall back | 1. Load D4b. Nudge 21:15 EST. 2. Delete the nights of 24 and 25 Oct. | 7 nights remain. Usual bedtime 23:00, nudge Mon 2 Nov 22:15 EST. |
| TC-120-36 | London, spring forward | 1. Load D4c. 2. Delete the nights of 21 and 22 Mar. | 7 nights remain. Nudge Mon 30 Mar 22:15 BST. |
| TC-120-37 | London, fall back | 1. Load D4d. 2. Delete the nights of 17 and 18 Oct. | 7 nights remain. Nudge Mon 26 Oct 22:15 GMT. |
| TC-120-38 | Delete the night that crosses the clock change | 1. Load D4a. 2. Delete the night of Sat 7 Mar (bed 23:00 EST, wake 07:00 EDT 8 Mar). | The night of 7 Mar is removed. The nights of 6 and 8 Mar remain. 8 nights remain and the usual bedtime is still computed from local bedtimes. |
| TC-120-39 | Nudge for the day after a deletion across the clock change | 1. Do TC-120-34. 2. Set now to Tue 10 Mar 12:00 EDT. | Nudge Tue 10 Mar 22:15 EDT (45 min before the usual bedtime in current local time). |
| TC-120-40 | Zone change after a deletion | 1. Do TC-120-21. 2. Change the user's zone to Europe/London on Tue 13 Oct. | The nudge follows the new local time from the next day (S-114 AC2): Wed 14 Oct 22:15 London time. The deleted nights stay out. |
| TC-120-41 | Delete at midnight | 1. Load D1. 2. Set now to Tue 13 Oct 23:59:30 and delete the nights of 4 and 5 Oct, finishing after Wed 14 Oct 00:00:10. | The nudge reflects the 7 remaining nights from the moment the second night is deleted. The nights keep their "night of" dates. |

## Non-functional

The story states no non-functional requirement. The cases above cover daylight saving (TC-120-34 to TC-120-39), because the nudge it feeds has that requirement in S-114. Performance, accessibility and what happens with two open tabs are not stated: see OQ-10 and OQ-11.

## Case count

| Area | Cases |
|---|---|
| AC1 | 6 (TC-120-1 to 6) |
| AC2 | 10 (TC-120-7 to 16) |
| AC3 | 25 (TC-120-17 to 41) |
| **Total** | **41** |

---

## Open questions

| # | Question | Cases affected | Who answers |
|---|---|---|---|
| OQ-1 | S-120 has no "Traces to" link to BR-07 / PR-21 / S-114. Should it? I used those documents for the usual-bedtime and nudge rules. | All of AC3 | Product |
| OQ-2 | Does "the diary" in AC3 include the weekly summary (S-116) and the CSV export (S-117)? Both would otherwise still count a deleted night. | None written; would add cases | Product |
| OQ-3 | "Last 14 nights": 14 most recent *logged* nights, or the last 14 calendar nights? After deleting a night in the window, does an older logged night move in? | TC-120-27, 28 | Product |
| OQ-4 | PR-21 doesn't say what the median is for an even number of nights (e.g. 8). Average of the middle two, earlier, or later? I picked data where the answer is the same either way, but TC-120-23 and TC-120-21 (step 1) depend on it. | TC-120-21, 23 | Product |
| OQ-5 | Does Esc or clicking outside the question count as "Cancel"? | TC-120-14 | Product |
| OQ-6 | When a deletion drops the diary below 7 nights, what does the page show where the nudge was? S-114 only says there is no nudge. | TC-120-25 | Product |
| OQ-7 | Is a deletion reversible (undo, trash, restore)? Does it also delete the night's journal notes, and are the notes still available to the coach? | AC3, none written | Product (notes and coach: also Regulatory & Brand if the coach wording changes) |
| OQ-8 | What does the diary show when it has no nights (the empty state), and does that text pass the claims check? | TC-120-5, 20 | Product; Regulatory & Brand for the copy |
| OQ-9 | Does the page update in place after confirming, or reload? | TC-120-3, 17 | Product |
| OQ-10 | Is there a limit on how fast a deletion must complete, or any accessibility requirement for the question (keyboard focus, screen reader)? | None written | Product |
| OQ-11 | If the same night is deleted in two tabs, or a night is deleted that no longer exists, what should the user see? | None written | Product |
