**D-1 did not reproduce, so I didn't write `repro.py`.** The settings save works for 21:00 to 00:00, and the app has no code that produces an "invalid time" message.

What I tried, against a throwaway database through the same `POST /settings` handler the form uses:

1. `quiet_start=21:00`, `quiet_end=00:00`: returned 303 (saved). The stored value reads back as 21:00 to 00:00, and the settings page renders both fields with no error text.
2. Also saved without error: 21:00 to 23:59, 22:00 to 07:00, and 21:00 with the end left blank.

Source search: no string like "invalid" exists in the time-handling code. The only validation is the timezone check in `diary.py`. `time.fromisoformat` accepts "00:00".

I did not run this in a real browser. Starting a local server needs a command approval I didn't get, so the native `<input type="time">` path is untested. If the message comes from the browser rather than the app, that would explain why the server accepts the value.

I added a ledger row, `bugs/ledger.md` (new file, gitignored), with status `not reproduced`, tracker `not filed`, and the attempts above.

To pursue this, could you tell me:
- The exact message you see and where it appears (under the field, or in a red banner on the page).
- The browser and whether the time fields use a 12-hour AM/PM display.
- Whether you're on the page from the `make run` server.

With that, I can run the browser check or a targeted repro.