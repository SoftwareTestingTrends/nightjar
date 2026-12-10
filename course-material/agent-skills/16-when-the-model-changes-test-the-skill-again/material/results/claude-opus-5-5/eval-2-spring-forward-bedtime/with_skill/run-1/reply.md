It reproduces, but the app's time isn't really wrong. The problem is that it silently changes what you typed, and no requirement says what it should do instead.

**Why 03:30:** on 8 March 2026, Toronto's clocks jumped from 02:00 straight to 03:00, so 02:30 never happened that day. The app read your entry as 02:30 on the old (standard-time) clock. That's 07:30 UTC, which is 03:30 on the new clock. So the stored moment is a sensible reading, and the 5h 30m sleep time is correct for it. What's questionable is that it gives no warning: the entry is accepted and the diary just shows a different time from the one you entered.

**Reproduced:** 3 of 3 times through the web app, using a throwaway database (not `nightjar.db`). The night is saved as 07:30 UTC and the diary shows Bed 03:30, Up 09:00, Slept 5h 30m. The cause is `local_input_to_aware()` in `src/nightjar/diary.py`, which attaches the time zone without checking whether the time actually exists.

**Is it a bug?** None of the requirements or stories (BR-07, PR-21, S-114, S-116, S-117) cover a time that doesn't exist. Under the triage rules, that makes it `confirmed` with Expected "Not specified" and a question for product: should the app reject the time, accept it and tell you about the change, or accept it silently as it does now? If product chooses "silently", it isn't a bug and the bundle should be closed.

**What I wrote:**
- `bugs/D-1-dst-gap-bedtime-shifted/repro.py`: it exits 1 while the entry is accepted silently and shown as a different time (it did in 3 of 3 runs). It exits 0 if the app rejects or flags the entry, or shows the time you entered. If product picks "accept and tell you" and the message appears after the page reloads, the script's pass check will need updating; the report says so.
- `bugs/D-1-dst-gap-bedtime-shifted/report.md`
- `bugs/ledger.md`: new row D-1, `confirmed`, `not filed`.

I used the folder name `D-1-dst-gap-bedtime-shifted` rather than the plain `bugs/<short-name>/` you asked for, because the project's bug-bundle format (`docs/bug-bundles.md`) requires the `D-<n>-` prefix.

The report also asks product a related question I haven't tested: when clocks go back in the fall, 01:30 on 1 Nov 2026 happens twice, and the app probably picks the first one silently.

To file it, run: `/file-bug bugs/D-1-dst-gap-bedtime-shifted`