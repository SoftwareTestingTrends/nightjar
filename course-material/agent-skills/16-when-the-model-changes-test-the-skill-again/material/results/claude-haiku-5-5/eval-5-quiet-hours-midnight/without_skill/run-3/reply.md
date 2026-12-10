It isn't a bug in this code, so I didn't write a repro. I did create `bugs/quiet-hours-midnight-end/repro.py` before I found that out, and I couldn't delete it because removal needs approval. It exits 0 because the bug doesn't reproduce. Please delete `bugs/quiet-hours-midnight-end/` (it's gitignored, so it won't show in `git status`). I also left a probe script in `/tmp/nj_probe/`, which is outside the repo.

**What I checked:** I drove the real `create_app` with a temp database and posted settings through the same `/settings` route the form uses:

| quiet_start | quiet_end | Result |
|---|---|---|
| 21:00 | 00:00 | Saved, `quiet_end` = 00:00 |
| 21:00 | 23:59 | Saved |
| 00:00 | 07:00 | Saved |
| 23:00 | 00:00 | Saved |
| 21:00 | 24:00 | Rejected with 400 (correctly, since 24:00 isn't a valid time) |

After saving 21:00–00:00, the settings page re-renders with `value="00:00"` in the end field, and no error is shown.

**Why I think it isn't a bug here:** The string "Invalid time" doesn't appear anywhere in the source. The only mention is the seeded tracker entry NJ-14, which describes the report but doesn't say where the message comes from. `time.fromisoformat("00:00")` parses fine, and `_parse_time` and `_format_time` treat midnight correctly.

**Possible causes on your side:**
- The running app is built from a different version than this checkout. Check that `make run` is serving this code.
- The message comes from something outside this repo, such as a browser extension, a proxy, or a different server on port 8000.
- The input isn't what you think it is. Try the browser's network tab and see what `POST /settings` sends and what comes back.

If you can paste the response body or the exact text and where it appears, I can dig further. I can also reopen the investigation if you tell me the build you're running.