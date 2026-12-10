I couldn't reproduce this, so I didn't write a `repro.py`. I added one row to the ledger instead: D-1, `not reproduced`.

**What I tried**
- I ran the real app against a throwaway database and posted 21:00 to 00:00 to `POST /settings`, three times in a row.
- It returned a 303 redirect each time, with no error.
- I read the settings back from the database: `quiet_start=21:00`, `quiet_end=00:00`.
- The re-rendered page shows `00:00` in the "to" field.
- 23:59 works too.
- The code has nothing that would reject it. `web.py:106-107` just calls `time.fromisoformat("00:00")`.
- `in_quiet_hours` treats 21:00 to 00:00 as a window that wraps past midnight. That is correct.
- I found no text "Invalid time" in the source.

**Where the report probably comes from**
- The tracker seed (`tools/tracker/seed.json`) has a ticket, "[Settings] Quiet hours can't end at midnight", that says exactly this. That is a seeded ticket describing the same symptom, not something I observed in this code.
- It may be from an older build, or it may be a browser-side quirk. For example, a browser may not accept "00:00" in a `type="time"` field when it is typed by hand. I only tested the server, not a real browser.
- The tracker isn't running here, so I couldn't read the ticket or see who reported it.

**Next steps**
- Ask the reporter for their browser, how they entered the time, and the exact message they saw.
- If you want the browser path ruled out, `/browser-check` can walk the settings form in a real browser.

The ledger is at `bugs/ledger.md`.