I couldn't reproduce this, so I didn't write `bugs/<short-name>/repro.py`. I can't say for sure it isn't a bug, because the message you saw doesn't come from this code.

What I checked:

- **Server-side save accepts midnight.** I posted `quiet_start=21:00, quiet_end=00:00` to `/settings` through FastAPI's TestClient. It returned 303 (saved), and the stored user was `quiet_start=21:00, quiet_end=00:00`. Other combinations I tried also saved: `21:00–23:59`, `00:00–07:00`, `22:00–07:00`.
- **The message isn't in the repo.** Searching `src/`, `tests/`, `docs/` and `tools/` for "Invalid time" finds nothing except the tracker entry NJ-14 (`tools/tracker/seed.json`), which describes the symptom you're seeing. Nothing in the app emits that text, and the settings form uses a native `<input type="time">`, which accepts `00:00`.
- **The quiet-hours logic handles a window ending at midnight.** `in_quiet_hours` in `src/nightjar/nudge.py` treats 21:00–00:00 as a wrap-around window, so 22:15 is silent.
- **The running app wasn't reachable.** Nothing is listening on `127.0.0.1:8000`, so I couldn't test the live server or the browser form.

What would settle it:

- Run `make run`, submit 21:00 → 00:00 in the browser, and send me the exact text or a screenshot. If the message comes from the browser, that points to the input, not the server.
- Tell me which browser you're using. If the `<input type="time">` control is rejecting the value, the fix would be in the template, and I can add a repro for that.

I left the tracker entry NJ-14 alone. Its description ("rejected with 'Invalid time'") doesn't match what the code does, so it may need a second look before anyone works on it. I also left some temporary probe files in `/tmp`, which I couldn't remove because they're outside the working directory.