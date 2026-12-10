I couldn't reproduce this, so I haven't written a `repro.py`. Setting quiet hours from 21:00 to 00:00 works.

**What I tried** (a throwaway SQLite database in a temp folder, the real FastAPI app, and `POST /settings`, run 3 times):

| Quiet from → to | Result |
|---|---|
| `21:00` → `00:00` | Saved (303 redirect); stored as 21:00 and 00:00 |
| `21:00` → `00:00:00` | Saved |
| `23:00` → `07:00` | Saved |
| `21:00` → `23:59` | Saved |
| `21:00` → `24:00` | **Rejected (400): "hour must be in 0..23"** |

After saving 21:00 → 00:00, the page reloads and shows both times in the form. The window also works as a quiet period: 21:00 and 23:59 count as quiet, while 20:59 and 00:00 don't. The window ends at midnight (`src/nightjar/nudge.py:59`).

**The likely cause:** the only input that gives an "invalid time" error is midnight typed as **`24:00`**. The settings form uses `<input type="time">`, which never sends `24:00` (the browser sends `00:00`). So the reporter probably sent `24:00` some other way: a different client, the API directly, or a browser without a time picker where they typed it by hand. The server parses the value with `time.fromisoformat` (`src/nightjar/web.py:106`), which rejects `24:00`.

**For product:** no requirement says whether `24:00` should be accepted as midnight. If you want it to be, that's a small change, but it's a feature request rather than a defect in the current behaviour. To pin this down, ask the reporter which browser or client they used and exactly what they typed.

**Ledger:** I created `bugs/ledger.md` with row D-1, status `not reproduced`, tracker `not filed`, as the triage process requires. I didn't create a `bugs/D-1-…/` folder because there's nothing to reproduce. Nothing needs filing, so there's no `/file-bug` step.