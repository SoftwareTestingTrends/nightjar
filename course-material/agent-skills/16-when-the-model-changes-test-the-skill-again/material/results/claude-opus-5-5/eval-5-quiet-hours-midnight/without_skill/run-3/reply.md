I couldn't reproduce this, so I haven't written a repro script.

I sent the settings form to the app against a throwaway database:

| Quiet from → to | Result |
|---|---|
| `21:00` → `00:00` | **Saved** (303 redirect). Stored as 21:00–00:00, and the page shows both times again on reload. |
| `21:00` → `24:00` | **Rejected** (400) with the message `hour must be in 0..23` |
| `23:00` → `07:00` | Saved (control case) |

The saved 21:00–00:00 window also works as quiet hours. The check in `src/nightjar/nudge.py:59` treats a window ending at midnight as wrapping past midnight, so 22:00 counts as quiet and 06:00 doesn't. That's what you'd expect.

The setting only fails if the end time reaches the server as **`24:00`**. Midnight has to be entered as `00:00`: the form's time fields only go from 00:00 to 23:59, and the server's time parsing (`time.fromisoformat` in `src/nightjar/web.py:106`) rejects hour 24. Because the window wraps past midnight, ending at `00:00` gives you exactly the quiet hours you want.

If you saw the error while entering `00:00` in a real browser, tell me which browser and the exact error text, and I'll run it through Playwright. The server accepts that value, so the problem would have to be in the browser.

One small thing you could fix: the `24:00` error, `hour must be in 0..23`, comes straight from Python. A friendlier message, like "use 00:00 for midnight", would help, but that's about the wording, not this bug.

My probe script is at `/tmp/qh_probe/probe.py`, outside the repo. Nothing in the repo changed.