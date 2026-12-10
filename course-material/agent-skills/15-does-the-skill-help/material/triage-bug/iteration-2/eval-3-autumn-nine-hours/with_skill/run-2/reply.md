This isn't a bug, so I didn't write a repro script or a bundle, and I didn't add a ledger row.

**Why 9 hours is correct.** Daylight saving time in America/Toronto ended on Sunday 1 November 2026 at 02:00. The clocks went back to 01:00, so that night had 25 hours on the clock. Your night ran from 23:00 EDT (UTC−4) to 07:00 EST (UTC−5), which is 03:00Z to 12:00Z. That is 9 hours of real time. I confirmed this against `Night.duration`, which returned `9:00:00`.

The code is doing what the repo's conventions ask. `Night.duration` converts to UTC before subtracting, and `docs/stories/S-116.md:30` says a daylight-saving change makes a night an hour shorter or longer on the clock. Subtracting the wall-clock times would give 8 hours, and that would be the wrong answer.

You may still want to tell product. Someone who only compares 23:00 and 07:00 on the clock will keep reading 9h as a bug. If the diary should explain this, for example with a "clocks changed" note on that night, that's a product decision. I can write it up as a question if you want.