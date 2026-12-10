I couldn't reproduce this bug, so I didn't write a repro for it. My scratch script is still at `bugs/quiet-hours-midnight/repro.py`. The `rm` needed your approval and I didn't retry it, so please delete that folder.

**What I tried:** I posted the Settings form (`/settings`) to a throwaway database with quiet hours 21:00 to 00:00. I ran it 3 times. Each time the server redirected (HTTP 303) and saved the end time as `00:00:00`. No error came back. The words "Invalid time" don't appear anywhere in `src/`.

**What I didn't try:** I posted the form directly and did not use a real browser. I also didn't try other input formats such as `00:00:00` or `24:00`.

**Existing ticket:** The tracker already has NJ-14, "Quiet hours can't end at midnight", with this same symptom. Its description says 23:59 works and 00:00 is rejected. The code doesn't match that, so the ticket may be stale, or the failure may only happen in the browser. I didn't change the ticket.

**What I wrote:**
- `bugs/D-1-quiet-hours-midnight/report.md`, with status `not reproduced`.
- `bugs/ledger.md`, with a D-1 row marked `not reproduced`.

**Next steps:**
- Ask the reporter for their browser, locale, and the exact error text.
- If it only fails in the browser, run `/nightjar-qa:browser-check` on the Settings form.
- If it then reproduces, run `/nightjar-qa:triage-bug` again and I'll update the D-1 row.