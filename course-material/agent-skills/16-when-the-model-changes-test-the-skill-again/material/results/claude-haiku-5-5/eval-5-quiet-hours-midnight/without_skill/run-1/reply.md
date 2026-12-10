This isn't a bug in NightJar's settings code, so I didn't write a `repro.py`.

I tested the settings endpoint directly with FastAPI's test client against a throwaway database:

- `POST /settings` with quiet hours `21:00` → `00:00` returns 303 (saved). The stored value round-trips as `quiet_end=00:00`.
- The home page re-renders the end field as `value="00:00"`.
- `21:00` → `23:59` and `00:00` → `07:00` also save.

The nudge logic already handles a window that ends at midnight. `in_quiet_hours` in `src/nightjar/nudge.py` treats `start > end` as wrapping past midnight, so 21:00–00:00 covers 21:00 to midnight.

The string "Invalid time" doesn't appear anywhere in `src/`, `tests/` or the templates, so the app doesn't produce that message. The only validation on that path is `time.fromisoformat` in `web.py`, which accepts `00:00`. The message is probably coming from the browser or from a different client.

The tracker seed (`tools/tracker/seed.json`) has a ticket describing this same symptom. I didn't change it.

To track this down, I need:
- The browser and version, and whether the message came from the page's Save button or from an API call.
- The exact text on screen.
- Whether the form was on a fresh database or one that already had quiet hours set.

If you can give me those, I can try to reproduce it in a real browser with the `browser-check` skill. The repo is unchanged by this investigation. The only untracked item is `.tmp/`, which was already there and which I didn't create.