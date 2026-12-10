This isn't a bug, so I haven't written a repro script.

Importing the same CSV twice doesn't store the nights twice. The code skips nights it already has, and a run confirmed it.

- **Code:** both import paths (`POST /import` in `src/nightjar/web.py:86` and the CSV loader in the browser-check skill) call `Diary.add_nights()` in `src/nightjar/diary.py:70`. It reads the existing `(bedtime_utc, wake_time_utc)` pairs, converts each incoming night to UTC, and only inserts pairs it hasn't seen. Because of the UTC conversion, the same instant written with a different offset still counts as a duplicate.
- **Run:** on an empty throwaway database, importing `data/sample_nights.csv` the first time added 21 nights. The second import added 0, and the diary held 21 nights. I ran this through `Diary` directly, not through the web page.

If you saw doubled nights, these are the likely causes:

- **Different values for the same night:** a night is a duplicate only if both bedtime and wake time match exactly. If the second CSV had slightly different times, such as a re-exported file with edited minutes or seconds, those rows count as new nights.
- **Manual entry:** nights added through the form call `add_night()` directly, with no duplicate check. Typing in a night that's also in the CSV would store it twice. That looks intended, but you may want it changed.
- **Old data:** an existing database could have duplicates from before the dedupe existed.

If you can share the CSV, or the import count shown after the second upload (`/?imported=N`), I can check which of these it is. I can also test through the web endpoint if you'd like.